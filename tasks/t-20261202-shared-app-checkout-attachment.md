---
id: t-20261202-shared-app-checkout-attachment
card_number: 0428-423
card_short_title: explicitly attach a checkout
type: task
areas: [identity]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
progress_source: symphony
kanban_summary: "An authorized second checkout can explicitly attach to the same installation's application as the first checkout. Both resolve…"
kanban_title: 0428-423 · explicitly attach a checkout
priority: normal
depends_on: [t-20261214-cli-attachment-required-checks]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1969", "mcpdev80/baseharbor#1978"]
merge_heads: ["mcpdev80/baseharbor#1978@1e21cd163e28ecfa89dc5820f0fcc9a2fb67f39a", "mcpdev80/baseharbor#1969@621ee82b6df6d9b2413f0a49a5d177d2e8bbc0d5"]
sources: ["mcpdev80/baseharbor#777"]
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1388", "https://github.com/mcpdev80/baseharbor/blob/develop/cmd/baha/app_repository_identity.go", "https://github.com/mcpdev80/baseharbor/pull/1937", "https://github.com/mcpdev80/baseharbor/pull/1969", "https://github.com/mcpdev80/baseharbor/pull/1978"]
kanban_scope: [cmd/baha/app_repository_identity.go, cmd/baha/app_repository_identity_test.go, cmd/baha/application_adoption.go, cmd/baha/application_adoption_test.go, cmd/baha/mcp_adoption_tools.go, internal/application/identity_resolution.go, internal/application/app_binding_contract_test.go]
kanban_acceptance: ["A second authorized checkout can explicitly attach to an existing application identity at the same installation, Target, and environment; it observes the canonical Core-assigned app ID and current revision without creating a per-checkout duplicate.", "Resolve the attachment by explicit installation + application ID + Target + environment. Names, paths, and Git URLs may aid discovery but never grant authorization; ambiguous or unauthorized cross-installation attachment fails closed.", "Add focused positive, negative, authorization, ambiguity, and concurrent attachment regressions; register contract tests through the existing Core REQUIRED_CLIENT_TESTS or package equivalent and prove the selected existing CI route executes them without skips.", "Keep implementation within BaseHarbor Core. Do not add a Demo fixture, new CI framework, credentials/secrets transfer, or broad multi-user/revocation semantics; card 0427-059 owns the Demo two-client fixture and its Docker/Podman qualification."]
kanban_followup_needed: ""
---

- [x] t-20261202-shared-app-checkout-attachment · Identity: explicitly attach a checkout to an existing application #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/identity #kind/task
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1969](https://github.com/mcpdev80/baseharbor/pull/1969), [baseharbor#1978](https://github.com/mcpdev80/baseharbor/pull/1978)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1388), [proof 2](https://github.com/mcpdev80/baseharbor/blob/develop/cmd/baha/app_repository_identity.go), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1937), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1969), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1978)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-cli-attachment-required-checks](t-20261214-cli-attachment-required-checks.md)  
**Required by:** [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md)  
**Priority:** normal  
**PRs:** [baseharbor#1969](https://github.com/mcpdev80/baseharbor/pull/1969), [baseharbor#1978](https://github.com/mcpdev80/baseharbor/pull/1978)  
**Source:** [baseharbor#777](https://github.com/mcpdev80/baseharbor/issues/777)
<!-- /generated:links -->

## Goal

An authorized second checkout can explicitly attach to the same installation's application as the first checkout. Both resolve the same Core-assigned application ID and current revision through the canonical identity authority, without relying on checkout-local identity stores or guessing from an alias.

## Scope

- In scope: `cmd/baha/app_repository_identity.go`, `cmd/baha/app_repository_identity_test.go`, `cmd/baha/application_adoption.go`, `cmd/baha/application_adoption_test.go` (new if required), `internal/application/identity_resolution.go`, and `internal/application/app_binding_contract_test.go` for the callable Core application identity/attachment path and focused regressions. Use the existing `baseharbor.app.adopt` tool in `cmd/baha/mcp_adoption_tools.go` for the public entry point, with a separate attachment selector that carries the Core-assigned application ID. Keep the authored Application Intent contract's rejection of supplied system-owned IDs.
- Out of scope: Demo test fixture and gate wiring (0427-059), broad collaborative editing or revocation policy, transferring private Target secrets to clients, and release qualification.

## Acceptance

- A second authorized checkout explicitly resolves the same canonical application ID and current revision after the first checkout changes the application.
- The binding is constrained to installation + application ID + Target + environment; names, paths, or repository URLs alone cannot select or authorize an attachment.
- Cross-installation, unauthorized, stale, and ambiguous requests fail closed without creating a duplicate identity or mutating deployment state.
- Concurrent explicit attachment converges on the same canonical identity without duplicate registration or mutation.
- Exercise the attachment through the registered MCP tool from independent client sessions. Name each exact test, its existing CI selector and trigger, and passing exact-head results in the handoff.

## Required checks

- Implement and regress the Core attachment path in the owning source and test packages. Keep tests focused on identity resolution and authorization; no live runtime is required unless implementation changes runtime behavior.
- Bind contract tests through the existing `REQUIRED_CLIENT_TESTS`/package equivalent in the same PR. Do not add a new gate or broaden global PR matrices.
- Prove exact source SHA -> test ID -> existing check -> trigger -> run URL/outcome; required tests must execute without skips and succeed on the candidate.

## Dependencies and file ownership

- Owned files or areas: the named application identity/adoption files, tests and existing MCP adoption entry point.
- Shared files: coordinate any shared CI catalog/selector changes with its owner; keep Demo files owned by 0427-059.

## Handoff

- Planning follow-up created 2026-12-02 after technical handoff for 0427-059. No product implementation or PR exists yet.
- Source contract is grounded in accepted Core task 0427-014 / PR #1388; current `develop` `df7b974c0a3c4dc67d7595465f27bc710509acb8` has no callable explicit cross-checkout attachment path satisfying the two-client acceptance. Demo fixture and runtime qualification remain with 0427-059.

## Development reset disposition

[#1937](https://github.com/mcpdev80/baseharbor/pull/1937) was closed unmerged at `846ceb8895d9836efe71e7c2c59622db511c538c`. Exact review found that target matching reused the stored record's Target where it should check the requested Target. The current checks did not qualify the candidate, and the focused foreign-Target and concurrent attachment cases required by this card were missing. The product card returns to Planned with no active candidate. The existing installation, application, Target and environment acceptance criteria remain the basis for the replacement.

## Active product candidate and CI prerequisite

**Product PR:** [#1969](https://github.com/mcpdev80/baseharbor/pull/1969) (open draft) implements the explicit checkout attachment path. It adds the attachment contract in `internal/application/identity_resolution.go` and focused regressions in `internal/application/app_binding_contract_test.go`. The PR binds the source/test pair to the existing Docker/Podman data-capabilities gates through the catalog. Head at dispatch: `9234990c0b25c99c66da6680d9655e2bca2a5a9a`.

**CI prerequisite:** [#1978](https://github.com/mcpdev80/baseharbor/pull/1978) (open) qualifies the exact identity-attachment pair in the trusted planner. It maps only `internal/application/identity_resolution.go` together with `internal/application/app_binding_contract_test.go` to the existing application contract and Docker/Podman data-capabilities checks. This is the trusted-base prerequisite for #1969: after #1978 is integrated into `develop`, #1969 must be updated with its two valid candidate gates and its existing required checks rerun.

Both PRs remain open. No merge, acceptance, or qualification is implied by their existence.

## In Progress — 2026-12-11

Dispatched for implementation. Binding sequence: rebase and integrate CI prerequisite #1978 first, then update product PR #1969 with its two valid candidate gates and rerun its existing required checks before acceptance.

## Independent review and integration of CI prerequisite #1978

The independent review of the trusted-planner prerequisite PR [#1978](https://github.com/mcpdev80/baseharbor/pull/1978) completed with APPROVE at exact head `1e21cd163e28ecfa89dc5820f0fcc9a2fb67f39a`, and the PR merged into `develop` as merge commit [d8454d9b7a07587effda9adabc5ae57b90f40960](https://github.com/mcpdev80/baseharbor/commit/d8454d9b7a07587effda9adabc5ae57b90f40960). Green exact-head CI run: [49177067419](https://github.com/mcpdev80/baseharbor/actions/runs/49177067419). The trusted planner now qualifies only the exact pair `internal/application/identity_resolution.go` with `internal/application/app_binding_contract_test.go` through the existing application contract checks and the Docker/Podman data-capabilities gates; incomplete pairs stay fail-closed.

Product PR [#1969](https://github.com/mcpdev80/baseharbor/pull/1969) remains the open product work for this card and must be updated with its two valid candidate gates and its existing required checks rerun before acceptance. This card therefore stays In Progress until #1969 is integrated and accepted.

## Verified integration

[BaseHarbor #1969](https://github.com/mcpdev80/baseharbor/pull/1969) passed the [selected PR run](https://github.com/mcpdev80/baseharbor/actions/runs/49272904829) at head `621ee82b6df6d9b2413f0a49a5d177d2e8bbc0d5` on Develop `0749be14cd1a242ea4b2e8971ee7c999935f6773`. The updated CLI and MCP source paths selected the required Go unit shards. Shard 0 passed `TestExplicitRepositoryAttachmentRejectsAmbiguousCoreRegistry` and `TestMCPAppAdoptExplicitAttachmentAcrossClients`. Shard 2 passed `TestExplicitRepositoryAttachmentReadsCurrentCoreRevision` and `TestMCPAppAdoptAttachmentChecksTheOwningAuthority`. The operator-authorization change selected both [Docker lifecycle](https://github.com/mcpdev80/baseharbor/actions/runs/49272904829/job/151596634968) and [Podman lifecycle](https://github.com/mcpdev80/baseharbor/actions/runs/49272904829/job/151596635031), which passed along with [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49272904829/job/151601645740).

The delegated Maintainer accepted the exact checked head and merged it as [Develop commit b5d7c138](https://github.com/mcpdev80/baseharbor/commit/b5d7c13885f7091118714fa8e205f3da6380ca0e). The merged tree matches the tested integration tree. The Demo acceptance remains on its separate card.
