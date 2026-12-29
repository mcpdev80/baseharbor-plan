---
id: t-20261224-r30-prometheus-native-tls
card_number: "0430-014"
card_short_title: "Prometheus native TLS boundary"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Simplify redundant Prometheus access TLS proxy only with equivalent authentication, query endpoints and topology."
kanban_title: 0430-014 · Prometheus native TLS boundary
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2290"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2290", "https://github.com/mcpdev80/baseharbor/actions/runs/52581932841", "https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162709193830", "https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162709193734"]
merge_heads: ["mcpdev80/baseharbor#2290@4995388979e0db3d075105aa1f19d67a5c226936"]
---

- [x] t-20261224-r30-prometheus-native-tls · Prometheus native TLS boundary #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2290](https://github.com/mcpdev80/baseharbor/pull/2290)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2290), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162709193830), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162709193734)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261229-r31-prometheus-scrape-peer-isolation](t-20261229-r31-prometheus-scrape-peer-isolation.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2290](https://github.com/mcpdev80/baseharbor/pull/2290)  
**Source:** 
<!-- /generated:links -->

## Goal

Simplify redundant Prometheus access TLS proxy only with equivalent authentication, query endpoints and topology.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/metrics/prometheus_files.go, Prometheus-specific realization/projection/test files; do not edit shared HTTP renderer, Perses datasource/provider generic logic, Loki, Tempo or OTLP.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Native verified TLS and same consumer scrape/query URL, CA/SAN and rotation; unauthenticated or wrong CA rejected; admin interfaces not exposed; retain gateway when access auth/HA/fixed endpoint requires it. Existing shared and HA topology survives.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Existing internal/metrics Prometheus single/HA runtime and conformance tests; add exact TestPrometheusTLSAccessBoundary, targeted metrics Docker/rootless Podman and existing Perses consumer check.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.

### 2026-12-29 — verified 0.4.30 product integration

- Exact independent pre-merge source review approved `4995388979e0db3d075105aa1f19d67a5c226936` after corrections to managed consumer admin/lifecycle access and retained shared-network reconciliation. Marcel explicitly approved [PR #2290](https://github.com/mcpdev80/baseharbor/pull/2290). GitHub confirms merged `f37cc96b5ca39f99b25f24b2dea8967993d03e3f`, parent `31ecfcae92f1f42b3264058ae0de27b662d96215`, and identical reviewed/merged tree `2c58b8dcbc7a187906d7d8a46ca2e97d65120744`. This is a product review/merge witness, not a native dispatcher receipt.
- The justified HA/authentication gateway remains, verified native member TLS and public mTLS boundary preserve the fixed consumer endpoint. Ordinary ensure and retained-owner unregister now share managed deny rules (admin, flags/status config, reload and quit); managed member HTTP lifecycle disabled. Runtime internal `promtool` validation of every member precedes SIGHUP, while authenticated development reload remains available. Legacy retained Compose keys are checked against the exact prior canonical registration projection and preserved; new registrations use stable identity-derived keys. Retirement accepts only exact legacy/current canonical owner definitions. Independent focused Go regressions for retained boundary, key migration, all-member validation and retirement passed.
- Exact [pull-request run 52581932841, attempt 1](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841) succeeded on the reviewed source: 32 checks success, 35 expected unselected skips, no failure or unfinished check. [Trusted Plan](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162700811873), [Source format](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162700811635), [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162727829316), and all selected existing affected gates passed.

**Test binding:** existing selected native gate/catalog: Prometheus-specific changed sources and tests select `atomic/docker/observability` and `atomic/podman/observability` via the trusted plan. The existing pre-release runtime suite's exact named selectors run `./internal/metrics` TLS and topology tests (including explicit named RUN/PASS assertions) and the existing Perses proxy TLS consumer integration fixture; package-discovered focused Go regressions remain in the existing selected checks. No new gate or full-matrix requirement.

| Actual named test in native observability gate | [Docker job 162709193830](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162709193830) | [Rootless Podman job 162709193734](https://github.com/mcpdev80/baseharbor/actions/runs/52581932841/job/162709193734) |
| --- | --- | --- |
| `TestPrometheusTLSAccessBoundary` — verified TLS/query and trust rotation | PASS 4.23s | PASS 4.99s |
| `TestPrometheusTLSAccessBoundaryRejectsMissingClientCertificate` | PASS 6.53s | PASS 2.18s |
| `TestPrometheusTLSAccessBoundaryAdminRequest` — managed denies, development authorized, retained-owner transition | PASS 15.43s | PASS 22.75s |
| `TestPrometheusDefaultTopologyRuntimeAcceptanceInCI` — omitted, false, override single and HA | PASS 82.82s | PASS 115.37s |
| `TestPrometheusHARuntimeFailoverAcceptanceInCI` | PASS 38.88s | PASS 46.04s |
| `TestPersesPrometheusDatasourceRuntimeProxyQueryTLS` — existing scoped fixture, not a full native Perses container journey | PASS 0.01s | PASS 0.01s |

Both exact hosted job logs independently read: the six managed consumer requests return HTTP 404 before and after ordinary unregister, the actual surviving sibling key `metrics-n-116b659047339334` remains, the provider reports two later successful reload timestamps, and authorized development reload returns HTTP 200. Both hosted acceptance/reset cleanup steps completed. Independent earlier local native tests on the same reviewed source likewise passed; one removed application’s empty test-only network was reported retained locally (no live workload, no containers or volumes), not a claim of exhaustive local cleanup.

**Explicit boundary:** this validates the published managed consumer interface and justified gateway, not global isolation of directly reachable internal Prometheus read-only member routes from authorized scrape-network peers. The separate planned [0431-010](t-20261229-r31-prometheus-scrape-peer-isolation.md) records that pre-existing internal boundary, without expanding or closing it here. No worktree deletion, stale worker claim, native receipt fabrication, release qualification, pre-release, promotion, tag or publication is asserted by this card closure.
