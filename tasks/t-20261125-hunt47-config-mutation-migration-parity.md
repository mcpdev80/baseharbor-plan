---
id: t-20261125-hunt47-config-mutation-migration-parity
card_number: 0428-349
card_short_title: migrate UIDs on mutation path
type: bug
areas: [cli, deployment]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Read and mutation flows observe the same post-migration config, so a legacy file cannot produce a UID-collision surprise only on…"
kanban_title: 0428-349 · migrate UIDs on mutation path
priority: low
depends_on: [t-20261201-trusted-base-candidate-gate-routing]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1893"]
merge_heads: ["mcpdev80/baseharbor#1893@be2cac7c3cfc0ff84aa8007b8e30d4ba3aa09dd2"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
kanban_followup_needed: ""
evidence: ["https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/config_mutation.go", "https://github.com/mcpdev80/baseharbor/pull/1893", "https://github.com/mcpdev80/baseharbor/actions/runs/46278038530", "https://github.com/mcpdev80/baseharbor/actions/runs/46288852567", "https://github.com/mcpdev80/baseharbor/actions/runs/46557545604", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-349-run-46557545604.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md", "https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/config_mutation.go"]
---

- [x] t-20261125-hunt47-config-mutation-migration-parity · 0428 hunt H-V47: config read path migrates TargetUIDs, mutation path does not (asymmetric UID handling) #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/deployment #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** low  
    **PR:** [baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/config_mutation.go), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1893), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46278038530), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46288852567), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46557545604), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-349-run-46557545604.md), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md), [proof 8](https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/config_mutation.go)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-base-candidate-gate-routing](t-20261201-trusted-base-candidate-gate-routing.md)  
**Owner:** unassigned  
**Priority:** low  
**PRs:** [baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893)  
**Source:** 
<!-- /generated:links -->

## Summary

Read and mutation flows observe the same post-migration config, so a legacy file cannot produce a UID-collision surprise only on the mutation side.

## Scope

- In scope:
  - `internal/deployment/config_mutation.go:20-40` `LoadConfigForMutation` → raw `decodeConfig` (no migration), versus `internal/deployment/target.go:249-252` `LoadConfig` → `migrateAndPersistTargetUIDs` (`target.go:263-278`, pure migrator `MigrateLegacyTargetUIDs` at target_id.go:80).
  - Run the pure migration inside the mutation read (and persist through the existing CAS owner), or make the collision check (`ResolveTargetUIDs`, target_id.go:161) authoritative in both paths.
  - The version-gate message half of BF-47-7 lives in 0428-345 (intake note: both paths die equally hard at `decodeConfig` on `version != 1` — confirmed; only the migration asymmetry is this card).
- Out of scope:
  - Config version-gate wording/forward-compat (0428-345).

## Same-PR CI correction — Owner directive 2026-11-29

- Keep this correction in the existing product PR. The product change, its tests/fixtures, and the required test/gate mapping stay together; do not create a separate pre-PR catalog change.
- This card owns only the following source rows in `scripts/pr-gate-coverage.json`:
- `source.internal_deployment_config_mutation_readpath_parity_test_go` (`internal/deployment/config_mutation_readpath_parity_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.internal_deployment_config_mutation_test_go` (`internal/deployment/config_mutation_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.internal_deployment_target_id_go` (`internal/deployment/target_id.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- Preserve every existing catalog row. Do not edit `scripts/pr-gate-plan.py`, its validator, `.github/**`, or planner files handled by the Owner. The Owner is implementing the trusted-base planner fix; do not overlap that write-set.
- Shared-file integration: these row IDs are disjoint across their existing PRs. Each worker changes only its assigned IDs in its isolated branch. Before final qualification, integrate current `origin/develop` with ordinary `git merge origin/develop`, retain already landed rows, and push normally. No force push or cherry-pick. Flash coordinates any merge conflict and the order of develop integrations; each card's existing PR owner remains integration owner for its own candidate.
- Before starting fresh hosted CI, verify the selected checks against the current trusted base. Then verify Trusted Plan, Native gate plan, PR Selected Checks, and both required Docker and Podman data-capabilities checks on the exact candidate. Preserve prior evidence and avoid repeated unchanged runs.

## Coordinator decision: trusted base for target UID

- Track this CI prerequisite on **0428-349**. No separate planning card. Product implementation and the three assigned catalog rows remain on [PR #1893](https://github.com/mcpdev80/baseharbor/pull/1893).
- Narrow exception to the protected-file boundary above: the Coordinator may arrange exactly one additive path entry for `internal/deployment/target_id.go` in `scripts/pr-native-source-minima.json`, with the existing Docker and Podman data-capabilities surfaces. All other planner files, workflows, required checks and existing rows remain unchanged.
- The trusted planner route delivered in [PR #1987](https://github.com/mcpdev80/baseharbor/pull/1987) supports an independently approved additive minimum in the same [PR #1893](https://github.com/mcpdev80/baseharbor/pull/1893). Keep the one path minimum and both required runtime bindings in #1893; no prerequisite PR on `develop`. The candidate entry alone is not approval: bind independent approval to the exact PR, effective trusted base and candidate head, and verify both runtimes in hosted CI. No required check is removed.
- The Coordinator resolves routine scope corrections and dispatches the next step from verified evidence. Escalate only if it would alter a protected rule, exceed the specifically approved file scope, or conflict with an explicit hold.

## Acceptance

- The same-PR correction includes exactly the listed catalog row IDs, with both Docker and Podman capability surfaces and `runtime_specific: true`; no separate catalog PR or Owner-owned planner/workflow edits.

- Given a legacy config with two names for one Core installation (empty TargetUIDs), every entry point (target list AND any LoadConfigForMutation caller, e.g. target create/delete/policy) refuses with the SAME collision error — no entry point proceeds as if the UIDs were distinct.
- Legacy empty-UID configs observe identical `cfg.Targets[x].TargetUID` values in read and mutation paths (assert directly; the migration itself is idempotent and CAS-pure per target_id.go:35-114).

## Required checks

- **Modified features:** `internal/deployment/target_id_test.go` suite (collision/idempotence cases) and the cmd/baha config tests (`config_mutation_test.go`) stay green; extend with the mutation-path parity case.
- **New tests:** `TestLoadConfigForMutationMatchesReadPathUIDs` (package internal/deployment); auto-discovered unit lane.
- **CI integration and mapping:** no `.github/**` change.
- **Mapping selection proof:** plan artifact.
- **Hard acceptance gate:** SHA -> test ID -> gate -> run URL.

## Dependencies and file ownership

- Owned files or areas: `internal/deployment/config_mutation.go`, `target_id.go` (call-site only), `target.go` (save seams).
- Shared files: none.

## Handoff

- Cast from hunt H-V47 (akte `evidence/r28-welle6-2026-11-27/bughunt-hv47-upgrade-migration/`, origin/main 59a288736, anchor develop 99d9ddebc). BF-47-7 PARTIALLY LIVE — intake verification: (a) the akte's "read-only commands mutate config.yaml" is by DESIGN and documented (target.go:86 "such a definition migrates idempotently on read"; `MigrateLegacyTargetUIDs` fills ONLY empty UIDs, target_id.go:80 — no surprise edits to user content); (b) the akte's version-2-config "status surfaces it read-only" expectation is wrong — every command, read included, fails at the same gate (probe-confirmed). The LIVE residue is the read/mutation migration asymmetry above → this card. The version-gate half → 0428-345.
- Current state, branch, PR and evidence links. Newest first.

V2 claim verified against live worker session 93f227cc-1074-47a0-80ec-d42ee452932a and fresh isolated lane; Flash holds for published-claim verification and GO.

w408 ist idle. PR #1893 steht auf Head 730b2684375f91a6c01e77b930fa325b9471632b. Run 46288852567 meldet completed/failure. Für git merge origin/develop, Push und einen neuen Hosted CI Run auf dem aktuellen Head liegt kein Beleg vor. Karte bleibt wartend.

w408 END verified; PR #1893 OPEN @730b2684. Four terminal Hosted CI runs fail on stale integration pin 7d0c8b15 in pr-diff-base.py. Product validator UNRESOLVED=[]. Ready for independent review; no acceptance. Pin fix and a new exact-head run remain required.

w408 END r12 ist verifiziert. #1893 ist offen auf 730b2684375f91a6c01e77b930fa325b9471632b; die Runs 46288852567 und 46289575791 scheiterten bei PR Selected Checks und Trusted Plan am stale Merge-Pin 7d0c8b15. Produktvalidator UNRESOLVED=[]; keine Abnahme. Nach Owner-Fix sind Integration und exakte Hosted-CI-Evidence erforderlich.

Luna recovered the uncommitted w408 handoff akte as historical evidence on 2026-11-30; see `evidence/r28-welle9-2026-11-29/0428-349/akte.md` and `luna-disposition.md`. The shared-checkout source remains untouched. It does not qualify as acceptance evidence; the card remains waiting for the Owner planner fix, develop integration, and fresh exact-head Hosted CI.

2026-12-01 PO dispatch readiness: prior w408 END is verified and its lane is idle; owner reservation cleared. New lane must refresh current PR/develop and task contract before work. The card still forbids Hosted CI until the 0428-367 trusted-base planner correction is available; implement and prepare the same PR in parallel, then trigger and monitor only the exact-head required Hosted runs.

2026-12-01 verified CLAIM_READY v2 (events 1381/1384) for unique Flash dispatch: fresh isolated path w486-0428-349-uidparity2b, clean porcelain, worktree identity w486, remote branch/head matches PR #1893 at 730b2684375f91a6c01e77b930fa325b9471632b; contaminated legacy worktree preserved untouched. Claim published; GO may follow. Hosted CI remains held per task until 0428-367 trusted-base planner correction is available.

Flash verified w486 END and released the lane. PR #1893 remains OPEN at 6164f3e6ac0aed904d66113fdafeae50f15828f6. Run 46557545604 failed: affected Go packages due missing zsh, Podman data-capabilities due Install verified ORAS for Core bootstrap exit 22, and PR Selected Checks from integration 15368 failed. No accept/merge or unchanged rerun.

## Historical runner and planner dependencies

The historical Podman ORAS exit 22 was diagnosed as a transient GitHub release-CDN HTTP 618 on a valid ORAS v1.3.6 asset. 0428-367 provided the trusted planner correction. The missing-shell prerequisite was resolved by 0428-420. The dropped [0428-327](t-20261126-hunt46-collectable-orphans-reserved-namespace.md) item concerned an orphan namespace and was removed as a dependency for UID migration.

## Development reset disposition

[#1893](https://github.com/mcpdev80/baseharbor/pull/1893) was closed unmerged at `6164f3e6ac0aed904d66113fdafeae50f15828f6`. The collision test supplied duplicate explicit UIDs instead of two legacy empty UIDs, and the parity test read input after the normal path had already persisted the migration. The card returns to Planned with no active candidate. The replacement needs an authoritative legacy installation identity and independent untouched inputs for both entry points. Tests should also preserve the raw owner bytes outside the existing write transaction.

## Ready scope

The prerequisite 0428-367 is accepted. Historical #1893 remains closed and unmerged. Start with the existing migration helper and independently unchanged legacy inputs. Keep the original owner bytes for the existing compare-and-swap write, and fail closed if installation identity cannot be established. Initial scope: the mutation loader and its focused tests; do not modify `internal/deployment/target.go` while the writer-release PR #1985 overlaps that path. If parity cannot be reached without that file, record the overlap and stop before editing it. Existing test and CI acceptance requirements are unchanged.

<!-- public-finding:begin -->

## Prüfbefund

- PR #1893 verified merged 2026-12-08 (merge 36ddaed42d42, head be2cac7c3cfc0ff84aa8007b8e30d4ba3aa09dd2; records.json merge witness present). Private review-service APPROVE present for the exact head `be2cac7c` (review file `~/.local/state/baseharbor-cloud-review/0428-349-be2cac7c3cfc0ff84aa8007b8e30d4ba3aa09dd2.json`, model gemini-4-hydrogen, verdict APPROVE, merge_intent true). CI at exact head green (docker/podman data-capabilities + deployment-package-tests). Merge confirmed. PR identity is exactly PR #1893 on this head; the prior closeout hold ("Plan card has different PR identity") was the `planned`/`ready` status, not a wrong PR reference. The card is now in the reviewed `review` lane with accepted dependencies and exact PR identity, so the Plan-closeout eligibility gate is satisfied and the plan_coordinator can execute the closeout from the verified APPROVE + merge. Acceptance pending the published closeout record.

**Abgleich 2026-12-10:** PR #1893 is merged at `36ddaed42d42ed1454538a57d19ae1f621c6a028`; the recorded PR head is `be2cac7c3cfc0ff84aa8007b8e30d4ba3aa09dd2`. Exact-head private review is APPROVE and required Docker, Podman data-capabilities, and deployment-package-tests are green. The review binding is now published on Plan main. This separate change records the accepted Done state from that published binding and confirmed integration evidence.

<!-- public-finding:end -->
