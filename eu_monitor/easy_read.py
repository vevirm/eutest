from __future__ import annotations

import hashlib
import io
import os
import re
import tempfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from .storage import Storage
from .util import is_https, isoformat, normalize_space, read_json, utc_now, write_json

DOCX_NAME = "eu-source-monitor-easy-read.docx"
MANIFEST_NAME = "eu-source-monitor-easy-read.json"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
INVALID_XML = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")


def _text(value: Any, default: str = "-") -> str:
    if value is None or value == "":
        return default
    cleaned = INVALID_XML.sub("\ufffd", normalize_space(str(value)))
    return cleaned or default


def _xml(value: Any) -> str:
    return escape(_text(value))


def _attr(value: Any) -> str:
    return escape(_text(value), {'"': "&quot;"})


def _run_id(record: dict[str, Any]) -> str:
    return _text(record.get("ingest", {}).get("run_id"), "unassigned")


def _read_optional_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    value = read_json(path)
    return value if isinstance(value, dict) else {}


def _atomic_write_bytes(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    finally:
        if os.path.exists(temporary_name):
            os.unlink(temporary_name)


def _status_rank(status: dict[str, Any]) -> str:
    value = _text(status.get("status"), "unknown")
    return value


def _derive_run_summary(run_id: str, statuses: list[dict[str, Any]]) -> dict[str, Any]:
    states = Counter(_status_rank(item) for item in statuses)
    incomplete = any(states.get(state, 0) for state in ("error", "incomplete", "truncated", "deferred", "skipped"))
    recorded = [_text(item.get("recorded_at"), "") for item in statuses if item.get("recorded_at")]
    counts = [item.get("counts") or {} for item in statuses]
    return {
        "run_id": run_id,
        "status": "incomplete" if incomplete else ("complete" if statuses else "unknown"),
        "started_at": min(recorded) if recorded else None,
        "completed_at": max(recorded) if recorded else None,
        "totals": {
            "new_findings": sum(int(item.get("new_main", 0) or 0) for item in counts),
            "new_review": sum(int(item.get("new_review", 0) or 0) for item in counts),
        },
        "status_counts": dict(states),
    }


def _run_sort_key(run_id: str, summary: dict[str, Any], statuses: list[dict[str, Any]]) -> tuple[str, str]:
    recorded = [_text(item.get("recorded_at"), "") for item in statuses if item.get("recorded_at")]
    timestamp = _text(summary.get("completed_at") or summary.get("started_at") or (max(recorded) if recorded else ""), "")
    return timestamp, run_id


def _is_gap(status: dict[str, Any]) -> bool:
    state = _status_rank(status)
    detail = _text(status.get("detail"), "")
    return state != "ok" or "NOT SCANNED" in detail or "PARTIAL" in detail


def _gap_label(status: dict[str, Any]) -> str:
    state = _status_rank(status)
    detail = _text(status.get("detail"), "")
    if state == "deferred" or "NOT SCANNED" in detail:
        return "NOT SCANNED"
    if state == "disabled":
        return "DISABLED, coverage gap"
    if state in {"incomplete", "truncated"} or "PARTIAL" in detail:
        return "PARTIAL"
    if state == "error":
        return "ERROR"
    return state.upper()


class _DocxBuilder:
    """Small standard-library WordprocessingML writer for the cumulative index."""

    def __init__(self) -> None:
        self.body: list[str] = []
        self.links: list[tuple[str, str]] = []

    def _run(
        self,
        value: Any,
        *,
        bold: bool = False,
        italic: bool = False,
        size: int = 22,
        color: str | None = None,
        underline: bool = False,
    ) -> str:
        properties = [
            '<w:rFonts w:ascii="Aptos" w:hAnsi="Aptos" w:eastAsia="Aptos" w:cs="Aptos"/>',
            f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>',
        ]
        if bold:
            properties.append("<w:b/><w:bCs/>")
        if italic:
            properties.append("<w:i/><w:iCs/>")
        if color:
            properties.append(f'<w:color w:val="{color}"/>')
        if underline:
            properties.append('<w:u w:val="single"/>')
        return f'<w:r><w:rPr>{"".join(properties)}</w:rPr><w:t xml:space="preserve">{_xml(value)}</w:t></w:r>'

    def _hyperlink(self, label: str, url: str, *, bold: bool = False, size: int = 22) -> str:
        relationship_id = f"rId{len(self.links) + 10}"
        self.links.append((relationship_id, url))
        run = self._run(label, bold=bold, size=size, color="0563C1", underline=True)
        return f'<w:hyperlink r:id="{relationship_id}" w:history="1">{run}</w:hyperlink>'

    def paragraph(
        self,
        content: str | None = None,
        *,
        text: Any = "",
        style: str | None = None,
        bold: bool = False,
        italic: bool = False,
        size: int = 22,
        color: str | None = None,
        align: str | None = None,
        before: int = 0,
        after: int = 120,
        shading: str | None = None,
        indent: int | None = None,
        hanging: int | None = None,
        keep_next: bool = False,
    ) -> None:
        properties = []
        if style:
            properties.append(f'<w:pStyle w:val="{style}"/>')
        if keep_next:
            properties.append("<w:keepNext/>")
        if shading:
            properties.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{shading}"/>')
        properties.append(f'<w:spacing w:before="{before}" w:after="{after}"/>')
        if indent is not None:
            hanging_xml = f' w:hanging="{hanging}"' if hanging is not None else ""
            properties.append(f'<w:ind w:left="{indent}"{hanging_xml}/>')
        if align:
            properties.append(f'<w:jc w:val="{align}"/>')
        runs = content if content is not None else self._run(text, bold=bold, italic=italic, size=size, color=color)
        self.body.append(f'<w:p><w:pPr>{"".join(properties)}</w:pPr>{runs}</w:p>')

    def heading(self, value: Any, level: int = 1) -> None:
        styles = {1: "Heading1", 2: "Heading2", 3: "Heading3"}
        self.paragraph(text=value, style=styles[level], keep_next=True, before=180 if level == 1 else 120, after=100)

    def bullet(self, value: Any, *, size: int = 20) -> None:
        content = self._run("• ", bold=True, size=size, color="1F4E79") + self._run(value, size=size)
        self.paragraph(content=content, after=70, indent=360, hanging=360)

    def banner(self, value: Any, *, fill: str, color: str) -> None:
        self.table([], [[value]], [9500], font_size=22, header=False, row_fills=[fill], row_colors=[color], bold_rows={0})

    def table(
        self,
        headers: list[str],
        rows: Iterable[Iterable[Any]],
        widths: list[int],
        *,
        font_size: int = 18,
        header: bool = True,
        row_fills: list[str] | None = None,
        row_colors: list[str] | None = None,
        bold_rows: set[int] | None = None,
    ) -> None:
        materialized = [list(row) for row in rows]
        bold_rows = bold_rows or set()
        borders = "".join(
            f'<w:{side} w:val="single" w:sz="4" w:space="0" w:color="B4C6E7"/>'
            for side in ("top", "left", "bottom", "right", "insideH", "insideV")
        )
        parts = [
            "<w:tbl><w:tblPr>",
            f'<w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:tblLayout w:type="fixed"/>',
            f"<w:tblBorders>{borders}</w:tblBorders>",
            '<w:tblCellMar><w:top w:w="70" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="70" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar>',
            "</w:tblPr><w:tblGrid>",
        ]
        parts.extend(f'<w:gridCol w:w="{width}"/>' for width in widths)
        parts.append("</w:tblGrid>")
        all_rows = ([headers] if header else []) + materialized
        for row_index, row in enumerate(all_rows):
            is_header = header and row_index == 0
            data_index = row_index - 1 if header else row_index
            fill = "1F4E79" if is_header else (row_fills[data_index] if row_fills and data_index < len(row_fills) and row_fills[data_index] else ("D9EAF7" if data_index in bold_rows else None))
            color = "FFFFFF" if is_header else (row_colors[data_index] if row_colors and data_index < len(row_colors) and row_colors[data_index] else None)
            bold = is_header or data_index in bold_rows
            parts.append("<w:tr>")
            for column_index, value in enumerate(row):
                width = widths[column_index] if column_index < len(widths) else widths[-1]
                shading = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
                parts.append(f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shading}</w:tcPr>')
                parts.append(f'<w:p><w:pPr><w:spacing w:before="0" w:after="40"/></w:pPr>{self._run(value, bold=bold, size=font_size, color=color)}</w:p></w:tc>')
            parts.append("</w:tr>")
        parts.append("</w:tbl>")
        self.body.append("".join(parts))
        self.paragraph(text="", after=60)

    def page_break(self) -> None:
        self.body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

    def record_title(self, record: dict[str, Any], *, heading: bool) -> None:
        item = record.get("item", {})
        title = _text(item.get("title"), "Untitled source item")
        url = _text(item.get("url"), "")
        content = self._hyperlink(title, url, bold=True, size=22) if is_https(url) else self._run(title, bold=True, size=22, color="17365D")
        self.paragraph(content=content, style="Heading3" if heading else None, keep_next=True, before=100, after=60)

    def link_paragraph(self, label: str, link_label: str, url: str) -> None:
        content = self._run(label + ": ", bold=True, size=20) + self._hyperlink(link_label, url, size=20)
        self.paragraph(content=content, after=70)

    def render(self, *, title: str, subject: str, now: datetime) -> bytes:
        document = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>'
            + "".join(self.body)
            + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            + '<w:pgMar w:top="720" w:right="720" w:bottom="720" w:left="720" w:header="360" w:footer="360" w:gutter="0"/>'
            + "</w:sectPr></w:body></w:document>"
        )
        relationships = [
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>',
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>',
        ]
        relationships.extend(
            f'<Relationship Id="{relationship_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="{_attr(url)}" TargetMode="External"/>'
            for relationship_id, url in self.links
        )
        relationships.append("</Relationships>")
        timestamp = isoformat(now)
        zip_timestamp = (now.year, now.month, now.day, now.hour, now.minute, now.second)
        parts = {
            "[Content_Types].xml": _content_types(),
            "_rels/.rels": _root_relationships(),
            "word/document.xml": document,
            "word/_rels/document.xml.rels": "".join(relationships),
            "word/styles.xml": _styles(),
            "word/settings.xml": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="' + W_NS + '"><w:updateFields w:val="true"/></w:settings>',
            "docProps/core.xml": _core_properties(title, subject, timestamp),
            "docProps/app.xml": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Application>Vibe EU Source Monitor</Application></Properties>',
        }
        output = io.BytesIO()
        with ZipFile(output, "w") as archive:
            for name, content in parts.items():
                info = ZipInfo(name, date_time=zip_timestamp)
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o600 << 16
                archive.writestr(info, content.encode("utf-8"))
        return output.getvalue()


def _content_types() -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
        '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
        '</Types>'
    )


def _root_relationships() -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
        '</Relationships>'
    )


def _styles() -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<w:styles xmlns:w="{W_NS}">'
        '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Aptos" w:hAnsi="Aptos"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:rPrDefault></w:docDefaults>'
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
        '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:qFormat/><w:rPr><w:b/><w:color w:val="17365D"/><w:sz w:val="40"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:qFormat/><w:rPr><w:color w:val="595959"/><w:sz w:val="24"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:color w:val="17365D"/><w:sz w:val="30"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="25"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="22"/></w:rPr></w:style>'
        '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>'
        '</w:styles>'
    )


def _core_properties(title: str, subject: str, timestamp: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'<dc:title>{_xml(title)}</dc:title><dc:subject>{_xml(subject)}</dc:subject><dc:creator>Vibe EU Source Monitor</dc:creator>'
        f'<cp:lastModifiedBy>Vibe EU Source Monitor</cp:lastModifiedBy><dcterms:created xsi:type="dcterms:W3CDTF">{timestamp}</dcterms:created>'
        f'<dcterms:modified xsi:type="dcterms:W3CDTF">{timestamp}</dcterms:modified></cp:coreProperties>'
    )


def _source_label(record: dict[str, Any]) -> str:
    source = record.get("source", {})
    return _text(source.get("publisher") or source.get("repository_or_source") or source.get("metadata_provider") or source.get("id"), "not recorded")


def _query_label(record: dict[str, Any]) -> str:
    query = record.get("query") or {}
    query_id = _text(query.get("id"), "not recorded")
    topic = _text(query.get("topic"), "Uncategorized")
    return f"{topic} / {query_id}"


def _add_main_record(builder: _DocxBuilder, record: dict[str, Any]) -> None:
    builder.record_title(record, heading=True)
    item = record.get("item", {})
    builder.paragraph(
        text=f"Topic/query: {_query_label(record)} | Published: {_text(item.get('publication_date'))} | Source: {_source_label(record)}",
        size=18,
        color="595959",
        after=50,
        keep_next=True,
    )
    builder.paragraph(
        text=f"Type: {_text(record.get('record_type'))} | Run: {_run_id(record)} | Record ID: {_text(record.get('record_id'))}",
        size=16,
        color="595959",
        after=70,
        keep_next=True,
    )
    if record.get("source", {}).get("metadata_provider") == "OpenAlex":
        builder.paragraph(text="OpenAlex metadata only; no full text was retrieved or read by the main pipeline.", size=18, italic=True, after=70, keep_next=True)
    quotes = record.get("evidence", {}).get("quotes", [])
    if not quotes:
        builder.paragraph(text="No exact quote is stored in this record. Inspect the raw JSONL before relying on it.", size=18, color="9C0006", shading="FCE4D6", after=90)
    for quote in quotes:
        builder.paragraph(
            text=f"Exact evidence: {_text(quote.get('evidence_scope'))}, field {_text(quote.get('field'))}",
            bold=True,
            size=18,
            after=40,
            keep_next=True,
        )
        builder.paragraph(text=_text(quote.get("quote"), ""), size=20, shading="F2F2F2", indent=240, after=50, keep_next=True)
        builder.paragraph(
            text=f"Quote SHA-256: {_text(quote.get('quote_sha256'))} | Field SHA-256: {_text(quote.get('field_sha256'))}",
            size=15,
            color="595959",
            after=90,
        )


def _add_review_record(builder: _DocxBuilder, record: dict[str, Any]) -> None:
    builder.record_title(record, heading=False)
    item = record.get("item", {})
    builder.paragraph(
        text=f"Type: {_text(record.get('record_type'))} | Topic/query: {_query_label(record)} | Published: {_text(item.get('publication_date'))} | Source: {_source_label(record)}",
        size=17,
        color="595959",
        after=45,
        keep_next=True,
    )
    builder.paragraph(text="Reasons: " + _text(", ".join(record.get("reasons", [])), "not recorded"), bold=True, size=18, color="9C0006", after=45, keep_next=True)
    if record.get("record_type") == "page_candidate_review":
        quote_scopes = {
            quote.get("evidence_scope")
            for quote in record.get("evidence", {}).get("quotes", [])
        }
        page_evidence = record.get("evidence", {}).get("page", {})
        if "official_pdf_text" in quote_scopes or page_evidence.get("evidence_scope") == "official_pdf_text":
            boundary = (
                "Official-PDF exact-phrase match held for review. Text was extracted with pypdf "
                f"{page_evidence.get('pdf_parser_version', 'version not recorded')} and automatically normalized; "
                f"PDF pages: {page_evidence.get('pdf_page_count', 'not recorded')}. Cross-sentence matches are labeled. "
                "No OCR, encryption bypass, or numeric-fact promotion was used. The complete PDF was not copied into JSONL. "
                "Exact excerpts, normalized-text and source-binary hashes, and parser metadata are in data/review.jsonl, "
                "earlier chunks under data/history/review/, and output/review.md."
            )
        else:
            boundary = "Official-page exact-phrase match held for review. Text was automatically normalized; cross-sentence matches are labeled. No numeric facts were promoted and the complete page was not copied into JSONL. Exact excerpts and hashes are in data/review.jsonl, earlier chunks under data/history/review/, and output/review.md."
        builder.paragraph(
            text=boundary,
            size=17,
            italic=True,
            after=45,
            keep_next=True,
        )
    if record.get("parent_record_id"):
        builder.paragraph(text="Parent main record: " + _text(record.get("parent_record_id")), size=16, after=45, keep_next=True)
    number = record.get("number")
    if number:
        builder.paragraph(
            text=f"Quarantined number: {_text(number.get('raw_text'))}; normalized value: {_text(number.get('normalized_value'), 'not normalized')}; unit: {_text(number.get('unit'), 'not recorded')}",
            size=17,
            after=45,
            keep_next=True,
        )
    builder.paragraph(
        text=f"Run: {_run_id(record)} | Record ID: {_text(record.get('record_id'))} | Complete exact evidence: data/review.jsonl, data/history/review/, and output/review.md",
        size=15,
        color="595959",
        after=100,
    )


def build_easy_read_docx(*, data_dir: Path, output_dir: Path, now: datetime | None = None, document_label: str | None = None) -> dict[str, Any]:
    """Rebuild one cumulative DOCX from all append-only records and statuses.

    Rebuilding is intentional: old records remain, new JSONL appends appear, and
    identical inputs produce identical bytes for a fixed ``now``. No record cap or
    silent review truncation is applied. Review entries are compact; their complete
    exact quotes and hashes remain in the existing evidence files.
    """
    now = now or utc_now()
    output_dir.mkdir(parents=True, exist_ok=True)
    storage = Storage(data_dir)
    findings = storage.all_records("findings")
    reviews = storage.all_records("review")
    feed_items = storage.all_feed_items()
    statuses = storage.all_statuses()
    state = _read_optional_json(data_dir / "state.json")
    current = _read_optional_json(output_dir / "index.json")

    summaries = {
        _text(item.get("run_id"), ""): item
        for item in state.get("runs", [])
        if isinstance(item, dict) and item.get("run_id")
    }
    if current.get("run_id"):
        summaries[_text(current["run_id"])] = current

    statuses_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for status in statuses:
        statuses_by_run[_text(status.get("run_id"), "unassigned")].append(status)
    findings_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    reviews_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    feed_items_by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in findings:
        findings_by_run[_run_id(record)].append(record)
    for record in reviews:
        reviews_by_run[_run_id(record)].append(record)
    for record in feed_items:
        feed_items_by_run[_run_id(record)].append(record)

    run_ids = set(statuses_by_run) | set(findings_by_run) | set(reviews_by_run) | set(feed_items_by_run) | set(summaries)
    derived = {run_id: _derive_run_summary(run_id, statuses_by_run.get(run_id, [])) for run_id in run_ids}
    ordered_run_ids = sorted(
        run_ids,
        key=lambda run_id: _run_sort_key(run_id, summaries.get(run_id) or derived[run_id], statuses_by_run.get(run_id, [])),
        reverse=True,
    )
    latest_run_id = ordered_run_ids[0] if ordered_run_ids else _text(current.get("run_id"), "no-run")
    latest = summaries.get(latest_run_id) or derived.get(latest_run_id) or _derive_run_summary(latest_run_id, [])
    latest_status = _text(latest.get("status"), "unknown")
    latest_totals = latest.get("totals") or {}

    builder = _DocxBuilder()
    builder.paragraph(text="EU Source Monitor", style="Title", align="center", after=60)
    builder.paragraph(text="Cumulative easy-read record", style="Subtitle", align="center", after=60)
    builder.paragraph(text=f"Generated: {isoformat(now)} | Latest run: {latest_run_id}", size=18, color="595959", align="center", after=160)
    if document_label:
        builder.banner(_text(document_label), fill="FFF2CC", color="7F6000")
    banner_fill, banner_color = ("E2F0D9", "375623") if latest_status == "complete" else (("FCE4D6", "9C0006") if latest_status == "incomplete" else ("E7E6E6", "595959"))
    builder.banner(f"Latest reported status: {latest_status.upper()}. This is not a guarantee of comprehensive coverage.", fill=banner_fill, color=banner_color)

    builder.heading("How to read this document", 1)
    builder.bullet("Main findings are source-bound records with exact normalized evidence quotes and hashes.")
    builder.bullet("Review records are not silent rejections. Every stored review record is listed with its reasons; complete review quotes remain in data/review.jsonl, data/history/review/, and output/review.md.")
    builder.bullet("NOT SCANNED, PARTIAL, ERROR, and DISABLED entries remain in the run history. They are not successful checks.")
    builder.bullet("OpenAlex entries are metadata-only. No publisher full text was retrieved through OpenAlex, and no paywall, login, CAPTCHA, rate-limit, or bot-control bypass is used.")
    builder.bullet("Official HTML/XHTML and PDF review entries contain exact excerpts from automatically normalized text. PDF text is extracted with pypdf, without OCR or encryption bypass. These entries are not complete-page/PDF copies, independent verification, or automatic main findings; unreadable and scanned/image-only PDFs remain NOT SCANNED.")
    builder.bullet("The feed-item inventory preserves unmatched feed items and crawler-era records. Only current feed URLs and direct feed-history URLs are page-scan candidates; legacy discovered records are retained but excluded. Inventory inclusion is not a relevance finding.")
    builder.bullet("Recursive link discovery is disabled. A complete run means the simplified, explicitly listed scope finished, not that all linked pages or the whole EU web presence were covered.")
    builder.bullet("This is a compact cumulative index, not a replacement for the complete JSONL and Markdown evidence. Use Word's Navigation Pane to jump between headings.")

    builder.heading("Latest run at a glance", 1)
    lookback = latest.get("lookback") or {}
    rotation = latest.get("rotation") or {}
    deep = latest.get("deep_scan") or rotation.get("deep_scan") or {}
    feed_item_urls = {
        str((record.get("item") or {}).get("url") or "")
        for record in feed_items
        if (record.get("item") or {}).get("url")
    }
    parsers = ", ".join(str(value) for value in deep.get("pdf_parser_versions") or []) or "none"
    summary_rows = [
        ["Run ID", latest_run_id],
        ["Started", _text(latest.get("started_at"))],
        ["Completed", _text(latest.get("completed_at"))],
        ["Lookback", f"{_text(lookback.get('start'))} to {_text(lookback.get('end'))} ({_text(lookback.get('days'))} days)" if lookback else "not recorded"],
        ["New main records", _text(latest_totals.get("new_findings"), "0")],
        ["New review records", _text(latest_totals.get("new_review"), "0")],
        ["All stored main records", str(len(findings))],
        ["All stored review records", str(len(reviews))],
        ["Collection seconds", _text(rotation.get("elapsed_seconds"), "not recorded")],
        ["Budget exhausted", _text(rotation.get("budget_exhausted"), "not recorded")],
        ["Feed-item inventory versions", str(len(feed_items))],
        ["Distinct inventory URLs", str(len(feed_item_urls))],
        ["Official-page deep scan", _text(deep.get("status"), "not recorded")],
        ["Page attempts / read",  f"{_text(deep.get('attempted_pages'), '0')} / {_text(deep.get('successful_pages'), '0')}"],
        ["Page skipped / failed / deferred", f"{_text(deep.get('skipped_pages'), '0')} / {_text(deep.get('failed_pages'), '0')} / {_text(deep.get('deferred_pages'), '0')}"],
        ["PDF support", _text(deep.get("pdf_enabled"), "not recorded")],
        ["PDF documents read / failed / partial", f"{_text(deep.get('pdf_documents_read'), '0')} / {_text(deep.get('pdf_documents_failed'), '0')} / {_text(deep.get('pdf_documents_partial'), '0')}"],
        ["PDF pages / bytes read", f"{_text(deep.get('pdf_pages_read'), '0')} / {_text(deep.get('pdf_bytes_read'), '0')}"],
        ["PDF content-stream bytes / parsers", f"{_text(deep.get('pdf_content_stream_bytes'), '0')} / {parsers}"],
        ["History URLs omitted at cap", _text(deep.get("history_urls_omitted"), "0")],
        ["Page scope", _text(deep.get("page_scope"), "not recorded")],
        ["Legacy discovered URLs / backlog excluded", f"{_text(deep.get('legacy_discovered_urls_excluded'), '0')} / {_text(deep.get('legacy_backlog_entries_excluded'), '0')}"],
        ["Per-host rate-limit wait seconds", _text(deep.get("rate_limit_wait_seconds"), "0")],
    ]
    builder.table(["Measure", "Result"], summary_rows, [3000, 6500], font_size=19)

    builder.page_break()
    builder.heading("Run and coverage history", 1)
    builder.paragraph(text="Every run found in the append-only status history is included. Successful collector counts are summarized; every non-ok status is repeated with its detail.", size=19, after=120)
    if not ordered_run_ids:
        builder.paragraph(text="No run history is stored yet.", italic=True)
    for run_id in ordered_run_ids:
        summary = summaries.get(run_id) or derived[run_id]
        run_statuses = statuses_by_run.get(run_id, [])
        state_counts = Counter(_status_rank(item) for item in run_statuses)
        totals = summary.get("totals") or {}
        builder.heading(f"Run {run_id}: {_text(summary.get('status'), 'unknown')}", 2)
        builder.paragraph(
            text=(
                f"New main: {_text(totals.get('new_findings'), '0')} | New review: {_text(totals.get('new_review'), '0')} | "
                f"Started: {_text(summary.get('started_at'))} | Completed: {_text(summary.get('completed_at'))}"
            ),
            size=18,
            after=60,
        )
        builder.paragraph(
            text=(
                f"New feed-item inventory versions: {_text(totals.get('new_feed_item_versions'), '0')} | "
                f"Inventory versions first ingested in this run: {len(feed_items_by_run.get(run_id, []))}"
            ),
            size=17,
            color="595959",
            after=55,
        )
        deep = summary.get("deep_scan") or (summary.get("rotation") or {}).get("deep_scan") or {}
        if deep:
            builder.paragraph(
                text=(
                    f"Official-page scan: {_text(deep.get('status'))}; attempted {_text(deep.get('attempted_pages'), '0')}, "
                    f"read {_text(deep.get('successful_pages'), '0')}, skipped {_text(deep.get('skipped_pages'), '0')}, "
                    f"failed {_text(deep.get('failed_pages'), '0')}, deferred {_text(deep.get('deferred_pages'), '0')}; "
                    f"history-cap omissions {_text(deep.get('history_urls_omitted'), '0')}; "
                    f"scope {_text(deep.get('page_scope'), 'not recorded')}; "
                    f"legacy discovered URLs excluded {_text(deep.get('legacy_discovered_urls_excluded'), '0')}; "
                    f"rate-limit wait {_text(deep.get('rate_limit_wait_seconds'), '0')} seconds; "
                    f"PDF support {_text(deep.get('pdf_enabled'), 'not recorded')}; "
                    f"PDF documents read/failed/partial {_text(deep.get('pdf_documents_read'), '0')}/{_text(deep.get('pdf_documents_failed'), '0')}/{_text(deep.get('pdf_documents_partial'), '0')}; "
                    f"PDF pages read {_text(deep.get('pdf_pages_read'), '0')}."
                ),
                size=17,
                color="595959",
                after=55,
            )
        builder.paragraph(
            text="Collector outcomes: " + (", ".join(f"{state}={count}" for state, count in sorted(state_counts.items())) if state_counts else "no collector statuses stored"),
            size=18,
            color="595959",
            after=70,
        )
        gaps = [item for item in run_statuses if _is_gap(item)]
        if not gaps:
            builder.bullet("No disabled, deferred, error, incomplete, or truncated collector status is recorded for this run.", size=18)
        for gap in gaps:
            builder.bullet(f"{_gap_label(gap)}: {_text(gap.get('id'))} [{_status_rank(gap)}]. {_text(gap.get('detail'))}", size=17)

    builder.page_break()
    builder.heading(f"Main findings: all {len(findings)} stored records", 1)
    builder.paragraph(text="Records are grouped by their first ingest run. Repeated items under different queries remain separate records. All stored exact evidence quotes and hashes are included here.", size=19, after=120)
    if not findings:
        builder.paragraph(text="No main finding records are stored.", italic=True)
    for run_id in ordered_run_ids:
        records = findings_by_run.get(run_id, [])
        if not records:
            continue
        builder.heading(f"Run {run_id}: {len(records)} main record(s)", 2)
        ordered_records = sorted(records, key=lambda record: (_query_label(record), _text(record.get("item", {}).get("title")), _text(record.get("record_id"))))
        for record in ordered_records:
            _add_main_record(builder, record)

    builder.page_break()
    builder.heading(f"Review queue: all {len(reviews)} stored records", 1)
    builder.paragraph(text="Every review record is listed in compact form with its reasons. Complete exact quotes, numeric context, access metadata, and hashes are preserved in data/review.jsonl, data/history/review/, and output/review.md; they are not silently discarded.", size=19, after=120)
    if not reviews:
        builder.paragraph(text="No review records are stored.", italic=True)
    for run_id in ordered_run_ids:
        records = reviews_by_run.get(run_id, [])
        if not records:
            continue
        builder.heading(f"Run {run_id}: {len(records)} review record(s)", 2)
        ordered_records = sorted(records, key=lambda record: (_text(record.get("record_type")), _query_label(record), _text(record.get("item", {}).get("title")), _text(record.get("record_id"))))
        for record in ordered_records:
            _add_review_record(builder, record)

    latest_deep = latest.get("deep_scan") or (latest.get("rotation") or {}).get("deep_scan") or {}
    docx_bytes = builder.render(title="EU Source Monitor cumulative easy-read record", subject=f"Cumulative records through {latest_run_id}", now=now)
    docx_path = output_dir / DOCX_NAME
    _atomic_write_bytes(docx_path, docx_bytes)
    digest = hashlib.sha256(docx_bytes).hexdigest()
    manifest = {
        "generated_at": isoformat(now),
        "latest_run_id": latest_run_id,
        "latest_status": latest_status,
        "document_label": _text(document_label) if document_label else None,
        "docx_file": DOCX_NAME,
        "docx_sha256": digest,
        "docx_bytes": len(docx_bytes),
        "counts": {
            "main_records": len(findings),
            "review_records": len(reviews),
            "runs": len(ordered_run_ids),
            "status_records": len(statuses),
            "gap_status_records": sum(_is_gap(item) for item in statuses),
            "feed_item_versions": len(feed_items),
            "feed_item_unique_urls": len(feed_item_urls),
            "page_review_records": sum(record.get("record_type") == "page_candidate_review" for record in reviews),
            "pdf_review_records": sum(
                record.get("record_type") == "page_candidate_review"
                and (
                    (record.get("evidence", {}).get("page", {}).get("evidence_scope") == "official_pdf_text")
                    or any(
                        quote.get("evidence_scope") == "official_pdf_text"
                        for quote in record.get("evidence", {}).get("quotes", [])
                    )
                )
                for record in reviews
            ),
            "page_scan_status_records": sum(item.get("phase") == "deep_scan" and str(item.get("id", "")).startswith("page:") for item in statuses),
            "pdf_scan_status_records": sum(
                item.get("phase") == "deep_scan"
                and item.get("status") == "ok"
                and str(item.get("content_type", "")).split(";", 1)[0].strip().lower() == "application/pdf"
                for item in statuses
            ),
            "skipped_page_status_records": sum(item.get("phase") == "deep_scan" and item.get("status") == "skipped" for item in statuses),
            "discovered_page_status_records": sum(item.get("phase") == "deep_scan" and item.get("origin") == "discovered_official_link" for item in statuses),
            "hyperlinks": len(builder.links),
        },
        "latest_deep_scan": {
            key: latest_deep.get(key)
            for key in (
                "status", "page_scope", "recursive_discovery", "tasks_total", "attempted_pages", "successful_pages",
                "skipped_pages", "failed_pages", "deferred_pages", "pdf_enabled", "pdf_documents_read",
                "pdf_documents_failed", "pdf_documents_partial", "pdf_pages_read", "pdf_bytes_read",
                "pdf_content_stream_bytes", "pdf_parser_versions", "history_urls_omitted",
                "legacy_discovered_urls_excluded", "legacy_backlog_entries_excluded",
                "rate_limit_wait_seconds", "elapsed_seconds", "budget_exhausted",
            )
            if key in latest_deep
        },
        "run_ids_newest_first": ordered_run_ids,
        "accumulation": "Rebuilt from complete append-only JSONL inputs; no record cap; identical inputs and fixed now produce identical DOCX bytes.",
        "complete_evidence_files": ["data/findings.jsonl", "data/review.jsonl", "data/feed-items.jsonl", "data/source-status.jsonl", "data/history/", "output/stockpile.md", "output/review.md"],
    }
    write_json(output_dir / MANIFEST_NAME, manifest)
    return manifest


def inspect_docx(content: bytes) -> dict[str, Any]:
    """Validate package integrity, XML, relationships, and return visible text."""
    with ZipFile(io.BytesIO(content)) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"Corrupt DOCX member: {bad_member}")
        names = set(archive.namelist())
        required = {"[Content_Types].xml", "_rels/.rels", "word/document.xml", "word/_rels/document.xml.rels", "word/styles.xml"}
        missing = required - names
        if missing:
            raise ValueError(f"Missing DOCX parts: {sorted(missing)}")
        for name in names:
            if name.endswith(".xml") or name.endswith(".rels"):
                ET.fromstring(archive.read(name))
        document = ET.fromstring(archive.read("word/document.xml"))
        relationships = ET.fromstring(archive.read("word/_rels/document.xml.rels"))
    text = "".join(node.text or "" for node in document.iter(f"{{{W_NS}}}t"))
    hyperlink_ids = [node.attrib.get(f"{{{R_NS}}}id") for node in document.iter(f"{{{W_NS}}}hyperlink")]
    relationship_ids = {node.attrib.get("Id") for node in relationships}
    missing_relationships = [relationship_id for relationship_id in hyperlink_ids if relationship_id not in relationship_ids]
    if missing_relationships:
        raise ValueError(f"Missing hyperlink relationships: {missing_relationships[:5]}")
    return {"text": text, "hyperlinks": len(hyperlink_ids), "members": len(names)}
