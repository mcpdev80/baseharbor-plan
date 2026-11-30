# 0428-301 — zsh/fish missing-binary behavior

- Task: `t-20261125-hunt33-shell-failfast`
- BaseHarbor develop inspected at `59205b274d004dc7c71bd6e114660e9c73440267`.
- Worker report: `coordinator/evidence/handoff-2026-11-30/w469-301-shellff.md`.

## Source behavior

`cmd/baha/context_terminal_test.go:458-468` loops over `zsh` and `fish`, calls `exec.LookPath` at line 460, and calls `t.Fatalf` at line 467 when that binary is absent. Both missing-binary paths therefore fail the `cli-3` test; neither silently skips. `.github/workflows/ci.yml:365-373` installs both binaries in the owning CLI cell before the test runs.

The fail-fast was introduced by [commit 2e445a14fa56f801a6a80ad9f80bc548035a3b12](https://github.com/mcpdev80/baseharbor/commit/2e445a14fa56f801a6a80ad9f80bc548035a3b12), task 0428-179.

## Hosted evidence

[Run 46514227784](https://github.com/mcpdev80/baseharbor/actions/runs/46514227784), job 142204218455 (`PR · Go unit · cli-3`), completed successfully on head `b5155cb7f4a98f434801b3a9e744e1765592e8fb`. Its log reports `/usr/bin/zsh` and `/usr/bin/fish`, then `PASS cli-3: 460 passed / 17 intentionally skipped / 477 discovered` at 2026-11-30T21:15:30Z. The hosted run proves the cell executes when both binaries are present; the code establishes the missing-binary failure branch.

## PO disposition

The diagnostic is complete and finds the behavior already implemented by 0428-179. No separate product fix or extra CI run is indicated. Keep this PR-less diagnostic in Luna handoff pending Maintainer disposition/closure; do not mark it accepted or closed from this report alone.
