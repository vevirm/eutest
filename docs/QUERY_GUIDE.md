# Query and phrase guide

The hard part is recall with precision. This repository therefore separates **candidate discovery** from **local inclusion**:

1. An official feed or OpenAlex supplies candidates.
2. The official-document phase reads bounded current-feed and direct feed-history HTML/XHTML pages and explicit `application/pdf` responses. It can supply body-only candidates. It does not follow links, so a PDF linked only from an HTML article is outside scope.
3. Local exact phrase rules decide whether the candidate has inspectable evidence.
4. Ambiguity goes to review instead of being resolved by a model.

OpenAlex documentation explains its search fields, phrase behavior, and stemming: [Search works](https://docs.openalex.org/api-entities/works/search-works).

## 1. Required-group semantics

```json
"required_groups": [
  ["Moldova"],
  ["disbursed", "allocated", "total performance-based EU financing"]
]
```

This means:

```text
Moldova AND (disbursed OR allocated OR total performance-based EU financing)
```

For a main feed finding, all groups must occur in **one normalized sentence**. Alternatives inside a group are exact surface phrases, not semantic expansion. Matching is case-insensitive, respects word boundaries, and allows whitespace variation.

Examples:

- `NIS2` does not match `XNIS2` or `NIS2024`.
- `Europe` does not stem to `European`.
- `research careers` and `research workforce` are separate exact alternatives.
- A title match and an abstract match can make an OpenAlex candidate visible, but normally cannot satisfy the title-complete main rule by themselves.

Bare terms such as `AI`, `security`, `industry`, `money`, `research`, `digital`, `energy`, `politics`, and `Europe` are banned by `eu_monitor/config.py`. Use named acts, programmes, indicators, institutions, or explicit multiword concepts instead.

## 2. Current query register

| Query ID | Topic | Channels | Purpose |
| --- | --- | --- | --- |
| `security_nis2` | Security | Feed + OpenAlex | NIS2 names and legal identifier |
| `security_cyber_resilience` | Security | Feed + OpenAlex | Cyber Resilience Act terminology |
| `security_hybrid_threats` | Security | Feed | Hybrid threats and FIMI terminology |
| `security_defence` | Security | Feed + OpenAlex | Named defence funds, policies, and partnerships |
| `money_eu_budget` | Money and budget | Feed | MFF, EU budget, Semester, and competitiveness vocabulary |
| `money_recovery_and_ukraine` | Money and budget | Feed | Named recovery, Ukraine, and Moldova financing instruments |
| `money_ecb_and_eurostat` | Money and budget | Feed | Explicit ECB and Eurostat indicator names |
| `research_horizon` | Research | Feed + OpenAlex | Named framework programmes and research councils |
| `research_era_and_open_science` | Research | Feed + OpenAlex | ERA Act and named open-science infrastructure/policies |
| `research_foresight` | Research and foresight | Feed + OpenAlex | Explicit futures/foresight methods and concepts |
| `research_careers` | Research | Feed + OpenAlex | Research-career policy as a separate concept |
| `industry_policy` | Industry | Feed + OpenAlex | Named industrial laws and programmes |
| `industry_eurostat` | Industry | Feed | Exact Eurostat production and trade indicators |
| `digital_laws` | Digital | Feed + OpenAlex | Named digital legislation |
| `energy_climate` | Energy and climate | Feed + OpenAlex | Named energy and carbon-policy instruments |
| `enlargement` | Enlargement/external action | Feed | Accession and current enlargement-package terminology |
| `democracy_rule_of_law` | Democracy and rule of law | Feed | Named rule-of-law and democracy instruments; no bare politics or democracy keyword |
| `migration_asylum` | Migration and asylum | Feed | Named migration, asylum, border, and return instruments from official terminology |
| `jobs_social_rights` | Jobs and social rights | Feed | Named social-rights laws and explicit working-condition concepts; broad jobs wording is not used |
| `public_health` | Public health | Feed | Named health unions, data infrastructure, medicines initiatives, and programmes |
| `agriculture_food_fisheries` | Farming, food, and fisheries | Feed | Named agricultural, food, fisheries, and rural-development policies and programmes |
| `regions_cohesion` | Regions and cohesion | Feed | Named cohesion funds and explicit regional-cooperation terminology |
| `trade_economic_security` | Trade and economic security | Feed | Named trade agreements and economic-security instruments rather than generic trade words |
| `foreign_policy_sanctions` | Foreign policy and sanctions | Feed | Explicit external-action, sanctions, and humanitarian-policy terminology |
| `justice_home_affairs` | Justice and home affairs | Feed | Named justice agencies, legal instruments, and anti-crime policies |
| `tax_competition` | Tax and competition | Feed | Named tax, customs, state-aid, and competition instruments; no bare money keyword |
| `transport_infrastructure` | Transport and infrastructure | Feed | Named transport networks, funding facilities, and mobility policies |
| `environment_circular_economy` | Environment and circular economy | Feed | Named environmental laws, strategies, and circular-economy instruments |
| `education_youth` | Education and youth | Feed | Named education, youth, mobility, and participation programmes |
| `institutions_citizens` | EU institutions and citizens | Feed | Named citizen-participation, election, parliamentary, and accountability mechanisms |
| `consumer_rights` | Consumer rights | Feed | Named consumer-safety, repair, and consumer-law instruments |
| `data_protection_rights` | Data protection and fundamental rights | Feed | Named data-protection laws, institutions, and fundamental-rights instruments |
| `media_culture` | Media and culture | Feed | Named media-law, culture-programme, and disinformation terminology |
| `civil_protection_preparedness` | Civil protection and preparedness | Feed | Named civil-protection and crisis-preparedness mechanisms; no generic disaster keyword |

The register now contains **34 queries across 26 distinct topics**. The original 16 query objects and all 10 OpenAlex-enabled queries are unchanged; the 18 additions are feed-only. All 34 feed-enabled queries also run against scanned official HTML/XHTML and direct-feed PDF text, but document-only and cross-sentence matches remain in review. The phrases and reference notes are in [`config/queries.json`](../config/queries.json). The register is a starting point, not a complete map of European politics and policy.

### Expansion reference-audit status

Each new reference records its exact URL and inspection level in `config/queries.json`: full-page inspected, snippet-only, blocked/unreadable, or 403. The audit corrected unsupported or ambiguous wording, including consumer-green-transition, EU-Ukraine defence, circular-economy, MEDIA Programme, Parliament plenary, Ombudsman, and migration-border phrases. Blocked pages were not retried through mirrors or proxies.

These checks support terminology selection only. They do **not** establish live feed recall, live precision, comprehensive topic coverage, or acceptable collection time. `tests/fixtures/politics_precision.json` contains 12 synthetic negative cases for regression testing, not live results or source evidence. Validate the first GitHub run and inspect its review queue before trusting the expansion.

## 3. What the false-positive fixtures teach

### Project acronyms are not concepts

`W7249387974` is a structural-monitoring dataset whose metadata contains the project acronym `FORESIGHT`. A broad OpenAlex search can return it. The local rules send it to review with abstract-only and publication-type reasons; the acronym is not treated as a foresight study.

### A report can belong to one query and not another

`W7247612655`, `Future research careers : today's choices for tomorrow's science : final report`, has foresight language in its abstract. It is useful for research-career and foresight research, but an abstract-only foresight match is not promoted silently to the main digest. `research_careers` is separate from `research_foresight` so the two concepts do not make each other's title rules artificially complete.

### Title evidence and access evidence are different

`W7250360099` has exact ERA Act title evidence and open-access location metadata in the offline fixture. The main digest can quote its OpenAlex title and reconstructed abstract snippets while labeling the work metadata-only and every landing page, PDF, and cached-content route as not retrieved. No full-text claim is made without a recorded download.

These fixtures are in `tests/fixtures/` and are replayed by `tests/test_pipeline.py`.

## 4. A safe process for adding phrases

1. **Find current primary terminology.** Use an official legal act, Commission/Council/Parliament page, ECB page, or Eurostat indicator release. Record the exact URL and what was actually inspected.
2. **Prefer named entities and explicit indicators.** Examples include `Net-Zero Industry Act`, `key ECB interest rates`, and `common framework for gradual integration`. Avoid broad topic words.
3. **Record surface variants.** Add official abbreviations, singular/plural forms, and spelling variants only when they are exact phrases you intend to match. Do not rely on stemming.
4. **Test candidate recall.** For OpenAlex, inspect results with `select`, `from_publication_date`, and `to_publication_date`. Check title, abstract, type, retraction flags, language, and open-access locations.
5. **Test precision.** Search for acronym collisions, datasets, software, unrelated uses, abstract-only matches, and non-European context. Add a fixture for each important failure mode.
6. **Separate concepts.** Do not combine careers, foresight, research infrastructure, and open science merely because they occur in one report.
7. **Add local rules and references.** Update `required_groups`, the candidate `openalex.search`, `rationale`, and `references[].validation` in `config/queries.json`.
8. **Run validation and tests twice.** The second identical run must not duplicate records.
9. **Validate live.** Inspect the first live collector and official-document statuses, direct-history omissions, PDF read/failed/partial counters and parser versions, the disabled recursive-discovery boundary, and the review queue before trusting the query. Open sampled PDF URLs and verify that stored excerpts actually occur in the extracted document text.

The project allows at most five `AND`/`OR`/`NOT` operators in one OpenAlex search. This is a **project limit**, not an OpenAlex hard maximum; OpenAlex documents a lower-rate tier for broader Boolean searches. Split broad concepts into separate queries rather than weakening local evidence rules.

OpenAlex candidate discovery requests 100 works per page and at most 20 pages per leaf date slice. A multi-day slice reporting more than 2,000 works is recursively split into disjoint inclusive date ranges; a single day over capacity remains truncated. This changes pagination only, not the local title, abstract, context, evidence, or review rules. Inspect `openalex_slices` in `output/index.json` for every leaf slice's dates, reported/fetched counts, pages, and truncation flag.

## 5. Numbers need their own evidence

Adding `annual inflation` or `industrial production` to a query does not make every nearby number structured fact. The numeric parser still needs explicit geography and period and rejects ambiguous mappings. A quote can therefore be a valid main finding while all of its numbers remain in review.

Do not “fix” a quarantined number by inferring its country, baseline, unit, or period. Read the parent source, improve the exact rule if appropriate, or leave it in review.

## 6. Promotions are narrow

Use `config/promotions.json` only after human inspection. A promotion can waive abstract-only/cross-field and publication-type reasons for a specific full OpenAlex URL. It cannot waive exact phrase, context, date, retraction, the configured open-access rule, language, or evidence-integrity rules.

Do not use promotions to make a dataset, acronym collision, or unrelated report disappear from review without recording why the specific work is genuinely relevant.

## 7. Validation commands

```bash
python -m eu_monitor --validate-only
python -m unittest discover -s tests -v

rm -rf /tmp/eu-monitor-query-check
python -m eu_monitor \
  --config-dir tests/fixtures/demo_config \
  --fixture-dir tests/fixtures \
  --data-dir /tmp/eu-monitor-query-check/data \
  --output-dir /tmp/eu-monitor-query-check/output \
  --now 2026-12-30T09:52:17Z
```

Repeat the last monitor command against the same directories and confirm zero new records. Then run:

```bash
python -m scripts.easy_read_docx --data-dir /tmp/eu-monitor-query-check/data --output-dir /tmp/eu-monitor-query-check/output --now 2026-12-30T10:00:00Z
python -m scripts.politics_brief --data-dir /tmp/eu-monitor-query-check/data --output-dir /tmp/eu-monitor-query-check/output --now 2026-12-30T10:00:00Z
```

Inspect `latest.md`, `review.md`, `eu-source-monitor-easy-read.docx`, `eu-politics-brief.md`, both manifests, and the raw JSONL field/quote hashes. The current suite contains **147 tests**, including PDF parser/evidence regressions and exit-code regressions for incomplete coverage and genuine execution failures. Install `requirements.txt` to run the three real-pypdf tests; without the pinned dependency, the offline build environment passes 144 and skips those three explicitly.

## 8. Known false-negative risks

- Exact phrases miss paraphrases, translations, images, tables, scanned/image-only PDFs, and full texts not exposed in feed/metadata fields or direct-feed document URLs.
- English-only configuration misses non-English publications.
- The rolling 183-day lookback can still miss high-volume results when a single day exceeds the 2,000-work leaf-slice capacity or the 20-minute budget stops collection. These cases remain **TRUNCATED**/**PARTIAL** or **NOT SCANNED**. RSS feeds may expose only recent items and cannot backfill the whole window.
- Feed coverage depends on what each publisher includes in RSS/Atom.
- Earlier versions did not inventory every unmatched feed item. The simplified monitor can use current feeds and previously stored direct feed evidence, but cannot reconstruct official items that earlier runs never saved. Legacy crawler-era records remain preserved but excluded from page tasks.
- Official-document scanning reads explicit HTML/XHTML up to 8,000,000 bytes per response and direct-feed `application/pdf` responses up to 50,000,000 source bytes, 500 pages, 100,000,000 decompressed content-stream bytes, and 500,000 normalized-text characters. It never follows article links. Document/direct-history caps, per-host waiting, evidence limits, parser failures, and the collection deadline can leave in-scope documents unread or unattempted. Skips, failures, cap omissions, and deferrals are labeled **NOT SCANNED** and make the run incomplete. Encrypted and scanned/image-only PDFs are not OCRed or decrypted. The history ceiling selects the newest eligible unique direct feed URLs first and reports older omitted URLs with a sample; it is not a comprehensive historical backfill. Linked-only HTML pages and PDFs are outside scope and recursive discovery is marked `disabled`.
- Conservative numeric and context rules intentionally reject some true but ambiguous matches.

A quiet or green run is not proof that nothing relevant was published. Green means execution and output generation finished; always inspect `coverage_status`, failed pages, skips, deferrals, caps, and evidence limits.
