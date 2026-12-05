# Public JSON and PaperPilot compatibility

Canonical feed: `https://ipplab.github.io/embodied-ai-conferences/data/catalog.json`. Other feeds share this site base. JSON links are omitted from the visitor-facing navigation and footer; files and schemas remain available to readers. Migration does not automatically change any PaperPilot account configuration.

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

Filtering is an intersection of domain, subfield and keyword query; conferences spanning domains are stored once. URL parameters are `domain`, `category`, `q`, `lang`; closed entries are visible by default; `hide=1` collapses them (`hide=0` remains a compatible explicit show value). Old `group` links map to the corresponding subfield. The hero follows the active filters and includes only verified open first submissions. There is no personal follow state.

## ARR and rolling journal processes

`submissionProcess: arr` uses `paper` for the qualifying ARR full-paper submission cutoff and `entryKey: paper`. Optional `commitment`/`commitmentDay` records a later commitment deadline for papers already reviewed by ARR. Its evidence and timezone are validated like other dates; it never enters first-submission sorting or the hero. `paperLabel` provides a bilingual display label.

`submissionProcess: rolling-journal` marks RLC 2027's rolling RLJ route. It has no fabricated fixed submission date and `entryKey: null`. The conference eligibility condition is explained in evidence. Its acceptance date is not a paper deadline.

These optional fields preserve the original schema-2 core. Existing PaperPilot readers may ignore research metadata and commitment display fields; implementing equivalent UI behavior there would be a separate change.

## Other feeds and migration limits

`data/research.json` remains the schema-2 title-index manifest for CoRL/CVPR, with coverage, paperCount and shards. No new conference paper index was inferred from adding schedule entries. Full legacy online schedule history remains unimported. Acceptance statistics are maintained independently below.

Before importing into a populated PaperPilot account, explicitly reconcile source identity and revision ownership; two independently maintained revision numbers do not establish which source is newer. Existing series, editions and confirmed dates must remain protected.

## Acceptance feed

`data/acceptance.json` retains the object-of-arrays shape (`seriesId -> edition rows`) and the legacy `year`, `submitted`, `accepted`, `rate`, `source` fields. Added fields: bilingual `track`, `note`/`noteEn`, `checked`, `sourceLabel`/`sourceLabelEn`, `status`, `approximate`, and `preliminary`. Missing values remain null, never zero. Rates are percentages (0–100). Matching integer counts take precedence for display, rounded to one decimal; a different published `rate` is shown alongside, and conflicts are labeled. Consumers must retain these scope and status annotations, not import every percentage as a final official figure.

Status values: `verified` (source checked in this audit), `snapshot` (previous public-source record retained), `reported` (attributed institution/project report or reproduced publisher welcome, organizer cross-check pending), `preliminary` (not a final decision), `conflicting` (source figures disagree), `partial` (some counts only), `unverified` (no rate verified). `checked` records an attempt, not proof of verification. A link on an unverified row is a research entry point.

`data/acceptance-coverage.json` records the audit date and the actual edition years for each series. Never synthesize five consecutive years: ICCV/ECCV are biennial, NAACL and 3DV have gaps, and COLM/RLC have only three editions through 2026. The site renders at most five rows per series. Build-time validation prevents missing conferences, duplicate editions, invalid counts and mislabeled preliminary results. See [audit coverage](ACCEPTANCE-AUDIT.md).


## Research themes (schemaVersion 1)

`data/preferences.json` is an additive read-only feed. `series[id]` contains the three most recent actual editions, independent of the selected submission year. Each row has `year`, `status` (`derived` or `pending`), and `topics` (keys in the bilingual `topics` dictionary). Derived rows include `source`, `sampleSize`, `sourceSha256`, `scope`, `basis`, `checked` and `complete:false`. `sampleSize` counts parsed unique titles, **not** accepted submissions or a rate denominator. Pending rows have no themes.

`method.zh/en` describes the title-keyword method and its limits. These themes are not reviewer preferences, a prediction of acceptance, or a comparable year-on-year distribution. Consumers must retain source scope and pending states. See `docs/RESEARCH-THEMES.md` and the audit file for collection details. Existing catalog, acceptance and research-index schemas are unchanged.


## Public two-conference schedule

The homepage shows at most two distinct series ordered by the next verified abstract or full-paper cutoff. After a mandatory abstract deadline, the later full-paper stage remains eligible for this schedule, explicitly labeled `registered` or `invited`; it is not a renewed first-submission opportunity. Both known dates remain visible. Closed-card collapsing applies after submission stages end, not when the abstract alone closes. Camera-ready, rebuttal, ARR commitment and rolling-journal eligibility dates do not enter this queue.

`assets/public.mjs` implements this presentation in `submissionStage`, `upcomingConferences`, `schedulePhase` and `selectedSchedule`. The original `entryKey` / first-entry helpers remain unchanged, so PaperPilot consumers can continue distinguishing new submission opportunities from conditional follow-ups. No popularity score or personal follow state affects ordering.
