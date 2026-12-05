# Public JSON and PaperPilot compatibility

The published `data/catalog.json` retains `schemaVersion: 2` and the existing series/edition structure. Revision 3 contains 24 conference series. Existing 13-series deadlines and editions are preserved. This work does not modify PaperPilot, access accounts or automatically import the public feed into it.

## Existing fields

`abstract` and `paper` are ISO timestamps with explicit offsets, or `abstractDay`/`paperDay` provide calendar-day precision. A field never contains both forms. Unknown dates remain null; a fallback `zone: UTC` with an empty `zoneLabel` does not claim an official timezone.

`entryKey` (`abstract`, `paper`, null) identifies the first-submission cutoff; `paperAudience` (`all`, `registered`, `invited`) describes later full-paper eligibility. `announcement`, `verification`, `checked`, `sourceProofs`, and `evidence` distinguish registry entries from verified evidence. A failed fetch cannot erase or advance an existing edition.

`rank` and legacy `group` remain available. CCF and TH directory classifications are read independently from `data/classifications.json`; research filters neither change their grades nor affect deadline chronology. N means absent from the specified directory version, not paper rejection. Missing classifications display ?.

## Additive research metadata

Each series now carries:

- `researchDomains`: one or both stable IDs `embodied`, `foundation`.
- `categories`: stable subfield IDs from `data/taxonomy.json`.
- `topicTags`: cross-cutting search tags, including RL, agents, simulation, benchmarks, video generation and NLP.
- `taxonomyReview`: editorial scope review date and official source URLs.

`data/taxonomy.json` has its own `schemaVersion: 1`, bilingual labels, scope definitions, permitted domain/subfield combinations and search aliases. These are editorial relevance groupings, not academic rankings or a promise that every current track accepts every topic. The source registry's existing `domains` remains an HTTP source allowlist, distinct from `researchDomains`.

Filtering is an intersection of domain, subfield and keyword query; conferences spanning domains are stored once. URL parameters are `domain`, `category`, `q`, `lang`; `hide=0` expands closed entries. Old `group` links map to the corresponding subfield. The hero follows the active filters and includes only verified open first submissions. There is no personal follow state.

## ARR and rolling journal processes

`submissionProcess: arr` uses `paper` for the qualifying ARR full-paper submission cutoff and `entryKey: paper`. Optional `commitment`/`commitmentDay` records a later commitment deadline for papers already reviewed by ARR. Its evidence and timezone are validated like other dates; it never enters first-submission sorting or the hero. `paperLabel` provides a bilingual display label.

`submissionProcess: rolling-journal` marks RLC 2027's rolling RLJ route. It has no fabricated fixed submission date and `entryKey: null`. The conference eligibility condition is explained in evidence. Its acceptance date is not a paper deadline.

These optional fields preserve the original schema-2 core. Existing PaperPilot readers may ignore research metadata and commitment display fields; implementing equivalent UI behavior there would be a separate change.

## Other feeds and migration limits

`data/research.json` remains the schema-2 title-index manifest for CoRL/CVPR, with coverage, paperCount and shards. No new conference paper index was inferred from adding schedule entries. Full legacy online history and new-conference acceptance statistics remain unimported.

Before importing into a populated PaperPilot account, explicitly reconcile source identity and revision ownership; two independently maintained revision numbers do not establish which source is newer. Existing series, editions and confirmed dates must remain protected.
