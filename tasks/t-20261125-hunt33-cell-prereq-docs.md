---
id: t-20261125-hunt33-cell-prereq-docs
card_number: "0428-296"
card_short_title: "hunt33-cell-prereq-docs"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: codex-pr-1899
kanban_status: closed
kanban_lane: closed
kanban_summary: Document the provider-image and host-runtime prerequisites for the object-storage acceptance cell in the English and German…
kanban_title: 0428-296 · hunt33-cell-prereq-docs
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1899]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46308208025", "https://github.com/mcpdev80/baseharbor/actions/runs/46378973057", "https://github.com/mcpdev80/baseharbor/pull/1899", "https://github.com/mcpdev80/baseharbor/commit/939dc6a9c3e49a0530309facbd9360aff9e22ea1"]
---

- [x] t-20261125-hunt33-cell-prereq-docs · 0428 hunt H-V33: hunt33-cell-prereq-docs #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** codex-pr-1899  
    **PR:** [baseharbor#1899](https://github.com/mcpdev80/baseharbor/pull/1899)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46308208025), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46378973057), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1899), [proof 4](https://github.com/mcpdev80/baseharbor/commit/939dc6a9c3e49a0530309facbd9360aff9e22ea1)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** codex-pr-1899  
**Priority:** not set  
**PRs:** [baseharbor#1899](https://github.com/mcpdev80/baseharbor/pull/1899)  
**Source:** 
<!-- /generated:links -->

## Goal

Document the provider-image and host-runtime prerequisites for the object-storage acceptance cell in the English and German how-to pages.

## Scope

- In scope: `docs/how-to/object-storage.md` and `docs/de/how-to/object-storage.md`; identify the SeaweedFS provider image and `weed` utility, the docker-only CI runtime selection, and the rootless Docker host setup with source references.
- Out of scope: `.github/**`, product code, CI behavior, and documentation changes unrelated to these prerequisites.

## Acceptance

- Both language pages accurately name `docker.io/chrislusf/seaweedfs:4.47`, the `ProviderImage` source, the `weed` utility, and the object-storage acceptance workflow reference.
- Both pages explain the `BASEHARBOR_TEST_RUNTIME=docker` host prerequisite and rootless setup script without implying that all CI cells use Docker.
- The PR changes only the two in-scope documentation files and preserves their language-specific links.

## Required checks

- Hosted documentation audit, English strict docs, German strict docs, and candidate page build pass on the exact PR head.
- Hosted `PR Selected Checks` succeeds on the same SHA; skipped unrelated runtime gates are not acceptance evidence for this docs-only scope.

## Evidence and review

- PR #1899 head `1d62b35e3dfc9aa7babb03563dda21b1ec094656`; Hosted run [46307089938](https://github.com/mcpdev80/baseharbor/actions/runs/46307089938) completed successfully. It includes the documentation audit, both strict documentation jobs, candidate page build, and `PR Selected Checks`.
- Review finding before acceptance: the German page contains the misspellings `Qalifizierung` and `Kanomische`. w415 has received a narrow correction mission and posted CLAIM_READY; it is waiting for GO with no product edits yet. Final rework verified: PR #1899 head `be47bdeae5cb02055afc57a468061a5327e2a061`, one German documentation file, exactly two spelling corrections. Hosted run [46308208025](https://github.com/mcpdev80/baseharbor/actions/runs/46308208025) completed successfully on that exact head with `PR Selected Checks`, documentation audit, both strict docs checks, and page build. The earlier run applies only to the prior SHA and is not final evidence.

## Handoff

- Worker END verified by Flash. PR remains open and unmerged; status is review pending the focused text correction and independent final review.

## Task

Hunt H-V33 fund: provider-image dependency (weed, workflow l.196) not documented as cell prerequisite; host side docker-only assumption undocumented. Docs task (docs/ reference) - no workflow edit.

## Documentation review correction — 2026-11-30

Owner-authorized independent Codex desktop session `codex-pr-1899` is continuing the preserved PR #1899 after the previous owner w415 handed off and no longer has an active lane. The prior candidate and Hosted run remain evidence; this claim does not accept or close the task. Review found that English setup link markup is quoted as code and points to a nonexistent `docs/how-to/getting-started.md`; the German text repeats the same English pseudo-link. Correct the links and remove implementation-status prose in the two task-owned pages, integrate current develop normally, then use only applicable documentation checks and independent review before merge.

## Link correction and current develop integration — 2026-11-30

PR [#1899](https://github.com/mcpdev80/baseharbor/pull/1899) advanced by normal push from `be47bdeae5cb02055afc57a468061a5327e2a061` to `bdd958e86db49dc9fc32462acd7e9dfa40f94f6f`. Merge commit `28e6040` integrates `develop` at `5d7386ffed4531afe264a4195271cd19f9c5cb73`; the final diff still contains only the two scoped documentation pages. The correction uses the existing English and German tutorial targets and removes implementation-status prose from the public pages. `git diff --check` and local documentation audit passed; the audit ran its six embedded checks locally. Static CI plan selects the four documentation validations and no runtime gates. Hosted run [46378346465](https://github.com/mcpdev80/baseharbor/actions/runs/46378346465) is in progress on this exact head; independent final review, terminal required CI and actual merge remain outstanding.

## Documentation qualification — 2026-11-30

Hosted run [46378346465](https://github.com/mcpdev80/baseharbor/actions/runs/46378346465) completed SUCCESS on PR #1899 head `bdd958e86db49dc9fc32462acd7e9dfa40f94f6f` against develop `5d7386ffed4531afe264a4195271cd19f9c5cb73`: documentation audit, EN/DE strict builds, Pages candidate build and `PR Selected Checks` all passed. GitHub reports the required check from Actions integration 15368 and PR merge state CLEAN. No runtime gate executed. The implementing Codex session cannot supply its own independent final review; review of the full current two-file candidate remains outstanding before merge and closure.

## Independent review correction — 2026-11-30

Independent Codex review of head `bdd958e86db49dc9fc32462acd7e9dfa40f94f6f` returned REVISE: the acceptance criteria require both language pages to reference the object-storage acceptance workflow, which was absent. The review checked the complete two-file diff, source references and successful Hosted run; this is not acceptance for a later head. Follow-up commit `4d8444d27df9bbaded0fdf41f38cdb4eec01a854` names `.github/workflows/runtime-s3-acceptance.yml` on both pages, retaining the corrected tutorial links. Normal push triggered the targeted documentation run [46378973057](https://github.com/mcpdev80/baseharbor/actions/runs/46378973057), currently in progress. Independent re-review of the final head and terminal required checks remain pending.

## Independent final review and exact-head checks — 2026-11-30

Separate Codex desktop review session `01a22b7c-6e61-7b11-aeee-37cfdf4da812` independently reviewed the complete current PR #1899 diff and returned **APPROVE** for head `4d8444d27df9bbaded0fdf41f38cdb4eec01a854`, base `5d7386ffed4531afe264a4195271cd19f9c5cb73`. Its earlier finding was corrected: both language pages now name `.github/workflows/runtime-s3-acceptance.yml`. The reviewer verified the image and ProviderImage source, weed utility, Docker-specific rootless CI prerequisite, in-scope EN/DE files and working language links. Hosted run [46378973057](https://github.com/mcpdev80/baseharbor/actions/runs/46378973057) completed SUCCESS on that head: documentation audit, EN and DE strict builds, candidate Pages build and required `PR Selected Checks` passed; the required check belongs to GitHub Actions integration 15368. Runtime gates were not selected. Acceptance awaits the actual PR merge and verification of its merge commit.

## Accepted and merged — 2026-11-30

PR [#1899](https://github.com/mcpdev80/baseharbor/pull/1899) was squash merged after independent APPROVE and successful affected documentation checks on head `4d8444d27df9bbaded0fdf41f38cdb4eec01a854`. GitHub reports merge commit [`939dc6a9c3e49a0530309facbd9360aff9e22ea1`](https://github.com/mcpdev80/baseharbor/commit/939dc6a9c3e49a0530309facbd9360aff9e22ea1), verified as the develop tip after merge. The independent review and exact-head run are recorded above.
