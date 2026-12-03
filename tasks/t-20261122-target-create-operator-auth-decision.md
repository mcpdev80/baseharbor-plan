---
id: t-20261122-target-create-operator-auth-decision
card_number: 0428-247
card_short_title: Add target.create authority
type: task
areas: [cli, security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: ""
kanban_title: 0428-247 · Add target.create authority
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1934"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46839979224", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-247-worker-handoff-w608.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-247-luna-run-reconcile.md"]
active_pr: 1934
head_sha: 0f06fd416ebb9a3aa97123f69a3c1850a67bcea3
kanban_scope: [cmd/baha/main.go, cmd/baha/main_test.go, cmd/baha/target_create_authorization_test.go]
kanban_acceptance: ["Address exact-head REVISE: Independent review found the target.create route ineffective: cliLocalWorkloadOperation returns target.create, but localWorkloadScope clears it because operatorauth.LocalWorkloadOperation excludes target.create. verifiedLocalWorkloadAuthorityWithRuntime therefore cannot issue the local-runtime grant, so the existing managed-operator authorization denial remains for the #1746 invocation. The positive test calls authorizeTargetCreation directly with a synthetic operator context and never performs target creation; the negative entrypoint test would deny before this change as well. Please implement the card's approved authorization route in-scope, prove an authorized operator completes actual target creation, and keep unauthenticated/unauthorized callers denied without persistence. Existing checks are green but do not validate this behavior.", "Address exact-head REVISE: Independent review found the target.create route ineffective: cliLocalWorkloadOperation returns target.create, but localWorkloadScope clears it because operatorauth.LocalWorkloadOperation excludes target.create. verifiedLocalWorkloadAuthorityWithRuntime therefore cannot issue the local-runtime grant, so the existing managed-operator authorization denial remains for the #1746 invocation. The positive test calls authorizeTargetCreation directly with a synthetic operator context and never performs target creation; the negative entrypoint test would deny before this change as well. Please implement the card's approved authorization route in-scope, prove an authorized operator completes actual target creation, and keep unauthenticated/unauthorized callers denied without persistence. Existing checks are green but do not validate this behavior."]
quality_revise_head: f4a906e556cb88d9be1a2c557f8a2e5de43d41c1
merge_heads: []
progress_source: symphony
---

- [ ] t-20261122-target-create-operator-auth-decision · Implement the approved target.create operator authorization route #task #release/v0-4-28 #status/planned #view/planned #area/cli #area/security #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#1934](https://github.com/mcpdev80/baseharbor/pull/1934)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46839979224), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-247-worker-handoff-w608.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-247-luna-run-reconcile.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** [baseharbor#1934](https://github.com/mcpdev80/baseharbor/pull/1934)  
**Source:** 
<!-- /generated:links -->

## Found by H-V27 (f0f6c8b4) + owner Pre-Release evidence, develop 676909a7

#1746 Pre-Release job 137212735131 runs `baha target create mcp-static --provider docker --access local-docker --reference local --scope default --default` and fails with managed-operator auth denial (`operator_authentication_required`). This is NOT a mapping carve-out #1771 can close and NOT a #1746 content defect; it is product auth semantics, the same class as consent 0428-236.

Exact chain (file:line, read-only verified):
- `cmd/baha/main.go:158-175` `cliLocalWorkloadOperation` maps only the `app` subcommands (plan/up); `target create` returns empty, so `main.go:153` sets no `localWorkloadScope`. App commands have a hook (`app_context.go:106,124`); target create has no analog.
- Denial at `cmd/baha/mcp.go:300` + `314-323`; `ManagedEnvironment` for dev is true (`internal/operatorauth/config.go:89-93`); `verifiedLocalWorkloadAuthorityWithRuntime` needs `LocalWorkloadOperation=true` (`local_workload_authority.go:57`) which target create never sets.
- `--access local-docker` resolves to `accessProvider=local` (`target.go:118-119`) only — satisfying the access condition, not the managed-operator boundary.
- Path: `createTarget` target.go:286 → `createTargetDefinition` target_mutation.go:583 → `authorizeTargetCreation`:64 → `authorizeMCPOperation` mcp.go:419 → managed boundary.

## Owner decision — 2026-11-25

`target.create` is mutating and requires an authenticated, authorized operator through the existing managed-operator/local-workload authority seam. Add the target-create route and authorization hook; do not weaken the shared authorization guard or carve out a managed-boundary exception. Reads remain unchanged. This decision is settled; no further Owner/Core decision is pending.

## Acceptance

1. Route `baha target create` through the approved operator-auth seam without changing shared authorization semantics.
2. A positively authorized operator can create the target; unauthenticated and unauthorized callers fail closed and do not persist a target.
3. Existing read-only target operations and recovery safety behavior remain unchanged.
4. Add deterministic positive and negative regressions, discovered by the existing `cmd/baha` Go unit/PR checks on the exact candidate SHA. Do not rely on the historical #1746 run as current evidence.

## Scope

- Owned files or areas: `cmd/baha/main.go`, `cmd/baha/main_test.go`, `cmd/baha/target_create_authorization_test.go`.
- In scope: map the `target create` invocation to the approved auth context; test the command boundary for authorized creation and fail-closed denial.
- Out of scope: shared `cmd/baha/mcp.go` guard logic, `internal/operatorauth/**`, auth/consent policy changes, read-only target behavior, unrelated target commands, `.github/**`, and unrelated gate/catalog files. If existing CI does not discover the test through `cmd/baha` unit checks, report the exact owner-scope routing delta.

## Dependencies and claims

No task dependencies. Live pool/claim reconciliation found no active 0428-247 owner. The prior Owner/Core decision resolves the former decision hold. The old PR #1746 is closed unmerged and is not the implementation candidate; start the correction from current `develop` in a new product PR.

## Verification

Capture the exact candidate SHA, test identifiers, existing CI check/selector, and terminal hosted result. Verify the denied cases leave target configuration unchanged. No workflow or protection change is authorized by this card.

## Handoff

No implementation, PR, merge or acceptance claimed. Ready for assignment under the settled 2026-11-25 Owner decision.

2026-12-02 PO disposition: w608 END_DONE and no longer live. PR #1934 is OPEN/CLEAN at exact head f4a906e556cb88d9be1a2c557f8a2e5de43d41c1; run 46839979224 and PR Selected Checks (integration 15368), Affected Go packages, Exact Candidate, Native gate plan, and cli-0..3 report success. The worker handoff claimed a cli-2 Docker flake, but the GitHub API shows cli-2 job and test step success and logs contain no failure; discrepancy documented in Luna reconciliation evidence. Candidate is ready for independent Codex review; no acceptance or merge.

## Development reset disposition

PR #1934 requires correction and fresh qualification after its rootless Podman failure. The unpublished test work was preserved for the next candidate.
