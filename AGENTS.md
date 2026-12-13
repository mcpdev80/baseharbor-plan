# AGENTS.md

For the contributor workflow, see [WORKFLOW.md](WORKFLOW.md). For the public
board and its navigation, see [BASES-KANBAN.md](BASES-KANBAN.md) and
[HOME.md](HOME.md).

## Mandatory test-to-CI routing for every task (Owner decision 2026-11-07)

Whenever implementation adds or changes a test, the same task owns its executable CI coverage before acceptance: identify the exact test name/package and requirements, register it with an existing selected check or native gate, and prove which source changes or integration events select that check. A green unit CI alone does **not** qualify a Docker, Podman/Quadlet, real database, remote Connector or cross-repository journey. Existing package-wide discovery is valid only when the test actually runs with its needed fixture and does not skip. Use native runtime gates for both relevant families and the existing develop-branch acceptance/release qualification for cross-repository workflows; PR CI remains focused on independently runnable tests. Do not add a parallel pipeline or blanket full-matrix PR tests.

Every acceptance record must state test → check/gate → trigger → execution result at the exact candidate SHA; absent, missing, skipped or failing mandatory tests are NOT PASS. The task scope includes any missing gate registration, selector, trigger or native-runtime route required by its tests. Shared planner/workflow changes and the backfill of previously accepted v0.4.27 test additions remain required product-planning work; see the [CI routing audit](evidence/v0.4.27-ci-test-routing-audit-2026-11-07.md) and [CI integration task](tasks/t-20261018-r27-ci-lanes.md). The historical CI-routing decision granted no authority for pre-release, promotion, tagging or publication.

## Test discovery and gate-catalog doctrine

- Ordinary Go unit tests are package-discovered through `go list ./...` and `go test -list`; never create a per-test registration list for them. Reject proposals for such a list.
- A contract test that protects a card acceptance invariant must be added to `REQUIRED_CLIENT_TESTS` or that package's equivalent in the same PR. Each task card's **Test binding** row must select exactly one accurate route: normal auto-discovery, contract/REQUIRED-set, or new check/catalog. Review must stop when the row is missing, ambiguous or inconsistent with the PR.
- Adding/removing validation check files (`scripts/ci-*.py`, `scripts/test_*.py`, or gate/check scripts) or a pre-release gate requires same-PR updates to `scripts/pr-gate-plan.py` and `scripts/release-requirements.json`. `scripts/ci-workflow-policy.sh` enforces the changed-file and gate-ID cases.
- At a release-window begin marker, the exact candidate Core `scripts/pr-gate-map-v1.json` `release` label must equal the release being opened. A mismatch blocks Prepare until the label and its catalog regression are reconciled.

## Public product planning

This repository publishes product requirements, release scope, public
milestones and verified evidence. Product requirements and release notes are
authoritative here. Historical planning work remains available in Git. Plan
updates publish public product milestones only; they do not automatically
dispatch or hand work to an execution system.

Read a card with `python3 scripts/plan.py show <id>`. Follow its linked
release, dependencies and public acceptance criteria. Product engineering
and verification rules live in the [BaseHarbor development guidelines](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md).

The public board uses Planned, In Progress, Review, Blocked and Done.
Relevant product blockers retain their concrete explanations and linked
follow-up cards. Keep Owner holds and existing release decisions. Before
publishing completed work, preserve the reviewed PR head, exact merge
witness and genuine HTTPS evidence.

## CI execution discipline

For product work, follow the binding [BaseHarbor CI execution discipline](https://github.com/mcpdev80/baseharbor/blob/develop/AGENTS.md#ci-execution-discipline): batch and precheck coherent verification candidates, inspect results before another push, justify reruns, and select impact-based checks. Repeated avoidable CI cancellations and automatic full-release PR matrices violate this rule. Planning-only edits continue to use this repository's cheap validator.

## Public edits

- Preserve card identities, product dependencies, acceptance criteria,
  review evidence and release history.
- Read the current main branch before editing. Render and validate with
  `python3 scripts/plan.py render` and `python3 scripts/plan.py check`.
- Plan is the public product board. Publish only aggregate public milestones:
  Ready → Planned,
  implementation begun → In Progress, acceptance-ready → Review, relevant
  product blocker → Blocked, and accepted, checked and integrated → Done.
  See [KANBAN-GUIDE.md](KANBAN-GUIDE.md) for multi-package mapping.
- `kanban_status` is the published milestone and `kanban_lane` is a generated
  display field. Keep product requirements, dependencies, releases and
  acceptance evidence in the public task records.
- Publish a successful integration only after independent acceptance,
  mandatory checks and verified merge of the reviewed head.
- Use normal Git history and reconcile concurrent changes. Deployment and
  runtime execution remain outside this public planning repository.

Read [WORKFLOW.md](WORKFLOW.md) for contributor guidance,
[BASES-KANBAN.md](BASES-KANBAN.md) for the board, and [HOME.md](HOME.md) for
product planning navigation.

## Recurring release cards

Every future concrete release needs the six [release lifecycle cards](RELEASE_WORKFLOW.md). The already-running v0.4.26 has only its four completion stages; do not recreate startup cards for it. On scheduling/changing scope run `python3 scripts/release_cycles.py sync`, then render/check and planning tests. Follow the version-specific startup policy; complete applicable Renovate intake before Prepare. Readiness, complete pre-release authorization, promotion/tagging authorization and post-release verification are distinct. Use normal workflow results and rerun only failed/affected checks; no evidence verifier or manifest reuse. Planning card creation authorizes none of those operations.
