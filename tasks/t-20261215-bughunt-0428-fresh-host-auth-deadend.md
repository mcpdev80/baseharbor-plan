---
id: t-20261215-bughunt-0428-fresh-host-auth-deadend
type: bug
areas: [security, access, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: "mcpdev80"
priority: critical
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2076", "mcpdev80/baseharbor#2080"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261215-bughunt-0428-fresh-host-auth-deadend · HF-01 · First-run authorization and Core bootstrap #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2076](https://github.com/mcpdev80/baseharbor/pull/2076), [baseharbor#2080](https://github.com/mcpdev80/baseharbor/pull/2080)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Required by:** [t-20261215-bughunt-0428-app-setup-new-error-paths](t-20261215-bughunt-0428-app-setup-new-error-paths.md), [t-20261215-bughunt-0428-no-input-exit-code-flip](t-20261215-bughunt-0428-no-input-exit-code-flip.md), [t-20261215-bughunt-0428-podman-host-docker-default](t-20261215-bughunt-0428-podman-host-docker-default.md), [t-20261216-bughunt-04281-keycloak-native-tls-umask](t-20261216-bughunt-04281-keycloak-native-tls-umask.md), [t-20261216-bughunt-04281-local-tenant-owner-membership](t-20261216-bughunt-04281-local-tenant-owner-membership.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2076](https://github.com/mcpdev80/baseharbor/pull/2076), [baseharbor#2080](https://github.com/mcpdev80/baseharbor/pull/2080)  
**Source:** 
<!-- /generated:links -->

## Goal

Fresh state, no operator OIDC: `platform local up --yes` and interactive managed Keycloak fail; `platform remote connect` new fails before starting containers. Core-less `app setup init --quick` / auto-adoption also blocked. Report #01, Docker rootless and Podman rootless.

## Scope and implementation entry points

`cmd/baha/operator_auth_boundary.go` (`ensureOperatorAuthForBoundary`, `resolveOperatorAuthBoundaryConfig`, `bootstrapManagedOperatorKeycloak`); `internal/operatorauth/authorization.go`, `config.go`, `local_runtime.go`; `cmd/baha/mcp.go` (`authorizeMCPOperation`), `local_workload_authority.go`, `app_init_wizard.go`, guided onboarding start-Core path. Trace local authorization, canonical application identity and first-owner initialization separately. `local=true` without a grant is not authority; validate when the canonical ID becomes available. Inspect test-only `baseharbor_ci_operator_testonly` / `DEMO_ATOMIC_GATE=1` use; masking is a hypothesis, not proof.

Restore successful locally owned fresh Core bootstrap with managed Keycloak and successful Core-less adoption without external OIDC. Use verified local OS/runtime/ownership authority scoped to exact operation and identity, never environment-name trust, unrestricted grants or unauthenticated remote/tenant access. Keep 0428-270 fail-closed and 0428-188 binding. `access whoami` without session and `access tenant init` before Core may fail with truthful instructions. Allow only non-sensitive local diagnostics and built-in catalog discovery without OIDC; no secret/tenant leakage. Fix EN/DE docs/help to describe real working sequence; docs-only workaround is not acceptance.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Fresh release binary, clean HOME/XDG/state, no auth fixtures, synthetic principal, existing Core or session: Docker and Podman each run noninteractive and PTY local bootstrap; guided new wizard; verify Core readiness, first-owner/login, Core-less quick init and auto-adoption, safe local target creation and diagnostics. Negative tests: remote target named local/dev, foreign runtime/socket/ownership, invalid or reused grant, cross-tenant operations and existing managed Core without auth denied. Test interrupted/retried bootstrap and no partial foreign mutation. Record exact package/test IDs and existing native gates; verify test-only operator is absent from binary and actual test path.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. No extra product prerequisite beyond the hotfix baseline.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Former intake card 0428-461 in PR #515; stable task ID preserved. Intake from Bug Hunt report #01, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.
- Reproduced the bootstrap authorization stall with published v0.4.28 on the isolated Docker and Podman hosts. Hotfix integration candidate `7b01d14` passed native workstation onboarding and the existing Demo lifecycle gate on both runtime lanes. The first-run guided journey and the full candidate acceptance remain pending. [Hotfix PR](https://github.com/mcpdev80/baseharbor/pull/2080) [CI run](https://github.com/mcpdev80/baseharbor/actions/runs/49683462863)

- 2026-12-16: HF-01 merged to develop at `93308fc42b874b481add0d1528177ee7f7d04851` and the hotfix branch at `279899d795ec4b9ed6393deb8ac92010f70ff0b4`. Both native fixtures reached READY and completed real first-tenant PKCE enrollment. Post-enrollment claim authorization is tracked in HF-15.

## Exact native acceptance

The original published-binary failure and both native onboarding and lifecycle checks are recorded above. The final clean stock runs completed Config Matrix and Guided with real managed first-owner authorization, along with Init, Lifecycle, Policy and Full Destroy.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
