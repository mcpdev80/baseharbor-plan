---
id: t-20261125-hunt38-go-base-pin-build-stage
card_number: "0428-309"
card_short_title: "pin unpinned Go base image in"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: Pin the sole unpinned Go build-stage image in deploy/control-plane/Dockerfile to an explicit version and digest without changing…
kanban_title: 0428-309 · pin unpinned Go base image in
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1944]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
merge_heads: ["mcpdev80/baseharbor#1944@e21f97279cadff0ab2133e815971ed6a5e556606"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46306891178", "https://github.com/mcpdev80/baseharbor/actions/runs/46310376414", "https://github.com/mcpdev80/baseharbor/actions/runs/46310394900", "https://github.com/mcpdev80/baseharbor/pull/1942", "https://github.com/mcpdev80/baseharbor/actions/runs/47242359970", "https://github.com/mcpdev80/baseharbor/pull/1944", "https://github.com/mcpdev80/baseharbor/actions/runs/47245126889", "https://github.com/mcpdev80/baseharbor/commit/28a00b7cb72a001a5f9c38f265869d75e1c36a3e"]
kanban_followup_needed: "Product PR #1944 is merged and its exact head, hosted checks, and Dockerfile build proof are recorded. #1898 is historical and closed unmerged; the authoritative PR association is #1944. The record is ready for the separate acceptance step with its merge witness."
active_pr: 1944
head_sha: e21f97279cadff0ab2133e815971ed6a5e556606
---

- [ ] t-20261125-hunt38-go-base-pin-build-stage · 0428 hunt H-V38: pin unpinned Go base image in build-stage Dockerfile #task #release/v0-4-28 #status/planned #view/planned #kind/task
    <!-- generated:card -->
    **PR:** [baseharbor#1944](https://github.com/mcpdev80/baseharbor/pull/1944)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46310376414), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46310394900), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1942), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47242359970), [proof 6](https://github.com/mcpdev80/baseharbor/pull/1944), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47245126889), [proof 8](https://github.com/mcpdev80/baseharbor/commit/28a00b7cb72a001a5f9c38f265869d75e1c36a3e)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** not set  
**PRs:** [baseharbor#1944](https://github.com/mcpdev80/baseharbor/pull/1944)  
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

## Historical evidence and review — 2026-11-28

- PR #1898 was then open and non-draft at reviewed head `c2886fe2a1988fb63dc616f4cd89891d9cf4e534`; that candidate pinned `golang:1.27-alpine` to digest `sha256:70bd7ddea8b6cbe5d6943cde279d6b67feb10cc924fb9100d1d8757c1575b280`.
- Hosted run [46306891178](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178) succeeded on that historical head, including Go build, Go unit shards, and `PR Selected Checks`. It is not the final product qualification.
- The then-current review noted that `evidence/0428-309-go-base-pin/EVIDENCE-0428-309.md` needed a final-head update. The authoritative replacement and final exact-head qualification are recorded below.

## Historical incident hold — 2026-11-29

- Reviewed candidate before rework: PR #1898 head `c2886fe2a1988fb63dc616f4cd89891d9cf4e534`; prior exact-head run `46306891178` succeeded.
- Current PR head `3355ea80e1519106cf37fc28d8decb19705aac04` is not a descendant of the reviewed head (GitHub compare reports divergent history). The current PR diff contains broad `.github/**` workflow edits outside this card, plus commits `trigger PR-ci on e13874675` and `nudge PR-ci e13874675 head`; workflow_dispatch runs `46310376414` and `46310394900` were cancelled.
- Flash issued STOP/QUESTION; the latest pane snapshot shows the stop instruction and no later command. At that time the instruction was to keep PR #1898 open and preserve its worktree, refs and logs. This is historical hold context; the PR was later closed unmerged and the replacement completed through #1944.

## Historical handoff — 2026-11-29

- Worker END and remote head were verified by Flash. At that time PR #1898 remained open and unmerged; review was pending exact-head evidence refresh and independent final review. PR #1898 was later closed unmerged; see final product completion below.

## Task

Cast from hunt H-V38 (akte evidence/r28-welle6-2026-11-26/bughunt-hv38-artifact-pins/ on origin/main, anchor a87da7d1): F4 REAL - build-stage base image (Go) at Dockerfile:1 unpinned (tag-only). Pin to explicit version+digest; keep build behavior; regression via existing image tests. Cross-reference F5 (setup-node@v6 SHA pinning) = DUPLICATE of existing card t-20261125-hunt33-setup-node-sha-pin (owner-scope) - cite, do not re-cast.

## Historical Flash freeze evidence — 2026-11-29

Flash recorded the exact remote head and found `merge-base c2886fe2a..FETCH_HEAD` failed (rc=1). The worktree was then reported at head `3355ea80e`; the prior evidence path appeared staged for deletion alongside an untracked evidence directory. Flash did not reset, restore, clean, or push. The then-current hold directed preserving the worktree and refs. PR #1898 was later closed unmerged and the replacement completed through #1944; this freeze is historical.

## Historical read-only recovery assessment — 2026-11-30

Independent review confirmed reviewed product head `c2886fe2a1988fb63dc616f4cd89891d9cf4e534` contains the one-line Go image pin and historical run [46306891178](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178) passed on that old head. Current #1898 head `3355ea80e1519106cf37fc28d8decb19705aac04` and current develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` do not contain that pin; the present PR is conflicting. A potential loss-preserving route after the required disposition is a separate clean branch from current develop containing only the reviewed Dockerfile FROM-line change, leaving the frozen worktree, existing refs and PR untouched; exact-head checks and an appropriate targeted build proof would still be required. The existing Runtime Image test builds Dockerfile.binary, not this Dockerfile, so it is not proof that this Dockerfile builds. The frozen worktree could not yet be located by a bounded read-only search. This assessment preceded the later #1944 recovery and is retained as historical context.

## Historical frozen-worktree evidence — 2026-11-30

The 2026-11-30 read-only inspection recorded a Codeman worktree at the then-observed path and HEAD `3355ea80e1519106cf37fc28d8decb19705aac04`; the prior evidence path appeared staged deleted with a same-path untracked file. The tracked HEAD blob is `d727a57d7b1eaa8279d307a155f14b157030134f`; the untracked file has SHA-256 `1d349ce56466445f5656253507cab6472f48d7d5925611b898ac1faf4538826a`. No file, index, branch, worker or PR was changed during that historical inspection. The old hold was later superseded by the verified normal-transport replacement PR #1944.

Read-only follow-up: streaming the tracked HEAD blob through SHA-256 produced `1d349ce56466445f5656253507cab6472f48d7d5925611b898ac1faf4538826a`, equal to the untracked file hash; both are 5,139 bytes. Thus the on-disk file is byte-identical to HEAD despite the staged deletion plus untracked presentation. This establishes equality for this file only, without changing the index or lifting the hold.


## Final product completion — 2026-12-04

The Owner-directed recovery landed through the authoritative replacement PR [#1944](https://github.com/mcpdev80/baseharbor/pull/1944); #1898 (branch head `3355ea80e1519106cf37fc28d8decb19705aac04`) is closed unmerged and remains historical. Its historical test-artifact state is preserved in Git; this does not assert that a prior worktree path remains live. Exact reviewed PR head `e21f97279cadff0ab2133e815971ed6a5e556606` merged to `develop` as `28a00b7cb72a001a5f9c38f265869d75e1c36a3e`; the merge tree is `4936c7c1c9447026a391443f76938878d7e24a37`. Exact PR run [47245126889](https://github.com/mcpdev80/baseharbor/actions/runs/47245126889) completed SUCCESS: `cli-build`, `cli-vet`, `cli-gofmt`, all four Go unit shards (`cli-0`–`cli-3`), and required `PR Selected Checks` job [144749261873](https://github.com/mcpdev80/baseharbor/actions/runs/47245126889/job/144749261873) passed. This run's selected native runtime gates were skipped; none were required for the Dockerfile-only pin. A separate exact `deploy/control-plane/Dockerfile` BuildKit `cacheonly` log successfully completed the pinned Go builder stage, `go mod download`, `go build ./cmd/baha`, and final-stage copy.

The accepted Planner route was delivered separately by Core PR #1942, exact head `0f7dd4fd09d6bf5da32571a29b8c44d148bdce7d`, merged at `bfa9a2c84104538856ef4f19a39278405b72d109`; run [47242359970](https://github.com/mcpdev80/baseharbor/actions/runs/47242359970), required job [144738792564](https://github.com/mcpdev80/baseharbor/actions/runs/47242359970/job/144738792564). It recognizes only the tag-preserving, digest-only Go builder change and selects existing checks; it is not itself the product completion. The earlier 0428-309 preservation hold is superseded only for this verified normal-transport replacement. The historical #1898 branch head is recorded above; its test-artifact history remains available in Git.
