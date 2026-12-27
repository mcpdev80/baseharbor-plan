---
id: t-20261017-release-0-4-30-cleanup
card_number: "0430-001"
card_short_title: "reconcile old PRs, tasks and"
type: maintenance
areas: [release]
release: v0.4.30
version: v0.4.30
release_stage: cleanup
parent: v0.4.30
owner: "mcpdev80"
kanban_lane: active
kanban_summary: Reconcile previous-release leftovers before new development. Start only after accepted v0.4.29 publication verification and…
kanban_status: active
kanban_title: "0430-001 · reconcile old PRs, tasks and"
priority: high
depends_on: [t-20261017-release-0-4-29-verify]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo, mcpdev80/baseharbor-console, mcpdev80/baseharbor-node-connector]
prs: ["mcpdev80/baseharbor#2274"]
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.29", "https://github.com/mcpdev80/baseharbor/pull/2274", "https://github.com/mcpdev80/baseharbor/pull/2257"]
---

- [ ] t-20261017-release-0-4-30-cleanup · v0.4.30 · Release start: reconcile old PRs, tasks and branches #task #release/v0-4-30 #status/active #view/active #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2274](https://github.com/mcpdev80/baseharbor/pull/2274)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.29), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2274), [proof 3](https://github.com/mcpdev80/baseharbor/pull/2257)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.30](../releases/v0.4.30.md) (v0.4.30)  
**Depends on:** [t-20261017-release-0-4-29-verify](t-20261017-release-0-4-29-verify.md)  
**Required by:** [t-20261017-release-0-4-30-updates](t-20261017-release-0-4-30-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2274](https://github.com/mcpdev80/baseharbor/pull/2274)  
**Source:** 
<!-- /generated:links -->

## Goal

Reconcile previous-release leftovers before new development. Start only after accepted v0.4.29 publication verification and explicit v0.4.30 activation.

## Scope and acceptance

- Read current remote PRs, task claims, branches, release evidence and running CI across BaseHarbor, Demo, Console, Connector and this plan repository.
- Close or supersede obsolete PRs/tasks only with an integration or explicit-obsolescence reference. Preserve genuinely active/future work and owner claims; no blanket deletion of unmerged code.
- Delete incorporated temporary branches. Preserve maintained tracks, immutable tags, approval/candidate refs and evidence still needed by release verifiers; apply existing artifact-GC retention rules.
- Publish a concise kept/removed/deferred inventory with reasons on planning main. No product changes, release or task acceptance is implied by cleanup.

## Required checks

Inspect actual remote state; verify required changes are incorporated before deletion. No runtime journey or full matrix for housekeeping.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#cleanup). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

The Maintainer authorized the v0.4.30 intake on 2026-12-27. The previous tag, public assets and 0429-015 are verified. Core Main is `ded728e6aaaf97476d88878800a82858b540e0ac`, qualified Core was `06903ecd36d387f235d900b77b842c5cc68edb3b`, and current Develop is `c10187052dc88f6b3268ceba457980a353cbe758`. Demo Main and Develop both point to `ba413661be50d76cc1a572defeffe84e8f1df16d`.

Draft Core #2274 has the exact published tree `90bc66f332c30b7190e019bd54c32e351fad1e26`, preserves current Develop ancestry and records the published Main parent. Develop still trusts the v0.4.27 routing catalog. A local replay rejects the released v0.4.29 catalog, and a policy-only diagnostic exposed further historical Demo-pin and impact-classification requirements. The ordinary protected integration remains open. PR #2257 is the v0.4.31 proof and stays open. It merges cleanly in a read-only replay on the proposed baseline. #2248 remains the separate Renovate intake under 0430-005. [Baseline draft](https://github.com/mcpdev80/baseharbor/pull/2274) · [Future proof](https://github.com/mcpdev80/baseharbor/pull/2257) · [Dependency intake](https://github.com/mcpdev80/baseharbor/pull/2248)

Core and Demo are active development repositories. Console and Node Connector are archived, with no open PRs at the inventory point. Keep archived tracks, future proof branches, and historical refs without verified integration or a documented supersession. The v0.4.29 closeout already removed the individually verified completed release topic branches. Orca product cards are Ready in parallel with intake; worktree admission waits only for the published-source reconciliation to merge into Develop. Renovate does not serialize product work. The existing bilingual documentation homepage caption is recorded under 0429-015 and can be reconciled in the v0.4.30 documentation readiness work.
