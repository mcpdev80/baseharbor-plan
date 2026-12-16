---
id: t-20261216-bughunt-04281-inspect-capability-duplicates
type: bug
areas: [cli, adoption]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: low
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2147", "mcpdev80/baseharbor#2145"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e", "https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013", "https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821", "https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303"]
---

- [x] t-20261216-bughunt-04281-inspect-capability-duplicates · HF-30 · Deduplicate reconciled capabilities in plain inspection #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/adoption #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** low  
    **PR:** [baseharbor#2147](https://github.com/mcpdev80/baseharbor/pull/2147), [baseharbor#2145](https://github.com/mcpdev80/baseharbor/pull/2145)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e), [proof 2](https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** low  
**PRs:** [baseharbor#2147](https://github.com/mcpdev80/baseharbor/pull/2147), [baseharbor#2145](https://github.com/mcpdev80/baseharbor/pull/2145)  
**Source:** 
<!-- /generated:links -->

## Goal

Bug Hunt #15: show one human-readable capability instance for each unambiguously reconciled logical requirement/provider, rather than duplicate Compose and manifest aliases. Do not collapse distinct real instances.

## Reproduction and evidence

- Report: Baha-Bug-15-inspect-capability-duplikate.md (2026-12-16, Core 8c4720e39f919a7d74459f22b8ec2285fc0ad893, rootless Docker). Paperless-ngx Compose and a minimized fixture with PostgreSQL service db and Redis service broker, plus baseharbor.yaml with SQL and cache enabled using default names. Run app setup inspect --plain. Four rows appear (db/default; broker/default); removing the manifest leaves only db and broker, plus the independent Logs suggestion. Exit 0. Reported three reproductions; no Podman run claimed.
- Source checked on develop cf2d2ed8e310513da76dbd9191a949e1a06abc59 and hotfix 336dc6499b0fd438fc4079d29ebaa92fbcae84b3. [Manifest findings and reconciliation](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/internal/repositoryinspect/inspect.go), [merge key](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/internal/repositoryinspect/result_helpers.go#L91-L113), [plain findings renderer](https://github.com/mcpdev80/baseharbor/blob/336dc6499b0fd438fc4079d29ebaa92fbcae84b3/cmd/baha/app_inspect.go#L200-L224). Source-only corroboration, not a new native test.

## Scope and implementation entry points

- Prefer a read-only human projection of existing Reconciliation results in cmd/baha/app_inspect.go; inspect.go, result_helpers.go, reconcile.go and reconcile_default_instance_test.go explain current alias semantics. Existing TestInspectReconcilesQuickInitDefaultSQLAndCacheWithComposeProviders only proves reconciliation, not CLI output.
- Use evidence-backed one-to-one default alias matching; retain separately named real providers and unresolved/ambiguous findings. Preserve evidence, source authority, observed versus declared versus suggested status, machine JSON schema and raw findings, manifest-free inspection, logs suggestions and exit codes. No global capability-name dedup, workload mutation, auth, provider or reconciliation-policy changes.
- HF-04, HF-05, HF-08, HF-09 and HF-11 cover independent inspect behavior; do not reopen or duplicate them. No Core or runtime dependency.

## Acceptance and regression checks

- Reproduce the reported four rows on the unmodified released binary or reachable hotfix baseline; prove red then green. Proposed CLI tests in cmd/baha: TestInspectPlainReconciledDefaultCapabilitiesOnce, TestInspectPlainDistinctAndAmbiguousCapabilitiesPreserved, TestInspectJSONPreservesCapabilityEvidence. Check exact row counts/identities and preservation of two genuine SQL/cache providers, unmatched declaration, manifest-free output, unknown/ambiguous detection, JSON findings/provenance and exit 0.
- Exercise existing internal/repositoryinspect TestInspectReconcilesQuickInitDefaultSQLAndCacheWithComposeProviders. Use minimal local fixtures; no authentication, Core, Docker or Podman required.

## Required checks / CI routing

- **Test binding:** contract — add the exact new acceptance CLI tests to scripts/pr-go-unit-shard.py REQUIRED_CLIENT_TESTS or extend an already-required equivalent. Existing package tests remain auto-discovered; no new per-test discovery list.
- Existing inspect-consumer-tests (go test ./cmd/baha -run 'Inspect|Reconcile' -count=1), cli-package-tests/CLI shard when selected, inspect-package-tests (go test ./internal/repositoryinspect/ -count=1), inspect consumer build/vet as selected. Preview exact changed app_inspect.go and test paths through trusted scripts/pr-gate-plan.py; if exact read-only paths are unresolved, bind only reviewed paths to existing checks under current policy, never exempt an entire package. No native runtime gate for a pure render correction. Keep unrelated selection unchanged.
- Record red/green test, check, trigger, exact candidate SHA and run result. Reconcile concurrent hotfix changes; use current integration/forward-port workflow and a coherent focused CI run; no new CI workflow or full native matrix.

## Public status history

2026-12-16 — Owner approved planning in v0.4.28.1; no product implementation or release authorization.

The minimized CLI fixture on the hotfix baseline reproduced two SQL and two cache rows from Compose and the manifest. The same test now shows one per reconciled default, keeps separately named and ambiguous providers, and retains Compose and manifest provenance in the JSON response. Affected CLI and repository inspection packages passed locally. [Shared develop candidate](https://github.com/mcpdev80/baseharbor/pull/2145)

## Shared candidate

Plain inspection suppresses a manifest-only default row only when exactly one observed named row satisfies that same SQL or cache requirement. The regression checks both matching rows and ambiguous observations. The underlying reconciliation data and its JSON representation remain available. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830)

## Protected integration

Accepted after the plain-render fixture reproduced the duplicate SQL and cache defaults on the previous source and passed on the shared candidate. Existing affected inspection and reconciliation checks passed. The protected hotfix and develop implementations and regression test are identical. [Hotfix merge](https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e) · [Hotfix required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821) · [Develop merge](https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013) · [Develop required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303)
