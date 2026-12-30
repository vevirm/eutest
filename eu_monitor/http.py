from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .util import host_allowed, is_https, redact, url_host


class SourceFetchError(RuntimeError):
    pass


@dataclass
class FetchResult:
    content: bytes
    final_url: str
    status: int
    content_type: str


class SafeRedirectHandler(HTTPRedirectHandler):
    def __init__(self, allowed_hosts: set[str], secrets: tuple[str, ...]):
        self.allowed_hosts = allowed_hosts
        self.secrets = secrets

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[no-untyped-def]
        if not is_https(newurl) or not host_allowed(newurl, self.allowed_hosts):
            raise SourceFetchError(f"Blocked redirect to non-allowlisted URL: {redact(newurl, self.secrets)}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_bytes(
    url: str,
    *,
    allowed_hosts: set[str],
    timeout_seconds: int,
    max_bytes: int,
    user_agent: str,
    pdf_max_bytes: int | None = None,
    headers: Mapping[str, str] | None = None,
    secrets: tuple[str, ...] = (),
) -> FetchResult:
    if not is_https(url):
        raise SourceFetchError("Only HTTPS URLs are allowed")
    if not host_allowed(url, allowed_hosts):
        raise SourceFetchError(f"URL host is not allowlisted: {url_host(url)}")
    request_headers = {"User-Agent": user_agent, "Accept": "*/*"}
    if headers:
        request_headers.update(headers)
    request = Request(url, headers=request_headers, method="GET")
    opener = build_opener(SafeRedirectHandler(set(allowed_hosts), secrets))
    try:
        with opener.open(request, timeout=timeout_seconds) as response:
            final_url = response.geturl()
            if not is_https(final_url) or not host_allowed(final_url, allowed_hosts):
                raise SourceFetchError("Final response URL failed HTTPS/host validation")
            response_content_type = response.headers.get("Content-Type", "")
            media_type = response_content_type.split(";", 1)[0].strip().lower()
            selected_max_bytes = max_bytes
            if media_type == "application/pdf" and pdf_max_bytes is not None:
                selected_max_bytes = pdf_max_bytes
            content = response.read(selected_max_bytes + 1)
            if len(content) > selected_max_bytes:
                raise SourceFetchError(
                    f"Response exceeded {selected_max_bytes} bytes for {media_type or 'missing Content-Type'}"
                )
            return FetchResult(
                content=content,
                final_url=final_url,
                status=getattr(response, "status", 200),
                content_type=response_content_type,
            )
    except SourceFetchError:
        raise
    except HTTPError as exc:
        raise SourceFetchError(f"HTTP {exc.code} for {redact(url, secrets)}") from exc
    except URLError as exc:
        reason = redact(str(exc.reason), secrets)
        raise SourceFetchError(f"Network error for {redact(url, secrets)}: {reason}") from exc
    except Exception as exc:
        raise SourceFetchError(f"Fetch failed for {redact(url, secrets)}: {redact(str(exc), secrets)}") from exc


def decode_bytes(content: bytes, content_type: str = "") -> str:
    charset = "utf-8"
    for part in content_type.split(";")[1:]:
        if part.strip().lower().startswith("charset="):
            charset = part.split("=", 1)[1].strip().strip('"')
    try:
        return content.decode(charset, errors="strict")
    except LookupError as exc:
        raise UnicodeError(f"Unknown response charset: {charset}") from exc
