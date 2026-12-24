---
id: t-20261224-docs-dependencies-update
card_number: "0429-042"
card_short_title: "Update docs dependencies"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update docs deps in requirements-docs.txt. The scoped change is compatible with the current release and passes the relevant…
kanban_title: 0429-042 · Update docs dependencies
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2223"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2223"]
merge_heads: ["mcpdev80/baseharbor#2223@02881eb3b265ebbbc904716bff1e364f84b27b8b"]
---

- [x] t-20261224-docs-dependencies-update · Update docs deps in requirements-docs.txt #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2223](https://github.com/mcpdev80/baseharbor/pull/2223)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2223)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2223](https://github.com/mcpdev80/baseharbor/pull/2223)  
**Source:** 
<!-- /generated:links -->

## Goal

Update docs deps in requirements-docs.txt. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Bump mkdocs-material 9.7.7->9.8.2, Pygments 2.20.0->2.21.0, pymdown-extensions 14.0->14.0.1.
- Allowed implementation paths: `requirements-docs.txt`.
- Out of scope: No unrelated documentation rewrites, theme redesign or software dependency updates.

## Acceptance

- Trusted Plan docs routing resolves; documentation-audit, mkdocs-en-strict, mkdocs-de-strict, pages-candidate-build pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Run existing documentation-audit, strict English and German MkDocs and pages-candidate-build; explicitly verify the requirements file routes to documentation checks.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
