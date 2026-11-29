---
id: t-20261125-hunt38-go-base-pin-build-stage
card_number: "0428-309"
card_short_title: "pin unpinned Go base image in"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w414-0428-309-gobasepin (session 0f86ed58-37aa-44e6-9ee1-86478c7dd280)
kanban_status: review
kanban_lane: review
kanban_summary: Pin the sole unpinned Go build-stage image in deploy/control-plane/Dockerfile to an explicit version and digest without changing…
kanban_title: 0428-309 · pin unpinned Go base image in
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1898]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46306891178"]
---

- [ ] t-20261125-hunt38-go-base-pin-build-stage · 0428 hunt H-V38: pin unpinned Go base image in build-stage Dockerfile #task #release/v0-4-28 #status/review #view/review #kind/task
    <!-- generated:card -->
    **Owner:** w414-0428-309-gobasepin (session 0f86ed58-37aa-44e6-9ee1-86478c7dd280)  
    **PR:** [baseharbor#1898](https://github.com/mcpdev80/baseharbor/pull/1898)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w414-0428-309-gobasepin (session 0f86ed58-37aa-44e6-9ee1-86478c7dd280)  
**Priority:** not set  
**PRs:** [baseharbor#1898](https://github.com/mcpdev80/baseharbor/pull/1898)  
**Source:** 
<!-- /generated:links -->

## Goal

Pin the sole unpinned Go build-stage image in `deploy/control-plane/Dockerfile` to an explicit version and digest without changing build behavior.

## Scope

- In scope: only `deploy/control-plane/Dockerfile` and the task evidence needed to show the exact candidate and qualification.
- Out of scope: product code, other images, `.github/**`, CI workflow behavior, release files, and unrelated pin findings (setup-node is tracked separately).

## Acceptance

- The build-stage image retains the `golang:1.27-alpine` tag and pins a verified matching digest.
- The Dockerfile build steps and application build behavior remain unchanged.
- The candidate is qualified on its final exact PR head by the applicable Hosted gates, including Go build/unit coverage and `PR Selected Checks`.
- Evidence records the final SHA, each required check, run ID, and terminal result; no stale-head run is represented as current evidence.

## Evidence and review

- PR #1898 is open and non-draft at head `c2886fe2a1988fb63dc616f4cd89891d9cf4e534`; the one-line Dockerfile change pins `golang:1.27-alpine` to digest `sha256:70bd7ddea8b6cbe5d6943cde279d6b67feb10cc924fb9100d1d8757c1575b280`.
- Hosted run [46306891178](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178) completed successfully on that exact head, including Go build, Go unit shards, and `PR Selected Checks`.
- Review finding before acceptance: `evidence/0428-309-go-base-pin/EVIDENCE-0428-309.md` lists earlier candidate heads and ends with “Task complete.” Update it to include the verified current head and run, then rerun the applicable Hosted checks on the resulting final head.

## Handoff

- Worker END and remote head verified by Flash. PR remains open and unmerged; review is pending exact-head evidence refresh and independent final review.

## Task

Cast from hunt H-V38 (akte evidence/r28-welle6-2026-11-26/bughunt-hv38-artifact-pins/ on origin/main, anchor a87da7d1): F4 REAL - build-stage base image (Go) at Dockerfile:1 unpinned (tag-only). Pin to explicit version+digest; keep build behavior; regression via existing image tests. Cross-reference F5 (setup-node@v6 SHA pinning) = DUPLICATE of existing card t-20261125-hunt33-setup-node-sha-pin (owner-scope) - cite, do not re-cast.
