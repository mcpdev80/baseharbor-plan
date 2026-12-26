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
kanban_status: active
kanban_lane: active
kanban_summary: "Make exact application project resource inventory independent of unrelated project churn, preserving authoritative ownership,…"
kanban_title: "0429-070 · Scoped destroy inventory"
priority: high
depends_on: [t-20261226-r29-trusted-compose-resource-family]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2253"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261225-r29-scoped-runtime-destroy-inventory · Scoped destroy inventory #task #release/v0-4-29 #status/active #view/active #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2253](https://github.com/mcpdev80/baseharbor/pull/2253)  
    **Needs:** [t-20261226-r29-trusted-compose-resource-family](t-20261226-r29-trusted-compose-resource-family.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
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

## Evidence and dependencies

See [native scoped destroy inventory evidence](../evidence/v0.4.29-scoped-destroy-inventory-2026-12-25.md). Separate product runtime inventory source from 050–069; mandatory 014 dependency before 011 candidate preparation, no artificial dependency or release activation.

- The independent owner-approved trusted CI family correction 0429-073 is a required accepted-develop dependency. Keep the existing #2253 and all original runtime acceptance; reconcile obsolete candidate-owned catalog/minima only after the trusted correction is accepted, without weakening any required gate.
