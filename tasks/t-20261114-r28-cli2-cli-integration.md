---
id: t-20261114-r28-cli2-cli-integration
card_number: 0428-069
card_short_title: Register unified command tree
type: task
areas: [cli, architecture]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: Register the unified CLI tree and preserve the behavior of legacy invocations through the agreed compatibility period. Reconcile…
kanban_title: 0428-069 · Register unified command tree
priority: high
depends_on: [t-20261114-r28-cli2-app-data, t-20261114-r28-cli2-app-export, t-20261114-r28-cli2-app-interact, t-20261114-r28-cli2-app-status, t-20261114-r28-cli2-context-shell, t-20261114-r28-cli2-source-pull, t-20261114-r28-cli2-wizard-env, t-20261114-r28-cli2-wizard-platform]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["@read-only"]
kanban_acceptance: ["Pin Core develop and map the existing legacy command paths and flags to their handlers, safety boundaries, proposed destinations, and existing check routes.", "Keep app-data and environment-wizard entries pending until 0428-064 and 0428-066 are accepted. Require a reviewed candidate for shared registration, help, completion, command indexes, and machine parity."]
---

- [ ] t-20261114-r28-cli2-cli-integration · CLI redesign: Register unified command tree #task #release/v0-4-28 #status/planned #view/waiting #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md), [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md), [t-20261114-r28-cli2-app-export](t-20261114-r28-cli2-app-export.md), [t-20261114-r28-cli2-app-interact](t-20261114-r28-cli2-app-interact.md), [t-20261114-r28-cli2-app-status](t-20261114-r28-cli2-app-status.md), [t-20261114-r28-cli2-context-shell](t-20261114-r28-cli2-context-shell.md), [t-20261114-r28-cli2-source-pull](t-20261114-r28-cli2-source-pull.md), [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md), [t-20261114-r28-cli2-wizard-platform](t-20261114-r28-cli2-wizard-platform.md)  
**Required by:** [t-20261109-r31-cli-manpage-after-consolidation](t-20261109-r31-cli-manpage-after-consolidation.md)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Register the unified CLI tree and preserve the behavior of legacy invocations through the agreed compatibility period. Reconcile current Core `develop` with the [owner working brief](../evidence/cli-redesign-20261114/brief.md), [command mapping](../evidence/cli-redesign-20261114/command-map.md), [code entry index](../evidence/cli-redesign-20261114/code-entry-index.md) and [reviewed contract](../evidence/cli-redesign-20261114/contract/cli-command-contract-v1.md). This is the shared-registration slice of the [CLI redesign](t-20261114-r28-cli-command-semantics.md).

## Scope

The independently startable step is a read-only routing baseline. Keep its written results in this planning card. Pin Core `develop` and inventory the currently shipped command paths and flags from `cmd/baha/testdata/cli-help-golden.txt`, `cmd/baha/commands.go` and `cmd/baha/completion.go`. Use `cmd/baha/machine_coverage.go` to distinguish machine operations from CLI-only presentation. Record the current handler, target or environment selection, mutation and consent boundary, proposed destination, and source or check for each entry. Mark pending handlers and unresolved compatibility or deprecation decisions explicitly.

Start with the three destructive paths at the [verified Core baseline](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/cmd/baha/commands.go). Root `baha destroy` calls `runtimeDestroyCommand` for the whole installation. `baha app destroy` is registered by `configuredApplicationCommand` and dispatches to `appDestroyCommand` for a single application. `baha env destroy` is registered by `envDestroyCommand`, scopes impact to the selected environment, defaults to keeping data, and requires separate consent for deletion. Use these as the first entries in the baseline before expanding to the remaining legacy routes.

After the prerequisites and applicable contract decisions are settled, integrate the top-level `app`, `env`, `target`, `context`, `platform`, `access` and `system` tree with one shared-registration owner.

## Routing inventory evidence

The [completed read-only routing inventory](../evidence/0428-069-routing-inventory.md) records all 185 Core help paths at `b5c6d05663071ff0b00d053d6fa5e98e801ca1dd`, with shipped usage and flags, machine classification and proposed destinations. It details the scope, consent boundaries and existing check routes for installation, application and environment destroy.

Six prerequisites are integrated. Product integration still requires acceptance of [0428-064](t-20261114-r28-cli2-app-data.md) and [0428-066](t-20261114-r28-cli2-wizard-env.md). Keep the compatibility aliases documented in the inventory through the agreed period.

## Compatibility dispositions

Professor X's decisions from 2026-12-12 resolve the three questions raised by the [routing inventory published in Plan PR #342](https://github.com/mcpdev80/baseharbor-plan/pull/342). Publish these dispositions before integration or wiring.

> 1. Semantic machine coverage: classify baha env destroy as semantic operation env.destroy and expose the same operation through CLI/JSON/MCP, following plan → preflight → apply → verify. JSON preview alone does not count as semantic coverage. Preserve ownership checks, fail-closed handling of ambiguous impact, the KEEP default, and distinct explicit consent for deleting data.
>
> 2. Command map: map the legacy baha env destroy to canonical baha env destroy, retaining the existing top-level env group and leaf. It is an environment lifecycle operation, not app setup or platform. Preserve current environment selection and consent behavior.
>
> 3. Completion: remove hard-coded dev/test/prod candidates. Complete from the selected target’s configured environment names; when target/config is unavailable, return no synthetic environment candidates. This follows the contract’s name-independent policy/authorization model.

## Entry points and ownership

- Bound the later product diff to registration in `cmd/baha/commands.go` and `cmd/baha/app.go`, shared help/completion, their dedicated tests and generated help/command indexes. Coordinate any parser or `cmd/baha/machine_coverage.go` change with its owner on the exact candidate. Handler and domain implementations, workflow changes and release notes belong to their respective owners.
- [0428-064](t-20261114-r28-cli2-app-data.md) owns the app-data and TLS behavior. Core currently registers `app env`, `app creds`, `app secret` and `app tls` separately. The accepted app-data handlers and their coverage are required before wiring those destinations.
- [0428-066](t-20261114-r28-cli2-wizard-env.md) owns environment wizard and app setup behavior. [Core PR #1999](https://github.com/mcpdev80/baseharbor/pull/1999) changes `cmd/baha/commands.go`, `cmd/baha/app.go` and `cmd/baha/machine_coverage.go`. At head `207685a88c211f2c991bcacb569e38ca8d33bdb8`, [PR · Trusted Plan](https://github.com/mcpdev80/baseharbor/actions/runs/48875179658/job/150301866598) failed because the native minima changes require independent exact PR/base/head approval. Selected native checks were skipped. Use the accepted integration commit to settle the shared registrations.
- [0428-070](t-20261114-r28-cli2-cli-docs.md) owns its EN/DE existing-command guidance and examples independently. Defer shared help, completion and the final command indexes to the integrated tree.

## Acceptance

The baseline identifies verified existing behavior, candidate-only destinations and unresolved decisions with sources. The full integration remains waiting on the eight prerequisites above. Six are accepted and integrated. The app-data and environment-wizard entries require their accepted handlers before full command-tree acceptance.

For final acceptance, every legacy help path and flag has an explicit disposition. Verify the unified grammar, guided entry, completions, generated help/indexes and parity of supported CLI/JSON/MCP operations on the exact candidate. Exercise the destructive paths with scope and consent assertions, including actionable noninteractive errors and unchanged state on denial. Record any intentionally CLI-only behavior in the command coverage inventory. Any compatibility change with an unresolved disposition requires a recorded decision before wiring it.

- Preserve authorization, ownership, consent, plan/preflight/apply/verify and semantic parity across supported interfaces. Unimplemented/unverified capabilities must be explicit; no secret values in Git, logs, audit or normal machine output.
- Use English CLI UX and actionable guided/noninteractive failures. Apply owner rule: as little as possible, as much as necessary.

## Required checks and handoff

- **Test binding (contract/REQUIRED-set).** Put any added or changed Go contract tests that protect this card's acceptance invariants in `REQUIRED_CLIENT_TESTS` in `scripts/pr-go-unit-shard.py` in the same product PR. Ordinary unit tests use package discovery. The read-only baseline introduces no tests and runs no product checks.
- Existing `./cmd/baha` seams include `TestCLIHelpGoldenMatchesEveryExecutableHelpInvocation` (`help_golden_invocation_test.go`, checked-in golden file), `TestCompletionAfterSubcommandSpaceReturnsChildren` (`completion_test.go`), `TestMachineDocumentationTracksRegistryAndCommandTree` (`machine_documentation_test.go`, checked-in generated reference), and `TestCorelessPlanCLIJSONMCPParityAndStableIdentity` (`app_coreless_machine_test.go`, local Core-less fixture). Verify that the trusted plan for a non-draft develop PR selects `PR · Go unit` for these command-tree changes. The generic `cli-guided-tests` route only runs `^TestGuided`. The [trusted selector](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/scripts/pr-gate-plan.py#L1352) treats shared registration/execution changes as mixed source requiring independent diff review.
- Preserve the [existing native mappings](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/scripts/pr-gate-coverage.json). Help golden source changes select both data-capabilities gates. The environment destroy registration seam has both Core-less lifecycle integration gates and `TestEnvironmentDestroyNativeLifecycle`. Recheck the exact changed paths and triggers against the trusted plan, including any affected native behavior or cross-repository qualification. Record test → check/gate → trigger → actual execution result at the exact candidate SHA before acceptance.

## Handoff

The read-only baseline can advance while integration waits. Use reviewed heads, successful mandatory checks and verified merge witnesses to record prerequisite and integration acceptance.
