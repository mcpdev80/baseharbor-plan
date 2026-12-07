# 0428-261 Trusted Plan Baseline — CQO Qualification

**Qualification date:** 2026-12-06  
**Disposition:** NOT ACCEPTED — qualification incomplete; routing defect found  
**Scope:** PR #1817 exact integration and native check selection for consumers #1816, #1810, and #1809.

## Candidate identities and hosted execution evidence

| PR | Final head | Merge commit | Actions runs by SHA |
| --- | --- | --- | ---: |
| #1817 | `d76aea570adafb670af2e4a620bb1f1bd30e8ce1` | `6df6807e7651b38fc142559ea9780238264b6d8f` | 0 / 0 |
| #1816 | `422e1f76f9ed48a5b745bed4599c9d9f96241e12` | `cd2fcda7e6704781ee59a9b4c25a38afbd09560e` | 0 / 0 |
| #1810 | `04aaea22d16e0630657a696c28903abae4f06610` | `951014e98b2fcdbbb870ed4355c6fca7106654c4` | 0 / 0 |
| #1809 | `0f9f45e0719370a2a417ae7e520d141dd9420ad7` | `840c4a6b6f012a2c698a3b0ee5863c7b82753200` | 0 / 0 |

GitHub Actions `actions/runs?head_sha=<sha>` was queried for all eight SHAs and returned `total_count: 0`. The only known run, [45290693530](https://github.com/mcpdev80/baseharbor/actions/runs/45290693530), ran on the earlier draft head `3bae61a71a66913e50f92b94e486a15a3253d74f`; it does not qualify the final head or integration.

The final #1817 catalog contains all seven expected source rows, each declaring the Docker and Podman `data.capabilities` surfaces. This verifies catalog content only.

## Independent selector execution

Core was checked out at merge commit `6df6807e7651b38fc142559ea9780238264b6d8f`. For each consumer, the exact API-reported PR base/head commits were used to reconstruct the changed paths with `scripts/pr-diff-base.py`. The native gate planner, coverage catalog, validator, and release requirements were loaded from each PR's trusted base commit, matching `.github/workflows/ci.yml` job `pr_native_impact`.

| Consumer | Changed paths | `pr-native-gate-plan.py` result |
| --- | ---: | --- |
| #1816 | 3 | `{"include":[]}` |
| #1810 | 9 | `native/docker/perses-runtime-smoke` only |
| #1809 | 5 | `{"include":[]}` |

The result follows `scripts/validate-pr-gate-coverage.py::resolve_native_checks`: it finds changed component IDs by path, then selects checks only when the component ID appears in a native check's `source_components`. Declaring `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities` in a component's `surfaces` does not itself put the component into those source-component lists. Consequently, the seven rows do not make these consumer paths select the advertised native data-capabilities checks.

The separate `scripts/pr-gate-plan.py` was also executed on each reconstructed exact consumer diff. All three plans reported `coverage_status: unresolved`. Its outputs were:

- #1816: `atomic/docker/data-capabilities`; unresolved CLI runtime impact for `cmd/baha/app_status_collect.go` and `cmd/baha/perses_lifecycle.go`.
- #1810: `atomic/docker/data-capabilities`, `atomic/docker/observability`, `atomic/podman/observability`, and `integration/static/public-contracts`.
- #1809: `atomic/docker/data-capabilities` and `integration/docker/coreless-lifecycle`.

These are planner outputs, not executed or passing CI gates. No Docker or Podman runtime tests were run in this planning workspace.

## Finding and required disposition

**MAJOR — native data-capabilities routes are not selected for the consumer changes.** This prevents acceptance of the catalog baseline as a verified test-routing change. The missing hosted evidence separately means no exact candidate CI result can be claimed.

Option C (accept with risk) is rejected: Quality cannot accept the owner's business risk. Option A is the required recovery path, but it starts only after the Core routing correction updates the native gate source-component bindings and proves both relevant runtime families are selected. Then the existing Docker and rootless Podman native gates must execute on an identified candidate SHA with terminal results, followed by independent CQO recheck. Individual Perses/environment product acceptance remains with the consumer cards.

## Reproduction

The read-only checkout was `/tmp/baseharbor-0428-261` at `6df6807e7651b38fc142559ea9780238264b6d8f`. Exact consumer diffs were resolved with:

```sh
python3 scripts/pr-diff-base.py --repository /tmp/baseharbor-0428-261 \
  --target-base <PR-base-SHA> --head <PR-head-SHA>
GITHUB_REPOSITORY=mcpdev80/baseharbor GITHUB_BASE_REF=develop \
  python3 scripts/pr-gate-plan.py --diff <diff.json> \
  --requirements scripts/release-requirements.json \
  --mapping scripts/pr-gate-map-v1.json
python3 scripts/pr-native-gate-plan.py --changed-paths-file <paths.txt> \
  --coverage <trusted-base-pr-gate-coverage.json> \
  --requirements <trusted-base-release-requirements.json>
```

The native selector outputs above were produced using the matching base commit's `pr-native-gate-plan.py`, `validate-pr-gate-coverage.py`, `pr-gate-coverage.json`, and `release-requirements.json`.
