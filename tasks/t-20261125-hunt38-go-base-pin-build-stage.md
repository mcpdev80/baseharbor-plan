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
kanban_status: blocked
kanban_lane: blocked
kanban_summary: Pin the sole unpinned Go build-stage image in deploy/control-plane/Dockerfile to an explicit version and digest without changing…
kanban_title: 0428-309 · pin unpinned Go base image in
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1898]
sources: []
blocker: "PR #1898 remains unsafe: the current head 3355ea80e is unrelated to reviewed head c2886fe2a, contains out-of-scope .github/** changes and manual CI-trigger commits, and conflicts with develop. w414 is idle and stopped. Flash froze the worktree at 3355ea80e with staged deletion of the prior evidence file and untracked evidence; no QUESTION was received. Preserve all artifacts; no reset, restore, cleanup, push, or merge. Resume only after a documented safe recovery plan using normal transport."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46306891178", "https://github.com/mcpdev80/baseharbor/actions/runs/46310376414", "https://github.com/mcpdev80/baseharbor/actions/runs/46310394900"]
---

- [ ] t-20261125-hunt38-go-base-pin-build-stage · 0428 hunt H-V38: pin unpinned Go base image in build-stage Dockerfile #task #release/v0-4-28 #status/blocked #view/blocked #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1898](https://github.com/mcpdev80/baseharbor/pull/1898)  
    **Blocker:** PR \#1898 remains unsafe: the current head 3355ea80e is unrelated to reviewed head c2886fe2a, contains out-of-scope .github/\*\* changes and manual CI-trigger commits, and conflicts with develop. w414 is idle and stopped. Flash froze the work…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46310376414), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46310394900)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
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

## Incident hold — 2026-11-29

- Reviewed candidate before rework: PR #1898 head `c2886fe2a1988fb63dc616f4cd89891d9cf4e534`; prior exact-head run `46306891178` succeeded.
- Current PR head `3355ea80e1519106cf37fc28d8decb19705aac04` is not a descendant of the reviewed head (GitHub compare reports divergent history). The current PR diff contains broad `.github/**` workflow edits outside this card, plus commits `trigger PR-ci on e13874675` and `nudge PR-ci e13874675 head`; workflow_dispatch runs `46310376414` and `46310394900` were cancelled.
- Flash issued STOP/QUESTION; the latest pane snapshot shows the stop instruction and no later command. Keep PR #1898 open and unmerged; preserve the worktree, refs and logs. No reset, cleanup, restore, push or merge. Resume only after the exact preserved state is verified and Luna publishes a safe normal-push recovery disposition.

## Handoff

- Worker END and remote head verified by Flash. PR remains open and unmerged; review is pending exact-head evidence refresh and independent final review.

## Task

Cast from hunt H-V38 (akte evidence/r28-welle6-2026-11-26/bughunt-hv38-artifact-pins/ on origin/main, anchor a87da7d1): F4 REAL - build-stage base image (Go) at Dockerfile:1 unpinned (tag-only). Pin to explicit version+digest; keep build behavior; regression via existing image tests. Cross-reference F5 (setup-node@v6 SHA pinning) = DUPLICATE of existing card t-20261125-hunt33-setup-node-sha-pin (owner-scope) - cite, do not re-cast.

## Flash freeze evidence — 2026-11-29\n\nFlash verified the exact remote head via ls-remote and confirmed `merge-base c2886fe2a..FETCH_HEAD` fails (rc=1). The preserved worktree `baseharbor/lane-0428-309-gobasepin` is at `3355ea80e`; `evidence/0428-309-go-base-pin/EVIDENCE-0428-309.md` is staged for deletion and a separate `evidence/` directory is untracked. Flash did not reset, restore, clean, or push. w414 was interrupted and is now idle; the required worker QUESTION was not received. Keep PR #1898 open and unmerged; preserve the worktree and all refs until a normal-push-only recovery disposition is published.

## Read-only recovery assessment — 2026-11-30

Independent review confirmed reviewed product head `c2886fe2a1988fb63dc616f4cd89891d9cf4e534` contains the one-line Go image pin and historical run [46306891178](https://github.com/mcpdev80/baseharbor/actions/runs/46306891178) passed on that old head. Current #1898 head `3355ea80e1519106cf37fc28d8decb19705aac04` and current develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` do not contain that pin; the present PR is conflicting. A potential loss-preserving route after the required disposition is a separate clean branch from current develop containing only the reviewed Dockerfile FROM-line change, leaving the frozen worktree, existing refs and PR untouched; exact-head checks and an appropriate targeted build proof would still be required. The existing Runtime Image test builds Dockerfile.binary, not this Dockerfile, so it is not proof that this Dockerfile builds. The frozen worktree could not yet be located by a bounded read-only search. This note is not Luna’s recovery disposition and does not release the existing hold or authorize a push, merge, reset or cleanup.

## Frozen worktree read-only verification — 2026-11-30

The frozen worktree was located via the repository worktree registry at `/home/marcel/dev/baseharbor-ecosystem/baseharbor/lane-0428-309-gobasepin` on Codeman. Read-only inspection confirms HEAD `3355ea80e1519106cf37fc28d8decb19705aac04`; the prior evidence path is staged deleted and a same-path untracked file remains. The tracked HEAD blob is `d727a57d7b1eaa8279d307a155f14b157030134f`; the untracked file has SHA-256 `1d349ce56466445f5656253507cab6472f48d7d5925611b898ac1faf4538826a`. No file, index, branch, worker or PR was changed. The existing hold remains until Luna publishes the required loss-preserving normal-transport disposition.

Read-only follow-up: streaming the tracked HEAD blob through SHA-256 produced `1d349ce56466445f5656253507cab6472f48d7d5925611b898ac1faf4538826a`, equal to the untracked file hash; both are 5,139 bytes. Thus the on-disk file is byte-identical to HEAD despite the staged deletion plus untracked presentation. This establishes equality for this file only, without changing the index or lifting the hold.
