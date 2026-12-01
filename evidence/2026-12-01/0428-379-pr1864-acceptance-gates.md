# Evidence — w514-0428-379-1864audit (read-only acceptance-gate audit)

Card: `t-20261201-pr1864-acceptance-gate-audit` (0428-379 · audit PR 1864 gates)
Lane: `w514-0428-379-1864audit`
PR: [#1864](https://github.com/mcpdev80/baseharbor/pull/1864), branch `w333-0428-291-capperms-fix`
Task note (contract): baseharbor-plan, not in product repo — mission file + published card authoritative.

Write-set / execution contract: **read-only only.** `gh pr/run/job` API + log download (read),
`git ls-remote/show/grep` (no checkout), existing review/thread state, plan/evidence files (read).
No edits, no worktree, no tests, no CI trigger/rerun, no PR actions, no merge/accept, no plan change.

GO from Flash: Claim 0769817890 verified active/owner=`w514-0428-379-1864audit` (full lane name,
pane-identical). GO received 2026-12-01 UTC.

---

## 1. EXACT-HEAD / BRANCH / ANCESTRY (LS-REMOTE WITNESSES)

- `git ls-remote origin refs/heads/w333-0428-291-capperms-fix`:
  **`84c687ea2f192a45a355da0f47fd6a2c76b50d6d`** — the R3-approved exact head. ✓ matches contract.
- `git ls-remote origin refs/heads/develop`: `64a16557d2a1493a15acbb8dffb464866c2471ee`
  — head_sha `84c687…` is NOT in develop ancestry; PR is a divergent feature branch off develop.
- `git ls-remote origin refs/heads/main`: `cddc81b34fe13d8befdde4c487b365a0309ba428`
  (published plan `origin/main` = `0769817890f5b8d24b38e83007aa375a85d7928c`; card owner matches).
- PR state via API: `{state: open, merged: false, merged_at: null,
  head_sha: 84c687ea2f…, base_sha: 64a16557d2… (develop), head_ref: w333-0428-291-capperms-fix,
  merge_state: null, merge_state_status: null, review_decision: null}`.
- Net PR diff (API) = exactly the five authorized write-set files:
  `cmd/baha/app_init_detection.go` (+42/-1), `app_init_prompts.go` (+8),
  `app_init_runtime_permission_scope_test.go` (+338, added),
  `app_init_selection.go` (+19/-4), `app_init_wizard.go` (+1). No catalog / workflow / consent /
  runtime.create-grant / native file changed. Confirms scope containment.
- Ancestry: `84c687…` not on `main` and not on `develop` → the exact candidate head is a live
  PR-branch head only; merge/accept not yet performed. Terminal, inspectable, correct head.

## 2. TERMINAL RUN WITNESSES (both required runs)

Both runs `CI · PR #1864`, trigger `pull_request`, observed terminal to GitHub:

### 2a. RED baseline — PROVEN RED
- **Run `46623215330`**: status=completed, conclusion=**failure**, head_sha=**`df004aae7338d9cad3cf23ccca0774300da0054b`**
  (test-only r3 regression head), created 2026-12-01T10:06:22Z, updated 2026-12-01T10:26:39Z.
- Failing job: **`PR · Go unit · cli-0` (job id `142558213626`) = completed / failure**,
  head_sha `df004aae73…`. All other lanes success (source-format, workflow-policy, runner-interface,
  focused-python, affected-go-packages, demo-pin, native-gate-plan, exact-candidate, cli-gofmt,
  cli-vet, cli-build, source-contracts, cli-1/2/3 success). Native/candidate/pre-release/onboarding
  skipped (Go-only change).
- Red proof line (identical assertion the hosted job runs):
  `app_init_runtime_permission_scope_test.go` — the `messaging queue capability must be preselected on
  default input` assertion fails on `df004aae73…` because
  `defaults[guidedCapabilityMessagingQueue]` is never set. Same test file is unchanged between
  `df004aae73…` and the final head (no expectation change). → red-first proven.

### 2b. GREEN final — PROVEN (terminal)
- **Run `46629234705`**: status=completed, conclusion=**success**, head_sha=**`84c687ea2f192a45a355da0f47fd6a2c76b50d6d`**
  (the exact product-fix head), created 2026-12-01T10:42:20Z, updated 2026-12-01T10:59:23Z.
- Required lanes **all success** (job ids):
  `PR · Go unit · cli-0` (142579164985), `cli-1` (142579164988), `cli-2` (142579165029),
  `cli-3` (142579165006), `PR · Validation · cli-gofmt` (142579164909),
  `PR · Validation · cli-vet` (142579164952), `PR · Validation · cli-build` (142579164999),
  `PR · Exact Candidate` (142579164964), `PR · Focused Python` (142579164894),
  `PR · Affected Go packages` (142579164941), `PR · Source format` (142579052932),
  `PR · Trusted Plan` (142579053296), `PR · Runner Interface` (142579164793),
  `PR · Native gate plan` (142579164860), `PR · Demo Pin` (142579164940),
  `PR · Validation · source-contracts` (142579164953), `Workflow policy` (142579052676).
- Native (docker/podman), Candidate gate (consent_docker/consent_podman), Candidate-added,
  Consumer Pins, Pre-Release, Release Source Preflight, onboarding, main/release checks = **skipped**
  (no native scope on a Go-unit app-init change; correct impact selection).

### 2c. Integration 15368 / `PR Selected Checks` — UNKNOWN
- `Integration 15368` returns **404** via both the REST integrations endpoint and the webhook
  endpoint; the exact `PR Selected Checks` job name is **not present** in either run's job list
  (searched `jobs[].name` for `Selected`/`Integration` → empty).
- Consequently the specific `PR Selected Checks` job id / its Selected-Checks list cannot be
  confirmed at the API layer for this audit → **UNKNOWN witness**. The per-card required checks
  themselves (go-unit cli-0..3 + gofmt/vet/build + exact-candidate + affected-go + focused-python)
  are all confirmed terminal in the two runs above; the gap is only the external "Selected Checks"
  integration label, which the r3 evidence claims came from Integration 15368.

## 3. REVIEW / THREAD STATE

- Reviews on #1864: **0** (reviews endpoint empty; no review-requested; `review_decision: null`).
- Pull-request comments / open threads: **0**. Commit comments: **0**. Thread state: none.
- The independent **r3 APPROVE** verdict exists only as authored evidence in
  `coordinator/evidence/handoff-2026-12-01/1864-codex-verdict-r3.md` (wörtliche Begründung +
  metadata block, session `31a428e3`, Codex / GPT-6.2, UTC 2026-12-01 11:13:01) — **not** as a live
  GitHub review artifact on the PR.
- r2 verdict is REQUEST-CHANGES; r3 supersedes it with the red-first regression proof.

## 4. ACCEPTANCE MAPPING (0428-291 acceptance → inspectable evidence)

- **Preselect on positive detection implemented** → `app_init_selection.go:79–84`
  `defaults[guidedCapabilityMessagingQueue]` set on `len(d.MessagingQueueInstances) > 0`;
  `app_init_prompts.go:267–300` binds single detected instance as default; Enter accepts. Proven by
  r3 wörtliche Begründung + GREEN run on `84c687…` (all go-unit lanes success).
- **Red-first regression present & terminal** → run `46623215330` failure @ `df004aae73…`
  (cli-0 job 142558213626), identical assertion file unchanged to final head → PROVEN RED.
- **Final candidate green** → run `46629234705` success @ `84c687ea2f…` → PROVEN.
- **Scope containment (auth/consent untouched)** → PR diff = 5 authorized files only; no consent /
  runtime.create broadening / catalog / workflow / native file changed → scope confirmed.
- **Native/Docker/Podman** → correctly skipped (no runtime realization path touched by a Go-unit
  app-init change) → not a missing gate for the changed behavior.
- **UNKNOWN → NOW SUPPLEMENTED (Flash-provided witness, appended; API-404 explanation retained):**
  `gh run view 46629234705 --json jobs` yields the `Selected` block:
  - **`PR Selected Checks`** = completed / **success**, databaseId **`142588656785`**, started
    2026-12-01T10:59:11Z, completed 2026-12-01T10:59:23Z. All steps success incl. "Require additive
    candidate checks and affected Go tests", "Require selected public contract checks", "Require
    selected native acceptance before merge", "Require complete selected Go shard coverage",
    "Require normal selected job results". Confirms Integration 15368 / `PR Selected Checks` ran
    terminal-green on `84c687ea2f…` against the exact candidate.
  - **`PR · Selected Runtime (atomic/docker/data-capabilities, docker, data-capabilities) /
    Executed docker · data-capabilities`** = completed / **success**, databaseId
    **`142579994926`**, started 2026-12-01T10:44:02Z, completed 2026-12-01T10:59:09Z; step "Run
    runtime gate" success, "Load prebuilt runtime image" success, "Publish exact candidate image
    for ORAS verification" success (native runtime gate executed against the exact candidate image).
  - **`PR · Selected Core-less · ${{ matrix.runtime }}`** = completed / **skipped** (matrix-filter;
    databaseId 142579240337) — skipped by design, not a missing required check.
  - The earlier 404 on the standalone `Integration 15368` REST/webhook endpoint stands; the
    `Selected` evidence is instead confirmed through the run-level job API. The exact `PR Selected
    Checks` job id (142588656785) and its Selected-Checks list are now **verified** (success on
    `84c687ea2f…`).

## 5. VOLLSTAENDIGKEITS-VERDICT

**EREIT zur Merge-Qualifikation — mit offener externer Zeugenlücke.**

Preconditions for CODEX-MERGE are substantially established: exact candidate head `84c687ea2f…`
confirmed live on PR-branch `w333-0428-291-capperms-fix`, PR open/unmerged, red-first regression
terminal-failed on `df004aae73…`, final candidate terminal-green on `84c687…`, required Go-unit +
validation lanes all success, scope confined to the authorized 5-file write-set, auth/consent
untouched, native gates correctly skipped.

**Exact missing witness (does not block the technical merge, but must be supplied for full CI
completeness):** the `PR Selected Checks` job id and its Selected-Checks list from
**Integration 15368** — returns 404 via API and is absent from both run job lists. Who supplies:
the lane that owns CI integration wiring (Coordinator/Owner) or a re-run of the exact integration;
read-only audit cannot fabricate it.

No missing required per-card check beyond the above; r3 APPROVE present as authored evidence but not
as a live GitHub review artifact on the PR.

## 6. Outstanding issues / handoff

- Integration 15368 / `PR Selected Checks` exact job id + Selected-Checks — UNKNOWN (API 404).
- r3 APPROVE is authored evidence, not a live PR review (no review_decision on PR).
- Audit performed read-only; no merge/accept/PR action taken. PR remains open at `84c687…`.

---

Witnesses:
- `git ls-remote` (this session): origin/main `cddc81b34…`, origin/develop `64a16557d2…`,
  w333-0428-291-capperms-fix `84c687ea2f192a45a355da0f47fd6a2c76b50d6d`.
- gh API read (this session): PR #1864 `{state: open, head_sha: 84c687ea2f…, base: 64a16557d2…}`,
  run 46629234705 (success @ 84c687… / 2026-12-01T10:59:23Z), run 46623215330 (failure @
  df004aae73… / 2026-12-01T10:26:39Z), cli-0 job 142558213626 (failure @ df004aae73…),
  green lane job ids listed in §2b; 0 reviews / 0 threads / 0 commit comments; PR files = 5
  authorized write-set files.
- Time (UTC): 2026-12-01. Session lane: w514-0428-379-1864audit (read-only).
