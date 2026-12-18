---
id: t-20261122-r29-target-policy-source-ingress-attestation-design
card_number: "0429-016"
card_short_title: "Policy source and artifact"
type: architecture
areas: [remote, deployment]
release: v0.4.29
version: ""
parent: v0.4.29
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Record a reviewed design for trustworthy policy source and artifact facts without implementing the feature.
kanban_title: 0429-016 · Policy source and artifact
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2185]
merge_heads: ["mcpdev80/baseharbor#2185@994b4a94941765d76ea66014c8b083fa5f5ac0ec"]
sources: ["mcpdev80/baseharbor#876"]
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2185"]
early: true
---

- [x] t-20261122-r29-target-policy-source-ingress-attestation-design · Policy source and artifact design #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/deployment #area/remote #kind/architecture
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2185](https://github.com/mcpdev80/baseharbor/pull/2185)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2185)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-qualify](t-20261017-release-0-4-29-qualify.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2185](https://github.com/mcpdev80/baseharbor/pull/2185)  
**Source:** [baseharbor#876](https://github.com/mcpdev80/baseharbor/issues/876)
<!-- /generated:links -->

## Goal

Record a reviewed design for trustworthy policy source and artifact facts without implementing the feature.

## Scope and ownership

Own only the design. Keep the preserved source branch as a design input: [28842990](https://github.com/mcpdev80/baseharbor/commit/28842990d8fe86cc9090b1867c6b503b57adccdc). No product, UI or CI implementation.

## Acceptance

Define how the apply path passes verified facts for target branch, remote and image digest to policy evaluation; a nil facts input is not an acceptable contract. State freshness, candidate binding, confirmation and read/write encryption/access boundaries. Preserve the referenced branch; do not rewrite or delete it. This does not claim delivery of editable presets.

## Required checks

Plan validation only.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
