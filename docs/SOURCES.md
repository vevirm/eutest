# Source registry and bibliographic provenance

See the exact URLs in `config/feeds.json`, allowlisted ISSNs and IDs in `config/journals.json`, phrases in `config/topics.json`, and the targeted OpenAlex searches in `config/research_queries.json`.

## Acquisition

- Official feeds: Council, Parliament, Commission Press Corner, ECB, Europol, ERC, EEA, EDPS, EU-OSHA, Eurostat (metadata only), Commission DG Energy, GROW, Environment, FISMA and JRC newsroom.
- Added and HTTP/XML-tested on 31 December 2026: European Investment Bank press and publications, European Banking Authority, Commission DG Research & Innovation, Mobility & Transport and Trade.
- Cellar: SPARQL Official Journal publication dates and preparatory document dates, English expressions, resolved PDF/XHTML items, work-level issuing agents and document type/date where supplied.
- Research: 20 explicitly configured journals. Defense and Security Analysis was additionally checked using a live OpenAlex work response and its matching source ID and ISSN.
- EDA's tested RSS-looking route returned HTML rather than RSS, so it was **not** silently included. NATO, EEAS and ENISA were not added without a verified feed adapter.

Scope is not the whole of Europe. Dated source feeds can omit older or recently indexed items; `status.json` is needed to distinguish actual zero new statements from incomplete coverage.

## Bibliographic field definitions

- Cellar: official title, work URI, CELEX where returned, publication/document date with exact meaning, issuing agent labels/URIs, supplied work document date and document type; repository is not presented as the author.
- OpenAlex: supplied title, raw ordered author names when available or indexed author names, IDs/ORCID, journal, publisher, ISSN, DOI, volume, issue, first/last page, publication date precision, work ID and landing page.
- Institutional feeds: source title, originating feed institution, raw supplied byline and date/date-field name, original item URL. Dates from a feed are not silently reclassified as original publication dates.

## Official technical references

- Cellar data model: https://op.europa.eu/en/web/cellar/cellar-data
- Cellar SPARQL examples (including work-created-by-agent and document type): https://op.europa.eu/en/web/cellar/cellar-data/metadata/knowledge-graph
- OpenAlex authorships: https://help.openalex.org/data/authorships/
- OpenAlex search and biblio fields: https://help.openalex.org/how-to/searching/

The new Cellar bibliographic query was tested with an official work and returned the Commission and DG Competition issuing-agent labels. The OpenAlex select fields, including publication date precision and authorships, were tested against a live response.
