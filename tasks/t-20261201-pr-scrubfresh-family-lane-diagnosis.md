---
id: t-20261201-pr-scrubfresh-family-lane-diagnosis
card_number: "0428-380"
card_short_title: "diagnose scrubfresh family"
type: task
areas: [security, ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO review)
kanban_status: review
kanban_lane: review
kanban_summary: "Establish which PR in the scrubfresh family is the current final candidate, whether the three branches contain disjoint work or…"
kanban_title: "0428-380 · diagnose scrubfresh family"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1911, mcpdev80/baseharbor#1907, mcpdev80/baseharbor#1902]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md"]
---

- [ ] t-20261201-pr-scrubfresh-family-lane-diagnosis · CI: diagnose scrubfresh family lane ownership #task #release/v0-4-28 #status/review #view/review #area/ci #area/security #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO review) · **Priority:** high  
    **PR:** [baseharbor#1911](https://github.com/mcpdev80/baseharbor/pull/1911), [baseharbor#1907](https://github.com/mcpdev80/baseharbor/pull/1907), [baseharbor#1902](https://github.com/mcpdev80/baseharbor/pull/1902)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO review)  
**Priority:** high  
**PRs:** [baseharbor#1911](https://github.com/mcpdev80/baseharbor/pull/1911), [baseharbor#1907](https://github.com/mcpdev80/baseharbor/pull/1907), [baseharbor#1902](https://github.com/mcpdev80/baseharbor/pull/1902)  
**Source:** 
<!-- /generated:links -->

## Goal

Establish which PR in the scrubfresh family is the current final candidate, whether the three branches contain disjoint work or duplicate commits, who currently owns each candidate, and which terminal Hosted runs apply.

## Scope

- Execution: read-only
- Refresh open/closed state, exact PR head/base, branch refs via `git ls-remote`, ancestry/commit identity, current live Plan cards and claims, authors/reviewers, and terminal Hosted run/job evidence for PRs #1911, #1907 and #1902.
- Compare branch commit sets and changed-file lists; distinguish the contaminated/historical #1907 candidate from any current qualification candidate using the existing 0428-324 disposition.
- Recommend the single safe next action and identify any stale or duplicate candidate. Do not infer ownership from historical card fields alone.
- Save a concise exact-head report at `evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md`.
- Out of scope: edits, checkout/merge/push, tests or CI triggers, PR comments/reviews, acceptance, merge, or changes to the existing 0428-324 task scope.

## Acceptance

- Record exact PR head/base, branch ref/commit witnesses, author and current owner for each PR.
- Record terminal Hosted run/job IDs and exact heads; mark missing/stale evidence UNKNOWN.
- Identify duplicate/disjoint commits and recommend one bounded next action without altering any candidate.

## Required checks

No tests or CI runs. Read-only GitHub, Git and Plan evidence only.

## Dependencies and file ownership

- Owned files or areas: none; read-only evidence only.
- Shared files: none; do not modify product branches, catalog files, or task 0428-324.

## Handoff

Provide the evidence path, exact PR heads, current ownership, terminal run IDs and one-line recommendation. No PR action.

## PO review — 2026-12-01

Worker dossier is recorded at `evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md`. Its proposed #1907 candidate is rejected because the existing 0428-324 disposition explicitly excludes that contaminated head. #1911 remains gated on 0428-351 as documented there. No underlying PR or 0428-324 card was changed.

PO: #1907 candidate recommendation rejected against the prior contamination ruling in 0428-324; #1911 remains gated on 0428-351. No PR action.
