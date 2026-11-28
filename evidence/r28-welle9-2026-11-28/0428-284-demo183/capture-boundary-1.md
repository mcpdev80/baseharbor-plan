# 0428-284 / PR #183 — run_tty capture boundary correction (lane w404-0428-284-demo183)

Card: t-20261125-0428-284-1812-postretry-gate-failure. Repo: mcpdev80/baseharbor-demo. PR #183.
Branch (existing candidate): w366-0428-284-democonsent. Mission checkout: /home/marcel/dev/baseharbor-ecosystem/baseharbor-demo.
Plan-repo remote witness: `git -C /home/marcel/dev/baseharbor-ecosystem/baseharbor-plan remote -v` shows the plan repo fetches/pushes `origin` = https://github.com/mcpdev80/baseharbor-plan (the `baseharbor` entry above is the product remote of the same shared repo object; verified before this first evidence commit).

## PLAN
1. Verify mission checkout: branch w366-0428-284-democonsent, head e3ae7008b938ea58f0f4285da68f121ba60a22c9, tracked tree clean; preserve untracked .tools/ and tests/**/__pycache__ (never clean/stage/modify them).
2. Read repo AGENTS.md and CONTRIBUTING.md, the current 0428-284 card, and current PR #183 review threads/evidence on their remote state.
3. Analyze run_tty capture_buffer/bytes_read in tests/guided/drive.py and tests/guided/test_consent_capture.py; determine whether a real log/capture divergence is producible.
4. Implement the fix inside the write-set only (drive.py, test_consent_capture.py): deterministic production run_tty regression proving the digest-bearing final-drain chunk is observed by the test hook and appears exactly once in the returned capture; keep fail-closed tests 22 and 23; if the architecture cannot produce the claimed divergence, remove the unsupported reconciliation dependency and test the actual read/capture invariant, stating so plainly.
5. Run only the focused relevant test suite plus required local pre-checks (format/build; no test module runs beyond the focused suite, no ci-fast-check.sh per owner policy stop 2026-11-26). Record literal results.
6. Commit under the canonical lane identity from the card frontmatter owner field; record base attestation: `git ls-remote <github url> refs/heads/main` SHA, ancestor proof, `git log --oneline origin/main..HEAD` listing only my own commit, `git diff origin/main...HEAD --name-only` listing only write-set paths.
7. Push a normal fast-forward onto the existing branch w366-0428-284-democonsent (no force, no second branch, no merge, no second PR); prove delivery with `git ls-remote` against the github.com/mcpdev80 URL.
8. Trigger only the existing appropriate Hosted test through the established mechanism (no .github edits, no workflow_dispatch); watch my own run to terminal state (AGENTS 4.6); record exact run IDs and results.
9. Publish evidence on origin/main (isolated plan worktree, branch push + plan PR + admin squash merge), show the ls-tree witness, then post the END line to the coordinator inbox and stop for independent review (no accept, no close, no merge).

## Commit identity block (visible Ansatz block)
- Per-card frontmatter owner value (verbatim, read at runtime from origin/main card tasks/.../t-20261125-0428-284-1812-postretry-gate-failure.md): recorded below once fetched.
- Product candidate identity: git user.name = w404-0428-284-demo183, user.email = w404-0428-284-demo183@baseharbor.local.
- Plan-side identity: the canonical lane X from the card frontmatter '(lane X)': git user.name = X, user.email = X@baseharbor.local (recorded below once fetched).
- Literal invocation: `git -c user.name=w404-0428-284-demo183 -c user.email=w404-0428-284-demo183@baseharbor.local commit -m '...'`
- Pre-push gate line: `git show -s --format=%an HEAD` must equal `w404-0428-284-demo183` exactly (and the plan-PR head must equal the canonical card lane identity).

## Findings

### Mandatory interim state (owner instruction 2026-11-28): test RED -> no commit, no push
The focused test_25 rerun on the current working tree is still failing with
`AssertionError: 0 not greater than or equal to 1 : run_tty's final-drain loop
must have read at least one chunk ...` (rc=1, ~6.1s). Per the interim-state
instruction, NOTHING was committed or pushed: the branch head stays
`e3ae7008b938ea58f0f4285da68f121ba60a22c9` locally and on origin (witnesses
below). All variant-2 work remains uncommitted in the working tree of
/home/marcel/dev/baseharbor-ecosystem/baseharbor-demo (write-set only:
tests/guided/drive.py +172/-23 vs e3ae7008b,
tests/guided/test_consent_capture.py +452/-281).

### State of the drain route (what works, what does not)
- Works: reconciliation call removed from run_tty (variant 2); hook reads the
  module global; FINAL_DRAIN_CHUNKS/hook only fire post-exit (proc.poll()
  guard); extra_child_fds/pass_through_fds plumbing; flow/env passthrough;
  the CHILD phase completes the PRODUCTION flow (outcome second_up, ~6s).
- Broken link: the digest-bearing drain line never reaches the supervisor's
  final-drain branch. The core-side drain route (BH_W404_T25_CORE_DRAIN gate)
  fires only when the fake core HOLDS a descriptor of the supervisor master,
  and the diagnostic scan proves it does not on the final (READY) run:
  `scan master=3 via=scan ptmx=[3] drain=1 argv=['--verbose', 'up']` (run 1,
  via the supervisor drain spawn's pass_fds copy) but
  `scan master=None via=scan ptmx=[] drain=1 argv=['--verbose', 'up',
  '--confirm-candidate', ...]` (the consented run whose exit must carry the
  drain bytes). I.e. the outer-master FORWARD (pass_through_fds=(_keep,) in
  the nested run_tty) does not survive into the second core: the nested
  plain-layout spawn places its OWN openpty master at child fd 3 and the
  forwarded outer copy is cloexec'd away at exec.
- Abandoned designs (do not resurrect, per coordinator lesson): suite
  re-entry in child, standalone drainer grandchild, dup2-to-4/5 renames in
  run_tty, closerange, O_NONBLOCK on the shared supervisor master,
  child-side drain after the flow (EIO-vs-EAGAIN semantics make the child
  drain unable to witness the supervisor's consumption without racing).
- Next approach (not yet implemented): make the SUPERVISOR the sole reader
  during the whole flow AND have the child write the drain line only after
  it has (a) closed its stdio and (b) observed, on a private NONBLOCKING
  dup, the queue-empty EIO state that proves the supervisor consumed
  everything (drain-to-EIO, not drain-to-EOF); then write once and exit
  immediately. Earlier EIO observation (sel=1 readerr=OSError(5)) showed
  this state IS detectable; the missing piece was writing AFTER the EIO
  while still alive, so the bytes queue unread and only the post-poll()
  final-drain branch reads them. Requires the child to keep stdio open
  during the flow (no premature supervisor EOF) - the stdio-close order is
  the exact point still under test.

## Local results (focused test_25, latest run, literal)
```
$ cd /home/marcel/dev/baseharbor-ecosystem/baseharbor-demo
$ timeout 280 python3 -m unittest tests.guided.test_consent_capture.ConsentCaptureRegression.test_25_run_tty_final_drain_appends_missing_log_bytes_once
rc=1
======================================================================
FAIL: test_25_run_tty_final_drain_appends_missing_log_bytes_once (tests.guided.test_consent_capture.ConsentCaptureRegression.test_25_run_tty_final_drain_appends_missing_log_bytes_once)
----------------------------------------------------------------------
AssertionError: 0 not greater than or equal to 1 : run_tty's final-drain loop must have read at least one chunk (deterministic via the drained-output route: the drain bytes are written only after the PTY read side hit EOF and the writer exited)

----------------------------------------------------------------------
Ran 1 test in 6.158s

FAILED (failures=1)
```
Pre-checks: python3 -m py_compile tests/guided/drive.py tests/guided/test_consent_capture.py -> OK.

## Remote witnesses (interim state, 2026-11-28)
```
$ git -C /home/marcel/dev/baseharbor-ecosystem/baseharbor-demo log --format='%h an=%an cn=%cn' -1
e3ae7008b an=Marcel Pfingstgräf cn=... (pre-existing head; NO new commit created this turn)
$ git ls-remote origin refs/heads/w366-0428-284-democonsent
e3ae7008b938ea58f0f4285da68f121ba60a22c9	refs/heads/w366-0428-284-democonsent
$ git diff --name-only e3ae7008b..HEAD
(empty - nothing committed; changes are uncommitted working-tree edits)
$ git status --short
 M tests/guided/drive.py
 M tests/guided/test_consent_capture.py
?? .tools/
?? tests/__pycache__/
?? tests/guided/__pycache__
```
Exact-head check run ids: none (no push, CI untouched this turn; the last
witnessed head run remains the earlier dispatch run 46045731548 SUCCESS on
e3ae700 in the prior handoff context).

## Remote witnesses
(to be appended verbatim)

## Local results
(to be appended verbatim)

## Hosted CI
(to be appended)

## Cleanliness
(to be appended; no container/compose project is started by this mission)

END: BLOCKED (2026-11-28 interim state). test_25 focused run RED (FINAL_DRAIN_CHUNKS=0); per owner interim-state instruction nothing was committed or pushed; branch head unchanged e3ae7008b locally and on origin. Unblock path: finish the drain-route forward (see Findings "Next approach"), green focused test_25, then commit/push/CI per the original plan.
