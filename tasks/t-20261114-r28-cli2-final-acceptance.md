---
id: t-20261114-r28-cli2-final-acceptance
card_number: 0428-071
card_short_title: Coordinate final review and
type: task
areas: [cli, architecture]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Coordinate final review and acceptance. Follow the owner working brief, command mapping and code entry index; revalidate current…"
kanban_title: 0428-071 · Coordinate final review and
priority: high
depends_on: [t-20261109-r31-cli-manpage-after-consolidation, t-20261114-r28-cli2-audit-events, t-20261114-r28-cli2-cli-docs, t-20261114-r28-cli2-env-delete]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151965104789", "https://github.com/mcpdev80/baseharbor/actions/runs/49395573492/job/152035091438", "https://github.com/mcpdev80/baseharbor/actions/runs/49391985790/job/152024705206", "https://github.com/mcpdev80/baseharbor/commit/dde4275d9c0393ee92fb2dd5789a9f0ab7e08750"]
kanban_scope: ["@read-only"]
kanban_acceptance: ["Build a read-only evidence map for the final 0.4.28 CLI acceptance against the published owner brief, command map, code entry index, and current dependent cards.", "Map the 154-command migration and safety matrix, local/remote/runtime evidence, documentation, and CI-routing criteria to existing sources and current evidence; mark what remains gated by each open prerequisite.", "Keep dependencies on 0431-008, 0428-058, 0428-070, and 0428-055 unchanged. No reviews, tests, CI, edits, acceptance, merges, or release actions."]
---

- [x] t-20261114-r28-cli2-final-acceptance · CLI redesign: Coordinate final review and acceptance #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151965104789), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49395573492/job/152035091438), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49391985790/job/152024705206), [proof 4](https://github.com/mcpdev80/baseharbor/commit/dde4275d9c0393ee92fb2dd5789a9f0ab7e08750)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261109-r31-cli-manpage-after-consolidation](t-20261109-r31-cli-manpage-after-consolidation.md), [t-20261114-r28-cli2-audit-events](t-20261114-r28-cli2-audit-events.md), [t-20261114-r28-cli2-cli-docs](t-20261114-r28-cli2-cli-docs.md), [t-20261114-r28-cli2-env-delete](t-20261114-r28-cli2-env-delete.md)  
**Required by:** [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md), [t-20261114-r28-cli2-coordination](t-20261114-r28-cli2-coordination.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Coordinate final review and acceptance. Follow the [owner working brief](../evidence/cli-redesign-20261114/brief.md), [command mapping](../evidence/cli-redesign-20261114/command-map.md) and [code entry index](../evidence/cli-redesign-20261114/code-entry-index.md); revalidate current `develop` and the owner-approved contract. This task is a bounded slice of existing umbrella `t-20261114-r28-cli-command-semantics`, not a second independent product.

## Scope

Coordinator collects exact-SHA PRs, audit outputs, ownership and CI routing, reviews every slice and merged behavior against owner brief, and submits to review worker/Owner-delegated Maintainer for actual review and merges.

## Entry points and ownership

- Starting points: `planning evidence and coordination only; no shared product files`. Verify exact current lines before changing files.
- Own only this slice and its dedicated tests; coordinate shared file writes and interface changes through the coordinator. `cmd/baha/commands.go`, shared parser/machine registry, `.github/**`, release notes and generated indexes are reserved for their respective integration/CI owners. Do not edit another worker's reserved files concurrently.
- One task/branch/PR per worker. Stop when dependency or safe behavior is undecided; do not guess or quietly weaken policy. No Console/Node Connector public repo implementation.

## Acceptance

All preceding cards accepted, no silent failure/skips; independently review 154-command migration/flags and safety matrix, real runtime/remote evidence where needed; record merge SHA/checks and remaining blockers. No release/tag authority.

- Preserve authorization, ownership, consent, plan/preflight/apply/verify and semantic parity across supported interfaces. Unimplemented/unverified capabilities must be explicit; no secret values in Git, logs, audit or normal machine output.
- Use English CLI UX and actionable guided/noninteractive failures. Apply owner rule: as little as possible, as much as necessary.

## Required checks and handoff

- Before coding list exact test IDs/packages and fixture/runtime requirements for this slice; execute appropriate focused tests and record actual results at exact candidate SHA. If native Docker/Podman, real TLS or cross-repo proof is required by changed risk, unit fakes are not a substitute.
- Map every added/changed test to an existing CI check or native gate and its trigger. If routing is missing, coordinate with the CI owner and block acceptance until actual execution is proven. No parallel CI framework or indiscriminate full matrix.
- Handoff exact branch/PR/commit, tests → check/gate → trigger → actual result, remaining gaps, dependencies and shared-file conflicts. review worker/Owner-delegated Maintainer reviews and merges only after actual checks; never claim an independent review that did not occur. No release/tag authorized.

## Handoff

Planned and unassigned. No product implementation or acceptance yet.

## Exact CLI acceptance evidence

The integrated [CLI changes](https://github.com/mcpdev80/baseharbor/pull/2028) passed their [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151965104789), including the native Docker and rootless Podman Observability jobs. [Core #2040](https://github.com/mcpdev80/baseharbor/pull/2040) supplies the [protected remote and two-device attachment evidence](https://github.com/mcpdev80/baseharbor/actions/runs/49391985790/job/152024705206). The [manual integration](https://github.com/mcpdev80/baseharbor/pull/2038) supplies the installer, documentation and help checks. The separate team acceptance card still owns concurrent mutation, replay, revocation and installation isolation.

The technical self-review matched the owner brief and migration command map against the [integrated Core revision](https://github.com/mcpdev80/baseharbor/commit/dde4275d9c0393ee92fb2dd5789a9f0ab7e08750), the generated help inventory and the English and German references. The 154-command migration brief is the historical starting inventory. At this revision, the help golden covers 306 executable paths. The generated EN and DE indexes each contain 311 command entries. The counts measure different registry surfaces.

The focused integrated run executed `TestCorelessPlanCLIJSONMCPParityAndStableIdentity`, `TestCLIManPageMatchesHelp`, `TestCompletionEnvironmentValues`, `TestUnifiedEnvironmentWizardRoutes`, `TestCLIHelpGoldenMatchesEveryExecutableHelpInvocation`, `TestMachineDocumentationTracksRegistryAndCommandTree`, `TestMCPEnvironmentDestroyRequiresExactPlanAndDeletionConsent` and `TestUnifiedCLIRoutesPreserveLegacyAuthority`. All passed. Audit events, environment deletion and CLI references retain their own accepted records. The release has separate preparation and qualification.
