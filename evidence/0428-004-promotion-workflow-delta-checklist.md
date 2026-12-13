# 0428-004 · v0.4.28 promotion workflow and delta checklist (read-only preparation)

Status: **checklist only.** No promotion, merge, tag, publication or release
execution is authorized or performed by this document. Card 0428-004 execution
still waits for accepted [0428-005](../tasks/t-20261017-release-0-4-28-qualify.md)
(complete pre-release validation) and a separate, explicit Maintainer
authorization. This checklist was qualified by planning review as independently
startable at published Plan revision
`5be57b8c6050268ec3a3b106275f6f65e31b2926` (internal handoff, 2026-12-12).

Scope basis: [tasks/t-20261017-release-0-4-28-publish.md](../tasks/t-20261017-release-0-4-28-publish.md)
(card 0428-004, `release_stage: publish`, version `v0.4.28`, depends on 0428-005)
and [RELEASE_WORKFLOW.md](../RELEASE_WORKFLOW.md#publish) (stage boundaries,
Publish section). Card creation is planning, not readiness or authorization.

## 1. Protection rules (verify current state at execution time)

The live GitHub rulesets for `mcpdev80/baseharbor` were observed read-only on
2026-12-12 via the GitHub REST API and must be re-verified at promotion time;
the rulesets below are the current observed state, not a frozen promise.

| Ref pattern | Ruleset (id, observed) | Enforced constraints | Promotion relevance |
| --- | --- | --- | --- |
| `refs/heads/main` | "main - released source" (23754542, active) | deletion blocked, non-fast-forward blocked, required linear history, PR-only with **squash only**, required review-thread resolution, extra approval for unattributed changes, strict required status check `PR · Main release checks` | The promotion PR into main must be squash-merged and green on `PR · Main release checks`. No bypass actors (`bypass_actors: []`, `current_user_can_bypass: never`). |
| `refs/heads/maintenance/v*` | "maintenance branches - required promotion" (28350696, active) | non-fast-forward blocked, linear history, PR-only squash, thread resolution, strict check `PR · Maintenance release checks` | Relevant only if a maintenance branch carries hotfix content for the release. |
| `refs/heads/release/v*` | "release branches - required checks" (28350695, active) | non-fast-forward blocked, strict check `PR Selected Checks` | Relevant if a release branch is part of the candidate route. |
| `refs/heads/develop` | "develop - integration branch" (disabled enforcement; "develop - required checks" also listed) | when enabled: 1 approving review, code-owner review, dismiss stale reviews, squash only | Ongoing develop work must not be swept into the promotion; develop merges stay on their own PRs. |

- **Source:** `gh api repos/mcpdev80/baseharbor/rulesets` and
  `.../rulesets/<id>` (observed 2026-12-12); card acceptance bullet
  "Verify current workflows, rulesets, exact content delta and candidate
  promotion constraints; no historical bypass".
- **Future input:** re-run the ruleset queries at execution time; record rule
  ids, enforcement state and parameters as of that moment.
- **Expected evidence:** dated API output or saved JSON for each ruleset,
  plus the exact merge method the ruleset allows; any mismatch between the
  observed rules and the planned promotion route blocks the promotion until
  reconciled.
- Historical bypass records (v0.4.26 Owner-directed closeout, v0.4.27
  publication) are history only and grant no route for v0.4.28.

## 2. Required approvals and authorizations

| Approval | Required before | Source | Future input | Expected evidence |
| --- | --- | --- | --- | --- |
| Complete pre-release validation on the frozen candidate | any promotion | [0428-005 card](../tasks/t-20261017-release-0-4-28-qualify.md); [RELEASE_WORKFLOW.md#qualify](../RELEASE_WORKFLOW.md#qualify) | accepted 0428-005 card state with exact candidate/ecosystem SHAs and normal required-job results | successful exact-head promotion-PR run with `PR · Main release checks` and the matching `qualified-release-v0.4.28/qualified-release.json`; the manifest binds candidate/tree/Demo/PR/target and artifact digests, but is not authorization |
| Separate Maintainer authorization for promotion/merge/publication | the promotion PR and any tag | [card 0428-004 scope](../tasks/t-20261017-release-0-4-28-publish.md); [RELEASE_WORKFLOW.md#publish](../RELEASE_WORKFLOW.md#publish) | explicit Maintainer/Owner instruction naming the frozen candidate | recorded authorization text/date in the card handoff; a green CI receipt alone never authorizes promotion |
| Reviewed release/promotion PR | main merge | [RELEASE_WORKFLOW.md#publish](../RELEASE_WORKFLOW.md#publish): "one release/promotion PR"; ruleset above (squash, thread resolution, extra approval for unattributed changes) | one PR against `main` carrying the approved tree and release metadata | PR link, review state, green `PR · Main release checks`, merge witness commit |
| Explicit Owner disposition for release-relevant unresolved triage entries | the tag | [RELEASE_WORKFLOW.md#publish](../RELEASE_WORKFLOW.md#publish) (TRIAGE-QUEUE reconciliation) | per-entry resolution or Owner disposition | see section 5 |
| Explicit authorization to execute the tag block (or Maintainer runs it) | the tag push | [card 0428-004 scope](../tasks/t-20261017-release-0-4-28-publish.md) | separate instruction; preparation-only authorization does not include execution | recorded decision; the delivered block itself is not a pushed tag |

Standing delegated Maintainer authority ([decision
2026-10-19](../decisions/2026-10-19-owner-delegated-maintainer-authority.md))
applies only within the Owner-assigned scope and does not authorize unrequested
releases. The [triage queue](../TRIAGE-QUEUE.md) is the current release-relevant
queue; its historical v0.4.27 entries are context, not v0.4.28 gates.

## 3. Candidate/Main tree comparison (verify at promotion time)

Goal: prove the post-promotion `main` tree equals the intended frozen
candidate tree, directly with Git — no CI evidence verifier and no inferred
SHA equivalence.

Steps:

1. **Freeze reference.** Take the reviewed immutable candidate handoff: exact
   candidate SHA and full 40-hex tree of `mcpdev80/baseharbor` (and the pinned
   Demo SHA if the release pins one). Record the exact `.github/workflows/release.yml`
   and `.github/workflows/pre-release.yml` blob SHAs in that candidate. The
   current selected contract is release blob
   `5ed710314add7ddf2d9df7ee2781d14cb8470b6d` and reusable pre-release blob
   `fbbc1799a3341405ce2752425b7244313cd32d67`, verified at Core commit
   `4a0b85fbfcc27014275c48a0a9ca171b834c7d60`; the older main release blob
   `a4e231b22a13255606e79dcf34d58df4396595b2` has a different direct-call
   contract. `develop` is moving and is not a candidate SHA. If either selected
   workflow blob changes, refresh the evidence and qualify the resulting exact
   candidate. *Source:* card 0428-004 scope ("reviewed immutable candidate
   handoff"). *Future input:* the frozen candidate recorded by accepted 0428-005.
   *Evidence:* candidate SHA/tree and both workflow blob SHAs.
2. **Direct tree comparison.** After the authorized promotion lands on `main`,
   compare `git rev-parse origin/main^{tree}` against the candidate tree (or
   `git diff --stat <candidate> origin/main`) and record the exact result.
   *Source:* card 0428-004 "Verify the resulting main SHA/tree against the
   intended candidate directly using Git"; `scripts/release-handoff.py` on
   Core `develop` defines the allowed metadata-only delta set
   (`CHANGELOG.md`, `docs/roadmap.md`, `docs/releases/index.md`,
   `docs/releases/<tag>.md`, `docs/internal/release-audits/<tag>.md`) — use it
   as a reference for what a legitimate promotion delta may contain, not as an
   approval payload. *Future input:* actual post-merge `main` SHA. *Evidence:*
   exact tree SHAs on both sides and the diff/allowance verdict recorded in the
   card handoff.
3. **No unrelated develop content.** Confirm the promoted tree contains no
   later unqualified develop commits: every commit between the candidate
   snapshot and `origin/main` is either part of the approved promotion PR or an
   explicitly reconciled hotfix (section 4). *Source:*
   [RELEASE_WORKFLOW.md#publish](../RELEASE_WORKFLOW.md#publish). *Evidence:*
   `git log --oneline <candidate>..origin/main` (or the squash merge witness)
   with each line dispositioned.
4. **Release metadata present on the tagged tree.** The release workflow on
   Core `develop` (`.github/workflows/release.yml`, tag-resolution job)
   requires, at the tagged SHA: a `CHANGELOG.md` entry `## [0.4.28]`,
   `docs/releases/v0.4.28.md`, and a valid
   `docs/releases/v0.4.28.demo-ref` (40-hex; already present on Core
   `develop` as of the 2026-12-12 observation). *Source:* the actual workflow
   file: the tag-resolution job runs
   `git show "$sha:CHANGELOG.md" | grep -Fq "## [${tag#v}]"`, which strips the
   `v` prefix from the tag, so the heading is `## [0.4.28]` while the tag and
   release-document filenames keep their `v` prefix. *Future input:* the
   promotion PR must carry any missing metadata. *Evidence:* file-existence/
   CHANGELOG grep output at the exact SHA.

## 4. Disposition of Main-only deltas

Hotfixes or fixes that landed only on `main` (or on maintenance branches)
after the candidate freeze are **main-only deltas** and must be reconciled
before tagging, not ignored:

- **Inventory.** `git log --oneline <frozen-candidate-base>..origin/main`
  lists every main-only commit since the freeze. Classify each: (a) already in
  the candidate, (b) release-metadata-only, (c) product hotfix not in the
  candidate.
- **Reconcile safely.** A product hotfix that belongs to the release must be
  brought into the promotion PR through a reviewed, gated path (it re-enters
  qualification for affected scope if it changes product behavior —
  [RELEASE_WORKFLOW.md#updates](../RELEASE_WORKFLOW.md#updates): "candidate
  changes re-enter affected qualification"). A hotfix that is not release-
  relevant stays on `main` and must not block or contaminate the promotion.
- **No wholesale clearing.** Do not bulk-merge develop or rebase `main` onto
  the candidate; the promotion carries the approved tree only. *Source:* card
  0428-004 scope ("Promote the approved tree rather than accidentally
  including later unqualified develop work").
- **Record.** Each main-only delta gets one line in the card handoff: SHA,
  classification, disposition (included via PR #x / excluded / deferred), and
  evidence link. *Expected evidence:* the disposition table plus the final
  tree comparison from section 3 confirming the intended result.
- A candidate-only fix is **not** resolved for the release unless the exact
  tagged tree contains it ([RELEASE_WORKFLOW.md#publish](../RELEASE_WORKFLOW.md#publish)).

## 5. Triage-queue reconciliation before the tag

Per [RELEASE_WORKFLOW.md#publish](../RELEASE_WORKFLOW.md#publish): reconcile
every entry in [TRIAGE-QUEUE.md](../TRIAGE-QUEUE.md) line by line before
authorizing a tag. Resolved entries move to "Abarbeitet / abgegeben" with a
concise resolution and durable HTTPS evidence (exact merged PR, candidate run,
or release). Unresolved and `ZWEIFEL` entries stay open; a release-relevant
unresolved entry needs an explicit Owner disposition before tagging. Do not
clear the queue wholesale. *Future input:* the queue state at promotion time
(its 2026-11-17 state is historical). *Expected evidence:* the updated queue
plus per-entry evidence links recorded in the 0428-004 handoff.

## 6. Tag command — deliberately OPEN

The final command block stays **open until the version, approved full `main`
SHA and remote are known** at execution time. It must not be filled in from
this checklist or from any placeholder. When (and only when) accepted 0428-005
and the separate Maintainer authorization exist, the Maintainer/authorized
agent regenerates the block from live state with all of:

1. the actual version (`v0.4.28` as declared by the card frontmatter `version`
   field — re-verify it has not been re-scheduled),
2. the full 40-hex approved `main` SHA from section 3,
3. the verified repository/remote (`https://github.com/mcpdev80/baseharbor`),
4. clean-state and identity checks, fetch, and **local and remote tag-absence
   guards** for `refs/tags/v0.4.28`,
5. an **annotated** tag on that exact SHA and an explicit push of that tag
   only; never move an existing version tag.

Reusable guard pattern (validated against v0.4.27, see
[evidence/r27-closeout-2026-11-14/round-1.md](r27-closeout-2026-11-14/round-1.md)
F-P3; adapt and re-verify at execution time, no moving target):

```bash
git fetch origin --tags --prune --prune-tags
git rev-parse --verify -q refs/tags/v0.4.28 && echo "LOCAL TAG EXISTS - STOP" || echo "local v0.4.28 absent: OK"
git ls-remote origin refs/tags/v0.4.28 | grep . && echo "REMOTE TAG EXISTS - STOP" || echo "remote v0.4.28 absent: OK"
# Only after the authorized promotion merge, with the ACTUAL 40-hex SHA:
# git cat-file -e <MAIN_SHA> && git tag -a v0.4.28 <MAIN_SHA> -m "BaseHarbor v0.4.28" && git push origin v0.4.28
```

After the tag, the selected Core `.github/workflows/release.yml` validates the
tag and identifies exactly one merged same-repository `release/v0.4.28` →
`main` promotion PR. It requires a successful CI run on that exact PR head with
`PR · Main release checks`, downloads that run's
`qualified-release-v0.4.28/qualified-release.json`, and verifies its tag,
candidate commit/tree, Demo SHA, PR number, target and archive/runtime digests
against the tagged commit. It then downloads and checksum-verifies the
archives from that same successful qualification and publishes them; it does
not rerun a duplicate full pre-release matrix after the tag. The manifest is
candidate-bound evidence, not approval for promotion or publication. A
prepared command is not a pushed tag; publication verification belongs to
[0428-007](../tasks/t-20261017-release-0-4-28-verify.md).
*Expected evidence after execution (out of scope here):* recorded release PR/
main SHA, exact delivered command, tag/ref and publish run in the card
handoff.

## 7. Boundaries restated

- This checklist authorizes nothing. No promotion PR, merge, tag, push or
  publication may be executed from it.
- Execution of card 0428-004 requires: accepted 0428-005 **and** a separate,
  explicit Maintainer authorization, each recorded with exact SHAs.
- Planning edits here go through the normal Plan PR and the single
  `Plan · validate` CI flow
  ([.github/workflows/validate.yml](../.github/workflows/validate.yml)); no
  test was added, so no new CI registration is required.
- Card 0428-004, this checklist, and any required CI mapping stay together; no
  second PR, helper worker or replacement pipeline is used.
