# PR #1929 terminal CLI and runtime-check results (read-only snapshot)

Checked 2026-12-04 UTC against the public GitHub REST API. No PR, workflow, product, or remote state was changed by this diagnosis.

## Exact PR and workflow state

- `GET /repos/mcpdev80/baseharbor/pulls/1929`: OPEN, head `e5e7a3987202d2749309f46898c20ab93e9994e0`, base `b4263688ac53e352e795251c77e1f1f146df4f1d`, updated 2026-12-04T00:34:14Z.
- `GET /repos/mcpdev80/baseharbor/actions/runs/47237230718`: `pull_request`, matching head; run attempt 1 completed `failure` at 2026-12-04T01:07:05Z.
- `GET /repos/mcpdev80/baseharbor/actions/jobs/144719533344`: `PR · Go unit · cli-1`, completed/failure, exact same head.
- `GET /repos/mcpdev80/baseharbor/actions/jobs/144719533522`: `PR · Go unit · cli-0`, completed/failure, exact same head.
- `GET /repos/mcpdev80/baseharbor/actions/jobs/144729899534`: `PR Selected Checks`, completed/failure, same run/head.

The linked exact job pages are the authoritative Hosted logs; the task workspace also retained local fetched copies for this read-only review.

## Distinct negative results

1. CLI-1 job 144719533344 failed `TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners` (`w128_failed_apply_destroy_test.go:283`). After the first destroy, a second destroy fails its idempotency assertion because the consumed `never-delivered/<applicationID>/dev.json` cannot establish the never-delivered state. This does not qualify the retry acceptance.
2. CLI-0 job 144719533522 failed `TestAppDestroyRequiresNeverDeliveredProofForRetainedRepositoryIdentity` (`app_destroy_uninitialized_test.go:57`). The test expected missing never-delivered proof for a retained repository identity to fail closed, but the candidate reported “Application already absent” and the test failed. This is a separate negative safety assertion.

Both log captures show the `postgres:18-alpine` image pulled successfully before their package test failure. These were executed tests, not skipped cells. They are separate tests and separate jobs in a run that later completed with overall failure; do not infer passing results for jobs that were skipped or not required.

## Product-planning interpretation

These current candidate failures belong to 0428-286's existing retry and fail-closed acceptance. Preserve the two assertions separately. Do not waive the fail-closed test, reuse initialization evidence as destroy-completion proof, or declare the product card accepted. The exact run completed failure. Despite all selected runtime/native jobs passing, the required PR Selected Checks aggregate failed alongside both CLI shards; independent review and acceptance remain unproven. The former 0428-383 native-gate diagnosis on old head `f748037…` is historical and does not establish the cause of these current test failures.


## Exact runtime matrix and aggregate check

All four Selected Runtime jobs passed on exact head `e5e7a3987202d2749309f46898c20ab93e9994e0`:

- [Podman guided, job 144720329584](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329584)
- [Podman data-capabilities, job 144720329501](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329501)
- [Docker guided, job 144720329519](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329519)
- [Docker data-capabilities, job 144720329617](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329617)

All four Native jobs passed:

- [Podman guided, job 144720799437](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799437)
- [Docker guided, job 144720799411](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799411)
- [Podman data-capabilities, job 144720799414](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799414)
- [Docker data-capabilities, job 144720799456](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799456)

[PR Selected Checks job 144729899534](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144729899534) failed. These runtime results do not override the failed CLI assertions or aggregate check.
