from __future__ import annotations

import json
import re
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlencode, urlsplit

from .execution import MonitorConfigurationError
from .http import SourceFetchError, decode_bytes, fetch_bytes
from .util import is_https, read_json, sha256_bytes


SELECT_FIELDS = [
    "id", "doi", "title", "publication_date", "type", "language",
    "open_access", "best_oa_location", "locations", "abstract_inverted_index",
    "has_content", "content_urls", "is_retracted", "is_pulled", "authorships",
]
CONTENT_EXTENSIONS = {"pdf": "pdf", "grobid_xml": "grobid-xml"}


def is_openalex_content_url(url: str, kind: str) -> bool:
    extension = CONTENT_EXTENSIONS.get(kind)
    if not extension:
        return False
    try:
        parts = urlsplit(url)
    except ValueError:
        return False
    return (
        parts.scheme == "https"
        and parts.hostname == "content.openalex.org"
        and not parts.query
        and not parts.fragment
        and re.fullmatch(r"/works/W\d+\." + re.escape(extension), parts.path) is not None
    )


def validate_search(search: str) -> None:
    operators = re.findall(r"\b(?:AND|OR|NOT)\b", search)
    if len(operators) > 5:
        raise ValueError(f"OpenAlex search has {len(operators)} Boolean operators; project limit is 5 to avoid the lower-rate broad-search tier: {search}")
    if not search.strip():
        raise ValueError("OpenAlex search cannot be empty")


def build_query_url(query: dict[str, Any], settings: dict[str, Any], start_date: str, end_date: str, page: int) -> str:
    openalex_settings = settings["openalex"]
    search = query["openalex"]["search"]
    validate_search(search)
    filters = [f"from_publication_date:{start_date}", f"to_publication_date:{end_date}"]
    if openalex_settings.get("require_oa", True):
        filters.append("is_oa:true")
    params = {
        "search.title_and_abstract": search,
        "filter": ",".join(filters),
        "select": ",".join(openalex_settings.get("select", SELECT_FIELDS)),
        "sort": "publication_date:desc",
        "per_page": str(openalex_settings.get("per_page", 25)),
        "page": str(page),
    }
    return "https://api.openalex.org/works?" + urlencode(params)


def build_work_url(work_id: str, settings: dict[str, Any]) -> str:
    if not re.fullmatch(r"W\d+", work_id):
        raise ValueError("OpenAlex work id must look like W123456789")
    params = {"select": ",".join(settings["openalex"].get("select", SELECT_FIELDS))}
    return f"https://api.openalex.org/works/{work_id}?" + urlencode(params)


def reconstruct_abstract(inverted: dict[str, list[int]] | None) -> dict[str, Any]:
    if not inverted:
        return {"text": "", "errors": ["abstract_missing"]}
    if not isinstance(inverted, dict):
        return {"text": "", "errors": ["abstract_index_invalid"]}
    slots: dict[int, str] = {}
    errors: list[str] = []
    for word, positions in inverted.items():
        if not isinstance(positions, list):
            errors.append("abstract_positions_invalid")
            continue
        for position in positions:
            if type(position) is not int or position < 0:
                errors.append("invalid_abstract_position")
                continue
            if position in slots and slots[position] != word:
                errors.append("conflicting_abstract_position")
            slots[position] = word
    if not slots:
        return {"text": "", "errors": sorted(set(errors + ["abstract_empty"]))}
    ordered_positions = sorted(slots)
    missing_count = ordered_positions[-1] + 1 - len(ordered_positions)
    if missing_count:
        errors.append("abstract_position_gaps")
    # Sorting available slots avoids allocating a huge range for corrupt metadata.
    # Any gap remains an explicit error and forces review in the pipeline.
    text = " ".join(slots[index] for index in ordered_positions)
    text = re.sub(r"\s+", " ", text).strip()
    return {"text": text, "errors": sorted(set(errors))}


def _location(location: dict[str, Any] | None) -> dict[str, Any] | None:
    if not location:
        return None
    source = location.get("source") or {}
    return {
        "landing_page_url": location.get("landing_page_url"),
        "pdf_url": location.get("pdf_url"),
        "license": location.get("license"),
        "license_id": location.get("license_id"),
        "version": location.get("version"),
        "is_oa": location.get("is_oa"),
        "source_name": source.get("display_name"),
        "source_type": source.get("type"),
    }


def access_metadata(work: dict[str, Any]) -> dict[str, Any]:
    return {
        "locations": [_location(location) for location in work.get("locations", []) if location],
        "best_oa_location": _location(work.get("best_oa_location")),
        "open_access": work.get("open_access") or {},
        "has_content": work.get("has_content") or {},
        "content_urls": work.get("content_urls") or {},
        "downloads": [],
        "download_errors": [],
    }


def sanitize_access(access: dict[str, Any]) -> dict[str, Any]:
    """Keep only HTTPS locations and validated OpenAlex cached-content URLs."""
    cleaned = dict(access)
    locations = []
    for location in access.get("locations", []):
        if not location:
            continue
        item = dict(location)
        for key in ("landing_page_url", "pdf_url"):
            if item.get(key) and not is_https(item[key]):
                item[key] = None
        locations.append(item)
    cleaned["locations"] = locations
    best = access.get("best_oa_location")
    if best:
        best = dict(best)
        for key in ("landing_page_url", "pdf_url"):
            if best.get(key) and not is_https(best[key]):
                best[key] = None
        cleaned["best_oa_location"] = best
    content_urls = {}
    for kind, url in (access.get("content_urls") or {}).items():
        if isinstance(url, str) and is_openalex_content_url(url, kind):
            content_urls[kind] = url
    cleaned["content_urls"] = content_urls
    return cleaned


def parse_work(work: dict[str, Any]) -> dict[str, Any]:
    abstract = reconstruct_abstract(work.get("abstract_inverted_index"))
    return {
        "openalex_id": work.get("id"),
        "doi": work.get("doi"),
        "title": work.get("title") or "",
        "publication_date": work.get("publication_date"),
        "type": work.get("type"),
        "language": work.get("language"),
        "is_retracted": bool(work.get("is_retracted")),
        "is_pulled": bool(work.get("is_pulled")),
        "abstract": abstract["text"],
        "abstract_errors": abstract["errors"],
        "fields": {"title": work.get("title") or "", "abstract": abstract["text"]},
        "access": access_metadata(work),
        "authorships": [
            {
                "author": (authorship.get("author") or {}).get("display_name"),
                "institutions": [institution.get("display_name") for institution in authorship.get("institutions", [])],
                "countries": authorship.get("countries") or [],
            }
            for authorship in work.get("authorships", [])
        ],
        "raw_work": work,
    }


class OpenAlexClient:
    def __init__(self, settings: dict[str, Any], api_key: str | None, fixture_dir: Path | None = None, *, deadline: Any = None):
        self.settings = settings
        self.api_key = api_key
        self.fixture_dir = fixture_dir
        self.deadline = deadline
        self.secrets = (api_key,) if api_key else ()

    def _check_deadline(self) -> None:
        if self.deadline is not None:
            self.deadline.check()

    def _timeout_seconds(self) -> int:
        configured = int(self.settings.get("http_timeout_seconds", 45))
        return self.deadline.timeout_seconds(configured) if self.deadline is not None else configured

    def _headers(self) -> dict[str, str]:
        headers = {"Accept": "application/json"}
        if self.api_key:
            headers["Authorization"] = "Bearer " + self.api_key
        return headers

    def fetch_work(self, work_id: str) -> dict[str, Any]:
        """Fetch one work's metadata; this does not imply that full text was accessed."""
        self._check_deadline()
        openalex_settings = self.settings["openalex"]
        if openalex_settings.get("require_key", True) and not self.api_key:
            raise MonitorConfigurationError("OPENALEX_API_KEY is required by config but is not set")
        url = build_work_url(work_id, self.settings)
        result = fetch_bytes(
            url,
            allowed_hosts={"api.openalex.org"},
            timeout_seconds=self._timeout_seconds(),
            max_bytes=int(self.settings.get("max_openalex_bytes", 8_000_000)),
            user_agent=self.settings.get("user_agent", "EuSourceMonitor/0.2"),
            headers=self._headers(),
            secrets=self.secrets,
        )
        try:
            payload = json.loads(decode_bytes(result.content, result.content_type))
        except (json.JSONDecodeError, UnicodeError) as exc:
            raise SourceFetchError(f"Invalid OpenAlex JSON for {work_id}: {exc}") from exc
        if not isinstance(payload, dict) or payload.get("id") != f"https://openalex.org/{work_id}":
            raise SourceFetchError("OpenAlex single-work response did not match the requested work id")
        return payload

    def _fetch_query_page(self, query: dict[str, Any], start_date: str, end_date: str, page: int) -> dict[str, Any]:
        self._check_deadline()
        url = build_query_url(query, self.settings, start_date, end_date, page)
        result = fetch_bytes(
            url,
            allowed_hosts={"api.openalex.org"},
            timeout_seconds=self._timeout_seconds(),
            max_bytes=int(self.settings.get("max_openalex_bytes", 8_000_000)),
            user_agent=self.settings.get("user_agent", "EuSourceMonitor/0.2"),
            headers=self._headers(),
            secrets=self.secrets,
        )
        try:
            payload = json.loads(decode_bytes(result.content, result.content_type))
        except (json.JSONDecodeError, UnicodeError) as exc:
            raise SourceFetchError(f"Invalid OpenAlex JSON for query {query['id']}: {exc}") from exc
        return self._validate_payload(payload, fixture=False)

    def fetch_query(self, query: dict[str, Any], start_date: str, end_date: str) -> dict[str, Any]:
        """Fetch a bounded date window, splitting large result sets by calendar date.

        The page limit applies to each leaf date slice, not to the whole query.
        Disjoint inclusive slices preserve the requested window without relying on
        deep page numbers. A single day over the leaf capacity remains explicitly
        truncated; it is never relabelled as complete.
        """
        self._check_deadline()
        if self.fixture_dir:
            path = self.fixture_dir / f"{query['id']}.openalex.json"
            if not path.exists():
                raise SourceFetchError(f"Missing OpenAlex fixture: {path.name}")
            payload = read_json(path)
            return self._validate_payload(payload, fixture=True)
        openalex_settings = self.settings["openalex"]
        if openalex_settings.get("require_key", True) and not self.api_key:
            raise MonitorConfigurationError("OPENALEX_API_KEY is required by config but is not set")
        max_pages = int(openalex_settings.get("max_pages", 2))
        per_page = int(openalex_settings.get("per_page", 25))
        if per_page < 1 or max_pages < 1:
            raise MonitorConfigurationError("OpenAlex per_page and max_pages must be positive")
        capacity = per_page * max_pages
        try:
            start_day = date.fromisoformat(start_date)
            end_day = date.fromisoformat(end_date)
        except ValueError as exc:
            raise MonitorConfigurationError("Invalid OpenAlex date bounds") from exc
        if end_day < start_day:
            raise MonitorConfigurationError("OpenAlex end date is before its start date")

        def merge(left: dict[str, Any], right: dict[str, Any]) -> dict[str, Any]:
            works_by_id: dict[str, dict[str, Any]] = {}
            for work in left["works"] + right["works"]:
                works_by_id.setdefault(work["id"], work)
            works = list(works_by_id.values())
            count = int(left["count"]) + int(right["count"])
            return {
                "works": works,
                "count": count,
                "truncated": bool(left["truncated"] or right["truncated"] or len(works) < count),
                "slices": left["slices"] + right["slices"],
            }

        def collect(slice_start: date, slice_end: date) -> dict[str, Any]:
            slice_start_text = slice_start.isoformat()
            slice_end_text = slice_end.isoformat()
            first = self._fetch_query_page(query, slice_start_text, slice_end_text, 1)
            reported = int(first["count"])
            if reported > capacity and slice_start < slice_end:
                midpoint = slice_start + timedelta(days=(slice_end - slice_start).days // 2)
                left = collect(slice_start, midpoint)
                right = collect(midpoint + timedelta(days=1), slice_end)
                return merge(left, right)

            works_by_id: dict[str, dict[str, Any]] = {}
            count = reported
            pages = 0
            for page in range(1, max_pages + 1):
                validated = first if page == 1 else self._fetch_query_page(query, slice_start_text, slice_end_text, page)
                pages = page
                count = max(count, int(validated["count"]))
                for work in validated["works"]:
                    works_by_id.setdefault(work["id"], work)
                works = list(works_by_id.values())
                if len(works) >= count or len(validated["works"]) < per_page:
                    break
            works = list(works_by_id.values())
            truncated = len(works) < count
            slice_audit = {
                "start": slice_start_text,
                "end": slice_end_text,
                "reported": count,
                "fetched": len(works),
                "pages": pages,
                "truncated": truncated,
            }
            return {"works": works, "count": count, "truncated": truncated, "slices": [slice_audit]}

        result = collect(start_day, end_day)
        works = result["works"]
        count = int(result["count"])
        slices = result["slices"]
        truncated = bool(result["truncated"] or len(works) < count)
        truncated_slices = [item for item in slices if item["truncated"]]
        slice_note = ""
        if truncated_slices:
            slice_note = " Truncated date slice(s): " + "; ".join(
                f"{item['start']}..{item['end']} reported={item['reported']}, fetched={item['fetched']}"
                for item in truncated_slices
            ) + "."
        elif truncated:
            slice_note = " Unique-work deduplication left a reported/fetched mismatch; treat the query as partial."
        detail = (
            f"OpenAlex reported {count} candidate(s) across {len(slices)} date slice(s); "
            f"fetched {len(works)} unique work(s) with per_page={per_page} and max_pages={max_pages} per slice."
            + slice_note
        )
        return {
            "works": works,
            "count": count,
            "fetched": len(works),
            "timed_out": False,
            "truncated": truncated,
            "detail": detail,
            "slices": slices,
        }

    def _validate_payload(self, payload: dict[str, Any], *, fixture: bool) -> dict[str, Any]:
        meta = payload.get("meta") or {}
        if meta.get("timed_out"):
            raise SourceFetchError("OpenAlex meta.timed_out was true; results are incomplete")
        works = payload.get("results")
        if not isinstance(works, list):
            raise SourceFetchError("OpenAlex response results is not a list")
        for work in works:
            if not isinstance(work, dict) or not re.fullmatch(r"https://openalex\.org/W\d+", str(work.get("id", ""))):
                raise SourceFetchError("OpenAlex result is missing a valid work id")
        count = int(meta.get("count", len(works)))
        if count < 0:
            raise SourceFetchError("OpenAlex response count is negative")
        return {
            "works": works,
            "count": count,
            "timed_out": bool(meta.get("timed_out", False)),
            "truncated": bool(count > len(works)) if fixture else False,
            "detail": "offline fixture" if fixture else "live API",
        }

    def download_pdf(self, work: dict[str, Any], destination_dir: Path) -> dict[str, Any]:
        """Download only an advertised OpenAlex cached PDF; never bypass another host's controls."""
        self._check_deadline()
        openalex_settings = self.settings["openalex"]
        content_urls = work.get("content_urls") or {}
        url = content_urls.get("pdf")
        if not url:
            raise SourceFetchError("No OpenAlex cached PDF URL is advertised")
        if not is_openalex_content_url(url, "pdf"):
            raise SourceFetchError("Refusing non-OpenAlex or unexpected cached PDF URL")
        locations = [work.get("best_oa_location")] + list(work.get("locations") or [])
        license_name = next((location.get("license") for location in locations if location and location.get("license")), None)
        if openalex_settings.get("require_license_record", True) and not license_name:
            raise SourceFetchError("No license is recorded; cached content was not downloaded")
        work_id = (work.get("id") or "").rsplit("/", 1)[-1]
        if not re.fullmatch(r"W\d+", work_id):
            raise SourceFetchError("Invalid OpenAlex work id; no file was saved")
        destination_dir.mkdir(parents=True, exist_ok=True)
        path = destination_dir / f"{work_id}.pdf"
        if path.exists():
            raise SourceFetchError(f"Refusing to overwrite existing download: {path.name}")
        result = fetch_bytes(
            url,
            allowed_hosts={"content.openalex.org"},
            timeout_seconds=self._timeout_seconds(),
            max_bytes=int(openalex_settings.get("max_download_bytes", 50_000_000)),
            user_agent=self.settings.get("user_agent", "EuSourceMonitor/0.2"),
            headers={"Accept": "application/pdf", **({"Authorization": "Bearer " + self.api_key} if self.api_key else {})},
            secrets=self.secrets,
        )
        if not result.content.startswith(b"%PDF-"):
            raise SourceFetchError("OpenAlex cached content was not a PDF; no file was saved")
        path.write_bytes(result.content)
        return {
            "path": path.name,
            "sha256": sha256_bytes(result.content),
            "license": license_name,
            "source_url": url,
            "bytes": len(result.content),
            "content_type": result.content_type,
        }
