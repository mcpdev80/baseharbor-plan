---
id: t-20261129-full-destroy-candidate-consent
card_number: "0428-358"
card_short_title: "preserve explicit candidate"
type: task
areas: [demo]
release: v0.4.28
version: ""
parent: ""
owner: w413-0428-358-consent (session 66c283f3-ad1c-4546-922b-c71ef766478c)
kanban_status: active
kanban_lane: active
kanban_summary: The Demo lifecycle suites execute full-destroy and observability scenarios with explicit candidate consent accepted by the…
kanban_title: 0428-358 · preserve explicit candidate
priority: high
depends_on: []
repos: [mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261129-full-destroy-candidate-consent · Demo: preserve explicit candidate consent in lifecycle gates #task #release/v0-4-28 #status/active #view/active #area/demo #kind/task
    <!-- generated:card -->
    **Owner:** w413-0428-358-consent (session 66c283f3-ad1c-4546-922b-c71ef766478c) · **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w413-0428-358-consent (session 66c283f3-ad1c-4546-922b-c71ef766478c)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

The Demo lifecycle suites execute full-destroy and observability scenarios with explicit candidate consent accepted by the current Core contract. Consent remains fail-closed; the PR 1897 canary failures become reproducible and pass on the pinned Demo revision.

## Scope

- In scope: inventory every `baseharbor-demo` lifecycle invocation exercised by the current Core candidate gates, identify all affected suites sharing the missing `--confirm-candidate` path (including Docker full-destroy and Podman observability), add focused regression coverage, and document the exact source pin needed by the Core gate.
- Out of scope: changing Core consent semantics, bypassing or weakening the consent guard, CI workflow files owned by the Core owner, deployments outside the test fixtures, and unrelated Demo suites.

## Acceptance

- The affected Demo command captures the candidate digest from the current invocation and supplies it explicitly through `--confirm-candidate`; no environment-variable or implicit auto-confirm path is added.
- The handoff lists every inspected Demo invocation and maps it to its selected Core gate; every suite using the defective shared invocation is covered, including any additional same-root-cause suites found by inventory.
- Docker full-destroy and Podman observability regression cases prove the intended consented path reaches its expected result; missing, malformed, or stale consent remains rejected by Core.
- A Demo PR provides the immutable source SHA. The Core owner updates the existing gate pin in its owned workflow/configuration and verifies the exact Demo SHA is selected; this card does not authorize edits to Core `.github/**`.
- The Core canary's affected Docker and Podman gates complete successfully on a candidate that includes the Demo fix, and the consent guard remains unchanged.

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
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: `baseharbor-demo` lifecycle command and regression tests that drive the affected Docker/Podman scenarios.
- Shared files: Core source pin and workflow wiring remain owned by the Core owner; no direct edits by this task.

## Handoff

- Initial evidence: BaseHarbor PR #1897 run 46291361290, head a03bb328e108ca5c578854b908355c532315cc22. Owner reports Docker `atomic/docker/full-destroy` job 141435928877 and Podman `atomic/podman/observability` job 141435928805 fail because Demo invokes deployment without `--confirm-candidate`.
- Handoff must add the Demo PR/SHA, owner-confirmed Core source pin, and terminal Hosted CI run IDs for both affected gates. Newest first.
