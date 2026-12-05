# Research scope and expansion — 2026-12-05

This release expands the public schedule from 13 to 24 conference series and adds two-level filtering. Scope assignments are editorial relevance decisions based on official calls and the site's intended coverage. They are independent of CCF/TH grades and current submission status.

## Scope boundaries

- Embodied AI: perception–decision–action loops, robotics, spatial understanding, simulation and interaction with physical environments.
- Foundation models: language/multimodal modeling, generation, reasoning, post-training and training/inference systems.
- Shared general AI, ML, RL and relevant vision/graphics venues may occur in both domains without duplicate records. Using an LLM as one component does not automatically move every robotics conference into the foundation-model category.
- Subfields: robotics; vision/multimodal; learning/decision; agents/multi-agent; NLP; training/inference systems; simulation/graphics; retrieval/knowledge.
- Simulation, benchmarks, video generation, RL and agents are also searchable cross-cutting tags. Benchmark is a contribution type, not a standalone conference family. No workshop, challenge, late-breaking track or journal is silently promoted to a main conference.

The initial expansion deliberately covers these research directions without extending into every data-mining, web, software, systems or HCI venue.

## Added series and official checks

| Series | Official evidence | Treatment |
| --- | --- | --- |
| ACL 2027 | https://2027.aclweb.org/calls/main/ | Jan 4, 2027 23:59 AoE ARR deadline; commitment date not obtained. |
| EMNLP 2026 | https://2026.emnlp.org/calls/main_conference_papers/ | May 25 ARR and Aug 2 commitment, 23:59 AoE. 2027 endpoint failed; no date extrapolation. |
| NAACL 2027 | https://2027.naacl.org/calls/main_conference_papers/ | Oct 12, 2026 ARR and Dec 23 commitment, 23:59 AoE; commitment is not a new submission opportunity. |
| COLM 2026 | https://colm.cc/Conferences/2026/CallForPapers | Mar 26 abstract and Mar 31 paper, 23:59 AoE. Current site still identifies 2026. |
| AAMAS 2027 | https://warwick.ac.uk/fac/sci/dcs/aamas2027/calls/call-for-main-track/ | Oct 1/8, 2026; end-of-day AoE wording retained at day precision. |
| RLC 2027 | https://rl-conference.cc/2027/index.html | Rolling RLJ submissions; May 1 acceptance eligibility is not a submission deadline. |
| MLSys 2027 | https://mlsys.org/Conferences/2027/CallForResearchPapers | Oct 30, 2026 21:00 UTC research-paper cutoff. |
| HRI 2027 | https://humanrobotinteraction.org/2027/full-papers/ | Sep 11/18, 2026 23:59 AoE. Full Papers only; LBR and final versions excluded. |
| SIGGRAPH 2027 | https://s2027.siggraph.org/program/technical-papers/ | Jan 21 registration / Jan 28 paper, 22:00 UTC. Jan 29 matching-MD5 uploads are not new submissions. |
| 3DV 2027 | https://3dvconf.github.io/2027/dates/ | Abstract and paper both Aug 28, 2026 23:59 AoE. |
| SIGIR 2027 | https://sigir2027.org/pages/submit-full.html | Jan 14/21, 2027, AoE, date-only evidence. |

Each date passed literal-source checks. Existing 13-series dates were retained. Added classifications were checked separately against the same versions already used: CCF 2026 PDF (public copy) and TH 2019-08-13 PDF. Listed entries include page references; N entries were checked using both acronyms and full names across the complete documents, distinguishing conference entries from journals such as THRI. Prior 13-series classification entries were not rewritten.

CCF PDF: https://dengpingfan.github.io/papers/CCF-Recommend-2026.pdf

TH PDF: https://numbda.cs.tsinghua.edu.cn/~yuwj/TH-CPL.pdf

## Validation and remaining gaps

macOS: 29 Node tests, 12 Python tests, JavaScript syntax validation and static build passed. Isolated Chrome checked domain/subfield intersections, URL restoration, Chinese/English keywords, filtered hero selection, ARR/rolling details, collapsed history, language/theme switching, research search and mobile viewport overflow. No physical mobile or Windows execution was performed.

New-conference acceptance histories and paper indexes remain absent. The 2027 EMNLP fetch failure and unavailable next COLM dates are explicit. Current source collection still requires review before publication; this release does not claim an unattended verification service.
