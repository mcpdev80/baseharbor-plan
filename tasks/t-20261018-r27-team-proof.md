---
id: t-20261018-r27-team-proof
card_number: 0427-059
card_short_title: prove two workstations share
areas: [acceptance]
type: acceptance
release: v0.4.28
version: ""
parent: v0.4.28
priority: normal
owner: ""
kanban_lane: closed
wait_reason: ""
kanban_summary: "Two isolated homes/checkouts attach one app on Docker VM; A changes, B sees same IDs and current revision. Race same…"
kanban_status: closed
kanban_title: 0427-059 · prove two workstations share
depends_on: [t-20261017-release-0-4-27-updates, t-20261018-r27-maintenance-client, t-20261018-r27-public-surfaces, t-20261018-r27-stage-versions, t-20261018-r27-state-recovery, t-20261022-r27-ci-access]
repos: [mcpdev80/baseharbor-demo]
prs: [mcpdev80/baseharbor-demo#198]
sources: ["mcpdev80/baseharbor#777"]
aliases: []
early: true
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle1-2026-11-15/team-proof/round-1.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle1-2026-11-15/mission-rev-relay/act-059-review-r1.md", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49404518163/job/152062988635", "https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152078557811", "https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152078557706", "https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152084749955", "https://github.com/mcpdev80/baseharbor-demo/commit/803b6acab2f3365ba4ab944d37db27e18d2b32bc"]
kanban_scope: [tests/team-authority, scripts/acceptance.sh, tests/gates.json, tests/gate-resources.json, .github/workflows/pr-config-matrix.yml]
kanban_acceptance: ["Implement the callable shared-deployment path and a bounded two-client fixture for two isolated homes/checkouts attaching the same application. After A changes it, B observes the same server-assigned IDs and current revision.", "Cover concurrent mutation serialization, stale approval rejection, lost response and management restart without duplicate mutation, revoking A while preserving B, private target secrets never reaching clients, and cross-installation/equal-alias denial.", Name every exact test and fixture in the PR. Register the team-authority gate in the existing Demo gate/resource selectors and make tests/team-authority path changes select it through pr-config-matrix; the gate must execute real assertions without skips., Run the Demo PR gate on the exact Demo PR head with Docker. Then run the existing targeted-demo-acceptance workflow with runtime=both and demo_ref set to that same exact PR head; require successful Docker and rootless Podman/Quadlet evidence for the applicable gate., "Record exact Demo and Core SHAs, test IDs, selector route, trigger, and run URLs in the handoff. Preserve accepted predecessor interfaces and do not self-review or claim acceptance."]
blocked_by: [t-20261202-shared-app-checkout-attachment, t-20261214-remote-checkout-attachment, t-20261214-targeted-team-authority-routing, t-20261214-first-workstation-target-enrollment]
merge_heads: ["mcpdev80/baseharbor-demo#198@c141630c28bcba885508baf287990d6d5f66ad4e"]
---

- [x] t-20261018-r27-team-proof · Acceptance: prove two workstations share one authoritative deployment #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/acceptance #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor-demo#198](https://github.com/mcpdev80/baseharbor-demo/pull/198)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle1-2026-11-15/team-proof/round-1.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle1-2026-11-15/mission-rev-relay/act-059-review-r1.md), [proof 3](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49404518163/job/152062988635), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152078557811), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152078557706), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152084749955), [proof 7](https://github.com/mcpdev80/baseharbor-demo/commit/803b6acab2f3365ba4ab944d37db27e18d2b32bc)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261017-release-0-4-27-updates](t-20261017-release-0-4-27-updates.md), [t-20261018-r27-maintenance-client](t-20261018-r27-maintenance-client.md), [t-20261018-r27-public-surfaces](t-20261018-r27-public-surfaces.md), [t-20261018-r27-stage-versions](t-20261018-r27-stage-versions.md), [t-20261018-r27-state-recovery](t-20261018-r27-state-recovery.md), [t-20261022-r27-ci-access](t-20261022-r27-ci-access.md)  
**Blocker follow-ups:** [t-20261202-shared-app-checkout-attachment](t-20261202-shared-app-checkout-attachment.md), [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md), [t-20261214-targeted-team-authority-routing](t-20261214-targeted-team-authority-routing.md), [t-20261214-first-workstation-target-enrollment](t-20261214-first-workstation-target-enrollment.md)  
**Required by:** [console-2](console-2-live-core-adapter-workflow-proofs.md), [t-20261018-r27-video-proof](t-20261018-r27-video-proof.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor-demo#198](https://github.com/mcpdev80/baseharbor-demo/pull/198)  
**Source:** [baseharbor#777](https://github.com/mcpdev80/baseharbor/issues/777)
<!-- /generated:links -->

## Outcome and acceptance

Two isolated homes/checkouts attach one app on Docker VM; A changes, B sees same IDs and current revision. Race same deployment/shared provider; stale approval rejected. Lost response and management restart preserve operation/result without duplicate mutation. Revoking A preserves B; private target secrets stay off clients. Different installation/equal aliases deny cross-boundary access.

## Inputs and output

Use only accepted predecessor interfaces and the existing authorities identified in [the release plan](../releases/v0.4.27.md). Output: the callable production path described above plus executable positive/negative regressions; a standalone unused adapter is not complete. Refresh actual remote SHAs before implementation.

## Dependencies and file ownership

Demo tests/team-authority/ independent two-client fixture and scripts only. These are bounded write reservations, not assertions that proposed files already exist. New interface/type paths are fixed by the contract predecessor before assignment. Never edit another slice's files or use its draft branch. Shared indexes/registrations belong only to `t-20261018-r27-public-surfaces` (documentation navigation belongs to the docs task). If an additional shared write is necessary, update dependencies/ownership before work; do not reconcile competing copies later.

## Required checks

One bounded two-client Docker integration; API/filesystem negatives elsewhere reused only with exact compatible inputs. Predecessor CI readiness must identify actual selected test commands, discovery and native fixtures before assignment. Owner implements, runs sufficient selected checks, diagnoses real failures and hands off exact-SHA evidence; no self-qualification or automatic full matrix. Reuse green evidence only through the existing verifier; failed/skipped/missing requirements remain open.

## Standards boundary

[Native delivery and stages](../decisions/2026-10-18-r27-native-delivery-and-stages.md) constrains this slice: reuse native tools/owners, no private release/registry/build/pipeline/controller framework; no default CI or GitOps prerequisite for local work. Runtime-specific unsupported behavior remains explicit.

## Handoff

Planning only, 2026-10-18. Unassigned; no product changes, acceptance, native run, merge or release authorized by this note. Product implementation starts after release startup prerequisites and Maintainer assignment. Preserve current v0.4.26 work and historical consumer PR commits.

## Blocked — technical finding (worker 3afd75c5, 2026-12-02)

The acceptance cannot be met as stated because the callable shared-deployment path it requires does not exist in the pinned Core and would live outside this card's file ownership. Exact findings from local native probes (Docker rootless, dedicated worker host, Core candidate `087556457195b6472f98959c8df2d930019c33c3` = Demo `baseharbor-core.ref`, Demo base `58ac70679efe5f7e95bd47d602841704fb9ffa67`):

1. Repository-owned `baha app init` allocates the application identity in the per-repository canonical Store (`<repo>/.baseharbor/apps/<name>/baseharbor.yaml`, `cmd/baha/application_adoption.go` `persistRepositoryApplication` → `Store.InitializeIdentity`, `internal/application/identity_resolution.go`). Two isolated checkouts therefore always receive distinct server-assigned IDs; a shared `BASEHARBOR_STATE_DIR`/XDG root does not change this because the store root is repository-local. Witness: homes A and B resolved `89660618-…` vs `7e2bfa28-…`/`61200fce-…` for one app name.
2. The only current cross-checkout identity-sharing seam is the remote path (`target.AccessProvider != "local"`, i.e. a workstation Target backed by a Node Connector or the enrolled-workstation Core session in `internal/targetsession`). The Demo acceptance surface is one Docker VM with local Targets; `baha up --control-plane-only` refuses a second same-host Core, so the workstation-onboarding prerequisite is not available on the qualified Demo fixture either. A real shared-app attachment on a local Docker Core would need a new Core-side product seam in baseharbor Core (`cmd/baha`, `internal/application`), which this card explicitly forbids ("Demo tests/team-authority/ independent two-client fixture and scripts only").
3. Without one shared server-owned identity, the dependent acceptance items are not callable over a local Docker Core either: concurrent mutation serialization on the same deployment, stale-approval rejection against the same pending deployment, lost response/management restart without duplicate mutation, and revoking A while preserving B (the `baha workstation revoke` surface is Keycloak/OpenBao+Postgres-backed Core-host administration, `cmd/baha/workstation_command.go` `openWorkstationAuthority`, not present on the fixture's Coreless app Target).
4. The 2026-11-21 reopening correctly withdrew the prior evidence: the existing `TestClientCommandsTwoHomesSameDeploymentPrecedence` (Core PR mcpdev80/baseharbor#1420, registered in `scripts/pr-go-unit-shard.py` REQUIRED_CLIENT_TESTS) asserts per-home server-assigned IDs and its own comment concedes IDs are per-home; the round-1 Docker witness recorded two distinct IDs. A Demo `tests/team-authority` fixture using only the accepted predecessor interfaces can reproduce that witness — i.e. an assertion of distinct IDs — but cannot satisfy "B observes the same server-assigned IDs".

Requested disposition: Coordinator/review worker to either (a) extend the card scope/ownership to add the Core-side shared-deployment attachment seam (product change in mcpdev80/baseharbor, with the Demo two-client fixture then exercising it), or (b) amend the acceptance wording, or (c) confirm an existing supported attachment interface I should target. Saved work location: no product changes; probe witnesses in this session's handoff detail and worker log.

## Reopened for acceptance gap — 2026-11-21

The prior review accepted the two-home evidence, but the stated acceptance requires both homes to attach the same application and observe its current revision after a change. The current `TestClientCommandsTwoHomesSameDeploymentPrecedence` calls `app init` independently and explicitly only asserts that each home receives a server-assigned ID; it does not assert equal IDs or revision visibility. The Docker witness also records two distinct IDs and says there is no ID sharing. Therefore the old evidence does not establish this acceptance, and the prior closure is withdrawn pending a real shared-app attachment test and exact gate evidence.

## Release boundary decision — 2026-11-13

Two concurrent independent workstation sessions, revocation isolation and multi-user authority stress acceptance move to v0.4.28. v0.4.27 still requires real single-workstation authenticated management, ownership and denial proof.

No implementation/acceptance is inferred; original stable card_number remains unchanged. Complete this through the normal v0.4.28 Coordinator/Worker/review worker merge process and current native tests.

## Historical harvest PR disposition — 2026-11-30

Plan PR [#130](https://github.com/mcpdev80/baseharbor-plan/pull/130) was closed after review. The current card already records that two-workstation acceptance is carried forward to v0.4.28; it remains open and was not accepted by closing the historical PR.

## Owner disposition — 2026-12-02

The Owner reactivated this v0.4.28 acceptance task and superseded the stale ghost-claim hold. The task remains limited to the two-client shared-deployment acceptance. It must deliver its test selector and exact-head Docker plus rootless Podman route in the task's PR; independent Quality acceptance and all required CI evidence remain mandatory.

## Follow-up disposition — 2026-12-02

A technical handoff claim confirmed that current Core `develop` `df7b974c0a3c4dc67d7595465f27bc710509acb8` has no callable explicit cross-checkout attachment path that lets the two Demo clients observe one server-owned application identity and revision. Accepted task 0427-014 / PR #1388 established the identity tuple (installation + application ID + Target + environment), but does not supply the needed callable local two-client path. No open, exact Core resolver exists. Created Core follow-up 0428-423 `t-20261202-shared-app-checkout-attachment` for that bounded prerequisite and linked it in `blocked_by`. This does not expand 0427-059's Demo file ownership: the Demo fixture, selector, and Docker/rootless-Podman qualification remain in 0427-059. Keep this card Blocked until 0428-423 is accepted, then resume its existing acceptance unchanged.

## Authenticated workstation prerequisite

[0428-423](t-20261202-shared-app-checkout-attachment.md) delivered explicit application attachment through local MCP. The two enrolled workstations need the same canonical lookup through the authenticated Core transport. [0428-441](t-20261214-remote-checkout-attachment.md) owns that prerequisite. The Demo acceptance and its success criteria remain unchanged.

## Native acceptance route

[0428-452](t-20261214-targeted-team-authority-routing.md) owns the Core workflow route for one scoped Docker and rootless Podman run. Both jobs must execute the same exact Demo PR head and Core revision. The Demo card retains the fixture and its assertions.

The real team fixture found that first-workstation registration required an operator login before the local Target existed. [0428-454](t-20261214-first-workstation-target-enrollment.md) addresses that production prerequisite.

## Exact-head evidence

The Demo fixture in [Demo #198](https://github.com/mcpdev80/baseharbor-demo/pull/198) independently enrolls two workstation homes and checkouts to one Core, attaches both to the same application and checks canonical revision visibility. It covers stale candidate consent, competing authenticated mutations, durable replay after losing the response and restarting management, private service-key containment, single-device revocation, and cross-installation denial at an equal Target alias.

The selected runtime route is `tests/team-authority/run.sh`. The assertions are `first_deployment`, `prepare_mutation`, `race_deployment`, `response_loss_and_replay`, `secret_privacy_and_revocation`, and `verify_foreign_alias` in `tests/team-authority/scenario.py`. The exact Demo head was `c141630c28bcba885508baf287990d6d5f66ad4e`; the pinned Core was `e607b94b98f4b894646a9b950ceb70e18c32b0b0`. The technical review was recorded as a self-review.

The [ordinary Docker PR check](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49404518163/job/152062988635) executed Config Matrix, Full Destroy, and Team Authority. After that pass, the targeted Team Authority dispatch used the same immutable Core and Demo revisions with runtime `both`. The [Docker job](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152078557811), [rootless Podman and Quadlet job](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152078557706), and [required paired result](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078/job/152084749955) all passed. Their logs record all fixture assertions and both scoped teardowns.

The protected squash merge [803b6ac](https://github.com/mcpdev80/baseharbor-demo/commit/803b6acab2f3365ba4ab944d37db27e18d2b32bc) matches the tested Demo tree `7b51d179b42b5f01ed73bb34d4279095b96a32a4`. Its target was Demo Develop. Release qualification remains on the final promotion candidate.
