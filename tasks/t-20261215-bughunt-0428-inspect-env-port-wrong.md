---
id: t-20261215-bughunt-0428-inspect-env-port-wrong
type: bug
areas: [cli, compose]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2094", "mcpdev80/baseharbor#2108"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49708806224", "https://github.com/mcpdev80/baseharbor/commit/8ac70ef4357b0452617d15e53b5bb3427cd5f893"]
---

- [x] t-20261215-bughunt-0428-inspect-env-port-wrong · HF-04 · Compose port interpolation #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2094](https://github.com/mcpdev80/baseharbor/pull/2094), [baseharbor#2108](https://github.com/mcpdev80/baseharbor/pull/2108)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49708806224), [proof 2](https://github.com/mcpdev80/baseharbor/commit/8ac70ef4357b0452617d15e53b5bb3427cd5f893)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2094](https://github.com/mcpdev80/baseharbor/pull/2094), [baseharbor#2108](https://github.com/mcpdev80/baseharbor/pull/2108)  
**Source:** 
<!-- /generated:links -->

## Goal

`.env APP_PORT=8081` with `127.0.0.1:${APP_PORT:-8080}:80` produces 8080 in inspect plain/JSON, while docker compose config reports 8081 (report #04).

## Scope and implementation entry points

`internal/repositoryinspect/compose_detection.go` (`resolveComposeDeterministicDefaults`, `composePortValues`), `compose_analysis.go`, `workload_source.go`, `workload_source_compose_quadlet.go`; trace shared normalized port evidence into conflict/exposure consumers.

Use existing Compose-compatible interpolation or explicitly mark unresolved evidence; never present a guessed default as effective. Distinguish project .env/process precedence from service env_file (not a Compose interpolation source). Do not execute arbitrary code, load foreign env or expose secrets. No new full Compose parser.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Fixture above compared to `docker compose config`; unset/default, empty variable (`:-` vs `-`), process precedence if supported, missing variable, service env_file not used for interpolation, long/short port syntax, unresolved output and JSON/plain parity. Verify consumers do not treat unresolved ports as confirmed safe.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. No extra product prerequisite beyond the hotfix baseline.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Former intake card 0429-033 in PR #515; stable task ID preserved. Intake from Bug Hunt report #04, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Published v0.4.28 reports the fallback 8080 when Compose evaluates the selected fixture as 8081. The source correction `a40e6ff7dc05f3ac884cb5f9321ee4b5250e1ae6` passes the existing inspection package and focused CLI checks. It preserves expressions and marks unresolved evidence in plain and JSON. [Core #2096](https://github.com/mcpdev80/baseharbor/pull/2096) is the prerequisite exact source binding.

- 2026-12-16: Published v0.4.28 showed 8080 when the example Compose environment used 8081. The corrected inspection preserves the unresolved expression in plain and JSON output. The required inspection package and CLI jobs passed, including the package-discovered cases TestComposePortInterpolationRemainsUnresolved and TestInspectDoesNotGuessInterpolatedPublishedPorts. [Protected shared CI](https://github.com/mcpdev80/baseharbor/actions/runs/49708806224)
- Technical self-review verified original source `a003c80be2b39d17fdaf1f7d2e94e99ea5b53179` remains an ancestor of the protected [shared merge](https://github.com/mcpdev80/baseharbor/commit/8ac70ef4357b0452617d15e53b5bb3427cd5f893). The merge tree equals the tested candidate `caa5210073d10dc27fee4016787434aff2bc4ac9`. [Develop forward-port](https://github.com/mcpdev80/baseharbor/pull/2108) is pending its own required checks.

- On 2026-12-16, the [source-only develop forward-port #2108](https://github.com/mcpdev80/baseharbor/pull/2108) passed 30 executed jobs, including the selected checks on both runtimes. The protected [develop merge](https://github.com/mcpdev80/baseharbor/commit/c2ae63409e0ede33eabeb9a2805dfc5d1fb2d5f6) has the tested tree. [Exact run](https://github.com/mcpdev80/baseharbor/actions/runs/49712722156)
