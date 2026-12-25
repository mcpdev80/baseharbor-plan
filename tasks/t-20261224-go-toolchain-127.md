---
id: t-20261224-go-toolchain-127
card_number: "0429-045"
card_short_title: "Qualify Go 1.27.5 toolchain"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Upgrade Go toolchain pin to 1.27.5. The scoped change is compatible with the current release and passes the relevant trusted…
kanban_title: 0429-045 · Qualify Go 1.27.5 toolchain
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup, t-20261224-github-actions-sha-pin, t-20261224-go-modules-minor-update]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2232"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2232"]
merge_heads: ["mcpdev80/baseharbor#2232@0d171f4cc9cf9be7795e5df3817d029518fd9f6f"]
---

- [x] t-20261224-go-toolchain-127 · Upgrade Go toolchain pin to 1.27.5 #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2232](https://github.com/mcpdev80/baseharbor/pull/2232)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2232)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md), [t-20261224-github-actions-sha-pin](t-20261224-github-actions-sha-pin.md), [t-20261224-go-modules-minor-update](t-20261224-go-modules-minor-update.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-native-candidate-image-receipt](t-20261224-r29-native-candidate-image-receipt.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2232](https://github.com/mcpdev80/baseharbor/pull/2232)  
**Source:** 
<!-- /generated:links -->

## Goal

Upgrade Go toolchain pin to 1.27.5. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Raise toolchain 1.26.9->1.27.5 in go.mod and go-version pins (1.26.9/1.27.2->1.27.5) in workflows.
- Allowed implementation paths: `go.mod`, `.github/workflows/docker-runtime-acceptance.yml`, `.github/workflows/pre-release.yml`, `.github/workflows/targeted-integration.yml`.
- Out of scope: No broad Go module upgrades, action migration or major dependency bump; no implementation until 043 and 044 are accepted.

## Acceptance

- Trusted Plan resolves; source-contracts, CLI build/vet/guided tests, ci-policy, ci-actionlint, coreless-lifecycle gates pass on Go 1.27.5.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Confirm Go 1.27.5 exists and is supported for all configured CI hosts before moving pins; prove native toolchain selection in each affected workflow. If incompatible, return verified exclusion or technical decision, not a blind merge.
- Run source-contracts, CLI build/vet/guided tests, ci-policy, ci-actionlint and coreless-lifecycle using actual Go 1.27.5. Existing module constraints remain unchanged.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`, `t-20261224-github-actions-sha-pin`, `t-20261224-go-modules-minor-update`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
