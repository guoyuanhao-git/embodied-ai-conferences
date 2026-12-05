# Official-source review: 2026-12-05

Catalog revision 2 records a manual review of all 13 registry entries. Quotes are literal fragments checked against retrieved official HTML; every dated edition passes the extracted evidence validator. No model calls, private PaperPilot account data, or third-party deadline aggregators were used.

| Conference | Reviewed result | Precision and limitations |
| --- | --- | --- |
| RSS 2027 | Extended abstract Dec 4, 2026; invited paper Apr 16, 2027 | Both 23:59 AoE. Only the extended abstract is a first submission. |
| IJCAI 2027 | Mandatory abstract Jan 4; paper Jan 11, 2027 | Both 23:59 AoE. |
| ICML 2027 | Mandatory abstract Jan 14; paper Jan 22, 2027 | Both 23:59 AoE; account-creation recommendation excluded. |
| IROS 2027 | Paper Mar 1, 2027 | IEEE RAS calendar; date only. Event detail returned no text. |
| CVPR 2027 | Enrollment Nov 10; paper Nov 16, 2026 | Existing dates rechecked; no clock time added. |
| ICLR 2027 | Abstract Sep 18; paper Sep 25, 2026 | Date only, AoE; no clock inferred. |
| ICRA 2027 | Paper Sep 16, 2026 | 23:59 PST interpreted literally as UTC−8. December journal transfers excluded. |
| AAAI 2027 | Abstract Jul 21; paper Jul 28, 2026 | Main Technical Track, 23:59 UTC−12. |
| CoRL 2026 | Paper May 28, 2026 | Abstract date still missing; EOD has no explicit time zone, so date only. |
| ECCV 2026 | Registration Feb 26; paper Mar 5, 2026 | 23:00 CET; matched corresponding HTML table columns. Profile-completion extensions excluded. |
| ACM MM 2027 | Meeting confirmed | No main-paper dates obtained from retrieved page. |
| ICCV 2027 | Meeting confirmed | Retrieved dates concern workshops/demos. Conflicting meeting ranges left unresolved. |
| NeurIPS 2027 | Future meeting in Europe | No main-paper dates obtained. |

Official URLs and minimal source quotations are stored with each edition in data/catalog.json. Retrieved CFP URLs were added to data/registry.json. Failed or incomplete evidence does not imply the conference has not announced a date.

The interface labels invited/registered-only papers, supports bilingual review summaries, and exposes per-conference review results. CCF/TH-CPL classifications and acceptance snapshots were not re-audited. Full legacy online history remains unimported; research-title coverage is unchanged.

Validation: macOS, Node unit tests (23), Python unit tests (8), JavaScript syntax check, and isolated Chrome desktop/mobile flows passed. The browser check covers bilingual navigation, filters, absence of personal follow controls, detail statistics and research search. RSS AoE boundary rollover to the next eligible conference has a dedicated test. No Windows execution or manual mobile-device testing was performed.
