---
id: t-20261129-full-destroy-candidate-consent
card_number: "0428-358"
card_short_title: "preserve explicit candidate"
type: task
areas: [demo]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: The Demo lifecycle suites execute full-destroy and observability scenarios with explicit candidate consent accepted by the…
kanban_title: 0428-358 · preserve explicit candidate
priority: high
depends_on: [t-20261214-targeted-full-destroy-runtime]
repos: [mcpdev80/baseharbor-demo]
prs: [mcpdev80/baseharbor-demo#189]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-demo/pull/185", "https://github.com/mcpdev80/baseharbor-demo/pull/189", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/47217653523", "https://github.com/mcpdev80/baseharbor/actions/runs/47295135200/job/144912817551", "https://github.com/mcpdev80/baseharbor/actions/runs/47295135200/job/144913582384"]
kanban_followup_needed: "Await an authorized Core integration SHA and run authorization for the Docker full-destroy and Podman observability gates; keep this planned until both exact-run results are available."
---

- [ ] t-20261129-full-destroy-candidate-consent · Demo: preserve explicit candidate consent in lifecycle gates #task #release/v0-4-28 #status/planned #view/planned #area/demo #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor-demo#189](https://github.com/mcpdev80/baseharbor-demo/pull/189)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261214-targeted-full-destroy-runtime](t-20261214-targeted-full-destroy-runtime.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/pull/185), [proof 2](https://github.com/mcpdev80/baseharbor-demo/pull/189), [proof 3](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47217653523), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47295135200/job/144912817551), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47295135200/job/144913582384)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-targeted-full-destroy-runtime](t-20261214-targeted-full-destroy-runtime.md)  
**Priority:** high  
**PRs:** [baseharbor-demo#189](https://github.com/mcpdev80/baseharbor-demo/pull/189)  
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

Coordinator END verified: #185 OPEN, target main, mergeability CONFLICTING, head f8e66354461b51eaf96b001ff587e719224a0584 equals the remote lane head. Hosted run 46299976455 completed SUCCESS on that exact head (guided-consent regression only); Core pin 0875564571. The PR adds .github/workflows/pr-config-matrix.yml, which is absent from main and therefore produced no run for this PR. Its pull_request base filter is develop, while #185 targets main; even after integration this filter misses this PR target. It does not provide the required Core Docker full-destroy or Podman observability canary evidence. Owner decision needed on this Owner-scope workflow file. Recommendation: remove it from this candidate; keep Core pin and canary wiring with the Owner. No acceptance.

## Development reset disposition

The isolated fixture fix from [Demo #185](https://github.com/mcpdev80/baseharbor-demo/pull/185) was integrated into Demo develop through [#189](https://github.com/mcpdev80/baseharbor-demo/pull/189), merge `7b6e5a0de6e59b0c7a0b693f87e9e83114bcddd3`. The [required Demo run](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47217653523) passed the Guided regression and selected Config Matrix acceptance. The old main candidate was closed. Core pin selection and exact Docker full-destroy and Podman observability evidence remain required under the existing Owner scope.

The current Core development variable `BASEHARBOR_PR_DEMO_SOURCE_SHA` resolves to Demo `1424693feab626a2f9ad813a90054e5014558bbd`. That commit contains the #189 merge. The [Demo Pin job](https://github.com/mcpdev80/baseharbor/actions/runs/47295135200/job/144912817551) confirmed this exact SHA in #1812 and its [Docker Full Destroy job](https://github.com/mcpdev80/baseharbor/actions/runs/47295135200/job/144913582384) passed. This is a Docker witness on the historical Core candidate. Podman Observability still needs proof on the approved common integration. The existing Owner hold remains recorded.

## Ready — 2026-12-11

Prepared for dispatch: all card dependencies accepted, no open product PR, no active work (verified 2026-12-11 against the published plan, GitHub and Orca worktree state). Remaining work, carried over from the resolved qualification note:

> The Core development pin contains the merged Demo fix. Verify Docker Full Destroy and Podman Observability on the approved Core integration with the same exact Demo pin.

Acceptance remains governed by this card's acceptance criteria; this note claims no acceptance.
