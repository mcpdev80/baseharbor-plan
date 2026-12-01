# 0428-301 — H-V33 zsh/fish fail-fast current-mainline verification

Read-only handoff from w494-0428-301-shellff; full transcript/evidence: coordinator `evidence/handoff-2026-12-01/w494-301-shellff.md`. Measured product `origin/develop` SHA `96f18baafd6cf25705a6c6c13324ca5de06324a9`; product `origin/main` SHA `cddc81b34fe13d8befdde4c487b365a0309ba428`.

Finding: fail-fast commit `2e445a14fa56f801a6a80ad9f80bc548035a3b12` and merge `db3f6927f` are not ancestors of develop or main. `cmd/baha/context_terminal_test.go` is absent from both refs and untracked in the local product worktree. `ci.yml` has no zsh/fish setup. Thus current mainline has no wrapper test and the behavior is **unproven**; the pass on run 46514227784 / job 142204218455 only qualifies the unmerged feature branch and cannot establish current-mainline behavior.

The card’s prior Nov 30 disposition incorrectly treated the fail-fast test and installation as present on develop. Correct it: no product or CI action follows from this read-only card alone. If the Maintainer chooses to restore the wrapper test, the owning CI-cell shell provisioning is `.github/**` scope and must be separately authorized; do not mutate the current open PR or assume its old run applies.

PO disposition: wait for Maintainer disposition before closing/reopening implementation scope. No code, tests, CI, or PR actions performed. Worker report is independently corroborated by the coordinator transcript; no test run required by the read-only contract.
