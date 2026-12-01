---
id: t-20261201-pr1922-develop-requalification
card_number: "0428-372"
card_short_title: "requalify PR 1922"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO disposition)
kanban_status: review
kanban_lane: review
kanban_summary: "Bring the existing PR #1922 candidate up to current develop and measure its event-specific validation after the test-only…"
kanban_title: "0428-372 · requalify PR 1922"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1922]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1922", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/tasks/t-20261201-perses-companydev-test-isolation.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-372-pr1922-requalification.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-372-w516-terminal-check.md"]
---

- [ ] t-20261201-pr1922-develop-requalification · CI: requalify PR 1922 after develop sync #task #release/v0-4-28 #status/review #view/review #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** high  
    **PR:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1922), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/tasks/t-20261201-perses-companydev-test-isolation.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-372-pr1922-requalification.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-372-w516-terminal-check.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO disposition)  
**Priority:** high  
**PRs:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
**Source:** 
<!-- /generated:links -->

## Goal

Bring the existing PR #1922 candidate up to current `develop` and measure its event-specific validation after the test-only `company-dev` isolation fix merged through PR #1925. This is a transport and qualification task for the existing integration candidate; it does not create another PR or accept/merge #1922.

## Scope

- Refresh PR #1922, `develop`, current claims, task 0428-368/369/370 evidence, and active ownership before acting. Baseline measured 2026-12-01: PR OPEN at `9c0c78297c5b264502736997b1f1b1f4fd43bc71`, `develop` at `64a16557d2a1493a15acbb8dffb464866c2471ee`, PR BEHIND.
- On the existing PR #1922 branch, integrate current `origin/develop` with a normal `git merge origin/develop`, preserving both sides. Push normally; no force-push, cherry-pick, new PR, or unrelated code edits.
- If a merge conflict requires a semantic decision or changes unrelated behavior, stop before resolving it and report exact files and alternatives to Luna. Do not edit `app_init_*`, `scripts/pr-gate-coverage.json`, `.github/**`, runner configuration, or the zsh wrapper/runner prerequisite tracked separately by 0428-327.
- After the merge, capture the exact resulting PR head and observe existing impact-selected Hosted PR checks to terminal. Also run the existing Hosted `workflow_dispatch` validation path needed to confirm the Perses `company-dev` tests on this exact candidate. Keep the known missing-zsh result distinct and make no runner/workflow change.
- No local tests, product changes beyond the normal develop merge, PR review/acceptance/merge, or release action.

## Acceptance

- Record the pre-merge PR/develop SHAs, merge commit and exact resulting PR head; confirm ancestry includes the measured `develop` head.
- Record terminal status and relevant job results for exact-head PR validation (`PR Selected Checks` must be identified, including its integration origin) and the existing workflow-dispatch validation. Name the Perses tests and confirm whether the `company-dev` failure is resolved; separately classify the zsh failure under 0428-327.
- Report any unresolved Required Check or semantic conflict to Luna. A green subset is not acceptance of PR #1922; this task itself only records the bounded synchronization and qualification outcome.
- Save a concise exact-head receipt in `evidence/2026-12-01/0428-372-pr1922-requalification.md`.

## Required checks

- Hosted PR checks selected by the existing impact rules on the exact merged candidate, observed by the lane that pushed it through terminal completion. Record Run IDs, job names, exact SHA, result, and `PR Selected Checks` integration ID where applicable.
- Existing Hosted workflow-dispatch validation for the exact merged candidate to exercise the two Perses dashboard tests. No local test execution or blanket release matrix.

## Dependencies and file ownership

- Existing integration candidate only: `mcpdev80/baseharbor#1922`. No new implementation write-set. The only permissible change is the normal merge of current `develop` into the existing branch and strictly necessary merge resolution; stop for Luna if resolution needs a product decision.
- Keep 0428-327's missing-zsh issue separate. Do not modify task 0428-322, the closed 0428-370 card, or the already completed 0428-368/369 diagnosis records.

## Handoff

Dispatch after this card is published and a unique claim is verified. Handoff must include branch, merge commit, exact PR head, changed-file list, ancestry evidence, terminal Hosted run/job IDs, and a separate disposition for the Perses and zsh results. No PR acceptance or merge.


## PO-Disposition — 2026-12-01

Worker evidence satisfies this card's bounded requalification/reporting scope. Exact candidate head is `55afd4ed42adf6791d5d1284bc428bf727d5bbae`; workflow_dispatch run `46626470004` completed successfully and confirmed the two Perses tests pass. Required PR run `46609893380` is terminal failure because `TestEndToEndInstalledZshAndFishWrappers` cannot find zsh in the runner. This is the separately tracked 0428-327 runner prerequisite; do not treat the PR as qualified or accepted. The qualification handoff is in review, while PR #1922 remains blocked from acceptance/merge pending the applicable required check and independent review. Lane evidence is published at [0428-372 requalification](../evidence/2026-12-01/0428-372-pr1922-requalification.md).


## Supplemental terminal check — 2026-12-01

Flash independently verified w516 report: PR #1922 exact head `55afd4ed42adf6791d5d1284bc428bf727d5bbae`, pull_request run `46609893380` terminal FAILURE (zsh prerequisite tracked by 0428-327 and ORAS HTTP 618 transient in docker/data-capabilities); workflow_dispatch run `46626470004` terminal SUCCESS with Perses company-dev tests green. The ORAS failure is an additional exact-head qualification failure; rerun required PR checks after the 0428-327 zsh fix. Card remains in review and PR #1922 is not qualified/accepted. Full lane receipt: [w516 terminal check](../evidence/2026-12-01/0428-372-w516-terminal-check.md).
