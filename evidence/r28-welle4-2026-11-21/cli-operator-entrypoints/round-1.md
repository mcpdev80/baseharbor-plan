# 0428-204 entry-point acceptance — 2026-11-21

Current source baseline: `c43d816120651c33a7a9c02f6ee805ae78440602` (local focused test source). The helper is test-only in `cmd/baha/test_operator_context_test.go`; hosted `PR · Validation · cli-build` passed at run `44887314441`, confirming production build remains separate. The local command below passed (34.679s):

```text
go test ./cmd/baha -run '^(TestMCPGenericClientDiscoversCompleteSemanticSurfaceAndExercisesReadOnlyTools|TestPersesLifecycleTransportActionMatrix|TestRestoreBindsOriginalExternalIdentityAndProtectedDestination|TestGuidedRepositoryRuntimeFixtureRegressionSuite)$' -count=1
```

| Entry-point class and fixture | Before: failing regression | After: source point and mapped gate | Hosted proof |
| --- | --- | --- | --- |
| `runWithIO` → `rootCommand().Execute` | `TestAppCreateListShowPlan` (`main_test.go:46`) and `TestSharedSecretsRuntimeFixtureUsesActualSourceOnlyInitialization` (`app_secrets_shared_runtime_test.go:25`) failed managed operator auth | `runWithIOAsTestOperator` (`test_operator_context_test.go:14`); test names hash to cli-0 and cli-2 | Run `44887314441`: `PR · Go unit · cli-0` job `136795363539` PASS and cli-2 job `136795363558` PASS |
| MCP server/client tool handler | `TestMCPGenericClientDiscoversCompleteSemanticSurfaceAndExercisesReadOnlyTools` failed when handler rebuilt the call context | `agent_mcp_test.go:88` passes `testOperatorContext`; test hashes to cli-0 | Run `44887314441`, cli-0 job `136795363539` PASS |
| Perses lifecycle transport | `TestPersesLifecycleTransportActionMatrix` failed when transport matrix built a fresh context | `perses_lifecycle_transport_test.go:53` applies helper in `persesMatrixContext`; test hashes to cli-0 | Run `44887314441`, cli-0 job `136795363539` PASS |
| Direct application restore | `TestRestoreBindsOriginalExternalIdentityAndProtectedDestination` failed on direct context creation | `application_restore_external_identity_test.go:83` applies helper before `machineNoninteractiveContext`; test hashes to cli-0 | Run `44887314441`, cli-0 job `136795363539` PASS |
| Repository apply fixture | `TestGuidedRepositoryRuntimeFixtureRegressionSuite` failed on direct fixture context | `repository_runtime_fixture_test.go:624` supplies helper at the shared apply-call boundary; test hashes to cli-0 | Run `44887314441`, cli-0 job `136795363539` PASS |

Exact hosted run [44887314441](https://github.com/mcpdev80/baseharbor/actions/runs/44887314441) at `f0f25e49753ad6b06b490072739437eeec42de8a` is terminal SUCCESS; all four CLI shards, build and aggregate `PR Selected Checks` passed. The complete set of entry-point regressions also passed in the local focused command at the source baseline above.

## Integration reconciliation — 2026-12-09

PR [#1726](https://github.com/mcpdev80/baseharbor/pull/1726) is closed without merge and is not integration evidence. The two alternate merges [#1615](https://github.com/mcpdev80/baseharbor/pull/1615) and [#1750](https://github.com/mcpdev80/baseharbor/pull/1750) are in the ancestry of exact develop `d229f6b17277c08ade207bb8bb833b4050a73d4d` (merge SHAs `9bd76324ec6d1364f512d718cb82f1fffc9105a4` and `c463edf87ee6f12c9da2ae2ee02ea6fe7c7ef0f9`). The test-scoped helper is present on that develop commit.

A clean checkout of that exact develop commit executed the following six tests locally, in 0.501 seconds for the package:

- `TestAppCreateListShowPlan`
- `TestSharedSecretsRuntimeFixtureUsesActualSourceOnlyInitialization`
- `TestMCPGenericClientDiscoversCompleteSemanticSurfaceAndExercisesReadOnlyTools`
- `TestPersesLifecycleTransportActionMatrix`
- `TestRestoreBindsOriginalExternalIdentityAndProtectedDestination`
- `TestGuidedRepositoryRuntimeFixtureRegressionSuite`

All six passed. The existing hosted evidence above pertains to the historical candidate, not this develop SHA. This record supplies source integration and current targeted execution evidence without claiming current hosted four-shard evidence or product acceptance.

### Hosted integration verification — 2026-12-09

At effective develop `10316ad45a36380a66033ef40bf7c9c8b9b6636c`, PR #1920 candidate `e66799ef668db3c0c3d7a4660d3cacca1801d9b5` changes only the two EOF test files; it retains the already integrated entry-point fixes. All four CLI shards and the aggregate passed in [run 48187043792](https://github.com/mcpdev80/baseharbor/actions/runs/48187043792). The five named entry-point tests other than `TestSharedSecretsRuntimeFixtureUsesActualSourceOnlyInitialization` appear as `shard-test-out … pass` in [cli-0](https://github.com/mcpdev80/baseharbor/actions/runs/48187043792/job/147904851296); that remaining test appears as pass in [cli-2](https://github.com/mcpdev80/baseharbor/actions/runs/48187043792/job/147904851300). These are current execution records for inherited work, not a claim that #1726 merged.

The Maintainer explicitly accepted 0428-204 on the recorded integration and current Hosted regression evidence on 2026-12-09. #1750 is the reconciled integration reference; #1726 stays historical and was not merged.
