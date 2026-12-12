---
id: t-20261120-r28-runtimetarget-failclosed
card_number: 0428-190
card_short_title: empty target accepted
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: ""
kanban_title: 0428-190 · empty target accepted
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["@read-only"]
kanban_acceptance: ["The read-only diagnosis may start independently of 0428-078. Trace registration callers, target ownership proof and validators on develop. Identify the empty-target and foreign-target rejection points, their error conventions, existing tests and the smallest regressions for valid, empty and foreign targets.", "Return source references, findings that depend on the 0428-078 target/state-root schema, and the minimal regression and existing CI route, including the test package, fixture and selecting path or event. Limit this slice to inspection and reporting. File and branch edits, test and CI runs, acceptance and merges are outside its scope.", "0428-078 must merge before any internal/observability/registry.go source edit. All six cards (0428-189–194) overlap in that file. Serialize their source edits after the merge."]
---

- [ ] t-20261120-r28-runtimetarget-failclosed · An empty or foreign runtime target is accepted instead of failing closed. #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/bug
    <!-- generated:card -->
    **Waiting for prerequisites**  
    **Needs:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:257-272`: empty targets and targets owned by someone else go through the same branch as valid ones. A registration can therefore bind a signal to nothing, or to another tenant target, and still report success.

## Acceptance

1. Fail closed on an empty target and on a target the registering scope does not own, with an error string that says which of the two it is.
2. Regression in both directions: valid target registers; empty target and foreign target each produce the named error.
3. Name the CI job that runs the test.


## Owner decision — 2026-11-25

Registration must fail closed when the target is empty or when the registering scope cannot prove ownership of that target. The registry may mutate only targets proven to belong to the registering scope; no implicit foreign-target access or ownership bypass is allowed.

## Boundaries

internal/observability/registry.go plus its test. Do NOT restructure registryPath and do NOT add target-uid/root fields - that schema work is the owner 0428-078 card (see [Read-only start and source-edit gate](#read-only-start-and-source-edit-gate)).

## Read-only start and source-edit gate

The read-only diagnosis described above may start independently of
[0428-078](t-20261114-r28-perses-dashboard-identity.md). The dependency shown
on this card governs product work. The diagnosis ends with source findings,
schema questions and the minimal regression and CI route.

0428-078 must merge before any source edit to `internal/observability/registry.go`.
All six cards (0428-189–194) overlap in that file. Serialize their source edits
after the merge, one card at a time.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
