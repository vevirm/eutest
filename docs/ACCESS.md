# Lawful publication and metadata access

The monitor distinguishes **discovery metadata**, **advertised access routes**, and **recorded downloads**. A URL in metadata is not evidence that a publication was read.

No component bypasses a paywall, CAPTCHA, login, rate limit, IP block, JavaScript challenge, PDF encryption, or other access control. PDF OCR is not configured. If an automated route is blocked, use a normal browser, an institutional subscription, an author/repository copy, or the publisher's support channel. Do not add proxying, control evasion, password bypass, or OCR to this repository.

## 1. OpenAlex metadata

Official references: [authentication](https://docs.openalex.org/how-to-use-the-api/rate-limits-and-authentication), [work search](https://docs.openalex.org/api-entities/works/search-works), and [API quick reference](https://docs.openalex.org/api-guide-for-llms).

Set `OPENALEX_API_KEY` through your local secret mechanism or GitHub Actions secrets. Do not write it into configuration, source code, issues, or downloaded sidecars. The client uses `Authorization: Bearer …` and redacts the key from handled errors.

```bash
# Metadata and advertised routes only; no publication download
python scripts/openalex_access.py metadata W7250360099

# Save the labeled metadata as JSON
python scripts/openalex_access.py metadata W7250360099 --output /tmp/W7250360099.metadata.json
```

The output labels reconstructed abstracts as OpenAlex metadata, not publisher full text. Landing pages, publisher PDFs, repository copies, and OpenAlex cached-content URLs remain access metadata until bytes are actually retrieved and hashed.

The delivered main configuration sets `openalex.require_oa` to `false`. This allows lawful OpenAlex title/abstract metadata for both OA and non-OA works; it does not unlock or retrieve restricted full text. Every OpenAlex digest entry is labeled metadata-only, advertised links show the recorded OA flag, and abstract-only or cross-field matches remain in review. A CAPTCHA, login, paywall, or bot challenge is never bypassed; that source or route is simply not scanned.

### Open-access filters are not access guarantees

`is_oa:true`, `open_access`, `best_oa_location`, `locations`, and license fields are aggregator metadata. They can be stale or incomplete. They do not prove that a file is currently available, that every version is open, or that reuse is legally permitted. Check the actual source and license before reuse.

## 2. Advertised OpenAlex cached PDF

```bash
python scripts/openalex_access.py download W7250360099
```

The download command is intentionally narrow:

- It requires an advertised `content_urls.pdf` on `https://content.openalex.org` with the expected work-path shape.
- It requires recorded license metadata by default.
- It sends the OpenAlex bearer key only to the allowlisted OpenAlex hosts.
- It enforces timeout and byte limits and checks the `%PDF-` signature.
- It refuses to overwrite an existing file.
- The script writes a JSON result containing the SHA-256, byte count, source URL, content type, and license metadata.

It does **not** automatically download an arbitrary publisher or repository `pdf_url`, parse the PDF, or insert its text into the digest. The separate main-pipeline PDF scanner reads only explicit `application/pdf` responses supplied directly by configured current feeds or direct feed history; it does not consume OpenAlex advertised PDF routes or discover PDFs from HTML links. A successful standalone download proves that bytes were retrieved and hashed, not that their claims were independently verified or that reuse is authorized.

GROBID XML may be advertised as machine-readable cached content, but it is excluded from verbatim evidence. A separate reviewed parser and provenance design would be needed before using it.

## 3. Other lawful routes to public publications

Use these routes manually or through their documented public interfaces:

1. **Publisher open-access page:** follow the HTTPS landing page or PDF advertised by OpenAlex/Crossref/the publisher in a normal browser.
2. **Institutional or subject repository:** look for an accepted manuscript, published version, license, and persistent identifier. A repository name is not relabeled as the publisher.
3. **EU Cellar:** use the official Publications Office resource, notification, metadata, and SPARQL interfaces below.
4. **Author or institution:** request a lawful copy when metadata is incomplete or automated access is unavailable.
5. **DOI resolution:** a DOI can identify and locate a work, but it does not guarantee open access. DOI and Zenodo downloads are not implemented or live-verified in this repository.

The main pipeline quotes configured feed fields, OpenAlex metadata, and exact excerpts from bounded official-document scans. Document requests are limited to allowlisted HTTPS URLs supplied directly by current feeds or direct feed history. Explicit HTML/XHTML responses are capped at 8,000,000 bytes. Explicit `application/pdf` responses are parsed with pinned `pypdf==7.4.2`, with separate source-byte, page, decompressed-content-stream, normalized-text, and deadline limits. The scanner does not extract or follow article links, execute JavaScript, crawl off host, perform OCR, or bypass a challenge or PDF encryption. A PDF linked only from an HTML article is therefore outside scope. Document matches remain in review; complete page/PDF text and binaries are not copied into JSONL. This is not a general web crawler or comprehensive full-text publication reader.

## 4. Cellar REST resources

Official documentation: [Cellar publications/REST](https://op.europa.eu/en/web/cellar/cellar-data/publications) and [metadata notices](https://op.europa.eu/en/web/cellar/cellar-data/metadata/metadata-notices).

Construct a request without network access:

```bash
python scripts/cellar_access.py --dry-run resource celex 32014R0001
```

After validating the endpoint, explicitly permit one live request:

```bash
python scripts/cellar_access.py --enable-live resource celex 32014R0001
```

The adapter uses a `publications.europa.eu/resource/...` HTTPS URL and content-negotiation headers including `Accept`, `Accept-Language`, and `Accept-Max-Cs-Size`. It saves raw response bytes without overwriting different existing content and writes a SHA-256 sidecar. Requested and actual media types are compared; a mismatch returns a failure status even though the raw response is preserved for diagnosis.

Cellar documentation examples may use HTTP. This adapter intentionally supports **HTTPS only** and never downgrades. That difference must be part of live validation.

## 5. Cellar notification Atom feeds

Official documentation: [RSS and Atom feeds](https://op.europa.eu/en/web/cellar/cellar-data/rss-and-atom-feeds).

```bash
python scripts/cellar_access.py --dry-run notifications 2026-12-29 2026-12-30
python scripts/cellar_access.py --enable-live notifications 2026-12-29 2026-12-30 --page 1
```

The adapter validates dates, channels, WEMI classes, action types, and page numbers. It saves the raw Atom response before parsing and records rejections and `moreEntries` metadata.

**Pagination is not assumed complete.** The standalone command fetches the requested page only. `pagination_complete` is true only when the parsed feed explicitly reports `moreEntries=false`; absence of that flag is not treated as proof of completion. Fetch subsequent pages deliberately and retain every sidecar.

## 6. Cellar read-only SPARQL

Official documentation: [knowledge graph/SPARQL](https://op.europa.eu/en/web/cellar/cellar-data/metadata/knowledge-graph).

A minimal connectivity query can be saved as `/tmp/cellar-connectivity.rq`:

```sparql
SELECT * WHERE { ?s ?p ?o } LIMIT 5
```

Then:

```bash
python scripts/cellar_access.py --dry-run sparql /tmp/cellar-connectivity.rq
python scripts/cellar_access.py --enable-live sparql /tmp/cellar-connectivity.rq --max-rows 5
```

The builder rejects update forms, `SERVICE`, `LOAD`, and common mutation keywords. `SELECT` needs an explicit `LIMIT` no greater than `--max-rows`. This is a guardrail, not a complete SPARQL security proof; review every query before running it. Use short, read-only queries and respect service limits.

Raw responses and query hashes are saved. JSON syntax validation is not independent verification of result semantics. Non-JSON responses are preserved and reported as invalid for the JSON-oriented script.

## 7. Cellar is not yet a main-pipeline source

`config/settings.json` sets `cellar.enabled` to `false`. The standalone scripts require `--enable-live` even after local experimentation.

Setting `cellar.enabled=true` does **not** silently add Cellar findings to the digest. Because no reviewed Cellar-to-evidence mapper is configured, the main pipeline records a configuration execution error, preserves partial output, and returns a red result. This fail-closed behavior is intentional. A future integration must define exact field provenance, dates, deduplication, phrase matching, quote verification, pagination, and failure handling before enablement.

## 8. Download retention and secrets

Default script downloads go under `downloads/`, which is gitignored. Sidecars can contain request URLs and metadata; inspect them before sharing. Never commit `.env` files or API keys. Append-only evidence and downloaded documents may have separate retention and license requirements.
