---
id: t-20261130-0428-292-podman-consent-readiness
card_number: "0428-360"
card_short_title: "diagnose Podman consent"
type: bug
areas: [cli]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: The focused rootless Podman remote-consent test reaches application readiness and cleans up only resources created by that test.…
kanban_title: 0428-360 · diagnose Podman consent
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1918]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46492820308"]
---

- [ ] t-20261130-0428-292-podman-consent-readiness · 0428-292: diagnose Podman consent readiness #task #release/v0-4-28 #status/planned #view/ready #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1918](https://github.com/mcpdev80/baseharbor/pull/1918)  
    **Ready to assign** · prerequisites accepted  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46492820308)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261116-r28-bug-apply-consent-ux](t-20261116-r28-bug-apply-consent-ux.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1918](https://github.com/mcpdev80/baseharbor/pull/1918)  
**Source:** 
<!-- /generated:links -->

## Goal

The focused rootless Podman remote-consent test reaches application readiness and cleans up only resources created by that test. The candidate digest confirmation, actual remote apply and refusal/no-mutation guarantees remain intact.

## Scope

- In scope: `cmd/baha/app_remote_candidate_consent_linux_test.go` only; diagnose and correct the Podman readiness timeout and test-owned Quadlet cleanup reported by Run 46492820308 on PR #1918 head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`.
- The Owner transferred this disjoint Podman test work from the Codex Desktop session to Codeman (Flash Handoff 996). PR #1884 is open, but its current remote file list does not include this test file. While this card is claimed, this file is an exclusive write-set; coordinate any later ownership transfer through Luna.
- Out of scope: all production Go files, all files shared with PR #1884, `scripts/**`, `.github/**`, runner/global runtime state, other tests, consent/auth behavior, and new runtime gates.

## Acceptance

- Identify from the hosted diagnostics why `TestRemoteApplyCandidateConsentConnectorRuntime` times out at `app_remote_candidate_consent_linux_test.go:342` with `services=[]`, and why cleanup reports remaining test-created Quadlet entries.
- Correct the fixture/readiness/cleanup cause in the single owned test file. Cleanup remains bounded to resources created by the test; no broad reset or removal of unrelated runner resources.
- Preserve positive consent and actual remote apply, exact displayed/accepted candidate digest, refusal/no-mutation assertions, and successful Docker behavior.
- On the final exact PR #1918 head, the existing focused `candidate_remote_consent_podman` gate must execute and pass the exact test. Record run ID, head, test name, result and URL. The existing Docker candidate gate must remain passing on that head.
- Report the exact changed-file set and final PR head to Luna. This subtask's gate evidence does not accept or merge PR #1918 or close parent card 0428-292; the parent retains its complete acceptance gates.

## Required checks

- **Test binding (select exactly one):** ☒ normal (Go test in `cmd/baha`) · ☐ contract · ☐ new check. The existing focused `candidate_remote_consent_podman` job already executes the exact test in Run 46492820308; confirm it again on the corrected exact PR head. No CI mapping or workflow changes are authorized in this task.
- **Hosted checks:** trigger the existing focused candidate Docker and rootless Podman jobs through PR #1918. Observe each run to terminal and record exact head, test ID, job, trigger, run URL and result. Do not use local test execution as acceptance evidence.
- **No broadened matrix:** do not add gates or alter workflow files; planner and `PR Selected Checks` blockers outside this file remain with parent card 0428-292.


- Changed test and runtime: `cmd/baha / TestRemoteApplyCandidateConsentConnectorRuntime`, Linux with Docker and rootless Podman/Quadlet.
- Existing CI check: `Candidate gate · candidate_remote_consent_podman`; current trigger: PR #1918 pull_request push. Exact previous execution evidence is Run 46492820308 (failure); corrected exact-head results are required.
- The parent task retains the full PR acceptance and all required-check/independent-review conditions.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_remote_candidate_consent_linux_test.go` exclusively while this card is active.
- Shared files: no shared paths with the current PR #1884 remote diff or the parent desktop owner's retained Write-Set. PR #1918 is the shared integration candidate; serialize pushes, reconcile its latest remote head and current `origin/develop` with normal merges, and never force-push or cherry-pick.

## Handoff

- Baseline: PR #1918, head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`, Run 46492820308 failed in `candidate_remote_consent_podman`; readiness timed out and cleanup found test-created Quadlet entries. Docker candidate gate passed.
- This task contributes to the existing PR #1918; do not create a second integration PR. Coordinate the push against the parent Desktop owner's other disjoint PR work.
- Flash dispatches only after the Plan card is published and a worker publishes a complete claim for the exclusive file. Luna publishes active owner before Flash GO. No edits before GO.
- Handoff must include exact new head, branch, changed-file list, test ID, terminal Podman/Docker candidate jobs, and run URLs. Parent PR acceptance remains tracked on 0428-292.
