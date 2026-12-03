---
id: t-20261203-cli-unknown-native-gate-routing
card_number: 0428-424
card_short_title: route cmd/baha/ux.go to native
type: task
areas: []
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Make the existing Docker and rootless-Podman data-capabilities checks execute for the source coverage row added for…
kanban_title: 0428-424 · route cmd/baha/ux.go to native
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1912"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/47220646430", "https://github.com/mcpdev80/baseharbor/commit/df305bbdd048bf12addcb074aeb0b46e2bdd7eb2"]
active_pr: 1912
head_sha: 4df0a6997fe18d744230537f813a9c5627401c18
kanban_scope: [scripts/pr-gate-coverage.json]
kanban_acceptance: ["Continue only the existing PR #1912 after refreshing its live head and develop base. Preserve the existing source.cmd_baha_ux_go component row and its Docker/Podman data-capabilities surfaces.", "In scripts/pr-gate-coverage.json, add source.cmd_baha_ux_go to source_components for the existing native/docker/data-capabilities and native/podman/data-capabilities checks. Keep the change limited to these two existing mappings; do not add gates or alter workflow files.", "On the resulting exact PR head, show that the existing native gate planner selects both data-capabilities checks, then record terminal passing results for those Docker and rootless-Podman jobs and PR Selected Checks. Keep the PR open and unaccepted for independent Quality review."]
kanban_followup_needed: ""
merge_heads: ["mcpdev80/baseharbor#1912@9b016b658ffa99efc92a51840fdf772bd1f11f35"]
---

- [x] t-20261203-cli-unknown-native-gate-routing · CLI gates: route cmd/baha/ux.go to native runtime checks #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1912](https://github.com/mcpdev80/baseharbor/pull/1912)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/47220646430), [proof 2](https://github.com/mcpdev80/baseharbor/commit/df305bbdd048bf12addcb074aeb0b46e2bdd7eb2)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1912](https://github.com/mcpdev80/baseharbor/pull/1912)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the existing Docker and rootless-Podman data-capabilities checks execute for the source coverage row added for `cmd/baha/ux.go` on PR #1912. The current source component maps to both surfaces, but neither native check lists that component in `source_components`, so the native jobs are skipped.

## Scope

- In scope: the existing `source.cmd_baha_ux_go` mapping in `scripts/pr-gate-coverage.json` and the `source_components` lists for the existing Docker and Podman data-capabilities native checks.
- Out of scope: product code, tests, CI workflows, new gates, changes to other source mappings, acceptance, and merging.

## Acceptance

- Continue only PR #1912 after refreshing its current head and the current `develop` SHA.
- Preserve the existing `source.cmd_baha_ux_go` component row and its Docker/Podman data-capabilities surfaces.
- Add `source.cmd_baha_ux_go` to the `source_components` list for both existing `native/docker/data-capabilities` and `native/podman/data-capabilities` checks. Keep the diff limited to those two mappings in `scripts/pr-gate-coverage.json`.
- On the resulting exact head, the existing native gate planner selects both checks, and Hosted CI records terminal passes for Docker data-capabilities, rootless-Podman data-capabilities, and PR Selected Checks.
- Record the exact base SHA, PR head, changed paths, planner selection and run URLs. Leave PR #1912 open for independent Quality review; do not accept or merge it.

## Required checks

- No new tests or workflow are required; this card repairs selection metadata for existing native checks.
- Confirm the plan output selects both native checks on the final candidate and inspect the terminal Hosted results bound to that exact head.
- Do not rerun unaffected checks or accept/merge the PR.

## Dependencies and file ownership

- Owned file: `scripts/pr-gate-coverage.json`, limited to the two existing data-capabilities `source_components` mappings.
- Shared files: none beyond the existing coverage catalog; preserve all other rows.

## Handoff

- Parent task: [0428-325](t-20261125-hunt45-cli-unknown-command-hardening.md). Its handoff for PR #1912 at `e67dbd43b7c7a92e4c236efd33c7157a844bbfcc` reports that run [46996213303](https://github.com/mcpdev80/baseharbor/actions/runs/46996213303) skipped both required native data-capabilities jobs.
- That candidate's `source.cmd_baha_ux_go` component has both runtime surfaces, but the existing native check records do not name the component in their `source_components`; this card owns only that missing linkage and its exact-head evidence.

## Current exact integration

Core [#1912](https://github.com/mcpdev80/baseharbor/pull/1912) merged into develop from `9b016b658ffa99efc92a51840fdf772bd1f11f35` as `df305bbdd048bf12addcb074aeb0b46e2bdd7eb2`. The exact pull-request run executed both Docker and rootless Podman data-capabilities checks successfully, together with the four CLI shards and PR Selected Checks. [Hosted run 47220646430](https://github.com/mcpdev80/baseharbor/actions/runs/47220646430).

## Acceptance record

Independent review confirmed the existing Docker and rootless Podman mappings on the integrated candidate. Both data-capabilities checks and the required aggregate completed successfully on its exact head. [Run 47220646430](https://github.com/mcpdev80/baseharbor/actions/runs/47220646430).
