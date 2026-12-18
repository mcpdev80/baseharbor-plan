---
id: t-20261218-r29-quickstart-first-shell
card_number: "0429-035"
card_short_title: "Quickstart in the first shell"
type: bug
areas: [platform]
release: v0.4.29
version: ""
parent: v0.4.29
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Remove the two confirmed v0.4.28.1 onboarding stops: the installer verifies its executable but the next README command may not…"
kanban_title: "0429-035 · Quickstart in the first shell"
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2187]
merge_heads: ["mcpdev80/baseharbor#2187@04f947127f15c1748d85fe2655c6b33e453f778e"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2187"]
early: true
---

- [x] t-20261218-r29-quickstart-first-shell · Make the documented Quickstart runnable in the first shell #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2187](https://github.com/mcpdev80/baseharbor/pull/2187)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2187)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2187](https://github.com/mcpdev80/baseharbor/pull/2187)  
**Source:** 
<!-- /generated:links -->

## Goal

Remove the two confirmed v0.4.28.1 onboarding stops: the installer verifies its executable but the next README command may not find it, and the sample scaffold command needs an explicit target directory.

## Scope and ownership

Own the installer-facing Quickstart guidance, EN/DE examples and their checks. Start with the documentation and only change installer guidance where needed; never edit a user's shell startup files silently. Keep runtime bootstrap diagnostics in the separate linked release card.

## Acceptance

- In a clean supported Linux shell, follow the published sequence verbatim. It selects and verifies the just-installed `baha` in the same terminal; it does not resolve an older executable earlier in PATH. Cover the default bin directory and a custom install directory containing spaces.
- Provide the correct sample scaffold command with an explicit destination (for example `--directory "$PWD"` in the dedicated sample directory). Confirm the command writes the expected project there and does not touch another checkout.
- Keep the first-launch guide continuous through Core readiness, the required operator/tenant login where applicable, and a real sample HTTP check. Distinguish scaffold success, Core readiness and live app response.

## Required checks

- **Test binding: contract.** Bind the installer/Quickstart command regressions to the existing required test set and run the applicable clean-shell/source-exact smoke on the existing acceptance route. Record check, trigger, exact commit and non-skipped results; no separate pipeline.
