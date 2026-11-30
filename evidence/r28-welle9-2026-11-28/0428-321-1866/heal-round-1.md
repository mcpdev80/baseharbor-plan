# Hop round-1 akte — 0428-321 / w334-0428-321-exitcodedocs (PR #1866)

> Provenance correction, 2026-11-30: this evidence is carried by Plan PR #277. The historical references to Plan PR #273 below are incorrect; #273 concerns a different task. PR #1884 was still open when this correction was recorded, so the claimed consent fix is a proposed candidate, not a merged resolution. The observations below describe the recorded historical run and do not qualify the current product PR. The current GitHub API reports 45 jobs/checks for run 46185490062: 27 success, 3 failure and 15 skipped; the 21/3/6 historical census below is not the full job count. The historical claim of 18 cancelled runs is not established by the current branch-level Actions API, which returns 13 runs including 4 cancelled; the original count may have used another scope and must not be treated as verified.

Lane: w401-0428-321-1866hop. Card: 0428-321 (exit-code taxonomy). Repo: mcpdev80/baseharbor. Coordination: disjunkt from the concurrent 0428-316 heal (w401-0428-316-1883heal); both owned by this session's coordinator.

## PLAN (numbered, mirrors the board file workers/todos/w401-0428-321-1866hop.json)

1. Own worktree /tmp/opencode/w401-0428-321-1866hop-wt from branch w334-0428-321-exitcodedocs; FIRST git action = git remote -v (github.com/mcpdev80). DONE.
2. git fetch origin; base attestation + ancestry proof. DONE.
3. VISIBLE ANSATZ block recorded (identity w401-0428-321-1866hop, per-commit invocation, pre-push %an gate). DONE.
4. Diagnose why 18 runs CANCELLED (historical count unverified; see correction above) — concurrency group + superseding head. DONE (finding below).
5. git merge --no-ff origin/develop into own branch (normal merge, identity w401-0428-321-1866hop). DONE.
6. Non-test prechecks (gofmt/vet/build) — all clean. DONE.
7. EIN normal push + delivery witness. DONE.
8. Watch all required checks on EXACT new head to terminal. DONE (run 46185490062, terminal FAILURE — same develop-side consent gap).
9. Akte published via isolated plan worktree + plan-PR #273. DONE.

## Identity block

- My lane: w401-0428-321-1866hop (mission header). Ambient git identity in worktree is w397-0428-307-idfallback; NOT used — every git op below is per-command with w401-0428-321-1866hop.
- git user.name: w401-0428-321-1866hop
- git user.email: w401-0428-321-1866hop@baseharbor.local
- Literal commit invocation: `git -c user.name=w401-0428-321-1866hop -c user.email=w401-0428-321-1866hop@baseharbor.local merge --no-ff origin/develop -m "hop(0428-321): base-refresh w334-0428-321-exitcodedocs onto current develop (w401 transport)"`
- Pre-push gate line: `git show -s --format=%an HEAD` printed `w401-0428-321-1866hop` exactly before the push; on mismatch STOP + report.

## Remote / zone witnesses

- Product remote: origin https://github.com/mcpdev80/baseharbor.git (resolved to github.com/mcpdev80 before any op).
- Planning repo: /home/marcel/dev/baseharbor-ecosystem/baseharbor-plan, origin https://github.com/mcpdev80/baseharbor-plan.git.

## Base attestation

- git ls-remote https://github.com/mcpdev80/baseharbor.git refs/heads/develop -> 6944e8761af6f07b801f55e39bb9a5409226c10b.
- Pre-hop branch head w334-0428-321-exitcodedocs -> 3702c09502203e82633d664690eac9484a370df9.
- Hop merge: `git merge --no-ff origin/develop` produced 5974c2d80df8396c6434ec511dcb719d18ba73e1.
- Post-hop: `git merge-base --is-ancestor origin/develop HEAD` -> ANCESTOR_JA (develop 6944e8761a IS an ancestor of the new head).
- `git log --oneline origin/develop..HEAD` lists my hop commit 5974c2d80d on top of the pre-existing w334 branch commits (single new commit; no foreign commit on top of develop beyond the branch's own chain).
- `git diff origin/develop...HEAD --name-only`:
  - cmd/baha/main.go
  - docs/de/reference/cli.md
  - docs/de/reference/errors.md
  - docs/reference/cli.md
  - docs/reference/errors.md
  - internal/cli/cli.go
  - internal/cli/cli_test.go
  - scripts/documentation-audit.sh
  - scripts/exit_code_taxonomy_audit.py

## Cancelled-run diagnosis (historical claim of 18 cancelled; count unverified)

- Finding: ALL PR #1866 CI runs share `concurrency.group: ci-${{ github.ref }}` = `ci-refs/pull/1866/head` with `cancel-in-progress: true` (ci.yml lines 24-26, workflow "CI · Source & Quality"). Any new `pull_request` event (synchronize / ready_for_review / converted_to_draft / rerun) in that group cancels the in-flight run.
- The 4 most recent CANCELLED runs:
  - 45888974142 (run 7907, head c0c39f3b9d) cancelled after ~47s, superseded by run 7908 (failure) same head at 2026-11-26T20:10:26Z.
  - 45891755326 (run 7909, head 6609608f5c) cancelled after ~41s, superseded by run 7910 (failure) same head at 2026-11-26T20:32:58Z.
  - 45895462941 (run 7915, head 03354deb87) cancelled after ~5.5min, superseded by run 7916 (success) same head at 2026-11-26T21:04:05Z.
  - 45909111789 (run 7928, head 3702c09502, run_attempt 2) cancelled after ~1h18m, superseded by run 7934 (45916731635) at 2026-11-27T00:27:05Z.
- Root reason: rapid successive pushes/re-triggers to the same PR while a prior run was in-flight. `cancel-in-progress: true` on the shared per-PR group kills the older run. This is normal CI churn, not a runner/infra defect.
- Owner-rule 2026-11-27 relevance: a run WITH an evidence mandate must not die via concurrency. The concurrency KEY is `ci-${{ github.ref }}` (branch/ref-scoped), NOT the tested-head SHA — so two runs on the same exact head can still cancel each other, and a head-scoped evidence run is not immune. This is a workflow-level property under `.github/workflows/ci.yml` lines 24-26, i.e. Owner scope. Finding reported as STATE (file:line) — NOT edited. To make evidence-mandate runs immune you would need the concurrency key to include the tested head SHA (e.g. `ci-${{ github.ref }}-${{ github.event.pull_request.head.sha }}` or a head-keyed group), which is a ci.yml change — Owner scope, reported not implemented.

## Hop result and CI on new head 5974c2d80d

- Hop: `git merge --no-ff origin/develop` -> 5974c2d80d (single new commit, identity w401-0428-321-1866hop verified an=cn).
- Push: normal push (no force) 3702c09502..5974c2d80d on w334-0428-321-exitcodedocs.
- Delivery witness: git ls-remote origin w334-0428-321-exitcodedocs -> 5974c2d80df8396c6434ec511dcb719d18ba73e1; PR #1866 headRefOid -> 5974c2d80d (state OPEN, mergeStateStatus BLOCKED).
- Pre-checks (non-test): gofmt -l cmd internal spec contracts = clean; go vet ./internal/cli/... ./cmd/baha/... = exit 0; go build ./cmd/baha/ = exit 0.
- CI run on new head: 46185490062 (event pull_request, created 2026-11-28T20:16:05Z), watched to terminal FAILURE.
- Composite check-runs on 5974c2d80d: pass=21, fail=3, skip=6, cancelled=0.
- The 3 failures:
  - `PR Selected Checks` (aggregator) — failure
  - `PR · Selected Runtime (atomic/docker/data-capabilities, docker, data-capabilities)` — failure
  - `PR · Selected Runtime (atomic/podman/data-capabilities, podman, data-capabilities)` — failure
- Verbatim failing line (run 46185490062, data-capabilities gate): `RuntimeError: guided up abort (first_rc=2); consent not completed and no second up was run (hash=False, prompt=False, foreign=None, hash_chars=0, transcript_chars=0, confirm_literal=False)`.
- Classification: PRODUCT / product-base-side. NOT candidate-side. The candidate diff is exit-code/documentation/catalog only (cmd/baha/main.go, internal/cli/cli.go, docs, tests, scripts/exit_code_taxonomy_audit.py); it touches ZERO of the consent/app_apply/deployment-record paths. The failure is the same develop-side `--confirm-candidate` gap (cmd/baha/app_candidate_consent.go at 6944e8761a) that also blocks 0428-316. PR #1884 (0428-292, lane w405, OPEN) targets exactly this gap.
- No rerun was run as an analysis substitute; no merge; no close/reopen. The head 5974c2d80d is the new branch tip and cannot be made green from the candidate write-set without editing product consent behaviour or ci.yml — both out of scope for this hop lane.

## Evidence of no local test run

- No local test executed on this host (coordinator/codeman server). Only non-test prechecks (gofmt/vet/build); results above.

## cleanliness

- No containers or compose projects started (native runtime gates run only in Hosted CI on GitHub shared runners).
- Stray build artifact `baha` from the local go build was removed; worktree clean.
- No scratch or stray files in the ecosystem root.

## END

END_DONE w401-0428-321-1866hop: hop DONE — w334-0428-321-exitcodedocs pushed 3702c09502..5974c2d80d (identity w401-0428-321-1866hop, develop ancestor proven), PR #1866 head 5974c2d80d; CI run 46185490062 terminal on new head: 21 pass / 3 fail / 6 skip / 0 cancel; the 3 failures are the develop-side data-capabilities consent gap (--confirm-candidate, cmd/baha/app_candidate_consent.go) fixed by PR #1884 — same blocker as 0428-316, candidate diff is exit-code/documentation only, zero overlap. cancelled_grund=per-PR concurrency group ci-refs/pull/1866/head with cancel-in-progress:true (ci.yml:24-26) supersedes in-flight runs on rapid pushes. head=5974c2d80d basis=6944e8761a planpr=#273.
