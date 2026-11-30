# Independent technical review — PR #1920 / Karte 0428-213

**APPROVE** — the test changes now fail on an arbitrary command/auth error and assert the relevant abort/approval outcomes; the authorized test-only scope and exact-head Hosted run are verified.

## Prompt/abort assertions (exact candidate `0cf0e3aaf3a88b249532c71b680340b523711085`)

- `cmd/baha/trust_uninstall_test.go:125-149`, `TestTrustUninstallPromptUnterminatedAffirmativeEOFRejects`: supplies partial `"y"` without newline (`:133-135`); fails on any non-nil command error (`:137-139`); requires the removal prompt (`:140-142`), `Host trust unchanged.` (`:144-145`), and retained `host-trust.json` (`:147-148`). Thus an earlier auth error cannot be mistaken for an EOF abort.
- `cmd/baha/trust_uninstall_test.go:154-175`, `TestTrustUninstallPromptEOFRejects`: supplies immediate EOF (`:162-164`); requires nil error (`:166-168`), the exact clean-abort notice (`:169-170`), and retained ownership file (`:172-173`). It does not separately assert prompt text; the neighboring EOF test below directly verifies prompt reachability.
- `cmd/baha/trust_uninstall_test.go:229-253`, `TestTrustUninstallPromptEOFAbortsCleanly`: supplies immediate EOF (`:237-239`); requires nil error (`:241-243`), `[y/N]: ` on stderr (`:244-246`), `Host trust unchanged.` (`:248-250`), and retained ownership file (`:251-253`).
- Positive control, `cmd/baha/trust_uninstall_test.go:183-214`, `TestTrustUninstallPromptCompleteAffirmativeApproves`: complete `y\n`, prompt reached, no abort notice, and ownership file removed (`:198-214`). This distinguishes complete approval from unterminated affirmative EOF.
- `cmd/baha/trust_status_regression_test.go:143-164`, `TestTrustStatusUninstallJSONModeEOFRequiresApproval`: positive operator context is used (`:145-155`); JSON mode must return an error containing `approval` (`:155-160`) and retain the ownership file (`:162-164`). The production JSON guard's literal error is `trust uninstall requires explicit approval` (`cmd/baha/trust.go:200-202`); this branch intentionally does not read the prompt.

## Negative-logic mapping to unchanged `trust.go`

- An auth/precondition failure before the prompt (the previous false-green path) returns non-nil and is rejected by the EOF cases' `if err != nil { t.Fatalf(...) }` assertions (`trust_uninstall_test.go:137-139, 166-168, 241-243`). Each setup uses `testOperatorContext` before invocation.
- Removing/bypassing the interactive prompt is detected by the explicit prompt-output assertions in `trust_uninstall_test.go:140-142` and `:244-246`.
- Propagating `io.EOF` as a read error is detected by the same nil-error assertions; treating a partial `y` as approval is detected by the abort notice and retained ownership checks at `:144-148`. The complete `y\n` control verifies the approval path at `:202-213`.
- Weakening the noninteractive/JSON approval guard at `trust.go:200-202` is covered by `TestTrustStatusUninstallJSONModeEOFRequiresApproval` at `trust_status_regression_test.go:155-163`: it requires an approval diagnostic and retained ownership.

## Scope and Hosted evidence

- Live PR #1920 is open at the requested head and based on `develop` `59205b274d004dc7c71bd6e114660e9c73440267`. Its complete changed-file list is exactly `cmd/baha/trust_uninstall_test.go` and `cmd/baha/trust_status_regression_test.go`; no `.github/**` or `scripts/**` paths are present. `trust.go` is unchanged.
- Run `46532304942` is `completed/success` on exact head `0cf0e3aaf3a88b249532c71b680340b523711085`. All four CLI Go shards and `PR Selected Checks` completed successfully; `PR Selected Checks` is from GitHub Actions integration `15368`. Docker/Podman HA jobs were skipped as unrelated/gated in this run; no live runtime test is claimed.

## Reviewer witnesses

- Reviewer identity: Codex, independent technical reviewer; not implementer or worker.
- Session witness: assignment context labels this as session 341, context-free. This runtime exposes no separate Horde session identifier to verify that label independently.
- Time witness: `2026-11-30 23:06:31 UTC` / `2026-12-01 00:06:31 Europe/Berlin` (runtime clock).
- Model witness: GPT-6 family per runtime identity; exact deployed model revision is not exposed here.

## Luna's independent witness cross-check and PO disposition — 2026-12-01

Read-only Codeman session metadata for `codex-1906-r1` confirms reviewer session UUID `31a428e3-05e9-4f4c-957f-75cf0c889bf8`, mode `codex`, CLI `0.172.0`, displayed model `GPT-6-Luna`, status idle. The reviewer artifact supplies the UTC timestamp and literal verdict. The session metadata does not expose a backend or a more exact model revision; those remain explicitly unavailable.

The review's technical APPROVE is recorded. Card acceptance remains pending: acceptance criterion 3 asks for evidence of the failing-before and passing-after behavior. Run 46532304942 is a passing exact-head Hosted run; the historical failed Hosted runs belong to older heads and reported unrelated compile/auth or inherited failures, not a demonstrated failure of the current assertions. The worker's claimed local mutation run is not Hosted evidence and is not used to satisfy the criterion. No second Hosted run or qualified red-before proof is present in the reviewed record. Keep the card in `review`; do not accept or merge until this evidence gap is resolved without a duplicate broad run.
