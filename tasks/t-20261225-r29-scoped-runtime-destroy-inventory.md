---
id: t-20261225-r29-scoped-runtime-destroy-inventory
card_number: "0429-070"
card_short_title: "Scoped destroy inventory"
type: bug
areas: [runtime, security, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Make exact application project resource inventory independent of unrelated project churn, preserving authoritative ownership,…"
kanban_title: "0429-070 · Scoped destroy inventory"
priority: high
depends_on: [t-20261226-r29-trusted-compose-resource-family]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2253"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2253", "https://github.com/mcpdev80/baseharbor/actions/runs/51924027987/job/160546017482", "https://github.com/mcpdev80/baseharbor/commit/cf8bcf705a7cb1e46cba3e1b66225d5b6cf40a4f"]
merge_heads: ["mcpdev80/baseharbor#2253@d0093725ca9b87a154bfb5e239fc120ef2592e0b"]
---

- [x] t-20261225-r29-scoped-runtime-destroy-inventory · Scoped destroy inventory #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2253](https://github.com/mcpdev80/baseharbor/pull/2253)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2253), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/51924027987/job/160546017482), [proof 3](https://github.com/mcpdev80/baseharbor/commit/cf8bcf705a7cb1e46cba3e1b66225d5b6cf40a4f)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261226-r29-trusted-compose-resource-family](t-20261226-r29-trusted-compose-resource-family.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2253](https://github.com/mcpdev80/baseharbor/pull/2253)  
**Source:** 
<!-- /generated:links -->

## Goal

Make exact application project resource inventory independent of unrelated project churn, preserving authoritative ownership, complete native discovery and fail-closed destroy/no-op behavior on Docker and rootless Podman.

## Scope and ownership

- Exact initial write paths: `internal/runtime/compose_resources.go` and focused existing `internal/runtime/compose_resources_test.go` or the already existing adjacent runtime command fixture if required for a real regression. Exact Core ac352038a16ea44dbdca061f147801ffcc60d9f3 + Demo d70b0b6d2ab5164e7112a4cda15460fe18e0abc6, native rootless Podman 5.7.0 (trace-off fixture-corrected canonical shared scopes). Actual Podman Demo Connectivity cleanup returned `destroyed:false` for deployment `demo/dev`: `Error: no such container bh-atomic-podman-connectivity-core-shared-keycloak-access`. This container belongs to a sibling Core project, not the application's exact project. `cmd/baha/app_destroy_retry.go:124–126` expects an exact authorized project inventory before confirming destroy no-op; `internal/runtime/compose_resources.go:260–326` `ListOwnedProjectResources` currently lists all host containers/networks/volumes and batch-inspects all names before filtering `firstRuntimeLabel`. A foreign vanishing object can therefore fail the selected application cleanup. Current develop retains this implementation.
- Obtain complete native exact project-scoped inventory before batch inspect: existing Docker and Podman Compose project label keys, exact equality (not string/name prefix), typed union of supported engine filters as applicable, explicit deduplication by verified native identity. Independently validate inspected owner evidence, all requested/returned identities, complete inventory and exact matching labels. Do not silently drop malformed/missing/extra rows, conflicting owner labels, unfamiliar labels, foreign ownership, replacement/identity mismatch, incomplete lists or native permission/transport failures. For exact scoped known identity disappearing between list and inspect, only typed/verified missing-after-list signal may trigger bounded read-only re-sample with current context, fresh complete exact inventory and identity checks; unknown or ambiguous failure remains fail closed. No infinite retries, blanket missing-object ignore, global scan/prune, foreign deletion, force removal or trusting partial/empty output as absence. No changes to product app-noop/Target cleanup authorization, audit/consent or unrelated runtime gates.
- Keep existing efficient batching for scoped resources, no unbounded per-resource network overhead; preserve stable exact result order, other callers and native resource types. One small product card, one PR; no workflow/helper PR, test reset/timeout-only shortcut, or host configuration change. Separate 064 fixture cleanup and 055/056 control-plane work; no shared source ownership overlap.

## Acceptance and required checks

- Existing native runtime unit/command fixture tests remain green; add focused exact label-filter commands both engines, union/dedup/complete inspect and stable sorted project resources, unrelated sibling container disappearing without failure, same-project disappearance with bounded fresh proof, wrong/missing/duplicate/malformed ownership or IDs, conflicting/replacement row, incomplete inspection, unknown/permission failure and context cancel/deadline. Never report no-op/empty when proof absent. Preserve foreign resources and exact same project ownership, no side effects on discovery failure, no broad ignore or auth change.
- **Native acceptance:** full original Demo Connectivity `bash scripts/acceptance.sh connectivity` (calls `tests/connectivity/run.sh`) via existing supported pinned Demo+Core native gate on both Docker and rootless Podman at exact corrected candidate, including genuine connectivity assertions and authenticated cleanup of only the selected app/companion; exact actual destroy result, no-op receipt and absence evidence for selected resources must agree (foreign/sibling protected resources intact). Exercise repeated destroy no-op and scoped disappearance regression under controlled native churn where feasible. Preserve canonical cleanup budget (acceptance.sh:227 900s, hosted job60m); prior local 480s whole-gate +30s termination is diagnostic only and cannot substitute qualification. Verify real named full scenario RUN/PASS and cleanup, no synthetic substitute, omitted cleanup, skipped/aggregate-only claim. Record exact Core/Demo SHAs, engine, execution, gate logs/receipt and clean scoped state. Existing ordinary protected selected CI required.
- Actual QA hosts exclusively leased after prior queues terminal and clean; no competing job, no foreign resource cleanup or arbitrary host changes. Do not conflate distinct local Policy timeout with this defect: its actual destroy completed 45 removed/2 preserved; verify final canonical matrix separately.

**Test binding** — Existing selected CI routes. Four runtime Go paths select package-discovered Go tests, both engine atomic Lifecycle, Connectivity and Data Capabilities, and both native Data Capabilities gates through the trusted family. Real Demo Connectivity with its selected cleanup and `TestCorelessFreshWorkloadRuntimeLifecycle` with `BASEHARBOR_CORELESS_ACCEPTANCE=1` also execute on the exclusive native Docker and rootless Podman runtimes.

## Evidence and dependencies

See [native scoped destroy inventory evidence](../evidence/v0.4.29-scoped-destroy-inventory-2026-12-25.md). Separate product runtime inventory source from 050–069; mandatory 014 dependency before 011 candidate preparation, no artificial dependency or release activation.

- The independent owner-approved trusted CI family correction 0429-073 is a required accepted-develop dependency. Keep the existing #2253 and all original runtime acceptance; reconcile obsolete candidate-owned catalog/minima only after the trusted correction is accepted, without weakening any required gate.

### Accepted on 2026-12-26

- Exact Core head `d0093725ca9b87a154bfb5e239fc120ef2592e0b`, Develop base `296160b3eb526ad87a02e05cc6b1800ccd061b14`, reviewed tree `b7d336f5e165dc58315d15173888fd45662843d2` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. The release coordinator completed the technical self-review under the Owner mandate. [Hosted CI run 51924027987](https://github.com/mcpdev80/baseharbor/actions/runs/51924027987) and its [required check](https://github.com/mcpdev80/baseharbor/actions/runs/51924027987/job/160546017482) succeeded. Trusted Plan selected six atomic runtime jobs and both native Data Capabilities jobs. All completed successfully.
- Both dedicated native lanes held exclusive leases and recorded clean start and final inventory. Verified candidate CLI SHA-256 `a2a168b65fb292b9439284f691c2be96ed58a4b5953800a90bfadbcc53e8d6c8` was identical on both. Runtime image IDs were Docker `sha256:b00b36fa08d7879467929803053de79d4fc0362520f5692303d47898ca6036b0` and Podman `5bc400cfbec2dad090da2718291468df402e141dc7711cc378fbafa5e84e111a`. Both images had the exact Core revision and executable bytes.
- Original Demo `bash scripts/acceptance.sh connectivity` passed on Docker 29.10.1 (09:51:13–09:59:26 CET) and rootless Podman 5.7.0 (09:50:56–10:01:52 CET). Both recorded actual cross-app connectivity and isolation, verified companion destroy and installation `destroyed:true`. Docker recorded 46 removed and one preserved outcome. Podman recorded 45 removed and two preserved outcomes. Both post-gate inventory results contained only the respective baseline networks, with successful cleanup and no failed or skipped teardown results.
- The original activated `TestCorelessFreshWorkloadRuntimeLifecycle` ran and passed on both hosts at the same Core head, including the audited repeated application-destroy no-op. Docker passed in 88.20 seconds and rootless Podman in 68.03 seconds. Both exact scoped runs exited zero with verified cleanup and their leases released. The tests for controlled disappearance and contradictory inventory also passed in the reviewed Go package suite.
- GitHub merged #2253 into protected Develop as `cf8bcf705a7cb1e46cba3e1b66225d5b6cf40a4f`. The verified merge retains the exact reviewed tree and both reviewed parents.
