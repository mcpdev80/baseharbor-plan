# 0428-346 PO disposition (2026-12-02)

- V2 events 3219, 3221, 3223 and 3224 reviewed. Worker w625 is released; PR #1879 remains OPEN at exact head `692efd1ea8e97acc335f5bdd8ea0c0a71812327a`.
- GitHub PR view confirms the changed paths are `docs/spec/machine-http-v1.md`, `internal/machinehttp/source_transfer_test.go`, and inherited `scripts/pr-gate-coverage.json`.
- Run 46880827912 is terminal failure. Required failures: `PR · Validation · documentation-audit`, `PR · Candidate-added checks`, and `PR Selected Checks`; other passing/skipped checks do not qualify the candidate.
- PO decision: add paired `docs/de/spec/machine-http-v1.md` to the same card and PR. Correct the German mirror so the documentation audit passes while preserving technical literals and the contract 426/401/403 distinctions.
- The coverage catalog file is inherited from 0428-343. Preserve it exactly; it remains shared/reserved to 0428-351 and is not owned by 346. No revert or row edit is authorized here. Do not merge or accept. Wait for 0428-351's trusted-base availability before focused Hosted Go qualification; the documentation audit also must pass at the resulting exact head.
- Cleared stale owner w625 and returned 0428-346 to planned for Flash to dispatch the scoped correction. Existing PR and branch retained.
- Event 3224's other reported owners were not cleared: #1918 remains OPEN; #183 remains OPEN; #1884 remains OPEN; #1894/#1915 and card 0428-271 need separate current evidence of completion and live owner/session checks. Historical Codex owner labels are not enough to overwrite those claims.
