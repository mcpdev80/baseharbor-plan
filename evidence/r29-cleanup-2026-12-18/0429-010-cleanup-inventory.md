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

## Follow-up inventory — 2026-12-23 21:00 UTC

Read-only verification; the December 18 census above is historical. No branch or
tag was removed, no product PR was changed, and no release was promoted.

| Repository | Verified main | Verified develop | Open PRs | Remote branches |
| --- | --- | --- | --- | ---: |
| baseharbor | `122186edd0d36ca7057b2e0aa729912ef5f0b9e6` | `ee038a6c8d817b3817823a38571bbebc001d4048` | [#2219](https://github.com/mcpdev80/baseharbor/pull/2219) | 264 |
| baseharbor-demo | `7dc361ec559a3c44a40c40bf85910d4adaa6dfb3` | `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6` | none | 182 |
| baseharbor-plan | `8b492f5de2c35d871b840ce4dbb2f15ef2c96c6c` | not present | [#582](https://github.com/mcpdev80/baseharbor-plan/pull/582) (this inventory) | 215 |

Previously open PRs, independently read back from GitHub:

| PR | State | Disposition |
| --- | --- | --- |
| #2186 | merged at `f74980b5fea1c0c6b55d259a5cc2070873307c1f` | integrated; review branch retention separately |
| #2185 | merged at `994b4a94941765d76ea66014c8b083fa5f5ac0ec` | integrated; review branch retention separately |
| #1968 | merged at `a9c86b99e8def92109eeaa84b496e3e7e5cfcff5` | integrated; review branch retention separately |
| #2019 | closed without merge | preserve unverified unique commits pending dependency-intake disposition |
| #1818 | closed without merge | preserve unverified unique commits pending incorporation or explicit obsolescence evidence |
| #2199, #2198, #2212, #2209 | closed without merge | obsolete helper PRs; no duplicate implementation or CI flow |

The sole open product PR is the existing 0429-031 offboarding increment, head
`f46183f67831bbd1262b450c95a4a791e04553c6`. Preserve its branch and worktree.
Its [Trusted Plan](https://github.com/mcpdev80/baseharbor/actions/runs/51375968692/job/158732919591)
fails. Do not retry the same unchanged check or treat a skipped journey as
approval. Resolve the trusted coverage conflict through the existing reviewed
policy and prove the required genuine WSL2 behavior without weakening checks.
No executing worker was observed on the Orca host during this census.

The release remains active; published roadmap shows 28 of 37 task cards accepted.
The cleanup card is Ready, independent of 031. Remaining release gates are
dependent on real acceptance and the existing release chain. The latest published
product tag is v0.4.28.1. No release state changed.

Remaining cleanup: classify the current remote branch heads against the
authoritative maintained branches and applicable retention requirements before
any removal. Keep active, maintained, immutable, evidence-bearing and otherwise
unverified references. This inventory does not establish that all cleanup
acceptance criteria are met; do not mark the card Done on this evidence alone.

## Branch-by-branch disposition and dependency census — 2026-12-23 22:19 UTC

Read-only GitHub branch/API snapshot with repository histories fetched without
checkout. Compared current branch HEAD against merged PR HEAD and the
verified merge commit's reachability from maintained main/develop. Protected,
maintained, release, evidence and active PR branches were explicitly retained.
Only a temporary named branch with an exact merged receipt older than seven
days was classified a candidate for later removal; no branch was deleted.

| Repository | Branches checked | Exact old merged temporary candidates | Kept (protected, active, recent or unclassified merged) | Deferred (no verified exact merge receipt) |
| --- | ---: | ---: | ---: | ---: |
| baseharbor | 264 | 0 | 5 | 259 |
| baseharbor-demo | 182 | 91 | 59 | 32 |
| baseharbor-plan | 214 | 0 | 1 | 213 |

The PR inventory is bounded to the latest 1,000 records per repository.
An unverified old branch is not evidence of unmerged code or grounds for
deletion. The Demo candidates are still retained until their exact HEAD,
current protection, ownership and evidence retention are checked immediately
before an expressly authorized removal. Keep active #2219 and the release
tracks. Prior four obsolete CI helper PR closures are documented above.
Release housekeeping remains Ready; this is not Done acceptance.

### Independent dependency preparation (0429-014)

At this read BaseHarbor had one open product PR (#2219), no open Renovate PR;
Demo and Plan had no open update PRs. [Dependency Dashboard #889](https://github.com/mcpdev80/baseharbor/issues/889)
(updated 2026-12-23 03:24 UTC) reports a blocked grouped update PR
[#2019](https://github.com/mcpdev80/baseharbor/pull/2019) (closed 2026-12-19)
and a config migration recommendation. No grouped update was recreated.
The dashboard includes patch/minor and major runtime/toolchain updates;
do not implicitly accept a PostgreSQL major upgrade, a new runtime or
CI-toolchain change from a grouped queue. Review actual affected pins,
test requirements and any explicit exclusions before the post-update
baseline is frozen. The updates stage retains its documented cleanup
prerequisite; this census is independent preparation, not release acceptance.

## Authorized Demo branch cleanup — 2026-12-23 22:37 UTC

After explicit owner authorization, all 91 previously classified old merged
temporary Demo branches were rechecked against their exact head SHA,
protection status, current open PRs and reachable merge receipts. Orca listed
only the Demo main worktree and no Demo agent sessions. The exact approved
references were deleted atomically, guarded by their original head SHAs.
GitHub readback confirmed 182 → 91 remote branches, all 91 intended references
absent and no other references missing. No tags, maintained or active branches
were changed. The 59 retained and 32 deferred Demo branches remain untouched.
This closes the authorized deletion step only; no release or card acceptance
is inferred from it.
