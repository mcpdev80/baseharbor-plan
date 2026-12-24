---
id: t-20261224-github-actions-sha-pin
card_number: "0429-043"
card_short_title: "SHA-pin GitHub Actions"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update and SHA-pin GitHub Actions in workflows. The scoped change is compatible with the current release and passes the relevant…
kanban_title: 0429-043 · SHA-pin GitHub Actions
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2230"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2230"]
merge_heads: ["mcpdev80/baseharbor#2230@30fe5895cb1c030640b29868589c412b819383f1"]
---

- [x] t-20261224-github-actions-sha-pin · Update and SHA-pin GitHub Actions in workflows #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2230](https://github.com/mcpdev80/baseharbor/pull/2230)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2230)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-go-toolchain-127](t-20261224-go-toolchain-127.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2230](https://github.com/mcpdev80/baseharbor/pull/2230)  
**Source:** 
<!-- /generated:links -->

## Goal

Update and SHA-pin GitHub Actions in workflows. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Update/SHA-pin Actions (checkout, setup-go/python/node, download/upload-artifact, upload-pages-artifact, docker/*-action, goreleaser-action, renovatebot/github-action) and Python/Node pins; exclude go-version, postgres:19, macos-26.
- Allowed implementation paths: `.github/workflows/artifact-gc.yml`, `.github/workflows/ci.yml`, `.github/workflows/docker-runtime-acceptance.yml`, `.github/workflows/host-trust-owned-e2e.yml`, `.github/workflows/pages.yml`, `.github/workflows/pre-release.yml`, `.github/workflows/renovate.yml`, `.github/workflows/runtime-image.yml`, `.github/workflows/targeted-integration.yml`.
- Out of scope: No Go toolchain pin changes, postgres:19, macos-26, new CI frameworks or disabled gates.

## Acceptance

- Trusted Plan resolves; ci-policy, ci-actionlint, pr-planner-tests, doc checks, coreless-lifecycle gates pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Run ci-policy, ci-actionlint, pr-planner-tests, relevant documentation checks and existing coreless-lifecycle gates selected by Trusted Plan.
- Resolve each action reference to a trusted immutable SHA; retain current Go runner and database pins.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
