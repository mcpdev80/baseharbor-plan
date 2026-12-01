# w496 — 0428-367 r4 handoff

## Head and channel
- PR #1924 (OPEN), branch lane-0428-367-gaterouting-w479.
- Start head 778c8b7b5c99ec51a461f7ac80802ad69e721436. Final head 666815a95e17bf4cd993e942d5a57480576965bf.
- r4 commits: 0eb30bbdc7 (kandidatenfirst, catalog-and-selection AND), 1cbc1b903a (strict catalog trust), 666815a95e (final: native executor routing witness).
- Identity: git config worktree user.name w496-0428-367-gatefixr4, user.email w496-0428-367-gatefixr4@users.noreply.github.com.

## Befund 1 — strict trusted-base membership
- Mechanism (1 line): trusted_base_gates() = (base_selected ∪ {catalog IDs marked native in the base_sha-pinned verified read}) − candidate_gates; a plain coverage row (pr or release-only) outside the verified selection grants nothing and stays fail-closed, and the reader's git show is SHA-pinned so a self-authored candidate working-tree row never feeds the decision.

## Befund 2 — meaningful regression assertions
- Mechanism (1 line): required_gates() routes every retained trusted gate to a concrete native executor row (pr_runtime_selected / pr_native_selected) and records the exact set as required_gates.native_retained; tests assert the exact routing rows and retained sets (not isinstance-only), tampered-root fail-closed and verbatim rules, and reader routing call(base_sha, root=root).

## Hosted CI evidence (exact head 666815a95e17bf4cd993e942d5a57480576965bf)
- Run 46581979385 (CI · Source & Quality): completed/success.
  - Job 142418534662 PR · Trusted Plan: success.
  - Job 142418614092 PR · Candidate-added checks: success.
  - Job 142418737030 Candidate gate · candidate_same_pr_gate_contract: success.
  - Job 142418737169 PR · Candidate workflow results: success.
- Run 465819314531 (PR Selected Checks): success.
- Job 142419314531 PR Selected Checks: success (from run 46581979385, same SHA).
- Two-run IDs: 46581979385 + 465819314531.

## Environment and root cause for the two prior red rounds
- The gate job checks out the PR merge ref with fetch-depth: 1; the base commit object is unresolvable there (git show rc=128). Any rule that required a catalog read for trust failed closed on the trusted base gate, exactly as reproduced in a shallow-clone simulation (reproduction: shallow clone --depth=1 of refs/pull/1924/merge, git show of the base SHA rc=128).
- The r4 fix moves trust authority to the verified base plan selection (checkout-depth independent) and adds an explicit native executor routing witness, while keeping the strict r3 bypass: catalog-only IDs and self-authored candidate rows never lift the fail-closed declaration check.

## Files and write-set
- scripts/pr-candidate-gate-dispatch.py: final r4 trusted-base logic + native executor routing (666815a95e).
- scripts/test_pr_candidate_advisory.py: r4 regression tests, Befund-1 strict membership and Befund-2 native retention with concrete asserts (666815a95e).
- Root-cause reproduction: shallow clone (--depth=1) of refs/pull/1924/merge; git show of the base SHA returns rc=128 there, which is what failed the prior catalog-trust rules in the gate job.
