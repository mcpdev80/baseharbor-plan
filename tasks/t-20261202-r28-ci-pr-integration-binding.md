---
id: t-20261202-r28-ci-pr-integration-binding
card_number: "0428-422"
card_short_title: "bind native PR checks to the"
type: task
areas: [ci, testing]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Resolve the existing native PR routing and runner prerequisites for the owner-authorized #1877/#1879 candidates, preserving…"
kanban_title: 0428-422 · bind native PR checks to the
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1940, mcpdev80/baseharbor#1958]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1940@f8e3b094c786163162cedf02d051c1beb52fc30b", "mcpdev80/baseharbor#1958@8a2b7013f70d3e55926dae826fd311051b4b5203"]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1901", "https://github.com/mcpdev80/baseharbor/actions/runs/47264268349", "https://github.com/mcpdev80/baseharbor/pull/1940", "https://github.com/mcpdev80/baseharbor/actions/runs/47278321334", "https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144859987738", "https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144863826524", "https://github.com/mcpdev80/baseharbor/actions/runs/47323251142/job/145014150246", "https://github.com/mcpdev80/baseharbor/commit/7b47d328753e00c01eeb928d02c8616b71863c1e", "https://github.com/mcpdev80/baseharbor/pull/1958", "https://github.com/mcpdev80/baseharbor/actions/runs/47325407673/job/145016216486", "https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31"]
kanban_scope: [.github/workflows/ci.yml, .github/workflows/pre-release-runtime-suite.yml, scripts/pr-candidate-gate-checks.json, scripts/pr-candidate-gate-dispatch.py, scripts/test_pr_candidate_advisory.py]

---

- [x] t-20261202-r28-ci-pr-integration-binding · CI: bind native PR checks to the candidate #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/testing #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1940](https://github.com/mcpdev80/baseharbor/pull/1940), [baseharbor#1958](https://github.com/mcpdev80/baseharbor/pull/1958)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1901), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1940), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144859987738), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144863826524), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47323251142/job/145014150246), [proof 8](https://github.com/mcpdev80/baseharbor/commit/7b47d328753e00c01eeb928d02c8616b71863c1e), [proof 9](https://github.com/mcpdev80/baseharbor/pull/1958), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47325407673/job/145016216486), [proof 11](https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1940](https://github.com/mcpdev80/baseharbor/pull/1940), [baseharbor#1958](https://github.com/mcpdev80/baseharbor/pull/1958)  
**Source:** 
<!-- /generated:links -->

## Goal

Resolve the existing native PR routing and runner prerequisites for the owner-authorized #1877/#1879 candidates, preserving trusted candidate binding and required runtime protection fail closed. PR #1901 was a historical qualification target and is already integrated; it is no longer an active target of this card.

## Evidence

- Historical PR #1901 merged at `e2d6abec6ee343a7acb40c553b129eba4c58620b`, from verified head `645f220d1cb13192409869c7aa0d7d58e34832a0`; its exact run [47264268349](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349) passed Required PR Selected Checks, affected Go, and all six Docker/Podman selected runtime executions. Its integration and current product outcome are separately recorded in 0428-351; it is not evidence that #1877/#1879 are qualified.
- Prior #1940 head `19fb46ab76b8b9d1af1807fa0954f4b511c1cb28` on base `5907f562962d59cdf82d5245a343f9629ab8e3a0` finished [run 47278321334](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334) with Demo Pin success and Podman Reconciliation and PR Selected Checks failures.
- Stage 1 [#1940](https://github.com/mcpdev80/baseharbor/pull/1940) merged to Develop at `7b47d328753e00c01eeb928d02c8616b71863c1e`. [Run 47323251142](https://github.com/mcpdev80/baseharbor/actions/runs/47323251142) passed all fourteen selected Docker and Podman runtime jobs, including Podman Reconciliation, and required job `145014150246` on exact head `f8e3b094c786163162cedf02d051c1beb52fc30b`. Independent review confirmed the existing required-check and archive-reload boundaries.
- Stage 2 [#1958](https://github.com/mcpdev80/baseharbor/pull/1958) merged to Develop at `09247746d7d78f7caff18541440e3451cdc0cc31` from `8a2b7013f70d3e55926dae826fd311051b4b5203`. It registers the existing Podman candidate executor and updates the manifest test fixture. [Run 47325407673](https://github.com/mcpdev80/baseharbor/actions/runs/47325407673) passed the ordinary checks for the two-file change, including the same-PR contract and the required aggregate. Local projections selected trusted Docker Data Capabilities for both product PRs and the candidate Podman route for #1879. The subsequent product runs confirmed that selection.
- At measured develop `df7b974c0a3c4dc67d7595465f27bc710509acb8`, the native plan step in `.github/workflows/ci.yml` takes `HEAD_SHA` from `github.sha` and passes it as `--integration-sha`. The current parent handoff records a successful controlled comparison with the candidate integration SHA. Verify the trusted artifact, base, PR head and integration commit together before choosing the correct binding.
- The same run separately reported missing executable declaration for `atomic/podman/lifecycle`.

## Scope

Check base, PR head, generated candidate and integration artifact identities at the workflow boundary. Stage 1 covers only the existing Docker and Podman job bindings and their runner, artifact, result and regression prerequisites in the declared paths. Stage 2 handles the reviewed candidate manifest mappings and their regression. PR #1936 retains its independent planner test ownership. The zsh and fish setup belongs to card 0428-420.

## Acceptance

- Record the actual trusted input tuple and preserve its verified binding. A positive control accepts the verified integration identity and a wrong-identity control fails closed. Keep missing source classification separate from the identity check.
- The candidate router selects the named executables for the required Docker data-capabilities and Podman lifecycle checks. An exact-candidate build, a runner check and a verified Demo pin must be available on those paths. Record selection and terminal execution, and reject missing or skipped checks.
- Normal affected checks cover these changes. Before any hosted execution, document the selected jobs and the exact candidate SHA. Avoid unrelated matrices and manual broad qualification.
- Independent review confirms exact binding, preserved required checks, and scoped changes. Close this successor only with published implementation evidence and actual selected execution on #1877 and #1879.

## Handoff

The published review binds both routing stages to their exact merged heads. The two requested product candidates then passed on Develop `09247746d7d78f7caff18541440e3451cdc0cc31`:

- [#1877 run 47326717648](https://github.com/mcpdev80/baseharbor/actions/runs/47326717648) passed the existing CLI checks, candidate evaluation, actual Docker Data Capabilities and the required aggregate on `f53a23c1de6ffdc0cfadad71d266ea588c38a70a`.
- [#1879 run 47326193598](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598) passed the candidate evaluation, actual trusted Docker Data Capabilities, the actual rootless Podman candidate executor and the required aggregate on `6e1bdff5680b8cb78d1bbfdec729d8fdc943148a`.

The live merge witnesses record #1940 and #1958 at the reviewed heads. This accepts the CI routing work. Product PR acceptance continues under the corresponding product cards.
