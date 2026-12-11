---
id: t-20261211-podman-unit-attribution-review
card_number: "0428-431"
card_short_title: "review nonce-safe unit"
type: review
areas: [runtime]
release: v0.4.28
version: ""
parent: ""
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: ready
kanban_summary: Determine from existing source and artifacts whether a nonce-safe signal uniquely associates an opaque Quadlet unit with the…
kanban_title: 0428-431 · review nonce-safe unit
priority: ""
depends_on: [t-20261202-0428-360-podman-root-cause-review]
repos: [mcpdev80/baseharbor-node-connector]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261211-podman-unit-attribution-review · Podman: review nonce-safe unit attribution #task #release/v0-4-28 #status/planned #view/ready #area/runtime #kind/review
    <!-- generated:card -->
    **Prerequisites accepted**  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261202-0428-360-podman-root-cause-review](t-20261202-0428-360-podman-root-cause-review.md)  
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
