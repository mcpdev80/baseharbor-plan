---
id: t-20261206-trusted-volume-inventory-ci-catalog
card_number: "0428-428"
card_short_title: "inventory gate mapping"
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Make the trusted PR catalog resolve changes to internal/runtime/repositoryvolumeinventory.go to the existing Docker and Podman…
kanban_title: 0428-428 · inventory gate mapping
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1974, mcpdev80/baseharbor#1979]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1974@5763fc54a42bd96c4c16b27d5b2dcde9b3940b77", "mcpdev80/baseharbor#1979@3c24ab12e6e87d415b4c3bc5973bbcdd61428dca"]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1974", "https://github.com/mcpdev80/baseharbor/pull/1979", "https://github.com/mcpdev80/baseharbor/actions/runs/47763602760", "https://github.com/mcpdev80/baseharbor/actions/runs/47791318301", "https://github.com/mcpdev80/baseharbor/actions/runs/47791508629"]
---

- [x] t-20261206-trusted-volume-inventory-ci-catalog · CI: trust volume inventory for both capability gates #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1974](https://github.com/mcpdev80/baseharbor/pull/1974), [baseharbor#1979](https://github.com/mcpdev80/baseharbor/pull/1979)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1974), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1979), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47763602760), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47791318301), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47791508629)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261126-hunt46-recovery-backup-volume-heuristic](t-20261126-hunt46-recovery-backup-volume-heuristic.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1974](https://github.com/mcpdev80/baseharbor/pull/1974), [baseharbor#1979](https://github.com/mcpdev80/baseharbor/pull/1979)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the trusted PR catalog resolve changes to `internal/runtime/repository_volume_inventory.go` to the existing Docker and Podman data-capability gates. Keep this catalog change separate from the recovery/backup product change so a candidate cannot establish trust for its own source mapping.

The missing trusted minimum was reported by [PR #1970](https://github.com/mcpdev80/baseharbor/pull/1970) and its [Trusted Plan run](https://github.com/mcpdev80/baseharbor/actions/runs/47702833149). Those links are diagnosis context; this task does not authorize edits to that PR.

## Scope

- In scope, and the complete write set:
  - `scripts/pr-gate-coverage.json`: add the source component for `internal/runtime/repository_volume_inventory.go` with exactly `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`.
  - `scripts/pr-native-source-minima.json`: require that same source path and those same two existing surfaces in the owner-managed trusted minimum.
- Out of scope: every other path. Any additional file, especially `.github/workflows/ci.yml`, requires its own expressly documented PO disposition before modification.
- Do not change product behavior, add or weaken gates, or use an exact-tree exception for the mixed product/catalog PR #1970. Owner approval, if needed to trust the catalog candidate, applies only to its reviewed exact tree.

## Acceptance

- The candidate diff contains exactly the two catalog files above and no other paths.
- Both catalog entries name the exact inventory source and both existing surfaces; no gate is removed, replaced, or weakened.
- The owner-reviewed exact candidate passes its applicable trusted planning checks, and `PR Selected Checks` passes on that same head. Missing, skipped, or failing applicable checks block integration.
- Planner evidence for a change to `internal/runtime/repository_volume_inventory.go` resolves both existing Docker and Podman data-capability gates. After integration to `develop`, verify the trusted rows are present at the recorded base SHA.
- Keep 0428-329 Planned until its separate three-file product candidate is based on the integrated catalog and proves its own checks, including actual Docker and rootless Podman runs. This catalog task does not claim product acceptance or runtime qualification.

## Required checks

- **Test binding (normal, auto-discovered):** the existing `pr-planner-tests` route owns the catalog regressions. Changed `scripts/pr-*` inputs select `scripts/test_pr_gate_plan.py`, `scripts/test_pr_gate_coverage.py`, `scripts/test_pr_ci_fallback.py`, and `scripts/test_pre_release_runtime_reuse.py`; this task adds no test or check definition.
- Run `scripts/ci-fast-check.sh` before publishing the candidate.
- On the exact reviewed catalog tree, run `PR · Trusted Plan`, `PR Selected Checks`, and every other required check selected for these changed paths by current `develop` policy. Do not trigger an unrelated full matrix or suppress an applicable check.
- Preserve the selector output for `internal/runtime/repository_volume_inventory.go` showing both existing gate IDs. The catalog-only candidate does not change Go source, so do not claim native runtime execution from it. The later 0428-329 source candidate must execute both mapped native data-capability gates and its affected Go tests on one exact head.

## Dependencies and scope

- Product prerequisite: [0428-329 · tighten recovery/backup match](t-20261126-hunt46-recovery-backup-volume-heuristic.md) depends on this catalog task; its product write set remains `cmd/baha/app_destroy_volumes_recovery_backup_test.go`, `internal/runtime/repository_volume_inventory.go`, and `internal/runtime/repository_volume_inventory_test.go`.
- Trust boundary: the PR candidate cannot make its own source mapping trusted. Integrate the reviewed catalog-only tree through the existing owner-controlled process; do not broaden that trust to a mixed product candidate.
- Any workflow-path guard or other policy change requires a separate PO disposition before work begins.

## Public status history and evidence

- 2026-12-06: Created as the separate catalog prerequisite for 0428-329. Implementation, exact-tree review, required checks, and integration remain outstanding.
- 2026-12-07: The original two-file catalog change was integrated in PR #1974. The selector still excluded the Podman sibling until the one-file follow-up in PR #1979. The union of the changes introduced by these two PRs is limited to the two catalog files listed in this task; the incremental follow-up diff contains only `scripts/pr-gate-coverage.json`. An unrelated product change was also integrated to `develop` between the two PRs. Review and acceptance must consider the exact heads and checks of both PRs.
- 2026-12-07: Both reviewed catalog PRs are merged to `develop`: #1974 at `4991aa6bb257d5b0f8e7f3b0fa7f66540a74f87f`, and #1979 at `fb9a6f0d643fe87a14ff9f72d605eea2bb06a205`. At the latter integrated tree the inventory source resolves the existing Docker and Podman data-capability gates and corresponding native checks. Both PRs passed their applicable exact-head checks. The follow-up was independently reviewed by review worker using the existing shared GitHub account; this does not represent a second-account GitHub approval. This task does not assert runtime qualification for the separate product change.
