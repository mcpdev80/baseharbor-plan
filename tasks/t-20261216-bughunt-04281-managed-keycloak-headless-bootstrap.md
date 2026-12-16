---
id: t-20261216-bughunt-04281-managed-keycloak-headless-bootstrap
type: bug
areas: [access, cli, core]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2147", "mcpdev80/baseharbor#2145", "mcpdev80/baseharbor-demo#212", "mcpdev80/baseharbor-demo#213"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274", "https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49780077931/job/153360741313", "https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e", "https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013", "https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821", "https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303"]
---

- [x] t-20261216-bughunt-04281-managed-keycloak-headless-bootstrap · HF-31 · Complete managed Keycloak headless bootstrap and PKCE #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #area/core #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2147](https://github.com/mcpdev80/baseharbor/pull/2147), [baseharbor#2145](https://github.com/mcpdev80/baseharbor/pull/2145), [baseharbor-demo#212](https://github.com/mcpdev80/baseharbor-demo/pull/212), [baseharbor-demo#213](https://github.com/mcpdev80/baseharbor-demo/pull/213)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479), [proof 3](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49780077931/job/153360741313), [proof 4](https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e), [proof 5](https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2147](https://github.com/mcpdev80/baseharbor/pull/2147), [baseharbor#2145](https://github.com/mcpdev80/baseharbor/pull/2145), [baseharbor-demo#212](https://github.com/mcpdev80/baseharbor-demo/pull/212), [baseharbor-demo#213](https://github.com/mcpdev80/baseharbor-demo/pull/213)  
**Source:** 
<!-- /generated:links -->

## Goal

Bug Hunt #16: a fresh READY local managed Core on a host without a browser has an actionable, supported first-tenant setup and explicit verified operator login path using a real browser on a reachable workstation. The documented auth-code-file flow must consume a genuine code issued for the same live PKCE challenge, not a prewritten placeholder. No unattended authorization bypass.

## Reproduction and source evidence

- Report: Baha-Bug-16-managed-keycloak-headless-deadend.md (2026-12-16, Core 8c4720e39f919a7d74459f22b8ec2285fc0ad893; rootless Docker 29.10.1 and Podman 5.7.0). On a fresh READY Core with no operator config, tenant init -e dev --no-browser --plain reports configuration required; the remediation points back to tenant init. A PTY wizard creates managed config, but the VM has no browser.
- [Current resolver](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/cmd/baha/operator_auth_boundary.go#L122-L151) rejects unconfigured noninteractive sessions before reaching login. [PKCE implementation](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/internal/operatorauth/login.go#L139-L165) reads the file before printing the newly generated authorization URL, contrary to [documented ordering](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/docs/explanation/authentication.md#L99-L118). The existing [headless test](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/internal/operatorauth/login_headless_test.go) prewrites a fake code and its fake token endpoint does not bind that code to the live challenge. Both defects corroborated on hotfix 336dc6499b0fd438fc4079d29ebaa92fbcae84b3 and develop cf2d2ed8e310513da76dbd9191a949e1a06abc59; no fresh native run claimed.
- The report's manually supplied state-as-code/invalid_grant is not bug evidence: a provider must reject such a code. Do not fix by accepting fabricated, stale or replayed codes.

## Scope / entry points / safety boundaries

- cmd/baha/operator_auth.go, operator_auth_boundary.go and the existing explicit tenant-init/login commands: document and support an explicit consented managed first-run configuration path, selected Target/environment only; no automatic auth provisioning by unrelated operations. If noninteractive input is insufficient, give an executable next step rather than the same failing command. --no-browser controls browser launch, not security consent; preserve external OIDC and existing interactive flows.
- internal/operatorauth/login.go and login_headless_test.go: emit the authorization URL before waiting for a real code or loopback callback; bound waits, honor cancellation, handle pending/empty file and terminal errors without busy looping; reject stale/mismatched/replayed code through the real provider and PKCE. Use a user-controlled private file, never log codes/tokens/verifier, unsafe file permissions or trust bypass. Preserve loopback-only listener, state/nonce and PKCE S256, issuer/audience/signature/TLS verification, selected Target CA, membership/authorization checks, explicit consent and fail-closed policy. No ROPC, synthetic identity, admin-token substitution, public callback binding, TLS downgrade or automatic login for arbitrary noninteractive commands.
- Update docs/explanation/authentication.md and matching German/help/first-run guidance where applicable. Explain actual workstation browser and secure loopback/issuer reachability requirements, including supported forwarding if needed; no plaintext credential exposure.
- Coordinate with [HF-01](t-20261215-bughunt-0428-fresh-host-auth-deadend.md), [HF-15](t-20261216-bughunt-04281-local-tenant-owner-membership.md), [HF-16](t-20261216-bughunt-04281-keycloak-native-tls-umask.md), [HF-17](t-20261216-bughunt-04281-managed-target-ca.md) for native prerequisites and [HF-22](t-20261216-bughunt-04281-noninteractive-operator-boundary.md) / [HF-24](t-20261216-bughunt-04281-managed-application-destroy.md) for existing fast denial. HF-21 is Demo owner renewal, not first-run onboarding. [Historical 0428-284](t-20261125-0428-284-1812-postretry-gate-failure.md) records the same file-hook limitation but deliberately fixed the Demo harness only; preserve its acceptance evidence. These are related, not duplicate product assignments. Independent red/green package work can begin after release updates; native end-to-end acceptance requires a usable clean READY Core and verified owner/CA fixes on the exact candidate.

## Acceptance / regression checks

- Reproduce on the published release where reachable or unpatched hotfix candidate when HF-01 masks it. Prove a new file begins missing/empty; start login; read emitted authorization URL; only then obtain a code bound to its fresh challenge and write it. No pre-seeded fake code. Extend internal/operatorauth TestLoginHeadlessCompletionViaCodeFile with a challenge-bound provider fixture; cover mismatch, stale/replay, cancellation, timeout, invalid file, loopback callback and preserved --no-browser semantics; proposed TestLoginHeadlessCodeFileRejectsInvalidOrStaleCode and TestLoginHeadlessCodeFileCancellation.
- Proposed cmd/baha tests TestOperatorAuthHeadlessTenantInitConfigurationPath and TestOperatorAuthHeadlessExplicitLoginPreservesNoninteractiveDenial: no prior config, explicit setup consent, actionable refusal when missing opt-in, correct Target/environment, no mutation on denial, verified first owner after completion, external and interactive parity. Preserve HF-22/HF-24 fast denial.
- Existing native rootless Docker and Podman/Quadlet onboarding/identity/lifecycle acceptance: fresh READY Core, no preseeded operator or session, real managed Keycloak Authorization Code + PKCE, complete documented external-browser/no-local-browser flow including delayed genuine code file, owner login and membership-protected operation; deny wrong state/code and verify no unauthorized mutations. Clean disposable test state. Capture real end-to-end evidence on both engines; fake issuer alone is insufficient. Verify docs command order against actual run. If stock journey needs staging, use existing release qualification, not an additional PR-wide Demo gate.

## Required checks / CI routing

- **Test binding:** contract — add exact CLI acceptance test names to scripts/pr-go-unit-shard.py REQUIRED_CLIENT_TESTS or extend equivalent required tests; operatorauth package test discovery remains normal.
- Existing selected go-unit-tests (go test ./... -count=1) / package coverage for internal/operatorauth, CLI package tests/shards for cmd/baha and existing docs checks. Prove exact changed login.go, login_headless_test.go and CLI boundary/test paths select their tests in the trusted planner. Native owners: existing atomic/docker/identity and atomic/podman/identity or existing native onboarding routes with real Keycloak, and both atomic/docker/lifecycle and atomic/podman/lifecycle as required by operator-auth impact. Prove the exact scenario is executed on both families through existing gate hooks; if not, extend existing fixtures and exact path routing, not a parallel gate. Preserve independent gate selection under mixed auth/identity changes.
- Use current hotfix CI efficiency/integration policy (including mixed operator-auth runtime coverage); reconcile live PRs before touching shared files. Batch coherent verification, only affected selected checks, forward-port through existing workflow, run exact Core/Demo stock acceptance once on the frozen candidate with other affected changes. Do not add a blanket matrix, new CI workflow, or rerun unrelated green checks with valid evidence.
- Acceptance record: actual red/green, test -> check/gate -> trigger -> exact candidate SHA and run result; missing/skipped native proof is not PASS. No release authorization.

## Public status history

2026-12-16 — Owner approved planning in v0.4.28.1; no product implementation or release authorization.

The challenge-bound TLS provider fixture reproduced an early missing-file failure before URL output. The new flow prints the fresh URL, accepts the matching code or callback URL in a private file, and rejects incorrect callback state or authority. The explicit local tenant setup preserves the existing operator configuration and gives a concrete configuration command when it is absent. Demo #212 passed and merged at `5c752d0ec743b5fb99d22c092c54401744aba707`. Its native stock path checks wrong-state denial and real first-owner authorization using the delayed file. Full native proof remains open. [Demo](https://github.com/mcpdev80/baseharbor-demo/pull/212) · [Source pin](https://github.com/mcpdev80/baseharbor/pull/2146) · [Shared develop candidate](https://github.com/mcpdev80/baseharbor/pull/2145)

The focused smoke test on both native VMs used Core `561c08e562680d3e4558fc4a7cf0491caf592ae1` and the protected Demo revision from #212. Each test bootstrapped an isolated ready Core, denied a mismatched callback state without creating a session, completed a new real Keycloak challenge using a delayed owner-only callback file, and proved authenticated Doctor and application listing. Both tests removed their own runtime containers, volumes and networks. This smoke evidence covers the headless operator boundary while the protected product and full stock checks are still pending. [Exact product candidate](https://github.com/mcpdev80/baseharbor/pull/2147)

## Shared candidate

The shared candidate adds an explicit managed-configuration option and checks the live PKCE callback through the private code file. Demo records rejection of an incorrect callback state and successful authentication through the delayed private file. The exact Demo revision also has a separately checked Main promotion candidate. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830)

Both exact hosted stock jobs explicitly verified rejection of a mismatched PKCE callback and successfully authenticated via the delayed private callback file. The jobs later stopped at the same independent metrics browser-route failure in HF-28. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479)

## Protected integration

Accepted for the headless workflow after scoped fresh native Docker and Podman fixtures completed wrong-state denial, the real delayed private callback, authenticated Doctor and application listing, and owned teardown. Both hosted reference jobs independently repeated wrong-state denial and real first authorization with the same tested product tree. The protected candidates also passed the selected identity and CLI checks. Whole-journey acceptance remains tracked in Prepare and HF-28. [Hotfix merge](https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e) · [Hotfix required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821) · [Develop merge](https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013) · [Develop required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303)
