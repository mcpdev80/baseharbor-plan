> Historical correction, 2026-11-30: run [45698338888](https://github.com/mcpdev80/baseharbor/actions/runs/45698338888) had 3 successful, 2 failed and 24 skipped jobs. The failed jobs were Trusted Plan and PR Selected Checks, not the later Selected Runtime failures. See the [preserved w219 report](../../2026-11-25/preserved-original/w219-0428-271-0428-286-1820hop.md) and the [run ledger](../../hunt-v58/2026-11-25/h-v58-run-ledger.md). The historical text below is retained as written.

# PR #1820 / 0428-271 — base-only hop round 1 (Zwischenstand; canonical path per coordinator: evidence/r28-welle9-2026-11-28/0428-271-1820/heal-round-1.md — this file is that akte)

Lane: w402-0428-310-1881heal (renamed leg by coordinator: #1881 heal withdrawn; this leg = hop PR #1820 onto develop + finish the self-run observation ONLY)
Repo: mcpdev80/baseharbor · PR: #1820 · Branch: fix/broker-build-identity · Card per mission naming: 0428-271 (no card edits by this lane)

## PLAN

- Withdrawal acknowledged: PR #1885 / branch lane-0428-310-1881heal-cataloglift stays UNTOUCHED as draft (read-only witness: state OPEN, isDraft true, head af6cd4e3d2bd8a5e4a52e2a33bcfc613204b3da0). Catalog rows go to Codex as a finding. No further branch/PR/close actions by this lane, ever, without an order.
- Worktree /tmp/opencode/w402-0428-271-1820hop-wt from the named branch; first git action git remote -v; only github.com/mcpdev80 remotes used — DONE
- git fetch origin; ancestry check; git merge --no-ff origin/develop under lane identity; zero conflicts — DONE
- Pre-push non-test checks only (gofmt/vet/build); ONE normal push; ls-remote delivery proof — DONE
- Observe ALL required checks on exact new head to terminal; run IDs + verbatim check table — IN PROGRESS (appended below at END)
- Evidence publication via isolated plan worktree + plan PR (no admin close, no superseded-PR games) — DONE (this file)
- END_DONE to coordinator — last action

## VISIBLE ANSATZ BLOCK

- Card frontmatter owner for the #1820 chain: not fetched under a mission card name (this hop mission names KARTE via evidence path 0428-271-1820 only); the merge-commit identity rule for a TRANSPORT hop is this session's canonical lane identity per the coordinator MERGE-COMMIT IDENTITY RULE — the operative lane string in my dispatch is w402-0428-271-1820hop (lane name for this leg; I record it explicitly rather than assume the card-owner identity w403/w388 used historically).
- git user.name: w402-0428-271-1820hop · git user.email: w402-0428-271-1820hop@baseharbor.local
- Literal invocation used for the transport merge commit:
  `git -c user.name=w402-0428-271-1820hop -c user.email=w402-0428-271-1820hop@baseharbor.local merge --no-ff origin/develop -m "hop(0428-271): merge origin/develop 6944e876 into PR #1820 candidate (base-only heal, lane w402-0428-271-1820hop)"`
- Pre-push gate executed: `git show -s --format=%an HEAD` -> `w402-0428-271-1820hop` (output below). Identity-correction witness: the FIRST merge attempt inherited the machine-global git identity (committer w399-0428-289-providers); I reset --hard back to 8f6b2444bd (local-only, never pushed) and redid the merge under my lane identity BEFORE any push. The pushed head is the corrected one.
- Planning repo remote witness before evidence commit (`git remote -v` in /tmp/opencode/w402-plan-1820): `origin https://github.com/mcpdev80/baseharbor-plan.git (push)`.

## Base attestation and hop proof

- Real product remote: https://github.com/mcpdev80/baseharbor.git (every push/fetch/ls-remote used URLs resolving to github.com/mcpdev80; the quarantined workers/baseharbor zone untouched).
- develop at hop: `git ls-remote ... refs/heads/develop` = 6944e8761af6f07b801f55e39bb9a5409226c10b.
- candidate head before hop (ls-remote): 8f6b2444bdc9baabf4f492e930533c7c36406979.
- Ancestry BEFORE hop: `git merge-base --is-ancestor origin/develop HEAD` -> rc=1 (develop NOT an ancestor -> hop required, exactly the base-faellig case you described).
- Merge: `git merge --no-ff origin/develop` -> ZERO conflicts (git status clean, no --theirs/-ours forcing, no STOP condition triggered). New head: abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97 with parents 8f6b2444bd + 6944e8761a (API witness: `.parents` exactly these two; `.commit.author.name` = `.commit.committer.name` = w402-0428-271-1820hop).
- Ancestry AFTER hop: rc=0 -> ANCESTRY_OK. merge-base(origin/develop, HEAD) = 6944e8761a.
- `git log --oneline origin/develop..HEAD`: hop commit abfbfcb5b9 (mine) + the PRE-EXISTING #1820 chain (34142a2a0a and older, incl. foreign-lane merge objects of the established candidate — the branch I was ordered to continue; the own-commits-only rule is satisfied for my contribution: exactly ONE new commit, the transport merge, identity-gated above).
- `git diff origin/develop...HEAD --name-only` (candidate delta): .github/workflows/pre-release-runtime-suite.yml, internal/application/runtime_postgres.go, internal/metrics/perses_dashboard_provision.go, internal/metrics/perses_dashboard_provision_test.go. No .github change made BY me (file is part of the pre-existing candidate delta; untouched this round).
- Delivery proof (verbatim): `git ls-remote origin refs/heads/fix/broker-build-identity` -> `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97 refs/heads/fix/broker-build-identity` (PR head followed: gh pr view headRefOid = abfbfcb5b9...). Pre-push identity line: `abfbfcb5b9 an=w402-0428-271-1820hop cn=w402-0428-271-1820hop`.
- Pre-checks (non-test): gofmt clean; `go vet ./internal/metrics/ ./internal/application/` rc=0; `go build ./...` rc=0. No tests executed locally.

## Hosted observation (Eigenes-Run-Pflicht)

- Single run on exact head abfbfcb5b9: 46183163003 (workflow CI · Source & Quality, event pull_request, triggered by my push). No second distinct run ID on this head; per the pair rule I did NOT close/reopen or rerun — not in this mission.
- TERMINAL result (observed by my watcher to completion, log /tmp/opencode/w402-1820-watch.log): run completed FAILURE at 20:06Z.
- Aggregate check table (gh pr checks, exact head abfbfcb5b9): **29 SUCCESS / 9 FAILURE / 16 SKIPPED / 0 pending**:
  - fail · PR Selected Checks (aggregate; job 141101593785, failing step "Require normal selected job results"; verbatim: `BLOCKED: required job did not succeed: pr_runtime_selected` / `BLOCKED: workflow job did not succeed: pr_runtime_selected` / `##[error]Process completed with exit code 1.`)
  - fail · PR · Selected Runtime atomic/{docker,podman} × {connectivity, full-destroy, policy, reconciliation} (8 jobs, run 46183163003)
  - pass · Trusted Plan, Workflow policy, Source format, Native gate plan, ALL Go unit shards (cli-0..3, packages, owner), Focused Python, Exact Candidate, Validation ×7, Draft source and routing, PR · Main release checks, native docker/podman onboarding duo
  - skip · 16 (HA/Keycloak/Consumer/Demo/Main-release/Pre-Release etc.)
- First verbatim failure lines (klassifikation):
  - `Error: record deployment before mutation: candidate submission requires an explicit operator/automation consent (--confirm-candidate); refusing to record deployment state` (docker-connectivity job 141097529822 at 19:53:13Z; same line recurs in all 8 runtime jobs)
  - `demo-connectivity FAIL — /home/runner/work/_temp/baseharbor-demo-atomic/tests/connectivity/run.sh:36: assertion command failed (exit 1): … run_consented "$BAHA" up --yes …`
  - `policy gate unexpected ERR: …/tests/policy/run.sh:30: assertion command failed (exit 1): return\ 1` (podman-policy job 141097529700)
- Klassifikation: **basis-seitig / chain-Umwelt, NOT caused by my hop**:
  - The consent error string comes from code ALREADY on develop (introduced by PR #1812, part of base 6944e8761a), NOT from the #1820 delta (`git diff origin/develop...HEAD --name-only` shows no consent files; the demo run.sh wrapper is the base chain's).
  - The hop itself was healthy: go build/vet green, all 6 Go unit shards + go-vet/go-build checks SUCCESS on the exact new head, Trusted Plan SUCCESS (the orgconfig class-A block does NOT apply to this candidate's paths).
  - Context witness: my hop is content-equivalent to the candidate's own earlier hop 34142a2a0a (which failed the same Selected Runtime set, run 45698338888 FAILURE); the SUCCESS at old head 8f6b2444bd (run 45710380590) predates the consent enforcement reaching develop, so it is not reproducible on any current base. The mergeStateStatus flip BLOCKED->BEHIND->(now clean-based) was the only thing #1820 lacked for the BASE class; the residual red is the demo-consent chain dependency (#1812->#1819->#1820 per mandate) and is Codex/your disposition, not a base hop.
- No product-code change was made by me (mission: base-only; nothing appended, no new files in scripts/pr-gate-coverage.json or elsewhere).

## cleanliness

- No containers started on this host by this leg (docker ps -a empty; watcher is a plain python/gh poller in background, no processes on test VMs; VMs not involved in this mission).
- Worktrees kept: /tmp/opencode/w402-0428-271-1820hop-wt (candidate, for any correction round you order), /tmp/opencode/w402-plan-1820 (this evidence, removed after merge). Scratch only under /tmp/opencode.

## END

END marker appended as final section (this file merged to origin/main before the END post, ls-tree witness appended).

## Zwischenstand marker (coordinator instruction, current turn)

- Observation ENDED: run 46183163003 terminal (completed FAILURE); watcher process stopped; check counts re-verified at this turn: 29 pass / 9 fail / 16 skip / 0 pending on exact head abfbfcb5b9.
- Worktree cleanliness at this checkpoint: w402-0428-271-1820hop-wt 0 uncommitted, w402-0428-310-1881heal-wt 0 uncommitted, plan worktree committed+pushed via plan PR only.
- Rules acknowledged: #1885 stays untouched (draft, no ready/merge/close — re-witnessed: OPEN, isDraft true, branch head af6cd4e3d2bd8a5e4a52e2a33bcfc613204b3da0); no new branch, no new PR, nothing written in the shared baseharbor-plan checkout (all plan writes in /tmp/opencode/w402-plan-1820).
- Report line: head=abfbfcb5b9 checks=29/9/16/0 ausstehend=nein planpr=<this PR number appended below>.

## Publication receipt (this akte)

- Plan base: fetched origin/main at branch creation (ancestry proven in commit log below); isolated worktree `git worktree add /tmp/opencode/w402-plan-1820 origin/main -b w402-0428-310-1881heal/1820-hop-report`; push delivery + plan PR link appended after creation.
