---
id: t-20261225-r29-trusted-atomic-native-family
card_number: "0429-069"
card_short_title: "Trusted atomic native family"
type: bug
areas: [testing, security, runtime]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Extend the existing trusted semantic-family native gate inheritance to reviewed atomic runtime families so legitimate…
kanban_title: "0429-069 · Trusted atomic native family"
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2249"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2249"]
merge_heads: ["mcpdev80/baseharbor#2249@394f622c6efd775398aba7c736cc2bd795fc8dcc"]
---

- [x] t-20261225-r29-trusted-atomic-native-family · Trusted atomic native family #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2249](https://github.com/mcpdev80/baseharbor/pull/2249)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2249)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-podman-openbao-ha-recovery](t-20261224-r29-podman-openbao-ha-recovery.md), [t-20261224-r29-shared-http-gateway-nonroot](t-20261224-r29-shared-http-gateway-nonroot.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2249](https://github.com/mcpdev80/baseharbor/pull/2249)  
**Source:** 
<!-- /generated:links -->

## Goal

Extend the existing trusted semantic-family native gate inheritance to reviewed atomic runtime families so legitimate credential-rotation and shared HTTP gateway implementations and reviewed semantic splits receive their exact protected both-engine gates without an independent one-off catalog bootstrap or approval variable. Unknown or ambiguous sources must continue to fail closed.

## Scope and ownership

- Initial write ownership: `scripts/validate-pr-gate-coverage.py`, `scripts/pr-gate-plan.py`, `scripts/pr-native-gate-plan.py`, existing focused tests `scripts/test_pr_gate_coverage.py`, `scripts/test_pr_gate_plan.py`, `scripts/test_pr_native_gate_plan.py`. Existing protected `trusted_native_family`/`inherit_native_source_families` resolves reviewed native data/onboarding families before additive candidate coverage; extend its typed base-owned family definition to atomic runtime gate IDs, using an anchored semantic grammar for `cmd/baha/runtime_credential_rotation.go` and specifically reviewed platform/semantic split suffixes. No broad `credential` substring, arbitrary suffix/path, unrelated credential/auth/security source or test-to-production spoof. Keep exact trusted path/component/package ownership and existing minima authoritative; additive candidate catalog may never weaken, replace or inject trusted minima. Validate unique exact existing base gate IDs, required engine/surface semantics, focused scope and both Docker and Podman `atomic/*/control-plane-recovery` (including their distinct exact source gate surfaces); missing/duplicated/wrong runtime/group/surface, unknown or ambiguous family fails closed. Never accept candidate-defined family authority.
- Demonstrated structural defect on legitimate existing source modification: PR #2237 73ebe51f fails Trusted Plan as uncatalogued `runtime_credential_rotation.go`; 124b4afe candidate catalog fails `missing trusted native minimum mapping for new production source`. Protected controller workflow `.github/workflows/ci.yml` loads minima only from verified base, explicitly retired per-PR minima variable; native selector likewise uses protected base catalog and exact trusted plan. The latent protected additive-only planner input/advisory replay may be reused as identity/immutability machinery, but do not re-enable approval variables, alter repo variables/permissions/required checks, use CI-only migration mode as bypass, or weaken protected controller. Existing CI-only migration explicitly excludes product Go changes, so not a route for 056. This card is a reusable policy correction to existing reviewed family inheritance, not a one-off 056 path baseline edit or helper branch/PR for #2237.
- Extend that same base-owned family mechanism to the second independently demonstrated legitimate source, `internal/serviceaccess/http_gateway.go`, with exact anchored semantic family (base file and only explicitly enumerated reviewed HTTP gateway implementation split suffixes; do not infer all `internal/serviceaccess/`, generic gateway/auth names or `_test.go`). Exact existing ownership/minima retain precedence. This shared renderer is consumed by Keycloak, Loki, Prometheus, SeaweedFS, ProviderUI, Perses, OTLP and Tempo; trusted gate IDs must include both `atomic/docker/data-capabilities` and `atomic/podman/data-capabilities`, both `atomic/docker/observability` and `atomic/podman/observability` (exact engine-specific surfaces), plus both existing `atomic/*/loki-runtime` routes and `native/*/data-capabilities` where their trusted focused check definitions apply. Verify each exact protected base `gates` versus `native_checks` entry and surface, not candidate definitions; preserve both engines and existing required checks, reject missing/duplicated/wrong route or unsupported family. Do not select unrelated HA routes or grant candidate authority to broad shared package policy. 066 product acceptance stays separate; no edits to its implementation or fixtures, no one-off mapping/helper PR. Architect confirmed #2247 599fa377 Trusted Plan fails as uncatalogued source, protected base c0b97101 has no exact native minimum and candidate catalog cannot authorize its own minimum.
- Native selector must independently consume/verify exact resolved trusted-plan artifact base/head/integration identity and reconcile exact inherited atomic routes, never trust candidate-added minima or arbitrary gate list. Preserve all existing selected checks and useful other routes (including existing onboarding, data-capability, package fallback and same-PR admission). Keep normal protected source/quality/CI controls. No product implementation or fixture changes on 056/050/051/other cards; no workflow/runner shared file change unless Architect proves necessary and explicitly coordinates only that seam. 050 receipt producer and 051 Docker Doctor workflow scopes are separate. One independent policy card, one PR, normal protected merge; no helper PR or one-off owner override.

## Acceptance and required checks

- Existing exact trusted coverage/planner/native-selector unit suites and ordinary protected CI all pass. Regression for real modified `runtime_credential_rotation.go` on representative exact 056 diff/tree plus legitimate reviewed split and mixed unrelated source: trusted planner and independent native selection require both exact existing atomic recovery gates and preserve all previous required checks. Exact/longest-owned and prior trusted minimum precedence retained; reject candidate arbitrary mapping/minima, path spoof, unsupported suffix, unknown/ambiguous path, missing/wrong/duplicate base route or surface, deleted/absent source, stale/mismatched trusted artifact and one-engine downgrade. Existing reviewed data/onboarding inheritance and all source-only fallback behavior preserved. No fabricated SHAs that trigger actual lazy fetch; use invocation-scoped GIT_NO_LAZY_FETCH=1 for synthetic local fixtures only.
- Regression for the actual modified `internal/serviceaccess/http_gateway.go` source, legitimate explicitly enumerated split, `_test.go`/unrelated security source/path spoof negative, exact owned/minimum precedence, mixed family changes, missing/wrong/duplicate route, and stale artifact. Verify every required focused atomic both-engine data/observability/Loki route and native both-engine data-capabilities route survives trusted planner and independent selector replay of exact #2247 candidate (without touching its worktree/PR). No product native acceptance claim: 066 will separately demonstrate actual gateway nonroot process/config/TLS/auth/reload and native representative tests.
- Run protected controller candidate validation in normal policy PR on exact head, with focused adversarial tests proving protected base remains authority. Demonstrate read-only local exact same-PR planning replay of current 056's legitimate source on corrected policy (not force-push/rebase another worker, not a merged/product acceptance claim): both actual native gate IDs/surfaces selected and all existing checks retained. No merely aggregate green or skipped required policy test. After accepted 069, normal 056 same existing product PR may update develop, resolve catalog conflict, correct bounded inner deadline and run its own exact actual named both-engine recovery tests. 069 does not attest those product tests or modify the 056 PR.

## Evidence and dependencies

See [trusted atomic native family routing evidence](../evidence/v0.4.29-trusted-atomic-native-family-2026-12-25.md). Independent reusable CI-policy objective; 056 and 066 final acceptance wait on accepted 069 only as the protected policy prerequisite, can retain/continue disjoint product implementation; 055 continues to wait on accepted 056 and 059 on accepted 066. Critical priority because the same protected policy blocks both genuine product fixes and their downstream acceptance. Mandatory 014 dependency before 011 candidate preparation, no cycles, no early release.
