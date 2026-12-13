# 0428-002 release cleanup inventory — reconciliation (2026-12-13, rev. 3)

**Lane / scope:** 0428-002 · reconcile previous-release leftovers · executed against the card acceptance criteria.
**Executed:** 2026-12-13 UTC. **Revision 3** resolves the re-review findings with one frozen, internally consistent named-ref snapshot per repository (2026-12-13T13:08:06Z, `evidence/0428-002/snapshot-2026-12-13T130806Z/`), reconciles every count to named refs, lists the Core additions/removals outside the deletion log, lists Demo's 31 remaining refs, and separates pre-delete OID classification from post-delete absence. No further refs were deleted while the inventory was being reconciled.

> This is the reconciliation outcome of card 0428-002 (v0.4.28 cleanup stage). No product, release, or task acceptance is implied by this cleanup.

---

## 1. Snapshot method (rev. 3)

All counts in this revision come from one frozen snapshot taken 2026-12-13T13:08:06Z:

- `snapshot-2026-12-13T130806Z/{repo}-refs.txt` — every remote head ref and OID, frozen via `gh api …/git/refs/heads` (baseharbor 267, demo 157, plan 113).
- `snapshot-2026-12-13T130806Z/{repo}-merged-pr-heads.txt` — the full merged-PR head set (name + head OID) frozen via the GitHub pulls API (baseharbor 1303, demo 175, plan 321 merged PRs).
- Base SHAs at snapshot time: baseharbor main `cddc81b3` / develop `c1818fae`; demo main `2618b396` / develop `1424693f`; plan main `f81ae290`.
- Classification per repo: a live head is **incorporated** if its frozen OID is an ancestor of a pinned base (`git branch -r --merged`) or equals a merged-PR head OID; otherwise **unincorporated**. Named lists per repo are in `snapshot-2026-12-13T130806Z/{repo}-ancestor-incorporated.txt`, `{repo}-mergedpr-incorporated.txt`, `{repo}-unincorporated.txt`.

Live-worker pushes moved some refs between the 2026-12-11 inventory and this snapshot; every delta is named in §4 and attributed. Counts are no longer quoted from drifting live queries.

---

## 2. PR reconciliation

Two PR observations at different times, kept separate:

- **Execution-time inventory (2026-12-13, before this PR existed):** baseharbor 9 open (#2008, #2003, #1999, #1978, #1969 draft, #1968, #1963, #1880, #1818), demo 0, plan 0. This is the count the PR-reconciliation decision was made against.
- **Frozen snapshot (2026-12-13T13:08:06Z):** baseharbor **11** open (the 9 above plus #2010 `mcpdev80/card-0428-316-docker-engine-binding` created 2026-12-13T12:11:09Z and #2011 `mcpdev80/card-0428-264-perses-status-faces-followup` created 2026-12-13T12:35:44Z — both open at the snapshot time), demo **0**, plan **1** (#393, this cleanup PR, created 2026-12-13T12:06:26Z).

No PR was closed. No open PR was obsolete; all 11 baseharbor and the 1 plan open PR declare live work and are retained.

---

## 3. Deletions — pre-delete classification vs post-delete absence (rev. 3)

**What was done before deleting (classification observation).** For each of the 23 refs below, the pre-delete classification recorded the head name and OID from the 2026-12-11 inventory snapshot (`evidence/0428-002/{bh,demo,plan}-heads.txt`) and re-verified on 2026-12-13 that the OID was unchanged (0 mismatches of 23) and incorporated: ancestor of a pinned base (merge witness in `deletion-log.tsv`) or head OID of a merged PR. This classification is the decision basis.

**What was observed after deleting (absence observation).** Each ref was re-queried after deletion and returned 404. Because GitHub's delete-ref endpoint is unconditional and documents no `expected_sha` precondition (the parameter sent is not honored; the success response is 204 No Content), **a later 404 proves only that the ref name is absent — it does not prove which OID the unconditional delete removed**. The OID-level link rests solely on the pre-delete classification above, not on the 404.

The 23 deleted refs, with witnesses in `deletion-log.tsv` (columns: repo, branch, pre-delete-classified OID, incorporation witness, post-delete observation):

- baseharbor (3): `lane-0428-293-diag-w545`, `lane-0428-308-xpermdup-fix`, `vn/b0a7d886-…` — all ancestors of develop (merge witnesses 1d0c8637e5, 7f134b56af, 7c12720fee).
- baseharbor-demo (6): `codex/demo-185-plain-consent-develop`, `codex/demo-candidate-connectivity-membership-20261204`, `codex/demo-openbao-owner-passwd-20261204`, `codex/demo-required-check-20261203`, `codex/demo-reset-isolate-selected-checks` (ancestors of develop; merge witnesses = PR #189/#195/#196/#187/#190 merge commits), `lane-w313-0428-078-democonsent` (merged PR #182 head-OID match, mergedAt 2026-11-26).
- baseharbor-plan (14): `MCP-129-0428-356-publish-pr-review-state`, `codex-review-1686`, `codex/owner-decisions-v0428-2026-11-25-r2`, `codex/publish-r22g`, `f2f8bf3ee`, `vn/674b4bf9-…`, `w192-0428-224-hunt-v49`, `w256-prhopverify`, `w275-0428-251-runaudit-akte`, `w341-blocked`, `w341-evidence`, `w394-final`, `work/bh-card-numbering`, `x-146h-bughunt` — all ancestors of main (merge witnesses in `deletion-log.tsv`).

**Retention/evidence disclosures (unchanged from rev. 2, confirmed by reviewer):**

- `w341-evidence` — name ends in `-evidence`; the retention matcher keys on a leading `evidence` segment and did not match the trailing suffix. Head fully incorporated (merge 1e67a5dfb4 / PR #201); no evidence file references its head OID.
- `w256-prhopverify`, `w275-0428-251-runaudit-akte` — head OIDs `08b1f66bb7…`, `9ff4e11086…` appear as historical commit/HEAD records in pre-existing plan evidence (`evidence/w271-stranded-census/akte.md`, `evidence/coordination/w260-…md`, `evidence/2026-11-26/w259-…md`, `evidence/r29-welle6-…/akte.md`). The cited content is preserved in `main` because both heads are ancestors of main; the refs themselves were incorporated.

---

## 4. Repo count reconciliation (named refs, snapshot 2026-12-13T13:08:06Z)

### 4.1 baseharbor: baseline 268 → snapshot 267

| delta | refs | attribution |
|---|---|---|
| removed (5) | `lane-0428-293-diag-w545`, `lane-0428-308-xpermdup-fix`, `vn/b0a7d886-…` | **this cleanup** (§3) |
| removed (2, external) | `runtime-validation/source-preflight/0428-354-qualification` (head 12ff722b6d, never merged, no PR ever opened with this head — externally removed, not by this cleanup); `w279-0428-078-pr1650-reissue` (PR #1855 merged 2026-12-12T20:17:04Z, head removed with the merge) | external |
| added (4) | `codex/0428-430-source-mapping` (PR #2003), `mcpdev80/card-0428-190-runtime-target-validation` (PR #2008), `mcpdev80/card-0428-264-perses-status-faces-followup` (PR #2011), `mcpdev80/card-0428-316-docker-engine-binding` (PR #2010) | new open-PR heads since 2026-12-11 |

Equation: 268 − 3 (cleanup) − 2 (external) + 4 (new) = **267**. Snapshot incorporation: 19 ancestor-incorporated (incl. `main`, `develop`, `release/v0.4.26`), 0 merged-PR-only, 248 unincorporated (all retained; see §5).

### 4.2 baseharbor-demo: baseline 163 → snapshot 157

| delta | refs | attribution |
|---|---|---|
| removed (6) | the 6 demo refs in §3 | **this cleanup** |
| added | none | — |

Equation: 163 − 6 = **157**. Snapshot incorporation: 24 ancestor-incorporated (incl. `main`, `develop`), **102 merged-PR-incorporated** (head OID matches a merged PR; retained as evidence/owner refs, listed in `baseharbor-demo-mergedpr-incorporated.txt`), **31 unincorporated** (listed by name+OID in `baseharbor-demo-unincorporated.txt`; all retained — no unmerged code deleted). The 31 are mostly historical v0.4.14–v0.4.19/demo-era refs plus recent `lane-0428-*`/`w*` heads whose merge state is unconfirmed.

### 4.3 baseharbor-plan: baseline 126 → snapshot 113

| delta | refs | attribution |
|---|---|---|
| removed (15) | 14 refs in §3 (**this cleanup**) + `plan/0428-431-review-evidence` (PR #334 merged 2026-12-12T23:21:12Z, head removed with the merge — **external**, not in the deletion log) | — |
| added (2) | `mcpdev80/card-0428-002-release-cleanup-inventory` (this PR's branch); `mcpdev80/plan-0428-189-implementation-slice` (pushed 2026-12-13 by the 0428-189 workstream; not by this cleanup) | new heads |

Equation: 126 − 14 (cleanup) − 1 (external) + 2 (new) = **113**. Snapshot incorporation: 1 ancestor-incorporated (`main`), **1 merged-PR-only** (`w253-demo170179-census`, OID 465d6adcb8 — the exact merged head of PR #57 under branch name `w253-demo170179-census-pr`, merged 2026-11-26; retained), **111 unincorporated** (all retained; listed in `baseharbor-plan-unincorporated.txt`). Rev. 1's "112 remaining" conflated the unincorporated count with the total; rev. 2's equation omitted `mcpdev80/plan-0428-189-implementation-slice`; rev. 3 misclassified `w253-demo170179-census` because its OID is a merged head under a different branch name. All three are corrected here.

---

## 5. Retained (Keep)

- **Protected bases and release tracks**: `main`, `develop`, `release/*`, immutable tags — never touched.
- **Open PR heads** (§2) and heads checked out in local/Orca worktrees.
- **Merged-PR-incorporated heads** (102 in demo, 1 in plan — `w253-demo170179-census`) retained as evidence/owner references.
- **Unincorporated heads** (248 baseharbor, 31 demo, 111 plan) retained: per "no blanket deletion of unmerged code", none is deleted without a confirmed incorporation or obsolescence reference. Named lists are in the snapshot directory.
- **Evidence SHA references**: kept heads whose OID is referenced in plan evidence were retained.
- **Retention name patterns** (leading `release/`, `candidate`, `approv`, `evidence`, `protected`, `tag` segment).

---

## 6. Scope confirmation

Executed against the card acceptance criteria. No product, release, tag, or task-acceptance change. The v0.4.27 tag, the published v0.4.28 evidence, and the 0427-010/v0.4.28 decoupling disposition (Plan PR #391 @ f81ae290) are untouched. Deletions are the 23 confirmed-incorporated temporary remote heads of §3 only; no further refs were deleted during the rev. 3 reconciliation. Maintained tracks, immutable tags, open PRs, merged-PR heads, and live worktrees are preserved.
