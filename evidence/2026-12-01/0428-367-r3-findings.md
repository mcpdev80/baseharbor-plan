# 0428-367 / PR #1924 — independent review r3 disposition

Independent Codex review r3 returned REQUEST-CHANGES on exact head `778c8b7b5c99ec51a461f7ac80802ad69e721436`. The complete reviewer record is preserved at coordinator `evidence/handoff-2026-12-01/1924-codex-verdict-r3.md`.

1. `trusted_base_gates()` unions every PR-scoped row in the base coverage catalog, including IDs absent from the verified `base_selected` set. That lets a candidate-only selected gate with a base-catalog ID bypass the missing-declaration failure. Derive trust strictly from verified base selection and use the pinned catalog only to validate it.
2. The two added regressions do not establish this catalog-ID/not-base-selected case or prove native/trusted retention. Add a precise fixture and assert the resulting trusted/native obligation and execution path.

PO disposition: return the same PR/card to Ready for a narrow correction. Keep exactly the three owned paths: `scripts/pr-candidate-advisory.py`, `scripts/pr-candidate-gate-dispatch.py`, `scripts/test_pr_candidate_advisory.py`. No workflow, manifest, coverage catalog, planner, or product PR changes. Keep PR #1924 open; no acceptance or merge. Existing run 46563115376 success is evidence for the old SHA only and must not qualify r4.

Reviewer witness: independent Codex, non-implementer; Horde session ID not exposed; GPT-6 family, exact revision unavailable; 2026-12-01 02:59:14 UTC.
