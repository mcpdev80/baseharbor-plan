# 0428-002 branch/PR/CI inventory (read-only)

**Lane / scope:** 0428-002 release-cleanup inventory subtask — bounded, read-only.
**Measured:** 2026-12-11 UTC, live `gh api` + `git ls-remote` against GitHub.
**Method:** every branch head via `git ls-remote --heads`, open PRs via `gh pr list --state open`, CI via `gh api .../pulls/<n>` mergeable_state, last commit date via `gh api .../commits/<sha>`.
**Rule:** no push, no PR/issue/branch/CI edit, no cleanup decision, no card/release change. Owner/claim/incorporation-uncertain refs go in Check/Later.

---

## 1. Baseheads (live)

| repo | ref | SHA | source |
|---|---|---|---|
| baseharbor | main | cddc81b34fe13d8befdde4c487b365a0309ba428 | `git ls-remote`, 2026-12-11 |
| baseharbor | develop | b5c6d05663071ff0b00d053d6fa5e98e801ca1dd | `git ls-remote`, 2026-12-11 |
| baseharbor | release/v0.4.26 | 212ae90e22e6ea2eeeaa84f35189b307b1ce32bc | `gh api`, protected |
| baseharbor-demo | main | 2618b3962330509add5bf265522995da2a9034ce | `git ls-remote`, 2026-12-11 |
| baseharbor-demo | develop | 1424693feab626a2f9ad813a90054e5014558bbd | `git ls-remote`, 2026-12-11 |
| baseharbor-plan | main | 76537518f384a475b68d0c141c31608b5a448afb | `gh api`, 2026-12-11 |

Counts: baseharbor 268 heads, demo 163 heads, plan 126 heads.

---

## 2. Keep list (protected + active open PR heads)

**baseharbor — 11 Keep**

| ref | SHA(12) | type | open PR # | CI / mergeable_state | last commit |
|---|---|---|---|---|---|
| main | cddc81b3 | protected | — | — | 2026-12-11 |
| develop | b5c6d056 | protected | — | — | 2026-12-11 |
| release/v0.4.26 | 212ae90e | protected | — | — | immutable release track |
| mcpdev80/worker-0428-066 | 207685a88c21 | PR head | #1999 | behind, open | 2026-12-11 |
| fix/0428-423-trusted-planner-identity-pair | cc953f565aba | PR head | #1978 | dirty, open | — |
| MCP-244-0428-423-checkout-…-anwendungen-binden | 9234990c0b25 | PR head | #1969 (draft) | dirty, open | — |
| MCP-241-0428-331-ambient-os-setenv-…-audit | 13721b5f06d2 | PR head | #1968 | dirty, open | — |
| MCP-35-0428-288-preserve-compose-service-ids-… | 57f0f3f02655 | PR head | #1963 | behind, open | — |
| lane-0428-289-provider-discovery-providers-2 | 3acbd1a12aac | PR head | #1880 | behind, open | 2026-12-02 |
| w279-0428-078-pr1650-reissue | 3c959bc73480 | PR head | #1855 | behind, open | 2026-12-02 |
| lane-0428-078-cf-fix | 20fc1cb7d496 | PR head | #1818 | dirty, open | 2026-12-04 |

All 8 baseharbor open PRs declare base `develop` (current default develop = b5c6d056). CI aggregate status on heads is not surfaced via this API surface (`pulls/<n>/head` returns 404; per-PR statuses empty/pending), so CI lane state is **unresolved from this repo** — no green/failure can be asserted here.

**baseharbor-demo — 2 Keep** (develop + main, only protected refs). No open PRs.

**baseharbor-plan — 2 Keep** (protected main `76537518` + open PR #334 `plan/0428-431-review-evidence` @ 4b7b19f7b11e, base main, mergeable behind).

---

## 3. Check / Later list (non-protected, no open PR)

Candidate counts (non-protected, no active open PR, live):
- baseharbor: 257
- baseharbor-demo: 161
- baseharbor-plan: 124

These are **not** deletion decisions. Per task scope they all go in Check/Later because owner/incorporation/claim is not established from this inventory alone. Representative buckets (full data in §5):

- **baseharbor `codex/…`, `work/…`, `lane-0428-…`, `w###-…`, `fix/…`** (257): mostly worktree/labelling branches from the 0427-0428 wave. Recency spans 2026-09-24 → 2026-12-11.
- **baseharbor-demo `codex/…`, `lane-0428-…`, `w###-…`, `ci/…`** (161): recent activity on develop (latest commit 2026-12-04); many demo branches last touched 2026-09→2026-11.
- **baseharbor-plan `w###-…`, `codex-review/…`, `hop-…`, `lane/w267-…`** (124): plan worktree branches; 18 dated 2026-11-27, recent 2026-12-10.

No branch in §3 was marked for deletion. Unclear branches are held for Check/Later.

---

## 4. Prior evidence carried forward / refreshed

- **baseharbor inventory (main cddc81b3 / develop b5c6d056)**: 9 open PR heads / 267 non-protected branches was a prior snapshot. **Refreshed:** currently **8 open PR heads** and **267 non-protected heads** (268 total − main). Counts reconcile to the current live state.
- **demo inventory (main 2618b39 / develop 1424693 / merge-base f23b6e0)**: carried forward **verified** — `compare develop…main` = `ahead_by:10, behind_by:55, merge_base_commit:f23b6e09be34, 10 main-only commits` (matches "10 main-only commits must be integrated before later branch disposition"). 161 non-protected heads; 93/3/67 split and the internal decision-reference wording are prior phrasing and **not** re-derived here. No integration/deletion authorized.
- **plan inventory (was c141746, superseded by eba87e8d after merged PR #338)**: **refreshed** — plan main has since moved. `eba87e8d53a3` is now 6 commits behind current main `76537518f384` (ahead_by:6, behind_by:0, base eba87e8d). Current plan main = `76537518` (merge #341, 2026-12-11). PR #334 (`plan/0428-431-review-evidence`) is still OPEN, base main, mergeable behind.

---

## 5. Full branch data (ref → SHA(12) → last-commit-date → author)

See the raw date/author capture files in this evidence directory (generated at measurement time):

- `baseharbor-dates.txt` (257 rows)
- `baseharbor-demo-dates.txt` (161 rows)
- `baseharbor-plan-dates.txt` (124 rows)
- `bh-heads.txt`, `demo-heads.txt`, `plan-heads.txt` (raw `git ls-remote`)
- `bh-open.json` (8 baseharbor open PRs), `demo-open.json` (0), `plan-open.json` (1)
- `plan-main-history.txt` (eba87e8d → 76537518)
- `demo-compare.txt` (develop…main = ahead 10 / behind 55 / merge-base f23b6e0)

> Note: CI per-PR status for baseharbor could not be asserted through the available API surface (returns empty/pending). PR mergeable_state values above are the only CI-adjacent signal captured.

---

## 6. Scope confirmation

No push, no PR/issue/branch/CI edit, no release or card change, no cleanup decision made. This report is a read-only inventory of the exact sources at 2026-12-11. The overall 0428-002 card status and the 0427-010 dependency were not changed.
