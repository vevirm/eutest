"""Bounded text extraction for PDFs supplied directly by an official feed.

The parser is imported lazily so HTML-only offline use remains possible. A missing
parser is a configuration/execution error; an unreadable source PDF is a coverage
gap. No password bypass, OCR, recursive discovery, or access-control workaround
is attempted.
"""

from __future__ import annotations

from dataclasses import dataclass
from io import BytesIO
from typing import Callable

from .execution import MonitorConfigurationError
from .http import SourceFetchError
from .rotation import DeadlineExceeded
from .util import normalize_space

PDF_PARSER_PIN = "7.4.2"
PDF_NORMALIZATION_VERSION = (
    "pdf-text-v1: pypdf page.extract_text(); pages joined; whitespace collapsed; "
    "no OCR and no layout reconstruction"
)
PDF_EVIDENCE_SCOPE = "official_pdf_text"
PDF_EXTRACTION_SCOPE = "pypdf_page_text"


@dataclass(frozen=True)
class PdfExtraction:
    text: str
    page_count: int
    extracted_pages: int
    content_stream_bytes: int
    parser_version: str
    normalization: str = PDF_NORMALIZATION_VERSION
    evidence_scope: str = PDF_EVIDENCE_SCOPE
    extraction_scope: str = PDF_EXTRACTION_SCOPE


def _open_pdf(content: bytes):
    """Open a PDF with bounded pypdf recovery structures and no password."""

    try:
        import pypdf
        from pypdf import PdfReader
    except (ImportError, ModuleNotFoundError) as exc:
        raise MonitorConfigurationError(
            f"PDF support is enabled but pypdf=={PDF_PARSER_PIN} is not installed; "
            "install the repository requirements.txt before running the monitor"
        ) from exc
    parser_version = str(getattr(pypdf, "__version__", "unknown"))
    if parser_version != PDF_PARSER_PIN:
        raise MonitorConfigurationError(
            f"PDF support requires pypdf=={PDF_PARSER_PIN}; found {parser_version}. "
            "Install the repository requirements.txt before running the monitor"
        )
    reader = PdfReader(
        BytesIO(content),
        strict=False,
        root_object_recovery_limit=10_000,
        xref_stream_maximum_entries=200_000,
        xref_rebuild_maximum_entries=200_000,
    )
    return reader, parser_version


def extract_pdf_text(
    content: bytes,
    *,
    max_pages: int = 500,
    max_content_stream_bytes: int = 100_000_000,
    max_text_characters: int = 500_000,
    check_deadline: Callable[[], None] | None = None,
) -> PdfExtraction:
    """Extract normalized text or raise an explicit source/configuration error.

    ``max_content_stream_bytes`` bounds the sum of decompressed page content
    streams inspected before text extraction. This is a defensive limit, not a
    guarantee against every parser resource-exhaustion case. Internal memory and
    recursion failures deliberately remain execution errors.
    """

    if b"%PDF-" not in content[:1024]:
        raise SourceFetchError("Invalid PDF header; the response is not scanned as a PDF")
    try:
        reader, parser_version = _open_pdf(content)
        if reader.is_encrypted:
            raise SourceFetchError(
                "Encrypted PDF is NOT SCANNED; no password or encryption bypass is attempted"
            )
        page_count = len(reader.pages)
        if page_count < 1:
            raise SourceFetchError("PDF contains no pages and is NOT SCANNED")
        if page_count > max_pages:
            raise SourceFetchError(
                f"PDF has {page_count} pages; configured limit is {max_pages}; document is NOT SCANNED"
            )

        parts: list[str] = []
        content_stream_bytes = 0
        raw_text_characters = 0
        extracted_pages = 0
        for page_number, page in enumerate(reader.pages, start=1):
            if check_deadline is not None:
                check_deadline()
            contents = page.get_contents()
            if contents is not None:
                stream_data = contents.get_data()
                stream_length = len(stream_data)
                if stream_length > max_content_stream_bytes - content_stream_bytes:
                    raise SourceFetchError(
                        "PDF decompressed content streams exceed the configured "
                        f"{max_content_stream_bytes}-byte limit at page {page_number}; document is NOT SCANNED"
                    )
                content_stream_bytes += stream_length
            extracted = page.extract_text() or ""
            parts.append(extracted)
            extracted_pages += 1
            raw_text_characters += len(extracted)
            # Bound parser output before final whitespace normalization. The
            # scanner applies the exact normalized-text limit again afterwards.
            if raw_text_characters > max_text_characters * 2:
                raise SourceFetchError(
                    "PDF raw extracted text exceeded the safe character limit at "
                    f"page {page_number}; document is NOT SCANNED"
                )
            if check_deadline is not None:
                check_deadline()

        text = normalize_space("\n".join(parts))
        if len(text) > max_text_characters:
            raise SourceFetchError(
                f"PDF yielded {len(text)} normalized characters; limit is {max_text_characters}; document is NOT SCANNED"
            )
        if not text:
            raise SourceFetchError(
                "PDF yielded no extractable text; it may be scanned/image-only. "
                "OCR is not configured, so the document is NOT SCANNED"
            )
        return PdfExtraction(
            text=text,
            page_count=page_count,
            extracted_pages=extracted_pages,
            content_stream_bytes=content_stream_bytes,
            parser_version=str(parser_version),
        )
    except (SourceFetchError, MonitorConfigurationError, DeadlineExceeded):
        raise
    except (MemoryError, RecursionError):
        raise
    except Exception as exc:
        raise SourceFetchError(
            f"PDF parsing failed with {type(exc).__name__}: {exc}; document is NOT SCANNED"
        ) from exc
