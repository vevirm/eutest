from __future__ import annotations

import re
from datetime import date, datetime
from typing import Any, Iterable
from urllib.parse import quote, urlencode

from .feeds import ParseResult, parse_feed
from .http import FetchResult, SourceFetchError, fetch_bytes
from .util import isoformat


ALLOWED_CHANNELS = {"ingestion", "nal", "sparql-load", "ontology"}
ALLOWED_HOSTS = {"publications.europa.eu", "op.europa.eu", "data.europa.eu", "eur-lex.europa.eu"}


def build_resource_url(ps_name: str, ps_id: str, language: str = "eng") -> str:
    if not re.fullmatch(r"[a-z][a-z0-9_-]*", ps_name):
        raise ValueError("Invalid Cellar production system name")
    if not re.fullmatch(r"[A-Za-z0-9_.:-]+", ps_id) or ".." in ps_id:
        raise ValueError("Invalid Cellar production system id")
    if not re.fullmatch(r"[a-z]{3}", language):
        raise ValueError("Language must be a three-letter ISO 639-3 code")
    url = f"https://publications.europa.eu/resource/{quote(ps_name, safe='')}/{quote(ps_id, safe='_:.-')}"
    return url + "?" + urlencode({"language": language})


def resource_headers(mime_type: str = "application/pdf", language: str = "eng", max_size: int = 50_000_000) -> dict[str, str]:
    if not re.fullmatch(r"[A-Za-z0-9!#$&^_.+-]+/[A-Za-z0-9!#$&^_.+-]+", mime_type):
        raise ValueError("Invalid Accept MIME type")
    if not re.fullmatch(r"[a-z]{3}", language):
        raise ValueError("Invalid Accept-Language code")
    if type(max_size) is not int or max_size < 1:
        raise ValueError("max_size must be a positive integer")
    return {
        "Accept": mime_type,
        "Accept-Language": language,
        "Accept-Max-Cs-Size": str(max_size),
    }


def _date_value(value: str | date | datetime) -> str:
    if isinstance(value, datetime):
        return isoformat(value)
    if isinstance(value, date):
        return value.isoformat()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}(?:\.\d{3})?(?:Z|[+-]\d{2}:\d{2})?)?", value):
        raise ValueError("Invalid Cellar notification date")
    return value


def build_notification_url(
    start: str | date | datetime,
    end: str | date | datetime | None = None,
    *,
    channel: str = "ingestion",
    wemi_classes: Iterable[str] = ("work",),
    page: int = 1,
    action_type: str | None = None,
) -> str:
    if channel not in ALLOWED_CHANNELS:
        raise ValueError("Invalid Cellar notification channel")
    allowed_wemi = {"work", "expression", "manifestation", "item", "dossier", "event", "agent"}
    classes = list(wemi_classes)
    if not classes or any(item not in allowed_wemi for item in classes):
        raise ValueError("Invalid WEMI class")
    if type(page) is not int or page < 1:
        raise ValueError("page must be a positive integer")
    params = {"startDate": _date_value(start), "wemiClasses": ",".join(classes), "page": str(page)}
    if end is not None:
        params["endDate"] = _date_value(end)
    if action_type:
        if action_type not in {"CREATE", "UPDATE", "DELETE"}:
            raise ValueError("Invalid notification action type")
        params["type"] = action_type
    return f"https://publications.europa.eu/webapi/notification/{channel}?" + urlencode(params)


def build_sparql_url(query: str, *, max_rows: int = 100) -> str:
    """Build a read-only SPARQL request. The query still requires live validation."""
    if type(max_rows) is not int or max_rows < 1:
        raise ValueError("max_rows must be a positive integer")
    stripped = query.strip()
    if len(stripped) > 8000:
        raise ValueError("SPARQL query is too long for this GET adapter; use a shorter read-only query")
    if not re.match(r"^(SELECT|ASK|CONSTRUCT|DESCRIBE)\b", stripped, re.IGNORECASE):
        raise ValueError("Only read-only SPARQL query forms are accepted")
    if re.search(r"\b(SERVICE|LOAD|INSERT|DELETE|UPDATE|DROP|CLEAR|CREATE|ADD|MOVE|COPY)\b", stripped, re.IGNORECASE):
        raise ValueError("SPARQL updates and SERVICE calls are not accepted")
    limit = re.search(r"\bLIMIT\s+(\d+)\b", stripped, re.IGNORECASE)
    if stripped.upper().startswith("SELECT") and (not limit or int(limit.group(1)) > max_rows):
        raise ValueError(f"SELECT query needs an explicit LIMIT <= {max_rows}")
    return "https://publications.europa.eu/webapi/rdf/sparql?" + urlencode({
        "query": stripped,
        "format": "application/sparql-results+json",
    })


class CellarClient:
    def __init__(self, settings: dict[str, Any]):
        self.settings = settings
        self.cellar_settings = settings.get("cellar", {})

    def _enabled(self) -> None:
        if not self.cellar_settings.get("enabled", False):
            raise SourceFetchError("Cellar adapter is disabled pending live endpoint validation")

    def fetch_resource_result(self, ps_name: str, ps_id: str, *, mime_type: str = "application/pdf", language: str = "eng") -> FetchResult:
        self._enabled()
        url = build_resource_url(ps_name, ps_id, language)
        return fetch_bytes(
            url,
            allowed_hosts=ALLOWED_HOSTS,
            timeout_seconds=int(self.settings.get("http_timeout_seconds", 45)),
            max_bytes=int(self.cellar_settings.get("max_bytes", 50_000_000)),
            user_agent=self.settings.get("user_agent", "EuSourceMonitor/0.2"),
            headers=resource_headers(mime_type, language, int(self.cellar_settings.get("max_bytes", 50_000_000))),
        )

    def fetch_resource(self, ps_name: str, ps_id: str, *, mime_type: str = "application/pdf", language: str = "eng") -> bytes:
        return self.fetch_resource_result(ps_name, ps_id, mime_type=mime_type, language=language).content

    def fetch_notification_result(self, start: str | date | datetime, end: str | date | datetime | None = None, page: int = 1) -> FetchResult:
        self._enabled()
        url = build_notification_url(
            start,
            end,
            channel=self.cellar_settings.get("channel", "ingestion"),
            wemi_classes=self.cellar_settings.get("wemi_classes", ["work"]),
            page=page,
        )
        return fetch_bytes(
            url,
            allowed_hosts=ALLOWED_HOSTS,
            timeout_seconds=int(self.settings.get("http_timeout_seconds", 45)),
            max_bytes=int(self.settings.get("max_feed_bytes", 4_000_000)),
            user_agent=self.settings.get("user_agent", "EuSourceMonitor/0.2"),
            headers={"Accept": "application/atom+xml"},
        )

    def fetch_notifications(self, start: str | date | datetime, end: str | date | datetime | None = None, page: int = 1) -> ParseResult:
        result = self.fetch_notification_result(start, end, page)
        return parse_feed(result.content, allowed_item_hosts=ALLOWED_HOSTS)

    def fetch_sparql(self, query: str, *, max_rows: int = 100) -> FetchResult:
        self._enabled()
        url = build_sparql_url(query, max_rows=max_rows)
        return fetch_bytes(
            url,
            allowed_hosts=ALLOWED_HOSTS,
            timeout_seconds=int(self.settings.get("http_timeout_seconds", 45)),
            max_bytes=int(self.cellar_settings.get("max_sparql_bytes", 4_000_000)),
            user_agent=self.settings.get("user_agent", "EuSourceMonitor/0.2"),
            headers={"Accept": "application/sparql-results+json"},
        )
