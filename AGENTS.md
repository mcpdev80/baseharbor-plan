# AGENTS.md

## Mandatory test-to-CI routing for every task (Owner decision 2026-11-07)

Whenever implementation adds or changes a test, the same task owns its executable CI coverage before acceptance: identify the exact test name/package and requirements, register it with an existing selected check or native gate, and prove which source changes or integration events select that check. A green unit CI alone does **not** qualify a Docker, Podman/Quadlet, real database, remote Connector or cross-repository journey. Existing package-wide discovery is valid only when the test actually runs with its needed fixture and does not skip. Use native runtime gates for both relevant families and the existing develop-branch acceptance/release qualification for cross-repository workflows; PR CI remains focused on independently runnable tests. Do not add a parallel pipeline or blanket full-matrix PR tests.

Every task handoff must state test -> check/gate -> trigger -> execution result with exact candidate SHA; absent, missing, skipped or failing mandatory tests are NOT PASS. The implementing task owns any missing gate registration, selector, trigger or native-runtime route required by its tests, in the same card and PR. Coordinate shared planner/workflow edits with the CI owner, but do not make a separate CI-owner task or handoff a prerequisite for completing the feature card. The CI owner coordinates shared-file changes and backfills prior accepted v0.4.27 test additions. See [CI routing audit](evidence/v0.4.27-ci-test-routing-audit-2026-11-07.md) and [CI integration task](tasks/t-20261018-r27-ci-lanes.md). v0.4.27 is unreleased: this decision authorizes neither full pre-release, promotion, release tags nor publication.

## Test discovery and gate-catalog doctrine

- Ordinary Go unit tests are package-discovered through `go list ./...` and `go test -list`; never create a per-test registration list for them. Reject proposals for such a list.
- A contract test that protects a card acceptance invariant must be added to `REQUIRED_CLIENT_TESTS` or that package's equivalent in the same PR. Each task card's **Test binding** row must select exactly one accurate route: normal auto-discovery, contract/REQUIRED-set, or new check/catalog. Review must stop when the row is missing, ambiguous or inconsistent with the PR.
- Adding/removing validation check files (`scripts/ci-*.py`, `scripts/test_*.py`, or gate/check scripts) or a pre-release gate requires same-PR updates to `scripts/pr-gate-plan.py` and `scripts/release-requirements.json`. `scripts/ci-workflow-policy.sh` enforces the changed-file and gate-ID cases.
- At a release-window begin marker, the exact candidate Core `scripts/pr-gate-map-v1.json` `release` label must equal the release being opened. A mismatch blocks Prepare until the label and its catalog regression are reconciled.

## Native Bases Kanban — binding task status workflow (2026-11-04)

The native Obsidian Bases board [BaseHarbor.base](BaseHarbor.base) replaces the unsupported CardBoard plugin. All task notes carry `kanban_status` (canonical lifecycle for agents), `kanban_lane` (writable Obsidian board column, including derived ready/waiting/queued), `kanban_title` and `kanban_summary` (generated display text). **Never modify generated #status/ tags or checkboxes directly.** Agents change `kanban_status`, Obsidian drag-and-drop changes `kanban_lane`; the renderer reconciles both and derives Ready from prerequisites. `active` means the assigned worker or Codex session is currently busy on that card; an owner field or historical claim alone is insufficient. The Coordinator verifies the live session-to-card mapping; only work parked behind an unaccepted task dependency may use Wait, and render returns it to Planned when the dependency is accepted. Handed-off work moves to Review and unstarted work stays Planned. Run `python3 scripts/plan.py render && python3 scripts/plan.py check` before committing and pushing. `plan.py claim` keeps both lifecycle fields in sync. Moving to closed requires a resolution and genuine HTTPS evidence; active/review/blocked retain owner/PR/blocker validation. Read [BASES-KANBAN.md](BASES-KANBAN.md) for details.


For v0.4.28, use Planning for unresolved work that has no identified follow-up.
A new Blocked card requires a concrete reason and existing canonical task IDs
in `blocked_by`. Use `kanban_followup_needed` to hold unresolved triage in
Planning. The renderer returns a Blocked card to Ready only after the linked
follow-ups and normal prerequisites are accepted. Preserve explicit
`kanban_owner_hold` and every current Owner decision.

## Current v0.4.27 CI execution — 2026-11-03

Marcel explicitly resumes Codeman. The binding work order is [CODEMAN-START.md](evidence/r27-ci-replacement-2026-10-26/CODEMAN-START.md). Work autonomously in small parallel iterations, preserve existing claims and unpublished work, and coordinate non-overlapping file ownership. There is no CI timebox or legacy-check fallback for product development. Complete ordinary CI before regular feature work. No gate manifests, evidence verification/reuse, run/job rechecking or additional receipt approval/shadow chain remains active. The only CI record contains merge SHA and PR number. Rulesets stay disabled while CI is repaired. Existing tests remain required. Owner delegation below applies. No release or tag is authorized by this planning change.

## Owner-delegated Maintainer authority — current precedence

Owner mandate 2026-11-26: local LLM worker sessions implement and transport assigned changes. At most two Coordinator-spawned Codex sessions run concurrently; they decide technical alternatives and card disposition, independently review exact worker candidates, and merge only after the required checks and evidence pass. Codex sessions do not implement product changes. Owner-only decisions remain with the Owner. Record the decision, exact source, actual checks and merge evidence; never describe an implementation session as an independent review. See the product [Development process](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md#development-process).

## Historical v0.4.26 assignments

The October 19-21 resumption, core-921/core-923 repair and release-recovery instructions are historical. v0.4.26 is published and its board is closed. They do not resume current Codeman work or assign current CI files. Preserve their [immutable original context](https://github.com/mcpdev80/baseharbor-plan/blob/5df54047097107808e92ba4fe1bb2a8197f8772a/AGENTS.md); use current task metadata and the single v0.4.27 CI order above.

Entry point for local and cloud coding agents. This repository holds BaseHarbor **planning** only; product code, engineering rules and specifications live in the product repositories.

> Planning authority: task and release notes in this repository are authoritative once this activation commit reaches `main`. GitHub source issues retain discussion/history only. Read [migration/cutover-checklist.md](migration/cutover-checklist.md) for the activation record and outstanding operational cleanup.

## Load only what your task needs

Do not read the whole vault. For an assigned task:

1. `git pull`, then `python3 scripts/plan.py show <id>` — file path, derived state, dependency status.
2. Read that task note, its release note in `releases/`, and its epic in `epics/` if `parent` points to one. Follow links only as needed.
3. For product work, read the product repository's own entry points (for BaseHarbor: [AGENTS.md](https://github.com/mcpdev80/baseharbor/blob/develop/AGENTS.md) and [DEVELOPMENT_GUIDELINES](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md)). This vault links to them; it does not duplicate them.

No task assigned? The ready-list command shows candidates, but **ready is not assigned**. The Coordinator assigns only existing authorized work. The Coordinator must not create or extend BaseHarbor cards; new findings go to Codex for disposition (new card, existing card, or no tracking), with any Owner-only decision escalated to the Owner.

## CI execution discipline

For product work, follow the binding [BaseHarbor CI execution discipline](https://github.com/mcpdev80/baseharbor/blob/develop/AGENTS.md#ci-execution-discipline): batch and precheck coherent verification candidates, inspect results before another push, justify reruns, and select impact-based checks. Repeated avoidable CI cancellations and automatic full-release PR matrices violate this rule. Planning-only edits continue to use this repository's cheap validator.

## Rules

- This is a live shared planning repository: publish planning updates directly to `main`, including claims, progress, blockers, handoffs and shared planning changes within the assigned scope. Do not create a planning branch or PR unless the Maintainer explicitly requests one. Product-code branching/review rules remain unchanged.
- Pull current `main` before editing. Before publishing, integrate concurrent changes, re-read affected notes, render and validate. Use a normal push or an expected-SHA update; on rejection repeat integration. Never overwrite another session or force-push.
- If a planning branch already exists, bring its still-relevant updates onto current `main` promptly after validation, preserve newer main content, then delete the obsolete remote branch. Publishing a handoff does not accept its product task. Do not leave completed planning branches behind.

- One assigned task per session. Claim before editing anything ([ownership protocol](WORKFLOW.md#ownership-protocol)): `scripts/plan.py claim`, commit, push; on a rejected push, pull and re-check the claim. A local `owner` field is not a lock.
- Edit only your task's note in this repository; coordinate shared notes (releases, epics, roadmap) separately.
- Respect file ownership and dependencies stated in the task; a draft or partial PR is not a completed prerequisite.
- Hand off and stop: update the task's Handoff section, set `#status/review` with the PR, push. Do not start another task on your own; report blockers.
- Never mark a task accepted or a release qualified; only the Maintainer does, with evidence. Ticking a checkbox is not acceptance.
- No force-push; preserve others' commits. All maintained text, metadata and headings in English.
- After editing metadata run `python3 scripts/plan.py render` and `python3 scripts/plan.py check`; both must pass before you push. This includes every claim, dependency acceptance, blocker update and handoff: publish the refreshed derived Ready cards and views with the task update, preserving concurrent changes.
- At Maintainer acceptance/assignment reviews, inspect the current release's ready queue and remaining prerequisite gaps. Keep independently executable task slices current so available work is visible in CardBoard Ready; do not invent readiness, weaken prerequisites or let implementation sessions start unassigned work. See [Ready queue maintenance](WORKFLOW.md) and the executable task rules.

Details: [WORKFLOW.md](WORKFLOW.md). Overview: [HOME.md](HOME.md).

## Recurring release cards

Every future concrete release needs the six [release lifecycle cards](RELEASE_WORKFLOW.md). The already-running v0.4.26 has only its four completion stages; do not recreate startup cards for it. On scheduling/changing scope run `python3 scripts/release_cycles.py sync`, then render/check and planning tests. Complete cleanup and applicable Renovate intake before new feature development. Readiness, complete pre-release authorization, promotion/tagging authorization and post-release verification are distinct. Use normal workflow results and rerun only failed/affected checks; no evidence verifier or manifest reuse. Planning card creation authorizes none of those operations.
