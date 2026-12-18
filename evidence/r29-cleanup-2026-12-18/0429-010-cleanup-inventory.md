# 0429-010 — Cleanup read-only inventory (v0.4.29 release start)

Card `t-20261017-release-0-4-29-cleanup` / 0429-010. **Read-only inventory first step only.**
No product code changes. No PRs closed, no branches deleted, no releases, no tags, no deployments.
Planning goes directly to main; product files stay with their normal owners.

## Sources (verified SHAs)

- Product `develop` HEAD (ls-remote): `61469b53caee3a3071c50c2b830db9c7ed40c090`
- Product `main` HEAD (ls-remote): `122186edd0d36ca7057b2e0aa729912ef5f0b9e6`
- Plan `main` HEAD (ls-remote): `95da4fb0a22c73ad6e356799444a7f745ce364d9` (merge of #581)
- Census date: 2026-12-18

## A. Open product PRs (mcpdev80/baseharbor, target develop)

| PR | Head branch | State | Owner / claim | Disposition |
| --- | --- | --- | --- | --- |
| #2186 | `lane-0429-027-backup-terminal` | open, mergeable | 0429-027 (active local worker `0429-027-Backup-Terminal-Pilot`, Draft PR) | KEEP — active 0.4.29 writer |
| #2185 | `mcpdev80/0429-016-Policy-Source-Design` | open, mergeable | 0429-016 (design-only, PR under review) | KEEP — active 0.4.29, in review |
| #2019 | `renovate/all-dependencies` | open, mergeable, `renovate/stability-days` PENDING | dependency intake (0429-014 scope) | KEEP — dependency intake, not yet merged |
| #1968 | `MCP-241-0428-331-ambient-os-setenv-test-isolation-audit-and-remediation` | open, NOT mergeable | 0428-331 (previous release) | DEFER — stale 0.4.28 branch, not mergeable; needs owner decision |
| #1818 | `lane-0428-078-cf-fix` | open, NOT mergeable | 0428-078 (previous release) | DEFER — stale 0.4.28 branch, not mergeable; needs owner decision |

Result: 5 open product PRs. 3 active (0.4.29), 2 deferred (stale 0.4.28, not mergeable). No
closings performed — closure needs integration/obsolescence reference per card scope.

## B. Active writers / worktrees (local, baseharbor)

- `lane-0429-027-backup-terminal` @ `/home/marcel/orca/workspaces/baseharbor/0429-027-Backup-Terminal-Pilot` — active 0.4.29 writer (Draft PR #2186). KEEP.
- `mcpdev80/0429-016-Policy-Source-Design` @ `/home/marcel/orca/workspaces/baseharbor/0429-016-Policy-Source-Design` — active 0.4.29 design work (PR #2185). KEEP.
- `fix/0429-035-quickstart-first-shell` @ `/home/marcel/orca/workspaces/baseharbor/tope` — orphaned working branch from the now-completed 0429-035 Quickstart plan-PR flow. No active worker is on it; the branch head `61469b53c` equals `origin/develop` (no real Quickstart commits yet). KEEP (reserved for next legitimate 0429-035 dispatch; not deleted).

## C. Plan repository stale branches (mcpdev80/baseharbor-plan)

111 non-main remote branches; 96 of them are older than the current release cycle
(latest non-main activity 2026-12-06, then 2026-12-02, 2026-12-01, and a large 2026-11-27
cluster of `w*`/`lane-*`/`evidence-*` working branches).

Disposition: DEFER. Deleting incorporated temporary branches is part of the cleanup card but
requires verifying each is incorporated and under the existing artifact-GC retention rules
(`artifact-gc.yml`, 7-day artifact retention). This inventory records the candidates; removal
needs an explicit follow-up decision — not performed here.

## D. Release chain state (v0.4.29)

- `t-20261017-release-0-4-29-cleanup` (0429-010) — queued, no dependencies. This inventory is
  its first read-only step; closure still requires the keep/remove/defer reconciliation.
- `t-20261017-release-0-4-29-updates` (0429-014) — queued, depends on cleanup.
- Remaining 0.4.29 release-chain cards (prepare/qualify/publish/verify) all wait on the chain.

## E. Deferred / excluded (explicit, per card scope)

- Archived Console and Node Connector repositories: excluded from active cleanup and release
  blockers (preserve read-only reports as historical evidence).
- No PR closures, branch deletions, releases, tags or deployments in this inventory.

## Next search point

Verify the two stale 0.4.28 PRs (#1968, #1818) with their owners before any close/defer decision,
and run the artifact-GC retention check against the 96 stale plan branches before any deletion.