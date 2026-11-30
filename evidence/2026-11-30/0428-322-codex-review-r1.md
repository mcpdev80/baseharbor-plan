# Independent review — PR #1906

- Candidate: `mcpdev80/baseharbor` PR #1906, head `a622c6673b360a4d0bb90c201429e229d8d91775`.
- Verdict: **REQUEST-CHANGES**.

## Finding

- **Documentation contradicts the accepted exit-status contract:** [docs/cli/applications.md](https://github.com/mcpdev80/baseharbor/blob/a622c6673b360a4d0bb90c201429e229d8d91775/docs/cli/applications.md#L119-L120) says “the child status never collides with them,” immediately after explaining that child statuses 1 and 2 overlap BaseHarbor failure codes. The German translation has the same contradiction at [docs/de/cli/applications.md](https://github.com/mcpdev80/baseharbor/blob/a622c6673b360a4d0bb90c201429e229d8d91775/docs/de/cli/applications.md#L105-L107). Reword both to say diagnostics/context distinguish failures; the numeric status still overlaps.

## Checks

- `preserveWorkloadExitStatus` continues to use `cli.WithExitCode(status, cli.Presented(...))`; the new `TestGuidedExecExit2Passthrough` asserts Presented (not UsageError), `cli.ExitCode(...) == 2`, and status text. Existing code-7 passthrough test remains present. Contract behavior and regression assertions are sound.
- The shard addition only emits a sorted per-test ledger after existing nonzero/failed, missing, incomplete, required-pass and nonempty-pass guards. The shard key, owner-loan cohort, modulo-4 selection, and test invocation are unchanged; output verdicts distinguish pass/skip/missing. Focused tests cover ledger delimiters and rows.
- PR changes six paths: the two app-exec Go files, English/German application docs, and the two authorized shard scripts. No `.github/**` paths are changed.
- Hosted run `46512207915` completed `success` on exact head `a622c6673b360a4d0bb90c201429e229d8d91775`; cli-2 job `142178360668` logs `shard-test-out TestGuidedExecExit2Passthrough pass`. `PR Selected Checks` is successful on that SHA with GitHub Actions integration `15368`.
- Live PR is open and `behind`; its API base SHA is `5d7386ffed4531afe264a4195271cd19f9c5cb73`, while current `develop` is `59205b274d004dc7c71bd6e114660e9c73440267`. This is not an acceptance or merge decision; a future candidate after synchronization needs its required exact-head qualification.

## Delivery

The requested ledger post (`python3 coordinator/scripts/v2-handoff.py post --to flash --key codex-1906-r1-verdict --file /dev/shm/codex-1906-r1-ledger.md`) returned `V2 handoff HOLD`: caller is not the bound Luna, Flash or an authorized Flash worker. No alternate posting path was used.
