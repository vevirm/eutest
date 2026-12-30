from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from html.parser import HTMLParser
from typing import Any, Iterable

from .util import host_allowed, is_https, normalize_space, parse_datetime


NORMALIZATION_VERSION = "html-text-v1: entities decoded; tags removed; whitespace collapsed"


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.ignored_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in {"script", "style", "noscript", "svg"}:
            self.ignored_depth += 1
        elif not self.ignored_depth and tag.lower() in {"p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4"}:
            self.parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in {"script", "style", "noscript", "svg"} and self.ignored_depth:
            self.ignored_depth -= 1
        elif not self.ignored_depth and tag.lower() in {"p", "div", "li", "tr", "h1", "h2", "h3", "h4"}:
            self.parts.append(" ")

    def handle_data(self, data: str) -> None:
        if not self.ignored_depth:
            self.parts.append(data)


def html_to_text(value: str | None) -> str:
    if not value:
        return ""
    parser = _TextExtractor()
    parser.feed(value)
    parser.close()
    return normalize_space("".join(parser.parts))


class _ArticleTextExtractor(HTMLParser):
    """Prefer main/article text and exclude detectable site chrome.

    This is deliberately conservative extraction, not a claim that every page's
    complete article was isolated. The chosen scope is stored with each result.
    """

    block_tags = {"p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4", "section"}
    ignored_tags = {"script", "style", "noscript", "svg", "nav", "footer", "aside", "form", "button", "select"}
    capture_tags = {"main", "article"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.main_parts: list[str] = []
        self.stack: list[tuple[str, bool, bool]] = []
        self.ignored_depth = 0
        self.main_depth = 0
        self.link_records: list[dict[str, Any]] = []
        self.active_links: list[dict[str, Any]] = []

    def _space(self) -> None:
        if self.ignored_depth:
            return
        self.parts.append(" ")
        if self.main_depth:
            self.main_parts.append(" ")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        captured = tag in self.capture_tags
        if captured:
            self.main_depth += 1
        ignored = tag in self.ignored_tags or (tag == "header" and not self.main_depth)
        if ignored:
            self.ignored_depth += 1
        self.stack.append((tag, ignored, captured))
        if tag == "a" and not self.ignored_depth:
            href = next((value or "" for key, value in attrs if key.lower() == "href"), "").strip()
            if href:
                record = {"href": href, "parts": [], "main": bool(self.main_depth)}
                self.link_records.append(record)
                self.active_links.append(record)
        if tag in self.block_tags:
            self._space()

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "a" and self.active_links:
            self.active_links.pop()
        match_index = next(
            (index for index in range(len(self.stack) - 1, -1, -1) if self.stack[index][0] == tag),
            None,
        )
        if match_index is not None:
            removed = self.stack[match_index:]
            del self.stack[match_index:]
            for _, ignored, captured in removed:
                if ignored:
                    self.ignored_depth = max(0, self.ignored_depth - 1)
                if captured:
                    self.main_depth = max(0, self.main_depth - 1)
        if tag in self.block_tags:
            self._space()

    def handle_data(self, data: str) -> None:
        if self.ignored_depth:
            return
        self.parts.append(data)
        if self.main_depth:
            self.main_parts.append(data)
        for link in self.active_links:
            link["parts"].append(data)


def html_to_article_content(value: str | None) -> tuple[str, str, list[dict[str, str]]]:
    """Return normalized text, its scope, and links inside that same scope."""
    if not value:
        return "", "empty", []
    parser = _ArticleTextExtractor()
    parser.feed(value)
    parser.close()
    main_text = normalize_space("".join(parser.main_parts))
    used_main = len(main_text) >= 80
    text = main_text if used_main else normalize_space("".join(parser.parts))
    scope = "main_or_article" if used_main else "body_without_detected_navigation"
    links = []
    for record in parser.link_records:
        if used_main and not record["main"]:
            continue
        links.append({
            "href": str(record["href"]),
            "text": normalize_space("".join(record["parts"])),
        })
    return text, scope, links


def html_to_article_text(value: str | None) -> tuple[str, str]:
    """Return normalized page text and the extraction scope actually used."""
    text, scope, _ = html_to_article_content(value)
    return text, scope


@dataclass
class FeedItem:
    item_id: str
    title: str
    url: str | None
    summary: str
    published_raw: str | None
    published: Any
    fields: dict[str, str]
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ParseResult:
    items: list[FeedItem]
    rejections: list[dict[str, str]]
    feed_title: str
    metadata: dict[str, Any] = field(default_factory=dict)


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _child_text(element: ET.Element, names: Iterable[str]) -> str | None:
    wanted = {name.lower() for name in names}
    for child in element.iter():
        if child is element:
            continue
        if _local_name(child.tag) in wanted:
            text = "".join(child.itertext()).strip()
            if text:
                return text
    return None


def _child_element(element: ET.Element, names: Iterable[str]) -> ET.Element | None:
    wanted = {name.lower() for name in names}
    for child in element.iter():
        if child is not element and _local_name(child.tag) in wanted:
            return child
    return None


def _atom_link(element: ET.Element) -> str | None:
    links = [child for child in element if _local_name(child.tag) == "link"]
    for link in links:
        rel = link.attrib.get("rel", "alternate")
        if rel == "alternate" and link.attrib.get("href"):
            return link.attrib["href"].strip()
    return links[0].attrib.get("href", "").strip() if links else None


def parse_feed(content: bytes, *, allowed_item_hosts: set[str]) -> ParseResult:
    if len(content) > 8_000_000:
        raise ValueError("Feed exceeds parser byte limit")
    lowered = content.lower()
    if b"<!doctype" in lowered or b"<!entity" in lowered:
        raise ValueError("DTD and entity declarations are not accepted")
    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        raise ValueError(f"Invalid XML feed: {exc}") from exc
    root_name = _local_name(root.tag)
    items: list[FeedItem] = []
    rejections: list[dict[str, str]] = []
    feed_title = ""
    if root_name == "rss":
        channel = next((child for child in root if _local_name(child.tag) == "channel"), None)
        if channel is None:
            raise ValueError("RSS channel is missing")
        feed_title = html_to_text(_child_text(channel, {"title"}))
        elements = [child for child in channel if _local_name(child.tag) == "item"]
        for element in elements:
            title = html_to_text(_child_text(element, {"title"}))
            url = (_child_text(element, {"link"}) or "").strip() or None
            summary_raw = _child_text(element, {"encoded", "description", "summary"}) or ""
            summary = html_to_text(summary_raw)
            published_raw = _child_text(element, {"pubdate", "published", "updated", "date"})
            item_id = (_child_text(element, {"guid", "id"}) or url or title).strip()
            metadata = _notification_metadata(element)
            _append_item(items, rejections, element, item_id, title, url, summary, published_raw, metadata, allowed_item_hosts)
    elif root_name == "feed":
        feed_title = html_to_text(_child_text(root, {"title"}))
        elements = [child for child in root if _local_name(child.tag) == "entry"]
        for element in elements:
            title = html_to_text(_child_text(element, {"title"}))
            url = _atom_link(element)
            summary = html_to_text(_child_text(element, {"summary", "content"}))
            published_raw = _child_text(element, {"published", "updated"})
            item_id = (_child_text(element, {"id"}) or url or title).strip()
            metadata = _notification_metadata(element)
            _append_item(items, rejections, element, item_id, title, url, summary, published_raw, metadata, allowed_item_hosts)
    else:
        raise ValueError(f"Unsupported feed root: {root_name}")
    metadata: dict[str, Any] = {}
    more_entries_raw = _child_text(root, {"moreentries"})
    if more_entries_raw is not None:
        raw = normalize_space(more_entries_raw)
        metadata["more_entries_raw"] = raw
        if raw.casefold() == "true":
            metadata["more_entries"] = True
        elif raw.casefold() == "false":
            metadata["more_entries"] = False
        else:
            metadata["more_entries"] = None
            rejections.append({"reason": "notification_more_entries_invalid", "title": feed_title[:200]})
    return ParseResult(items=items, rejections=rejections, feed_title=feed_title, metadata=metadata)


def _notification_metadata(element: ET.Element) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    cellar_id = _child_text(element, {"cellarid"})
    if cellar_id:
        metadata["cellar_id"] = cellar_id
    root_cellar_id = _child_text(element, {"rootcellarid"})
    if root_cellar_id:
        metadata["root_cellar_id"] = root_cellar_id
    classes = [_local_name(child.tag) for child in element.iter()]
    if "class" in classes:
        metadata["classes"] = ["".join(child.itertext()).strip() for child in element.iter() if _local_name(child.tag) == "class"]
    identifiers = ["".join(child.itertext()).strip() for child in element.iter() if _local_name(child.tag) == "identifier"]
    if identifiers:
        metadata["identifiers"] = identifiers
    return metadata


def _append_item(
    items: list[FeedItem],
    rejections: list[dict[str, str]],
    element: ET.Element,
    item_id: str,
    title: str,
    url: str | None,
    summary: str,
    published_raw: str | None,
    metadata: dict[str, Any],
    allowed_item_hosts: set[str],
) -> None:
    if not item_id and not title:
        rejections.append({"reason": "missing_id_and_title", "title": title[:200]})
        return
    if url:
        if not is_https(url) or not host_allowed(url, allowed_item_hosts):
            rejections.append({"reason": "item_url_not_allowlisted", "title": title[:200], "url_host": url})
            return
    fields = {"title": title, "summary": summary}
    items.append(
        FeedItem(
            item_id=item_id,
            title=title,
            url=url,
            summary=summary,
            published_raw=published_raw,
            published=parse_datetime(published_raw),
            fields=fields,
            metadata=metadata,
        )
    )
