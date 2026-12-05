# Reviewed update contract

The collector emits page IDs, HTTPS URLs, normalized text and hashes, plus independent fetch outcomes. Fetching alone cannot prove dates. A reviewed candidate contains:

```json
{"baseRevision":0,"series":[{"id":"cvpr","pages":[{"id":"1","url":"https://cvpr.thecvf.com/Conferences/2027/CallForPapers","text":"Actual official source text"}],"editions":[]}]}
```

Edition entries use the schema v2 fields and `proofs: [{"field":"edition|rules|abstract|paper|timezone","source":"1","quote":"literal source excerpt"}]`. Rules and both dates require corresponding evidence; precision cannot exceed the source. `pipeline.apply` uses the shared evidence rules before merging. Its output is a review candidate, not an automatic publication. Keep candidate evidence with the change review, and never invent text to make validation pass.

Classification changes require separately checking the cited directory and page. Do not accept new grades from date collectors. Index refreshes must preserve prior papers after fetch errors. Pages only serves public files; source evidence review artifacts expire after 30 days, so long-term approved evidence belongs in edition sourceProofs and Git history.
