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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Ship the unified command structure for BaseHarbor v0.4.28. Use the owner working brief, command mapping and reviewed contract to…"
kanban_title: 0428-069 · Register unified command tree
priority: high
depends_on: [t-20261114-r28-cli2-app-data, t-20261114-r28-cli2-app-export, t-20261114-r28-cli2-app-interact, t-20261114-r28-cli2-app-status, t-20261114-r28-cli2-context-shell, t-20261114-r28-cli2-source-pull, t-20261114-r28-cli2-wizard-env, t-20261114-r28-cli2-wizard-platform, t-20261214-unified-cli-trusted-admission, t-20261214-unified-cli-ha-catalog-admission, t-20261214-unified-cli-access-test-admission]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2028, mcpdev80/baseharbor#2049]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2028@94a64619c454e23c9c1cf8099445e62aa8410c04", "mcpdev80/baseharbor#2049@e9ee63808b3bc467c2dd2fd54cb7cef150b2d484"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151965104789", "https://github.com/mcpdev80/baseharbor/commit/2e5e75f7511c1dc1d22781ae43894478430afdf8", "https://github.com/mcpdev80/baseharbor/actions/runs/49458920142/job/152269131551", "https://github.com/mcpdev80/baseharbor/commit/9b3aa259e4b5c3b52b2b684a179bf79cefbb1361"]
kanban_scope: ["Shared Core command tree and machine operation registration", "Help, completion, generated command indexes and dedicated CLI and machine parity tests", "Existing source and test selection for the changed registrations"]
kanban_acceptance: ["Publish only the canonical command paths and supported options. Retire replaced CLI paths and compatibility flags.", "Use the same canonical command grammar in JSON mode. Advertise and accept only canonical operation names in MCP and Machine HTTP. Preserve authorization and consent semantics.", "Verify current EN/DE Pages, installation instructions, examples, generated help, completion and manuals. Qualify affected Core and Demo consumers with the existing selected native Docker and Podman checks on the exact candidate."]
---

- [x] t-20261114-r28-cli2-cli-integration · CLI redesign: Register unified command tree #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2028](https://github.com/mcpdev80/baseharbor/pull/2028), [baseharbor#2049](https://github.com/mcpdev80/baseharbor/pull/2049)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151965104789), [proof 2](https://github.com/mcpdev80/baseharbor/commit/2e5e75f7511c1dc1d22781ae43894478430afdf8), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49458920142/job/152269131551), [proof 4](https://github.com/mcpdev80/baseharbor/commit/9b3aa259e4b5c3b52b2b684a179bf79cefbb1361)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md), [t-20261114-r28-cli2-app-export](t-20261114-r28-cli2-app-export.md), [t-20261114-r28-cli2-app-interact](t-20261114-r28-cli2-app-interact.md), [t-20261114-r28-cli2-app-status](t-20261114-r28-cli2-app-status.md), [t-20261114-r28-cli2-context-shell](t-20261114-r28-cli2-context-shell.md), [t-20261114-r28-cli2-source-pull](t-20261114-r28-cli2-source-pull.md), [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md), [t-20261114-r28-cli2-wizard-platform](t-20261114-r28-cli2-wizard-platform.md), [t-20261214-unified-cli-trusted-admission](t-20261214-unified-cli-trusted-admission.md), [t-20261214-unified-cli-ha-catalog-admission](t-20261214-unified-cli-ha-catalog-admission.md), [t-20261214-unified-cli-access-test-admission](t-20261214-unified-cli-access-test-admission.md)  
**Required by:** [t-20261109-r31-cli-manpage-after-consolidation](t-20261109-r31-cli-manpage-after-consolidation.md), [t-20261214-demo-unified-cli-fixture](t-20261214-demo-unified-cli-fixture.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2028](https://github.com/mcpdev80/baseharbor/pull/2028), [baseharbor#2049](https://github.com/mcpdev80/baseharbor/pull/2049)  
**Source:** 
<!-- /generated:links -->

## Goal

Ship the unified command structure for BaseHarbor v0.4.28. Use the [owner working brief](../evidence/cli-redesign-20261114/brief.md), [command mapping](../evidence/cli-redesign-20261114/command-map.md) and [reviewed contract](../evidence/cli-redesign-20261114/contract/cli-command-contract-v1.md) to identify existing capabilities and their current destinations.

The December 15 release decision retires replaced public command paths and compatibility flags for v0.4.28. The same grammar applies to CLI JSON invocations. MCP and Machine HTTP expose the canonical operation names. Keep the existing authority, consent, ownership checks and operation semantics. Current examples and automated consumers must use the public command and operation names shipped by the candidate.

## Scope

The independently startable step is a read-only routing baseline. Keep its written results in this planning card. Pin Core `develop` to `8141ea8f3096624db2027826f10b4f3c66863442` and use the current registration/help sources `cmd/baha/testdata/cli-help-golden.txt`, `cmd/baha/commands.go`, `cmd/baha/app.go` and `cmd/baha/completion.go`, together with `cmd/baha/machine_coverage.go`, the owner working brief, command mapping and code-entry index. Record the current handler, resource, Target/environment selection, mutability and consent boundary, proposed destination and existing check/source for each entry. This update is written planning evidence only: it does not edit Core, start shared registration, run product tests or CI, or merge anything.

The routing audit recorded three destructive paths at the [historical Core baseline](https://github.com/mcpdev80/baseharbor/tree/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha). Root `baha destroy` calls `runtimeDestroyCommand` for the whole installation. `baha app destroy` is registered by `configuredApplicationCommand` and dispatches to `appDestroyCommand` for a single application. `baha env destroy` is registered by `envDestroyCommand`, scopes impact to the selected environment, defaults to keeping data, and requires separate consent for deletion. Use these as the first entries in the baseline before expanding to the remaining legacy routes.

After the prerequisites and applicable contract decisions are settled, integrate the top-level `app`, `env`, `target`, `context`, `platform`, `access` and `system` tree with one shared-registration owner.

## Routing inventory evidence

The [completed read-only routing inventory](../evidence/0428-069-routing-inventory.md) records all 185 Core help paths at `8141ea8f3096624db2027826f10b4f3c66863442`, with shipped usage and flags, machine classification and proposed destinations. The 185 golden help paths match the 185 paths in the Plan inventory. The generated `docs/reference/cli-machine-coverage.md` has 187 data rows: 104 semantic, 64 presentation, 17 excluded and 2 aliases. The inventory remains the per-path evidence; this card records the exact-head reconciliation and semantic cross-check below.

### Current-baseline semantic audit

The read-only CLI routing baseline was completed on Core `8141ea8f3096624db2027826f10b4f3c66863442`. Its result maps the registered 185-command help surface by resource, Target/environment defaults, mutability, consent and next-step guidance; that audit intentionally created no file, PR or CI artifact. The following points are the routing-baseline inputs taken from that completed evidence:

- **Semantic coverage.** `cmd/baha/testdata/cli-help-golden.txt` is the authoritative current help inventory with 185 command paths. `docs/reference/cli-machine-coverage.md` has 187 rows: 104 semantic, 64 presentation, 17 excluded and 2 aliases. The inventory count is 185 golden help paths; the generated reference has its own row count, including the two explicit aliases `baha app workspace paths` and `baha workspace paths` (`cmd/baha/app_workspace_source_model.go`).
- **Resource, Target and environment defaults.** Application lifecycle entries use the effective Target chain (explicit override, `BASEHARBOR_TARGET`, persisted selection, configured default, unique configured target, then implicit local), with ambiguous selection refused fail-closed. `baha env destroy` resolves Target through the same selection seam but takes the environment from its positional NAME or `BASEHARBOR_ENVIRONMENT` and refuses a missing environment; it does not infer an implicit `dev` for this command. Root installation destroy spans all configured Targets. The card does not treat the owner's proposed name-independent environment policy as shipped merely because a command accepts a name.
- **Mutability and consent.** Read-only/status/preflight/help paths do not mutate. Application and installation destruction render concrete impact plans, preserve shared/foreign/unverified resources, authorize the owning domain and require explicit consequence consent; `--yes` is not a substitute for destructive data-deletion consent. Environment destroy defaults to KEEP and requires separate explicit consent for DELETE DATA, fails closed on ambiguous ownership/impact and retains the environment identity for retry after an incomplete failure. Candidate-digest and stale-impact refusals are part of the existing boundary that shared registration must preserve.
- **Next-step guidance.** Current refusals generally identify the concrete repair (`target activate NAME`, `BASEHARBOR_TARGET`, a valid application/environment selector, or the destructive re-run/consent path). Shared registration must retain those actionable messages rather than replacing them with generic parser failures.
- **Registration mismatches.** `app maintenance` is implemented in `cmd/baha/app_maintenance_client.go:31` but is not registered in `cmd/baha/commands.go`, `cmd/baha/app.go`, the 185-path golden surface or the 187-row generated reference; it is therefore an unresolved owner-reserved registration mismatch, not a current integrated command. Completion still hard-codes `dev/test/prod` at `cmd/baha/completion.go:84-89`, and the completed audit also records that `baha use` and `baha target activate` persist the same selection while the proposed `context use` routing collides with that existing behavior. These are audit findings for the later integration, not authorization to edit shared registration now.

Seven prerequisites are integrated. [0428-064](t-20261114-r28-cli2-app-data.md) is accepted on Core [`1491aabd45c4336e396576c2109c78074858ef3c`](https://github.com/mcpdev80/baseharbor/commit/1491aabd45c4336e396576c2109c78074858ef3c). Comparing its integrated help snapshot with the routing baseline leaves the same 185 command paths. Only the existing `baha app secret`, `baha app secret list`, and `baha app secret set` help sections changed. The command registration, completion, and machine coverage source files are identical to the routing baseline. Product integration still requires acceptance of [0428-066](t-20261114-r28-cli2-wizard-env.md). Keep the compatibility aliases documented in the inventory through the agreed period.

## Verified prerequisites and implementation scope

[Core #2024](https://github.com/mcpdev80/baseharbor/pull/2024) supplies the accepted app-data and TLS work. [Core #1999](https://github.com/mcpdev80/baseharbor/pull/1999) supplies the accepted environment wizard and application association handlers at [Develop `c2685fef`](https://github.com/mcpdev80/baseharbor/commit/c2685fef3ece40b99f0b004effa91f983ca39fa6). The read-only routing inventory remains the baseline for the product work.

Use the existing command and operation implementations for the canonical paths. Preserve the existing structured result and authorization semantics where multiple legacy routes share a proposed destination. The local workload and consent classification must follow the actual operation when its command path changes. Per-terminal context and persisted Target selection retain their separate behavior.

Keep this product change in one Core PR for the shared CLI and machine registration, completion, help, generated indexes and tests. The approved environment-destroy disposition in this card owns its semantic command registration and selected parity checks. The already accepted handler behavior and release workflows stay with their existing owners.

## Compatibility dispositions

The technical decisions from 2026-12-12 resolve the three questions raised by the [routing inventory published in Plan PR #342](https://github.com/mcpdev80/baseharbor-plan/pull/342). Publish these dispositions before integration or wiring.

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

The baseline identifies verified existing behavior, candidate-only destinations and unresolved decisions with sources. The full integration waits for acceptance of the environment-wizard and app-setup handlers in 0428-066. The read-only baseline records the accepted app-data handlers and current help, and leaves shared registration to the integration step.

For final acceptance, every legacy help path and flag has an explicit disposition. Verify the unified grammar, guided entry, completions, generated help/indexes and parity of supported CLI/JSON/MCP operations on the exact candidate. Exercise the destructive paths with scope and consent assertions, including actionable noninteractive errors and unchanged state on denial. Record any intentionally CLI-only behavior in the command coverage inventory. Any compatibility change with an unresolved disposition requires a recorded decision before wiring it.

- Preserve authorization, ownership, consent, plan/preflight/apply/verify and semantic parity across supported interfaces. Unimplemented/unverified capabilities must be explicit; no secret values in Git, logs, audit or normal machine output.
- Use English CLI UX and actionable guided/noninteractive failures. Apply owner rule: as little as possible, as much as necessary.

## Required checks and handoff

- **Test binding (contract/REQUIRED-set).** Put any added or changed Go contract tests that protect this card's acceptance invariants in `REQUIRED_CLIENT_TESTS` in `scripts/pr-go-unit-shard.py:15` in the same product PR. Ordinary unit tests use package discovery. The read-only baseline introduces no tests and runs no product checks.
- Existing `./cmd/baha` seams include `TestCLIHelpGoldenMatchesEveryExecutableHelpInvocation` (`help_golden_invocation_test.go`, checked-in golden file), `TestCompletionAfterSubcommandSpaceReturnsChildren` (`completion_test.go`), `TestMachineDocumentationTracksRegistryAndCommandTree` (`machine_documentation_test.go`, checked-in generated reference), and `TestCorelessPlanCLIJSONMCPParityAndStableIdentity` (`app_coreless_machine_test.go`, local Core-less fixture). Verify that the trusted plan for a non-draft develop PR selects `PR · Go unit` for these command-tree changes. The non-draft develop PR unit route is in `.github/workflows/ci.yml:1668`; the generic `cli-guided-tests` route at `.github/workflows/ci.yml:1757` only runs `^TestGuided`. The [trusted selector](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-plan.py#L1352-L1378) treats shared registration/execution changes as mixed source requiring independent diff review.
- Preserve the [existing native mappings](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-coverage.json). Help golden source changes select both data-capabilities gates. The environment destroy registration seam has both Core-less lifecycle integration gates and `TestEnvironmentDestroyNativeLifecycle`. Recheck the exact changed paths and triggers against the trusted plan, including any affected native behavior or cross-repository qualification. Record test → check/gate → trigger → actual execution result at the exact candidate SHA before acceptance.

## Canonical-only integration

[Core #2049](https://github.com/mcpdev80/baseharbor/pull/2049) implements the release command structure and updates the help, manual, machine API and documentation. `baha context clear --persisted` restores explicit saved Target recovery under the canonical command tree. The [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49458920142/job/152269131551) passed at Core head `e9ee63808b3bc467c2dd2fd54cb7cef150b2d484`, GitHub integration `f69740481dd284ae6efa25c1ce09a125d881dc8d`. The [accepted Develop merge](https://github.com/mcpdev80/baseharbor/commit/9b3aa259e4b5c3b52b2b684a179bf79cefbb1361) matches the tested tree `41271a38332254fa6afdb4be40fb7eba72aaaee9`. The candidate passed the public contracts and selected native Docker and rootless Podman checks, including Docker backup and restore with authenticated verification of the recovered log entry. The [paired Demo acceptance](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49458030249) passed with this Core head.

## Historical integration evidence

Core PR [#2028](https://github.com/mcpdev80/baseharbor/pull/2028) at head `94a64619c454e23c9c1cf8099445e62aa8410c04` ran [CI · Source & Quality](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111) on integration `da87aa510b5b337284b99e00004bdf6bfe285adf` with tree `4804057ecebe0ae23c92488dccaab0fb39d12236`.

- The exact generated help preserves all 185 legacy paths and every option token listed in their baseline usage. It records 306 paths and 311 matching English and German machine-coverage entries, including the alias rows. The three historical proposed connectivity subcommands have no corresponding registration. The established top-level `baha connect`, `baha disconnect`, and `baha connections` retain their executable routes. `baha app pull` documents `--up` as an option. [CLI help snapshot](https://github.com/mcpdev80/baseharbor/blob/da87aa510b5b337284b99e00004bdf6bfe285adf/cmd/baha/testdata/cli-help-golden.txt) · [machine coverage](https://github.com/mcpdev80/baseharbor/blob/da87aa510b5b337284b99e00004bdf6bfe285adf/docs/reference/cli-machine-coverage.md)
- The required [CLI shards](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111), [public contracts](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151944515641), and [documentation audit](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151943797307) passed. The machine index records `baseharbor.env.destroy` as a semantic CLI JSON and typed MCP operation with explicit impact preview, confirmation, and separate permanent data consent.
- `TestEnvironmentDestroyNativeLifecycle` ran and passed on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151943915289) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151943915279). The selected Demo Observability checks passed on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151944987408) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151944987534) with [verified Demo source `1424693feab626a2f9ad813a90054e5014558bbd`](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151944008854).

- [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151965104789) completed successfully, including selected Docker and [rootless Podman Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151944987282). The protected squash merge [`2e5e75f7511c1dc1d22781ae43894478430afdf8`](https://github.com/mcpdev80/baseharbor/commit/2e5e75f7511c1dc1d22781ae43894478430afdf8) has the same tree as the tested integration.

## Demo handoff

The isolated local Demo MCP contract against this verified Core tree passed with the updated fixture inventory. [0428-447](t-20261214-demo-unified-cli-fixture.md) tracks the separate hosted Demo PR checks and the immutable Demo input for release qualification.
