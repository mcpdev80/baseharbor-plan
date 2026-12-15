---
id: t-20261215-bughunt-0428-ancestor-manifest-init-hijack
card_number: "0428-462"
card_short_title: "Ancestor baseharbor.yaml"
type: bug
areas: [cli, compose]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: planned
kanban_summary: baha app setup init inside a repository whose ancestor directories contain an unrelated baseharbor.yaml either refuses with an…
kanban_title: 0428-462 · Ancestor baseharbor.yaml
priority: normal
depends_on: [t-20261017-release-0-4-29-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261215-bughunt-0428-ancestor-manifest-init-hijack · Bug Hunt v0.4.28: Ancestor baseharbor.yaml hijacks app setup init in repo #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

`baha app setup init` inside a repository whose ancestor directories contain an unrelated `baseharbor.yaml` either refuses with an actionable message naming the foreign ancestor manifest, or cleanly uses the repository as its own root — instead of silently hijacking the ancestor manifest. Today `--quick` dies with the misleading "Error: unknown option --quick" (exit 2, a flag documented in the same command's usage), and `--yes` treats the ancestor directory (e.g. $HOME) as repository root, walks the entire home tree and hard-fails on a permission-denied file inside Docker-internal state.

## Scope

- In scope: ancestor manifest search without repo/git-root boundary or warning (`cmd/baha/app_input_resolver.go`, `currentRepositoryManifest`; its comment "app init is rooted in the current directory" contradicts behaviour), `--quick` rejection in the existing-manifest parser (`cmd/baha/app_runtime_init.go`, `parseRepositoryInitOptions` -> `unknownOptionUsage`), and hard propagation of permission errors during the repository walk (`internal/repositoryinspect/inspect.go` L292/L353, `filepath.WalkDir`).
- Out of scope: changing the documented upward-manifest search semantics for genuinely nested projects without a repo boundary, unless the fix decides otherwise explicitly; unrelated CLI redesign.
- Handoff: full dossier `~/dev/Tests/Baha-Bug-02-ancestor-manifest-captures-init.md` (baha 0.4.28-dev+9b3aa25, develop 9b3aa259; VM 192.168.6.166 rootless Docker; repo changedetection.io@2ada094b cloned to ~/tests/2026-12-15-changedetection/app; foreign ~/baseharbor.yaml dated 2026-11-04 moved to ~/tests/altbestand-2026-11-04/ as counter-proof: after the move --quick parses and detection proceeds).

## Acceptance

- With an unrelated baseharbor.yaml in an ancestor directory and none in the repo, `app setup init --quick` does not fail with "unknown option --quick"; it either initialises the repository correctly or errors with a message naming the foreign ancestor manifest and how to proceed.
- The repository walk never descends into unrelated user state (e.g. ~/.local/share/docker) and a single unreadable file does not abort initialisation with an opaque "could not resolve the repository workload source" error.
- Regression tests cover: (1) ancestor manifest + repo without manifest + --quick, (2) ancestor manifest + --yes walk with an unreadable subtree, (3) counter-proof that a clean tree behaves as before.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Public status history and evidence must identify exact source SHA, test → CI gate → trigger → actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and scope

- Product prerequisites:
- Scope boundaries:

## Public status history and evidence

- Public status transitions, linked PRs and verification evidence. Keep internal assignments and handoffs in Symphony.
