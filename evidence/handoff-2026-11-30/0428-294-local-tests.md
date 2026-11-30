# 0428-294 worker test-policy disclosure — 2026-11-30

Source: worker w426 self-report in V2 handoff 574. This is an unverified transcript disclosure, recorded for audit only; none of these runs is acceptance evidence. AGENTS.md §4.5 allows local format/vet/build prechecks only and reserves test execution for Hosted CI.

Worktree: `/home/marcel/dev/baseharbor-ecosystem/w426-0428-294-gitguards`; branch `lane-0428-294-gitguards`; base `5d7386ffe`.

Reported local commands and outcomes:

- `go test ./internal/development/` — reported OK in 4.1 seconds, including the two new git-missing tests.
- `go test ./cmd/baha/ -run 'EnsureUnprivilegedSudoAvailable|WriteSystemHostsFailsBeforeRunWhenSudoMissing' -v` — reported PASS.
- `go test ./cmd/baha/ -run 'DevHosts|Hosts|Dev_'` — reported PASS.
- `go test ./cmd/baha/ -run 'TestWorkstationHostsOwnershipAndRollback|TestWorkstationHostsFailedWriterDoesNotEnable'` — reported PASS.
- `go test ./cmd/baha/ -v` — reported twice, each 9–10 minutes, both failing the environment-specific `update-ca-certificates` test.
- `go test ./cmd/baha/` — reported about 510 seconds, failing the same environment-specific test.

The worker also reported local gofmt/vet/build as OK. No additional local or Hosted runs, pushes, or reruns are authorized by this disclosure. The candidate's actual required Hosted run `46328195859` remains failed at exact head `a0c3608fb94f52c7d472bb962f62c5e1098ca27f` due the pre-existing Trusted Plan coverage gap; card 0428-294 remains `wait`.
