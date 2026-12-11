---
id: t-20261129-handoff-seat-release
card_number: "0428-354"
card_short_title: "safe handoff-based lane"
type: task
areas: [coordination, tooling]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: Safely hand over completed work and release its execution slot while review and CI continue independently.
kanban_title: 0428-354 · safe handoff-based lane
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: ""
evidence: []
---

- [ ] t-20261129-handoff-seat-release · Coordinator: safe handoff-based lane release #task #release/v0-4-28 #status/planned #view/ready #area/coordination #area/tooling #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Prerequisites accepted**  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Safely hand over completed work and release its execution slot while review and CI continue independently.

## Acceptance

- An integrated runner builds the real `baha` CLI and executes it as a child process through a complete successful handoff. The resulting receipt must preserve the job/card identity, full `refs/heads/...` branch, exact candidate SHA and session ID; the execution slot is released exactly once, while review and Hosted CI continue independently.
- The integrated runner exercises missing or invalid END data, dirty work, branch/SHA mismatch, and missing or ambiguous session identity. Every invalid case must fail closed, retain the work and execution slot, and identify the rejected handoff without losing its follow-up data.
- Repeating a valid handoff is idempotent: the same identity and receipt are retained and the slot is released once. Injected handoff failures preserve the work and slot for retry.
- Automated checks for successful, fail-closed, retry and independence behavior pass on the exact candidate revision. Record the test identifiers and the hosted run URL for that revision.
- After the integrated checks pass, run the existing Hosted **Release Source Preflight** against that same exact candidate SHA. Acceptance requires a successful hosted run linked to the SHA; workflow configuration alone is not evidence.
- Keep this as qualification evidence for the candidate only. Do not expand repository-wide required gates or treat this preflight as a general required gate.

## Dependencies and execution order

- No separate card dependency. First add or complete the integrated runner process test and its automated cases in the candidate PR.
- Once that candidate SHA exists and the integrated checks pass, run the existing `.github/workflows/ci.yml` Release Source Preflight on that exact SHA. Do not substitute local execution or a different SHA.
- The card is ready for implementation; it is not qualified until both the integrated hosted evidence and exact-SHA Release Source Preflight succeed.
