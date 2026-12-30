# EU Source Monitor: latest run

- **Run ID:** `20261230T095217Z`
- **Started:** 2026-12-30T09:52:17Z; **completed:** 2026-12-30T09:52:17Z.
- **Mode:** offline_fixture.
- **New main findings:** 9; **new review records:** 31; **total stockpiled findings:** 9.

> **Run status: COMPLETE (collectors finished).** No enabled collector reported a truncation or fetch failure. This is not a guarantee of comprehensive coverage.

The main digest contains exact normalized source substrings only. It does not contain model-written summaries. Ambiguous matches and numbers are in [review.md](review.md); the full append-only reading view is [stockpile.md](stockpile.md). Complete normalized source fields and their hashes are preserved in [data/findings.jsonl](../data/findings.jsonl) for audit.

## Collector status

- **eurostat_euro_indicators:** `ok`. Parsed 3 item(s); main candidates=3, new main=3, review=11 (numeric=11), new review=11, outside lookback=0; rejected items=0.
- **ecb_press:** `ok`. Parsed 1 item(s); main candidates=1, new main=1, review=11 (numeric=11), new review=11, outside lookback=0; rejected items=0.
- **council_press:** `ok`. Parsed 1 item(s); main candidates=4, new main=4, review=6 (numeric=6), new review=6, outside lookback=0; rejected items=0.
- **openalex:research_era_and_open_science:** `ok`. offline fixture. Main candidates=1, new main=1, review=1 (numeric=0), new review=1, rejected=0.
- **openalex:research_foresight:** `ok`. offline fixture. Main candidates=0, new main=0, review=2 (numeric=0), new review=2, rejected=0.
- **cellar:** `disabled`. Documented REST/SPARQL/notification adapter included; disabled pending live endpoint validation and a reviewed Cellar-to-evidence mapper

## New main findings

### [Monetary policy decisions](<https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html?date=20261217>)

- **Publisher:** European Central Bank; **source ID:** `ecb_press`.
- **Published:** 2026-12-17; **retrieved:** 2026-12-30T09:52:17Z.
- **Queries:** money_ecb_and_eurostat (Money and budget).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The new Eurosystem staff projections see headline inflation averaging 3.1% in 2026 and 2027, 2.3% in 2028 and 2.0% in 2029.

Matched phrase(s): headline inflation. Quote SHA-256: `954dfa54c4136f732b7823ca10dc36e99442059118c61f1120ab4bfc097c7fba`; field SHA-256: `e7b0002e3753beccc69bbcda5c25da492eda46fc5a7d4aa3c675144344800763`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> For inflation excluding energy and food, staff expect 2.4% in 2026, 2.8% in 2027, 2.4% in 2028 and 2.3% in 2029.

Matched phrase(s): inflation excluding energy and food. Quote SHA-256: `d0681ff93aa84ffb64eb168ecf4641b8332db7c45531fe7887c0515fdf4feea8`; field SHA-256: `e7b0002e3753beccc69bbcda5c25da492eda46fc5a7d4aa3c675144344800763`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The Governing Council decided to raise the three key ECB interest rates by 25 basis points.

Matched phrase(s): key ECB interest rates. Quote SHA-256: `3cc4984418aff03f39894b10443c8203ee98ea7504552268b4a211c0d3f8efa2`; field SHA-256: `e7b0002e3753beccc69bbcda5c25da492eda46fc5a7d4aa3c675144344800763`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> Accordingly, the interest rates on the deposit facility, the main refinancing operations and the marginal lending facility will be increased to 2.75%, 2.90% and 3.15% respectively, with effect from 23 December 2026.

Matched phrase(s): deposit facility, main refinancing operations, marginal lending facility. Quote SHA-256: `520550808642090f023b8cd3ec756690e8fa84d680279db51454d1205a014910`; field SHA-256: `e7b0002e3753beccc69bbcda5c25da492eda46fc5a7d4aa3c675144344800763`.

### [Annual inflation down to 3.7% in the euro area](<https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-17122026-ap>)

- **Publisher:** Eurostat; **source ID:** `eurostat_euro_indicators`.
- **Published:** 2026-12-17; **retrieved:** 2026-12-30T09:52:17Z.
- **Queries:** money_ecb_and_eurostat (Money and budget).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> Annual inflation down to 3.7% in the euro area

Matched phrase(s): annual inflation. Quote SHA-256: `c96f9e9e863997ae90d5aef6cd2bbcd93e9f19b901ea8cb43994b323d1b94d59`; field SHA-256: `c96f9e9e863997ae90d5aef6cd2bbcd93e9f19b901ea8cb43994b323d1b94d59`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The euro area annual inflation rate was 3.7% in November 2026, down from 4.0% in October.

Matched phrase(s): annual inflation. Quote SHA-256: `420227fc3eaf0bfe50596a39ba131aab69615f3bda8cf18de5fe4988f507941f`; field SHA-256: `d6459b3e00800a486a435ab78bb49efdae8a92ca54fb5822e02694aafa855222`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> European Union annual inflation was 3.7% in November 2026, down from 4.0% in October.

Matched phrase(s): annual inflation. Quote SHA-256: `6963ad4136469c0e308cda8c692c0b3efdfe5c0fb0158c2e2579810c52847810`; field SHA-256: `d6459b3e00800a486a435ab78bb49efdae8a92ca54fb5822e02694aafa855222`.

**Structured numbers (explicit labels only):**

- **Raw:** `3.7%`; **normalized:** 3.7 percent.
  Geography: euro_area (raw: euro area); reference period: November 2026; comparison period: -; type: level.
- **Raw:** `3.7%`; **normalized:** 3.7 percent.
  Geography: EU (raw: European Union); reference period: November 2026; comparison period: -; type: level.

### [Annual increase in labour costs at 3.5% in euro area](<https://ec.europa.eu/eurostat/web/products-euro-indicators/w/3-17122026-bp>)

- **Publisher:** Eurostat; **source ID:** `eurostat_euro_indicators`.
- **Published:** 2026-12-17; **retrieved:** 2026-12-30T09:52:17Z.
- **Queries:** money_ecb_and_eurostat (Money and budget).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> In the third quarter of 2026 the hourly labour costs rose by 3.5% in the euro area and by 3.6% in the EU, compared with the same quarter of the previous year.

Matched phrase(s): hourly labour costs. Quote SHA-256: `2c7efdac54a5603f97fe2c80d546d4afa0a3a5ff79377dea68096ed6ac1e574a`; field SHA-256: `377a39d993d4653bb4b3bf3427d37753930812f41365558304c19d1c621c8a1d`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The two main components of labour costs are wages & salaries and non-wage costs.

Matched phrase(s): non-wage costs, wages & salaries. Quote SHA-256: `d7caa9b94423eee3f8c82abf51394e7e680637a2ad497384de227b1904d3a8dc`; field SHA-256: `377a39d993d4653bb4b3bf3427d37753930812f41365558304c19d1c621c8a1d`.

### [Industrial production up by 0.2% in the euro area and stable in the EU](<https://ec.europa.eu/eurostat/web/products-euro-indicators/w/4-15122026-ap>)

- **Publisher:** Eurostat; **source ID:** `eurostat_euro_indicators`.
- **Published:** 2026-12-15; **retrieved:** 2026-12-30T09:52:17Z.
- **Queries:** industry_eurostat (Industry).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> Industrial production up by 0.2% in the euro area and stable in the EU

Matched phrase(s): industrial production. Quote SHA-256: `440f9dd456ad80ea2c56d83161de8a7e257f10bbaa6885eed9eab19b034d6d05`; field SHA-256: `440f9dd456ad80ea2c56d83161de8a7e257f10bbaa6885eed9eab19b034d6d05`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> In October 2026, compared with September 2026, seasonally adjusted industrial production increased by 0.2% in the euro area and remained stable in the EU, according to first estimates from Eurostat, the statistical office of the European Union.

Matched phrase(s): industrial production. Quote SHA-256: `13edeee1972c6ea09a699f6f01c82d57b4afffc5d672dffbeb617da692ab9513`; field SHA-256: `e3c23b619a396531e8f111e2c065f96fe1720915580993afe6986932fb000658`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> In September 2026, industrial production grew by 0.3% in the euro area and by 0.5% in the EU.

Matched phrase(s): industrial production. Quote SHA-256: `2028de62576a802c5f9dce90751473e1f9b805236cd3a77098433f0d6e226193`; field SHA-256: `e3c23b619a396531e8f111e2c065f96fe1720915580993afe6986932fb000658`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> In October 2026, compared with October 2025, industrial production decreased by 0.2% in the euro area and increased by 0.5% in the EU.

Matched phrase(s): industrial production. Quote SHA-256: `2ef36d7d38c92b69cb8753788a4117979ae3c4f2ec57ba1173caf567cc29c872`; field SHA-256: `e3c23b619a396531e8f111e2c065f96fe1720915580993afe6986932fb000658`.

### [The European Research Area and the ERA Act: How Can Research Libraries Contribute to Achieving the "Fifth Freedom"?](<https://doi.org/10.5281/zenodo.25092675>)

- **OpenAlex:** [https://openalex.org/W7250360099](<https://openalex.org/W7250360099>)
- **DOI:** [https://doi.org/10.5281/zenodo.25092675](<https://doi.org/10.5281/zenodo.25092675>)
- **Metadata provider:** OpenAlex; **publisher:** not asserted from OpenAlex repository/location metadata; **repository/source:** Zenodo (CERN European Organization for Nuclear Research); **source ID:** `openalex`.
- **Full-text status:** OpenAlex metadata only; no full text was retrieved or read by the main pipeline.
- **Published:** 2026-12-09; **retrieved:** 2026-12-30T09:52:17Z.
- **Queries:** research_era_and_open_science (Research).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `openalex_title_metadata`; field: `title`; all required groups in this quote: `True`.**

> The European Research Area and the ERA Act: How Can Research Libraries Contribute to Achieving the "Fifth Freedom"?

Matched phrase(s): ERA Act, European Research Area. Quote SHA-256: `e794a6d66dc91cdb2c3feacc7bc0281d7ec22f4c07b12a4ba07908c167999864`; field SHA-256: `e794a6d66dc91cdb2c3feacc7bc0281d7ec22f4c07b12a4ba07908c167999864`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> For more than 20 years, the EU and its Member States have worked towards a European Research Area (ERA).

Matched phrase(s): European Research Area. Quote SHA-256: `bc30a2ed3d1120f777f80a46c0a50bb0b5b0b5687b61a847ef6e132fbb0ff169`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> In recent years, this work has gained momentum through the implementation of ERA structural policies and actions and the forthcoming ERA Act, expected to give the ERA a stronger legislative basis.

Matched phrase(s): ERA Act. Quote SHA-256: `eddf6a56f149cc07ab51b9ccb2e4702455d6750f9beabaae703c8e31b74b2db9`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> Research libraries already contribute to the European Research Area by supporting the exchange of knowledge and key areas such as open science.

Matched phrase(s): European Research Area, open science. Quote SHA-256: `4355efdba56607e286a2f20914b8b6e38b5c83deb7d35e29b00d05d90a03255e`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Exact normalized substring; evidence scope: `openalex_abstract_metadata`; field: `abstract`; all required groups in this quote: `True`.**

> This panel focused on how research libraries can become more involved through national policies, institutional strategies and European cooperation, and what is needed from the ERA Act to support this.

Matched phrase(s): ERA Act. Quote SHA-256: `d8ac9a0ab29e8dd41d74e752a75e2fc61fc40f44f5e168974649c9c8272f6827`; field SHA-256: `3122975df2a4c11f32a053f81be58d19a0c3de0595209471d4f9d696a92149e9`.

**Access routes:**

- [Advertised landing page](<https://doi.org/10.5281/zenodo.25092675>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised PDF](<https://zenodo.org/records/25092676/files/LIBER_WE_2026_Panel%20Session.pdf>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [Advertised landing page](<https://doi.org/10.5281/zenodo.25092676>); OpenAlex OA flag: yes; license: cc-by; version: version not recorded; status: metadata only unless a download is explicitly recorded. Access was not verified.
- [OpenAlex cached pdf](<https://content.openalex.org/works/W7250360099.pdf>); status: advertised by OpenAlex metadata, not downloaded in this run.
- [OpenAlex cached GROBID XML](<https://content.openalex.org/works/W7250360099.grobid-xml>); machine-readable metadata/full-text derivative; not downloaded and excluded from verbatim evidence in this run.

### [The European Union and Moldova reiterate their strong partnership and announce the disbursement of €157 million under Growth Plan funding at the 10th EU-Moldova Association Council](<https://www.consilium.europa.eu/en/press/press-releases/2026/10/05/the-european-union-and-moldova-reiterate-their-strong-partnership-and-announce-the-disbursement-of-157-million-under-growth-plan-funding-at-the-10th-eu-moldova-association-council/>)

- **Publisher:** Council of the European Union; **source ID:** `council_press`.
- **Published:** 2026-10-05; **retrieved:** 2026-12-30T09:52:17Z.
- **Queries:** money_recovery_and_ukraine (Money and budget), money_moldova_demo (Money and budget), security_defence (Security), security_hybrid_threats (Security).
- **Evidence label:** `source_bound`. This is what the marked source or metadata record said, not independent verification of the underlying claim.

**Exact normalized substring; evidence scope: `official_feed_title`; field: `title`; all required groups in this quote: `True`.**

> The European Union and Moldova reiterate their strong partnership and announce the disbursement of €157 million under Growth Plan funding at the 10th EU-Moldova Association Council

Matched phrase(s): Growth Plan funding. Quote SHA-256: `85be55b4fa41fd5fc1895dfc4280b918e81969288abc7aee00e340c0da11a695`; field SHA-256: `85be55b4fa41fd5fc1895dfc4280b918e81969288abc7aee00e340c0da11a695`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The EU congratulated Moldova on its strong progress in implementing reform commitments under the Moldova Reform and Growth Facility.

Matched phrase(s): Moldova Reform and Growth Facility. Quote SHA-256: `dda9576562a8ea413642bc7c068ad43a9a101710c3cbcacdb86349082ab9c395`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> This brings total performance-based EU financing under the Facility paid so far to Moldova to around €661 million.

Matched phrase(s): Moldova, total performance-based EU financing. Quote SHA-256: `68efbbc5d6eae37ecc52819a97c40a63488e24ec39d9ba5103b10cc85c139d79`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> Following the successful completion of 18 reforms during the latest reporting period, the European Commission has today disbursed €157 million to Moldova.

Matched phrase(s): Moldova, disbursed. Quote SHA-256: `325dc10b629a533e8744e84af41366aa43b4788b25db64109ce544e5462fe138`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The EU and Moldova also welcomed their reinforced cooperation under the European Peace Facility, through which the EU has allocated €317 million between 2021-2026.

Matched phrase(s): European Peace Facility. Quote SHA-256: `a45d35ffc9869672b5acf09cd5fdf987d649d46f645540cdd31acba06c524392`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The EU commended the deepening of cooperation on foreign policy issues, as well as Moldova’s efforts towards full alignment with the EU Common Foreign and Security Policy and Moldova's participation in EU missions and operations under the EU Common Security and Defence Policy.

Matched phrase(s): Common Foreign and Security Policy, Common Security and Defence Policy. Quote SHA-256: `69b8e995464f7aecb2b149a76e575d3738ed5dd850e19ecff45785cd9c1e34b5`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> They recalled the importance of the EU-Moldova Security and Defence Partnership and welcomed continued EU support for Moldova’s resilience and defence capabilities.

Matched phrase(s): EU-Moldova Security and Defence Partnership. Quote SHA-256: `9a3dec35538377b2459b11bcc89a416aeb8e0451813da1ced78b60ef0ebc56c1`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The EU commended Moldova’s commitment to democratic processes and electoral integrity despite large-scale Russian interference and hybrid threats and stressed the need to further strengthen resilience against foreign information manipulation and interference.

Matched phrase(s): foreign information manipulation and interference, hybrid threats. Quote SHA-256: `ba4619947c3d65e7d7a1aab092b92bac7e4be99968ca15369244bce33ab54e6a`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

**Exact normalized substring; evidence scope: `official_feed_summary`; field: `summary`; all required groups in this quote: `True`.**

> The EU reaffirmed its commitment to strengthening Moldova’s crisis management structures and enhancing its ability to counter hybrid threats, including through the EU Partnership Mission in Moldova.

Matched phrase(s): hybrid threats. Quote SHA-256: `ce0ad84520982800fab0923d42344ba9e836db9371752b188225b67df5d5a40b`; field SHA-256: `f4cdd96dc601d70fb96c20efa5931e7d4700bf390f73773c8b5bf00ad3bf9c6c`.

## New review records

31 new review record(s). See [review.md](review.md) for exact evidence and quarantine reasons.
