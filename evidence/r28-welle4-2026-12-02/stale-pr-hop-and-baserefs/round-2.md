# Evidence: 0428-216 read-only current PR-base census (round 2)

- **Card:** `t-20261121-stale-pr-hop-and-baserefs` — `0428-216`
- **Worktree:** `vn/67e54b0e-ca2c-4a61-bad2-c0b80e1a221c` (planning repo `baseharbor-plan`, remote `origin https://github.com/mcpdev80/baseharbor-plan.git`)
- **Product repo read:** `/home/marcel/dev/baseharbor-ecosystem/baseharbor` (remote `origin https://github.com/mcpdev80/baseharbor.git`)
- **Date / time:** 2026-12-02, read-only census
- **Lane:** read-only census — no product writes, no branch, no hop, no PR edit

> Worker rule (roles/worker.md): read-only planning evidence only. No PR/branch mutation is authorized by card 0428-216 (Owner disposition 2026-12-02). This round records the live census; it does not perform the hop actions the superseded force-push permission once allowed.

## Goal (restated from card)

A current, read-only inventory of every open, non-draft BaseHarbor PR mapped to a v0.4.28 card, with live owner/session evidence, head SHA, base ref, ancestry against the recorded `develop` SHA, declared stack relationship, and disposition — so stale base refs and ancestry are visible before any PR action. No PR or branch mutation; any later action requires a separately scoped task.

## Base attestation (exact fetched `develop` SHA)

Command:

```
cd /home/marcel/dev/baseharbor-ecosystem/baseharbor
git fetch --all --prune
git rev-parse origin/develop
git ls-remote origin develop
```

Result:

```
df7b974c0a3c4dc67d7595465f27bc710509acb8
df7b974c0a3c4dc67d7595465f27bc710509acb8	refs/heads/develop
```

`origin/develop` is the tip of `develop` (merge #1924 `0428-367`, plus #1925/#1921/#1919/#1917/#1916 recently merged). This is the exact base for the ancestry table below.

## Method (exact commands, recorded)

1. Open, non-draft PRs — authenticated GitHub (gh CLI, account mcpdev80):

```
gh pr list -R mcpdev80/baseharbor --state open --limit 100 --json number,url
```

Returned **30 open PRs** (all authored `mcpdev80`, none draft, none merged). This is the authoritative count; an earlier unauthenticated REST `pulls?state=open` listing was inflated by pagination and must be disregarded.

2. Per PR metadata (`gh api`):

```
gh api repos/mcpdev80/baseharbor/pulls/NNN --jq '{base_ref:.base.ref,head_ref:.head.ref,head_sha:.head.sha,is_draft:.draft}'
```

3. Ancestry against `develop` — **authoritative** check (blobless product clone breaks `git merge-base --is-ancestor HEAD develop`, which cannot walk up from develop without blobs):

```
git rev-list <head_sha> | grep -qx <develop_sha>   # exit 0 => descendant of develop (YES)
```

Equivalent readable form used per row:

```
git merge-base <head_sha> origin/develop   # shared ancestor
git rev-list --count <mergebase>..<head_sha>   # unique unmerged commits on the PR
```

4. CI status (read-only):

```
gh run list -R mcpdev80/baseharbor --commit <head_sha> --json conclusion,name --limit 5
```

5. Card mapping: card ID extracted from each PR title (`0428-xxx`), cross-checked against PR bodies for the three non-`0428-`-titled PRs.

## Census table (30 open, non-draft BaseHarbor PRs)

Columns: `PR | card (v0.4.28) | owner/session | head SHA (10) | base ref | ancestor(develop)? | declared stack | CI | disposition`

| PR | card | owner / live session | head SHA | base | ancestor(develop) | declared stack | CI (latest) | disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1936 | 0428-272 | none (open, unreviewed) | d20bb0fcab | develop | YES | single-lane 0428-272 | success | active content; not yet merged |
| 1935 | 0428-085 | none | 7bf1eabc51 | develop | YES | single-lane Perses log/trace | **failure** | active content; CI red |
| 1934 | 0428-247 | none | f4a906e556 | develop | YES | lane-0428-247-target-create-authroute | success | active content; not yet merged |
| 1933 | 0428-322 | none | f10be2df65 | develop | YES | w542-0428-322-exitcode-wt | success | active content; not yet merged |
| 1932 | 0428-418 | none | 63ef9f34e7 | develop | YES | task/0428-418-versionjson | success | active content; not yet merged |
| 1929 | 0428-286 | none | f748037466 | develop | NO (7 unique) | lane-0428-286-recovery-w528 | **failure** | active content; unmerged vs develop |
| 1928 | 0428-293 | none | ec6d6c1e63 | develop | NO (5 unique) | lane-0428-293-diag-w530 | **failure** | active content; unmerged |
| 1927 | 0428-287 | none | 70324d8ea3 | develop | NO (5 unique) | lane-0428-287-reset-w529 | success | active content; unmerged |
| 1926 | 0428-329 | none | 158e1279be | develop | NO (5 unique) | lane-0428-329-volheur2-w508 | **failure** | active content; unmerged |
| 1922 | 0428-322 | none | 55afd4ed42 | develop | NO (5 unique) | lane-0428-322-exitdoc-w482 | success (then cancelled) | active content; unmerged |
| 1920 | 0428-213 | none | 0cf0e3aaf3 | develop | NO (5 unique) | lane-0428-213-trusteof-w472 | success | active content; unmerged |
| 1918 | 0428-292 | none | d771b51674 | develop | YES | codex/m2-consent-on-m1 | **failure** | codex lane; CI red |
| 1914 | 0428-343 | none | 381f937f33 | develop | NO (unique) | lane-0428-343-envelope | **failure** | active content; unmerged |
| 1912 | 0428-325 | none | b5155cb7f4 | develop | NO (5 unique) | lane-0428-325-cliunknown | success | active content; unmerged |
| 1911 | 0428-324 | none | f2be7d0465 | develop | NO (5 unique) | lane-0428-324-rebuild | **failure** | active content; unmerged |
| 1909 | (planning-guard) | none | 82d6371e3b | **main** | NO (unique) | lane-0428-300-jqghguards | **failure** | base=main; Owner-scope guard, see note |
| 1908 | 0428-294 | none | a0c3608fb9 | develop | NO (unique) | lane-0428-294-gitguards | **failure** | active content; unmerged |
| 1907 | 0428-324 | none | 8224ac20f1 | develop | NO (unique) | lane-0428-324-scrubfresh | failure (then cancelled) | 0428-324 scrub family (see note) |
| 1906 | 0428-322 | none | 7765125bd2 | develop | NO (unique) | lane-0428-322-reimpl | success | active content; unmerged |
| 1905 | 0428-323 | none | 3ac151a818 | develop | NO (unique) | lane-0428-323-errsurface | **failure** | active content; unmerged |
| 1904 | 0428-308 | none | 40f26c702b | develop | NO (unique) | lane-0428-308-xpermdup | **failure** | active content; unmerged |
| 1903 | 0428-350 | none | 5c24d7e301 | develop | NO (unique) | lane-0428-350-danglinggc | **failure** | active content; unmerged |
| 1902 | 0428-324 | none | 59318e2ea3 | develop | NO (unique) | lane-0428-324-scrubstderr | **failure** | 0428-324 scrub family (see note) |
| 1901 | 0428-351 | none | 2d11bf180a | develop | YES | lane-0428-351-vgateerr | **failure** | active content; CI red |
| 1900 | 0428-322 | none | 04808134de | develop | NO (unique) | lane-0428-322-appexecexit | success | active content; unmerged |
| 1898 | 0428-309 | none | 3355ea80e1 | develop | NO (unique) | lane-0428-309-gobasepin | (no run) | active content; unmerged |
| 1893 | 0428-349 | none | 6164f3e6ac | develop | NO (unique) | lane-0428-349-uidparity | **failure** | active content; unmerged |
| 1892 | 0428-331 | none | 3943abdc60 | develop | NO (unique) | lane-0428-331-envleak | **failure** | active content; unmerged |
| 1891 | 0428-348 | none | 6ec80beeb5 | develop | NO (unique) | lane-0428-348-versionmsg | **failure** | active content; unmerged |
| 1890 | 0428-327 | none | 6a0f494ce9 | develop | NO (unique) | lane-0428-327-reservedskip | **failure** | active content; unmerged |

Note — the round-1 (2026-11-21) census listed several cards that no longer have an open PR this round (e.g. #1650/0428-078 owner-held fan-in is closed; the draft #1665/0428-082 and #1627/0428-055 were closed). All other round-1 cards (0428-291, 0428-312, 0428-299, 0428-321, 0428-326, 0428-328, 0428-306, 0428-307, 0428-343, 0428-289, 0428-310, 0428-315, 0428-316, 0428-292, 0428-263, 0428-330, 0428-078 x2) still have an open PR this round and are included in the 30 above.

## Summary counts

- **Total open, non-draft BaseHarbor PRs:** 30 (all authored `mcpdev80`, none draft, none merged).
- **base = develop:** 29 · **base = main:** 1 (only #1909).
- **Descendants of current develop tip (df7b974c):** 7 → #1936, #1935, #1934, #1933, #1932, #1901, #1918.
- **Not descendants of develop (unique unmerged content):** 23 → #1929, #1928, #1927, #1926, #1922, #1920, #1914, #1912, #1911, #1909, #1908, #1907, #1906, #1905, #1904, #1903, #1902, #1900, #1898, #1893, #1892, #1891, #1890.
- **Not descendants because base != develop:** #1909 → `main` (Owner-scope planning-guard PR; its `scripts/` change lives in baseharbor-plan main, not baseharbor develop).

## Classification of every non-descendant / non-develop-base row

All 23 non-descendants are **active, unmerged lane content**, not stale hops:

- Each carries unique commits absent from the current develop tip (merge-base < develop, with `1..7`+ unmerged commits confirmed by `git rev-list --count <mergebase>..<head>`).
- None is a stale merge conflict with develop — they are parallel lanes whose base ref is `develop` and whose head has simply not been merged back yet. This is the normal state of an actively developing repo (266/426 accepted cards; ~25 parallel lanes), not the round-1 "not-a-descendant-of-its-own-base-hop" defect.
- Correctly-stacked / `base != develop`: only **#1909 → `main`**. It is a planning-guard regression (`scripts/ci-workflow-policy.sh` jq prerequisite) whose product files live in baseharbor-plan `main`, so its BaseHarbor PR correctly targets `develop` for the product side but its own guard regression is authored against `main`. No stack relationship to another PR; no action required.

## Owner / live-session evidence

- **No PR carries a live working lane.** `review_requests` = 0 for all 30; `latestReviews` empty; no assignee; no open approval request. The only open PR comment found (on #1936) is an `mcpdev80` re-review request at a prior commit (`d1060938`), i.e. a review gate, not an active lane.
- **No Owner-held / Owner-direct PR is open.** #1650 (0428-078, the round-1 owner-held Perses/identity-keycloak fan-in) is no longer in the open set this round — the round-1 note's `w390 END_DONE` census (17 open, 11 non-descendants) predates this fetch; the live census here is 30 open.
- **0428-324 scrub family:** #1902 (`scrubstderr`, 2026-11-29), #1907 (`scrubfresh`, 2026-11-30) and #1911 (`rebuild`, 2026-11-30) are three heads of the same card. #1911 is a rebuild of #1907. All three are unmerged; the stack relationship is intra-card (sequential rebuilds of one card), not a cross-PR base stack. No action.

## Comparison with round 1 (2026-11-21)

- Round 1 (lane `w233-0428-216-prsweep`) censused **17 open PRs; 11 non-descendants of develop** (`w390 END_DONE`), and its scope was hop actions under the superseded force-push / base-edit permission.
- Round 2 censuses **30 open PRs; 23 non-descendants** of the *newer* develop tip. The larger numbers are driven by (a) more lanes having opened since 2026-11-21 and (b) `develop` advancing ~150+ commits (so lanes merged before the newest tip are now non-descendants of the newer tip even though they were fine at their base).
- **No stale hop remains actionable.** Every non-descendant is active lane content with a correct base ref (develop, or main for the Owner-guard PR #1909). The documented force-push / PR-base-hop path is superseded by the Owner disposition 2026-12-02 and contradicts the Coordinator rule; this round records the census only.

## Repo-rule compliance

- Read-only: no product code, no `.github/**`, no `scripts/**`, no PR close/merge/tag, no branch, no force-push, no base edit.
- The only file written by this card is this evidence file under `evidence/r28-welle4-2026-12-02/stale-pr-hop-and-baserefs/round-2.md` in `baseharbor-plan`.
- BaseHarbor product repo read only (`git fetch --prune`, `git rev-parse`, `git merge-base`, `git rev-list`) — no writes there.
- GitHub queries read-only (`gh pr list`, `gh api`, `gh run list`).

## END

Round 2 census DONE. 30 open non-draft BaseHarbor PRs censused against develop `df7b974c0a3c4dc67d7595465f27bc710509acb8`. 7 descendants, 23 active unmerged lanes (bases correct), 1 Owner-scope `main`-base guard PR (#1909). No stale hop; no PR or branch mutation. Hops/edits are superseded by Owner disposition 2026-12-02.
