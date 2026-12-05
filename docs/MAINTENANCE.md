# Reviewed update contract

The collector emits page IDs, HTTPS URLs, normalized text and hashes, plus independent fetch outcomes. Fetching alone cannot prove dates. A reviewed candidate contains:

```json
{"baseRevision":0,"series":[{"id":"cvpr","pages":[{"id":"1","url":"https://cvpr.thecvf.com/Conferences/2027/CallForPapers","text":"Actual official source text"}],"editions":[]}]}
```

Edition entries use the schema v2 fields and `proofs: [{"field":"edition|rules|abstract|paper|timezone","source":"1","quote":"literal source excerpt"}]`. Rules and both dates require corresponding evidence; precision cannot exceed the source. `pipeline.apply` uses the shared evidence rules before merging. Its output is a review candidate, not an automatic publication. Keep candidate evidence with the change review, and never invent text to make validation pass.

Classification changes require separately checking the cited directory and page. Do not accept new grades from date collectors. Index refreshes must preserve prior papers after fetch errors. Pages only serves public files; source evidence review artifacts expire after 30 days, so long-term approved evidence belongs in edition sourceProofs and Git history.


## DeepSeek-backed scheduled checks

`update.yml` reads `DEEPSEEK_API_KEY` only from GitHub Actions Secrets. Optional Actions
variables `DEEPSEEK_BASE_URL` and `DEEPSEEK_MODEL` default to the official HTTPS endpoint
and `deepseek-flash`. No model credential is shipped to Pages or stored in artifacts.
The client keeps TLS verification enabled, rejects redirects, caps calls and tokens,
and never prints provider response bodies on errors. No unbounded retries occur. Invalid date extraction receives at most one evidence-only
repair request, charged against the same per-run budget.

Schedules (UTC; Beijing time in parentheses):
- Daily date checks at 02:17 (10:17).
- Extra checks for conferences within seven days of a deadline at 08:17, 14:17, 20:17
  (16:17, 22:17, 04:17). Combined with the daily check this is every six hours.
- Official new-edition link discovery and accepted-index change checks every Sunday
  at 03:37 (11:37). Only allowlisted official links are suggested; new domains require review.
- Acceptance statistics checked on the first day of each month at 04:47 (12:47),
  with theme-index checks included. Newly announced statistics can also be checked
  manually using the monthly workflow mode for one conference.

Initial publication policy: source- and schema-validated facts identical to previously
verified dates can refresh their audit timestamps. New editions, changed dates, changed
submission rules, acceptance counts and research themes are review candidates, retained
as Actions artifacts for 30 days. Review artifacts must be inspected and approved changes
committed before they become public facts. No CCF/TH classifications are model-writable.
Do not describe automatic checks as human verification. Original curator notes and last
manual-check date remain available. Fetch/model failures retain published facts.

`data/automation-status.json` exposes selected-run coverage, actual model usage and the
Actions run URL. `lastAttemptAt` is not the last successful check. Catalogue revision
changes only when a proven edition is reconfirmed. Monthly/weekly candidates are not
claimed as published updates. PDFs and unsupported indexes remain for manual review.

The extractor sees bounded page text and must provide literal quotations. This is a
conservative validation gate, not proof that a model cannot misinterpret a webpage.
Cached successful extractions are reused for unchanged pages; failed extraction is retried
on later runs. Monthly work deferred by the budget is retained in the cache and resumed
by subsequent daily checks, without marking it complete. Date runs (daily/near/weekly) allow 48 calls and a conservative 2,000,000-token reservation;
monthly statistics runs allow 12 calls / 240,000 reserved tokens; two-conference trial
rounds allow 4 calls / 240,000 reserved tokens;
the connectivity probe has its own 2,000-token cap. These are execution limits, not a
monthly currency budget. Search/tool charges are not enabled by this implementation.

### Five-minute trial

A push changing `config/automation-trial.json` starts a trial only before its expiry.
Its default mode checks CoRL and CVPR twice, waiting 300 seconds after the first check. Round two forces
fresh inference; it cannot masquerade as a cached model call. A config mode of `check` runs a single CoRL/CVPR post-fix check. There is no permanent
five-minute cron. A manual `trial` run has the same two-round bound. Normal schedules
continue thereafter. Missing/invalid credentials fail the connectivity step before
published data is modified. Trial evidence is saved as round-1.json / round-2.json.

Actions commits use `GITHUB_TOKEN`, whose pushes do not start another push workflow.
Therefore this workflow explicitly builds/deploys the committed revision in a dependent
publish job. Normal human code pushes still use pages.yml. Both share the Pages deployment
concurrency group; failed pushes never deploy uncommitted candidate data.


### Actual usage and the next full-query cost

`data/automation-costs.json` records each run's actual API-reported input, output and
cache-hit tokens, plus the separately recorded connectivity probe. `nextFullQuery`
retains the next daily run requesting all catalogue conferences, with scope and incomplete
checks; a partial/budget-limited attempt must not be described as a complete successful
verification. Individual five-minute trial rounds remain separately identifiable.
Estimates use the DeepSeek official CNY price table checked on 2026-12-05, reporting a
peak/off-peak range. Missing cache breakdown widens the range; missing usage is flagged.
This is not an account invoice or balance read. The model name/provider and pricing date
are stored so a model switch or future price change cannot silently reuse a false price.
Update the versioned price table after checking official prices. Failed requests without
usage are excluded and make the estimate incomplete. No automatic exchange-rate guesses.


### Explicit full scan

A short-lived config mode `full` runs one fresh daily-scope scan of every registered
conference, bypassing extraction cache. It has a separate 48-call / 2,000,000 reserved
UTF-8-byte-token budget, allowing one extraction and at most one repair per conference.
Regular date-check budgets now use the same full-coverage ceiling, while reusing valid
unchanged-source extraction caches. Monthly research budgets remain smaller and resume
on later daily runs after dates have been processed. This test covers submission dates/rules;
monthly statistics work is not mixed into its measured cost. Coverage reports separate
attempted conferences, reconfirmed facts, review candidates, source/extraction failures
and budget deferrals. Finishing a job never means every date was verified.


## Release to iPPLab

The active scheduler is `.github/workflows/update.yml`; `.github/workflows/sources.yml`
is a manual-only collector. Scheduled checks can be paused by setting the Actions variable
`AUTO_UPDATE_ENABLED=false`. Manual checks remain available. One-time push trials are
explicitly disabled in `config/automation-trial.json`; normal schedules do not consult that
switch. Actions cron is UTC, runs on the default branch, and can be delayed by GitHub.

Recommended destination: `iPPLab/embodied-ai-conferences`, with Pages URL
`https://ipplab.github.io/embodied-ai-conferences/`. Transfer the existing public repository
to preserve Git history, workflow configuration, and repository Secrets. GitHub documents
that Secrets stay associated with a transferred repository; they cannot be read back by
this agent. See https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository .

Transfer requires admin access to the personal repository and permission to create a
repository in iPPLab. The GitHub connector cannot transfer/create repositories or change
Pages settings. After transfer:
1. Check the GitHub App has access to the transferred repository under iPPLab.
2. Verify Actions is enabled, `DEEPSEEK_API_KEY` remains configured, and Pages Source is
   GitHub Actions. Organization policies may restrict runners/actions or require approval.
3. Run Publish conference schedule, then a manual two-conference check before resuming
   normal schedules if the organization disabled them during transfer.
4. Verify the new homepage, bilingual details, JSON endpoints, developer links and cost
   history. The footer repository link follows the GitHub Pages hostname automatically.
5. Update README and local remotes to the verified new address. Git repository URLs
   redirect after transfer, but GitHub Pages URLs do not; update any PaperPilot feed URL
   only as a separately authorized PaperPilot change.

Current quality boundary: the first full scan attempted 24/24 conferences; four dates
were reconfirmed, three results require review, and 17 did not pass evidence validation.
Automated extraction must not be advertised as fully verified. Public dates remain
source-backed curator data with conservative automatic reconfirmation, plus review artifacts.
