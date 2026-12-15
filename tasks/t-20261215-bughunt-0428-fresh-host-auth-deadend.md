---
id: t-20261215-bughunt-0428-fresh-host-auth-deadend
card_number: "0428-461"
card_short_title: "Fresh host blocked by operator"
type: bug
areas: [security, access, cli]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: planned
kanban_summary: A fresh host without any operator-OIDC configuration can complete a documented first-run path to a working BaseHarbor…
kanban_title: 0428-461 · Fresh host blocked by operator
priority: high
depends_on: [t-20261017-release-0-4-29-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261215-bughunt-0428-fresh-host-auth-deadend · Bug Hunt v0.4.28: Fresh host blocked by operator auth gate with no first-run path #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/access #area/cli #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

A fresh host without any operator-OIDC configuration can complete a documented first-run path to a working BaseHarbor installation: either an explicit trusted-local bootstrap for unconfigured local dev, or corrected docs plus a documented external-OIDC bootstrap. Today every entry point (platform local up, the guided bootstrap wizard, app commands, even read-only doctor/status/list) fails closed with "Managed-environment machine operations require an authenticated BaseHarbor operator", while the only offered repair (managed Keycloak) requires a ready control plane that is itself blocked — a chicken-and-egg dead end.

## Scope

- In scope: `internal/operatorauth/authorization.go` (fail-closed denial ~L284-295), `cmd/baha/operator_auth_boundary.go` (`resolveOperatorAuthBoundaryConfig` L119-121 assumeYes/noInput immediate ErrConfigurationRequired; managed-Keycloak bootstrap L239 requires ready control plane), `internal/operatorauth/config.go` (ManagedEnvironment always true since 0428-270), the guided bootstrap wizard path (`cmd/baha/onboarding.go` ModeBootstrap fails before onboardingStartCore), and the contradicting docs (`docs/tutorials/homelab.md`, `docs/how-to/developer-access.md:114`, `baha access login --help` "remains login-free").
- Out of scope: re-opening the removed trusted-local fail-open seam as a name-derived bypass (0428-270 decision stands); new identity providers; RBAC/JIT governance.
- Handoff: full dossier `~/dev/Tests/Baha-Bug-01-fresh-host-operator-auth-deadend.md` (baha 0.4.28-dev+9b3aa25, develop 9b3aa259; reproduced always on 2 fresh VMs: Docker rootless 29.10.1 on 192.168.6.166 and Podman 5.7.0 on 192.168.6.148; 8 blocked paths A-H incl. interactive PTY, guided wizard and read-only `system domain`/`trust status`/`agent describe`; no containers started by the wizard). Related-but-not-duplicate: 0428-270 (removed dead seam fail-closed), 0428-188 (local grant binding).
- Deepened evidence (2026-12-15, second test pass): the app-level adoption path is ALSO structurally blocked — `authorizeMCPOperation("app.adopt", …, m.ApplicationID, …)` (`cmd/baha/app_init_wizard.go:169`) needs a canonical ApplicationID for local-grant issuance (`cmd/baha/local_workload_authority.go:153-158`: empty ID ⇒ `return nil, true, nil`, no grant), but `app.adopt` is exactly the operation that creates the new app's identity; with `localGrant == nil` the call falls into grant-less `AuthorizeMachineOperation` ⇒ fail-closed denial. `baha app up --yes` (auto-adoption) hits the same wall. CI only passes because of the test-only build tag `baseharbor_ci_operator_testonly` + `DEMO_ATOMIC_GATE=1` synthetic operator (`cmd/baha/ci_integration_operator_enabled.go`), absent from release binaries. Additionally gated on fresh hosts: `target new --runtime-provider podman` (cross-ref card 0429-032 (Podman-only host defaults to docker)) and read-only system inspection (Pfad H).

## Acceptance

- One decision stated in the PR: (a) an explicit, non-name-derived first-run/trusted-local policy path for unconfigured local dev so a fresh host can start Core and the bootstrap wizard completes, or (b) docs and error texts corrected plus a documented, actually executable external-OIDC bootstrap for fresh hosts.
- The guided bootstrap wizard (platform remote connect -> new) either completes on a fresh host or fails with an actionable, non-circular instruction.
- A regression test proves the chosen path on a fresh state root (no ~/.config/baseharbor, no ~/.local/share/baseharbor): the documented first-run commands either succeed or produce the corrected, non-circular error.
- Docs homelab.md, developer-access.md and the access login help no longer contradict observed behaviour.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Public status history and evidence must identify exact source SHA, test → CI gate → trigger → actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and scope

- Product prerequisites:
- Scope boundaries:

## Public status history and evidence

- Public status transitions, linked PRs and verification evidence. Keep internal assignments and handoffs in Symphony.
