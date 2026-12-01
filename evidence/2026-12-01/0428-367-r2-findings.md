# 0428-367 / PR #1924 — independent review r2 findings and disposition

Source: Flash handoff event 1399, which identifies the full verdict at `evidence/handoff-2026-12-01/1924-codex-verdict-r2.md`; independent review returned REQUEST-CHANGES for exact PR head `5ffc93d6c88a111b6c619f4142d27eabe5d6d970`. Run 46556619631 is green on this head, but CI success does not resolve review findings.

## Findings to resolve

1. `trusted_base_gates()` still ignores `base_sha` and reads `scripts/pr-gate-coverage.json` from the candidate working tree. A candidate can add a `scope: pr` row and make an otherwise unmanifested selected candidate-only gate look trusted; `required_gates` then filters it out, leaving no executable candidate declaration. The exemption regression does not use a manipulated catalog and misses this behavior.
2. The tests do not assert that a trusted/native required gate remains in the required set and is executed through the native route. The suppression test does not provide a verified `base_sha`/root, and an empty-list assertion is insufficient.

## Luna disposition

Return card 0428-367 to planned for a fresh worker claim. Keep the existing scope limited to `scripts/pr-candidate-gate-dispatch.py` and `scripts/test_pr_candidate_advisory.py`; do not edit workflows, manifests, planner files, or affected product PRs. Correct trusted-catalog provenance using the verified base SHA (or reject candidate catalog entries unless they match verified-base selection). Add a candidate-mutated catalog fixture proving an untrusted, undeclared selected gate fails closed, and assert that the trusted gate is retained and executed via the native required path. Preserve the existing valid candidate-only declaration and all fail-closed cases.

The next candidate needs focused Hosted Python/planner coverage, Candidate gate, Candidate workflow results, and PR Selected Checks on its exact new head. No local test run, acceptance, merge, or unrelated native/runtime matrix is authorized by this disposition. The previous worker lane was released; dispatch a fresh unique claim after this plan change publishes.
