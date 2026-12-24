---
id: t-20261224-r29-podman-loki-alloy-provision
card_number: "0429-057"
card_short_title: "Podman Loki/Alloy provision"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Identify and correct the native Podman Loki/Alloy managed-provider startup failure before readiness/log ingestion, while…"
kanban_title: "0429-057 · Podman Loki/Alloy provision"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2238"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2238"]
merge_heads: ["mcpdev80/baseharbor#2238@2d382cbdfe4fe3b9ffcf372866fac92340ee9df5"]
---

- [x] t-20261224-r29-podman-loki-alloy-provision · Podman Loki/Alloy provision #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2238](https://github.com/mcpdev80/baseharbor/pull/2238)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2238)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2238](https://github.com/mcpdev80/baseharbor/pull/2238)  
**Source:** 
<!-- /generated:links -->


## Goal

Identify and correct the native Podman Loki/Alloy managed-provider startup failure before readiness/log ingestion, while preserving provisioning, security, cleanup and native workload ingestion contracts. The observed provisioning timeout alone does not establish a deterministic product root cause.

## Scope and ownership

- Start from exact observed Core [ac352038](https://github.com/mcpdev80/baseharbor/commit/ac352038a16ea44dbdca061f147801ffcc60d9f3) and retest current develop. Existing [Loki integration test](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/logs/loki_integration_test.go#L53-L74) uses provision context 90 s inside 3 min overall. [runtimeLokiRealization.Apply](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/logs/realization.go#L121-L155) fails at runtime.UpProject before waitLokiReady; Loki/access containers reported running, Alloy not created. Distinguish project render/config validation, image pull/cache, Quadlet dependencies/ordered startup, unit creation/start transaction, runtime latency/cancellation, and actual service readiness.
- Initial permitted write paths: internal/logs/realization.go, internal/logs/loki_integration_test.go, internal/logs/loki_test.go; if reproduced failing phase establishes ownership, existing internal/logs/render.go and existing focused render/consumer tests. Establish exact final paths before implementation, use existing trusted registered files/tests. If cause is common lower-level Podman runtime path (052 may own workload-specific adapter files), send exact reproducer and ownership proposal to Architect before any edits outside this set. No blanket provider change or duplicate fix.
- No changes to unrelated OpenBao recovery, 055 fixture teardown, auth/access issuer policy, secrets, TLS, log data isolation, resource ownership, provider defaults, image pins, workflow files, Go version, or broad retry budgets. No skipping Alloy, returning ready before it exists or before Loki actually accepts workload logs, blind timeout increases, arbitrary sleep, or helper PR. A finite targeted timeout correction allowed only if evidence shows the exact supported operation legitimately exceeds its current phase budget and cancellation/error behavior remains bounded.

## Acceptance and required checks

- Reproduce or bracket observed rootless Podman 5.7.0 provisioning failure on fresh isolated fixture with exact source/image identity. Collect sanitized phase timestamps, generated unit/dependency and runtime transaction state, available remaining context and actual engine completion, before scoped teardown. Compare Docker and Podman with same inputs and measured host I/O, idle and representative supported contention. If a current baseline passes, repeat a bounded equivalent reproduction and retain actual results; do not assert root cause from a deadline alone.
- Add focused ordinary Go regressions in existing files for exact failed phase, successful convergence, genuine unavailable/start failure and prompt bounded cancellation; preserve meaningful error causality and ensure no foreign resource or security boundary weakened. Demonstrate Loki/access/Alloy real started state and existing readiness, workload log ingestion through intended pipeline, scoped teardown and preservation of foreign/external resources. No fake running/healthy from partial project state.
- **Test binding:** contract — preserve existing Go tests and exact trusted internal/logs/* impact mapping in [pre-release-runtime-impact.json:423–430](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/scripts/pre-release-runtime-impact.json#L423-L430). Exact existing gates atomic/podman/loki-runtime and atomic/docker/loki-runtime invoke BASEHARBOR_LOGS_INTEGRATION=1 and TestManagedLokiIngestsRealComposeWorkloadLogs via [pre-release-runtime-suite.yml:677–680](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/pre-release-runtime-suite.yml#L677-L680). Require actual RUN/PASS from both real supported engines on exact candidate, existing applicable trusted source/unit/native checks. Prove actual selected route rather than assume catalog presence is execution. If normal PR selector omits required existing gate, obtain exact-head evidence through that existing authorized targeted route or report concrete coverage defect to Architect; no separate helper PR, gate weakening or broad unrelated suite.
- Original failed Podman provisioning/ingestion must actually pass with demonstrated correction and Docker must not regress. Retain source SHA → test → selected check/gate → trigger → actual outcome, with sanitized diagnostics if genuine failure remains. Skipped/absent tests never PASS.

## Evidence and dependencies

See [native provider deadline evidence](../evidence/v0.4.29-native-provider-deadlines-2026-12-24.md). Initial Loki source ownership disjoint from 056 OpenBao and 055/045/050–054; no artificial dependency. Use separately authorized exclusive disposable-host lease or existing lease schedule, never overlap broader QA or remove another fixture's resources. If evidence later proves a shared 052 lower-level source seam, coordinate exact ownership and add only justified dependency; unrelated investigation remains parallel. 014 release coordination requires accepted result; no back-edge. One owning product PR and ordinary protected review/merge.
