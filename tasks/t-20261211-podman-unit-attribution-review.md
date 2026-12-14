---
id: t-20261211-podman-unit-attribution-review
card_number: "0428-431"
card_short_title: "review nonce-safe unit"
type: review
areas: [runtime]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Determine from existing source and artifacts whether a nonce-safe signal uniquely associates an opaque Quadlet unit with the…
kanban_title: 0428-431 · review nonce-safe unit
priority: ""
depends_on: [t-20261202-0428-360-podman-root-cause-review]
repos: [mcpdev80/baseharbor-node-connector]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/connector/target_access.go#L201-L213
  - https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/runtime/quadlet/manager.go#L105-L130
  - https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/runtime/quadlet/observation.go
  - https://github.com/mcpdev80/baseharbor-plan/blob/b39384d2e710e4c59a5668828bb6d710a873fb39/evidence/2026-12-02/0428-419-podman-root-cause.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/b39384d2e710e4c59a5668828bb6d710a873fb39/tasks/t-20261130-0428-292-podman-consent-readiness.md
---

- [x] t-20261211-podman-unit-attribution-review · Podman: review nonce-safe unit attribution #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** unassigned  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/connector/target_access.go#L201-L213), [proof 2](https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/runtime/quadlet/manager.go#L105-L130), [proof 3](https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/runtime/quadlet/observation.go), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/b39384d2e710e4c59a5668828bb6d710a873fb39/evidence/2026-12-02/0428-419-podman-root-cause.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/b39384d2e710e4c59a5668828bb6d710a873fb39/tasks/t-20261130-0428-292-podman-consent-readiness.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261202-0428-360-podman-root-cause-review](t-20261202-0428-360-podman-root-cause-review.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Determine from existing source and artifacts whether a nonce-safe signal uniquely associates an opaque Quadlet unit with the remote-consent test invocation, and identify the remaining evidence needed to distinguish activation failure from a container that started and was removed.

## Scope

- Read the Connector revision pinned by the historical candidate (resolve and record the full revision), its Quadlet unit generator and existing exact-head run artifacts. Trace unit names, fragments, drop-ins and project labels to their sources.
- Reuse the accepted [0428-419 review](../evidence/2026-12-02/0428-419-podman-root-cause.md) and subsequent [0428-360 decisions](t-20261130-0428-292-podman-consent-readiness.md); do not repeat their completed diagnosis.
- Read-only only: no product or test edits, runtime mutation, CI, PR changes or new execution. The Owner hold and the test-only scope remain in force.

## Acceptance

- Cite exact source revisions and file locations, artifacts and their availability. Determine whether an existing signal uniquely binds the opaque unit to the invocation without heuristics; explicitly report ambiguity or unavailable evidence.
- State what existing journal, unit state or container history can distinguish activation failure from a started-then-removed container, and identify missing data without presenting either hypothesis as proven.
- Recommend the smallest additional signal and whether a separate Connector scope is needed, or state why the existing evidence suffices. Identify the exact Owner decision needed before any additional write or CI; this review itself authorizes neither.

## Required checks

- **Test binding:** normal auto-discovery; no executable test is added or changed by this read-only review. Validate source and artifact references and document unavailable evidence; no CI run is authorized.

## Dependencies and scope

- The accepted 0428-419 investigation is input evidence, not a new prerequisite. This review does not depend on 0428-360 and does not change its hold.

## Public status history and evidence

- The 2026-12-02 Owner disposition on 0428-360 requested a separate read-only Connector generator check. Historical [PR #1918](https://github.com/mcpdev80/baseharbor/pull/1918) is closed unmerged; no active candidate is implied.
- The read-only review completed on Orca item 46 on 2026-12-11. It examined the archived Connector source at `0e16bd1adc5035717109ccafe1812700f8d10383`. The available record did not identify the exact Connector binary revision used by the failing hosted runs.
- The Connector forwards the name and content supplied by Core through `internal/connector/target_access.go:201–213` and consumes them in `internal/runtime/quadlet/manager.go:105–130`. The content-hashed `bh-unit-<hash>.service` name carries no project nonce. Core supplies the project label and nonce-bearing drop-in content, and the Connector's own activation drop-in in `internal/runtime/quadlet/ownership.go` carries no nonce. The historical inventory did not establish an exact `FragmentPath` or `DropInPaths` link between the opaque unit and the invocation's nonce-bearing files. Its attribution remains unresolved.
- Existing records for run `46492820308` at Core head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199` and run `46912053011` at `d771b51674c43f65373d4797fcce350b9d4e4443` show the readiness timeout and Quadlet residue. They lack the failing invocation's final `ObservePublished` result, an attributable unit journal, and nonce-scoped container history. The final run's result comes from the published Plan record because its historical run API returned 404. The evidence leaves both failed activation (H2) and start followed by removal (H3) open. [0428-419 review](../evidence/2026-12-02/0428-419-podman-root-cause.md) · [0428-360 qualification history](t-20261130-0428-292-podman-consent-readiness.md)
- The smallest additional diagnostic is a bounded capture at the existing final readiness failure, before cleanup. Record the invocation's final `ObservePublished` outcome and its `SubState`, `Result`, and `ExecMainStatus` from `internal/runtime/quadlet/observation.go`. Use `systemctl --user show` only for a unit bound to that exact nonce by its identity or by an exact `FragmentPath` or `DropInPaths` match. Record `LoadState`, `ActiveState`, `SubState`, `Result`, `ExecMainStatus`, `FragmentPath`, and `DropInPaths`. If there is no unique match, record attribution as unavailable. Capture `podman ps -a` with the exact `label=com.docker.compose.project=<invocation-nonce>` filter, limited to container ID, image, state/status, name, and matching label. Preserve the original test failure and record collection errors or truncation. These snapshots can show state before cleanup. A missing row cannot exclude a transient container, and a unit snapshot cannot reconstruct activation history.
- The Owner authorized a separate Plan-only specification of that signal. A further Owner decision is required to authorize the implementation location, write scope and any CI execution, including a separate Connector scope if it proves necessary. The 0428-360 hold remains in force.
- The [Podman readiness diagnostic specification](../evidence/2026-12-14/0428-360-podman-readiness-diagnostic-spec.md) defines the capture point, exact attribution rules and how to interpret incomplete evidence. The implementation and execution decision remains open.
