# Release lifecycle

Every future concrete release has six visible task cards. The already-running v0.4.26 has only the four completion cards; its startup is not replayed. Planning is live on `main`; product changes retain their own PR/review rules. Creating a card is neither acceptance nor authorization to execute a release.

| Stage | Result | Boundary |
| --- | --- | --- |
| Cleanup | Previous leftovers reconciled | Before new development |
| Updates | Renovate intake integrated and baseline recorded | Required before Prepare; feature startup follows the version policy below |
| Prepare | Complete ecosystem pre-release readiness | No complete pre-release yet |
| Qualify | Complete authenticated pre-release approval | Explicit Maintainer run authorization |
| Publish | Approved promotion and exact tagging command | Separate merge/tag/publication authorization |
| Verify | Published artifacts, Pages and closeout verified | Tag push alone is insufficient |

## Binding sources

Read the current product sources at execution time; this page is a short planning entry, not a second release contract:

- [Canonical release audit](https://github.com/mcpdev80/baseharbor/blob/develop/docs/internal/pre-release-documentation-audit.md), including its readiness vocabulary, complete ecosystem checklist and sections 1–13.
- [Releases and versioning](https://github.com/mcpdev80/baseharbor/blob/develop/docs/reference/releases.md), [readiness](https://github.com/mcpdev80/baseharbor/blob/develop/docs/development/pre-release-readiness.md), [development rules](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md) and [agent/CI rules](https://github.com/mcpdev80/baseharbor/blob/develop/AGENTS.md).
- Actual [pre-release workflow](https://github.com/mcpdev80/baseharbor/blob/develop/.github/workflows/pre-release.yml), [resume/evidence verifier](https://github.com/mcpdev80/baseharbor/blob/develop/scripts/pre-release-resume.py), [promotion verifier](https://github.com/mcpdev80/baseharbor/blob/develop/scripts/release-handoff.py), [release workflow](https://github.com/mcpdev80/baseharbor/blob/develop/.github/workflows/release.yml) and [Pages workflow](https://github.com/mcpdev80/baseharbor/blob/develop/.github/workflows/pages.yml).

The current Owner instruction removes CI evidence manifests, verification/reuse and extra receipt approvals everywhere. Historical release records are preserved. Actual product tests, immutable source pins, published artifact checksums and build provenance remain required.

## Cleanup

Inventory all relevant product/consumer/planning PRs, task claims, branches and CI. Close only superseded/incorporated work with a reason and destination. Preserve active future work, unmerged required changes, other owners, immutable tags, protected refs and retained evidence. Remove incorporated temporary branches under existing retention rules. Record what was removed, retained and deferred; do not turn migration closure or housekeeping into product acceptance.

## Updates

Process all pending applicable Renovate updates first: dependency dashboard, grouped/superseded PRs, manifests/locks, action/toolchain/container pins across active BaseHarbor and Demo repositories (and plan tooling if present); archived Console and Node Connector are excluded. Review, integrate and run sufficient impact-based checks through existing product PRs before feature development. Fix actual conflicts/failures. Incompatible/unverified updates remain an explicit blocker until corrected or the Maintainer records a deliberate exclusion; no blind auto-merge or silent omission. Record the resulting immutable baseline. Later arrivals remain normal dependency intake; candidate changes re-enter affected qualification.

**v0.4.29:** Cleanup and Updates remain in order, and Prepare still requires completed Updates. Scoped development can run in parallel with intake; only a task with a concrete technical dependency should declare an explicit prerequisite. Do not copy the default all-features startup edge into new v0.4.29 tasks. The existing v0.4.28 exception remains unchanged.

**v0.4.30 (Maintainer decision, 2026-12-27):** Renovate remains mandatory before Prepare, but is parallel with product development, not a feature-start gate. Publish independently scoped Ready cards immediately after the previous release has been verified and this release activated. Before opening product worktrees against Develop, verify the released v0.4.29 source reconciliation has actually merged; never build on stale Develop. Re-read the current baseline after dependency changes and revalidate affected contracts in the normal product PR. Preserve concrete product prerequisite edges; no skipped dependency intake, review, protected CI or qualification. v0.4.31 remains unchanged.

## v0.4.28: one qualified promotion candidate

For v0.4.28, freeze the workflow source with the candidate. Record the exact Core commit and tree and the Git blob IDs for CI, reusable pre-release, runtime suite and publication in the Prepare card. The [original workflow review](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/.github/workflows/release.yml) established the one-promotion approach. The selected version must prove per-platform BuildKit provenance and sign the candidate OCI index before promotion. A workflow change after freeze requires a new candidate SHA and qualification.

Qualification runs before promotion on the single `release/v0.4.28` → `main` PR. On a non-draft PR, the CI workflow calls the reusable pre-release workflow with `qualify: true`; `PR · Main release checks` must pass on the exact PR head. The reusable workflow creates `qualified-release-v0.4.28/qualified-release.json` only when qualification is enabled and all required checks succeed. Its manifest binds the tag, candidate commit and tree, Demo SHA, promotion PR and target, the qualifying integration commit, the archive and runtime checksums, and the signed OCI index digest. This is evidence that binds the outputs to the candidate, not an authorization to merge, tag or publish. Do not substitute a targeted `only_gates` run for complete qualification or start a separate manual full run.

After the separately authorized promotion is merged, tag the resulting Main commit with the verified candidate tree. The selected `release.yml` workflow verifies the tag against the one merged promotion PR and its successful exact-head `PR · Main release checks` run. It downloads that run's qualification manifest, checks the tag, candidate, tree, Demo SHA, PR and target, then checks the exact archive and image digests and verifies the OCI index signature against the qualifying integration commit. It publishes those verified outputs without a duplicate full pre-release run. A tag, manifest or green check does not grant authorization. Record the qualified source commit embedded in the binary/image and the resulting main commit when they differ; verify the exact tree and workflow blob. Keep the unchanged v0.4.27 tag and published artifacts outside scope.

### v0.4.28 artifact-binding recovery

The maintainer authorizes a narrow recovery for promotion [Core #2044](https://github.com/mcpdev80/baseharbor/pull/2044) from [qualification run 49486185667](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667). The required release checks and actual qualification passed on source `1e50fd9e560758daa01632b22583ebf7b77e130c` with tree `df006c51ae1f8b647413a09c13d233f6113e656c`. GitHub skipped [the final artifact-binding job](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667/job/152361556603).

For this case, retain the original tested product tree, Demo pin and verified run. The promotion may add only the exact recovery workflow, verifier and test changes. The required Main check on the new promotion commit independently verifies the unchanged product paths, original PR and qualifying integration, successful checks, archive and runtime checksums, OCI index signature, and both platform provenance statements. Run the focused recovery tests. The tag workflow verifies the new protected Main check and the original evidence, then publishes those exact artifacts. A product change, a missing or failed qualification check, or an evidence mismatch blocks recovery.

If publication fails after the tag was created, keep the exact annotated tag and qualified artifacts. A protected workflow-only correction may retry publication from Main when it verifies the existing tag, the tagged source, the successful promotion check and the original artifact digests. Record the signing workflow commit separately from the tagged product commit when they differ.

For future releases, the qualification check must fail if the required artifact binding is missing. A release-only binding or publication failure should be recoverable without repeating unaffected tests. A recovery verifies exact original checks and artifact identities and covers the changed release code through focused checks. Publication still requires normal protected promotion and a verified exact tag.


## Prepare

Apply audit sections 1–8 and section 9 atomic-first prerequisites. The Prepare card depends on the completed Updates stage (no retroactive startup cards for v0.4.26), not on every feature card. It can track release-readiness preparation while development proceeds. CardBoard feature cards and epics remain the authoritative progress view. **Qualification**, not Prepare, requires all scoped implementation, CI, docs and consumer tasks to be accepted. Preparation does not grant permission to qualify, publish, or tag. Newly added scope must also be complete before qualification or any later accepted release stage; the release-cycle validator enforces this even after scope changes. Also inspect release/epic requirements that have no leaf task yet, and any explicitly deferred acceptance/test debt. Zero children is not completed scope.

At the release-window begin marker, compare `scripts/pr-gate-map-v1.json`'s `release` label from the exact candidate Core source with the release being opened. A mismatch is a red flag and blocks Prepare; reconcile the release label and catalog regression in the same reviewed candidate before proceeding. Record the candidate Core SHA and observed label.

Readiness includes active BaseHarbor and Demo, current CLI/JSON/MCP/HTTP semantics, real supported auth/mTLS/lifecycle/cleanup and developer journeys, standards/ownership/security review, EN/DE user/reference/spec docs, navigation/links/staleness, strict Pages candidate builds/workflow, changelog and concise developer-facing release notes. Notes cover what changed, why it matters, usage/upgrade/compatibility, security and deliberate deferrals. The product README stays compact and free of process rules. Do not publish Pages to claim readiness.

Freeze exact actual ecosystem sources, immutable consumer bindings, candidate tree and release-specific test inventory without circular pins. Check the required platform/runtime/HA/consumer coverage, current source qualifiers and available tooling. Missing/failed/skipped/unverified required coverage blocks readiness. Produce an exact-source test plan and concrete run inputs for review. Preparation alone authorizes no complete pre-release, merge, tag or publication.

## Qualify

Require accepted preparation and the explicit Maintainer authorization for the qualification run. Freeze the actual candidate commit/tree, Demo source and selected workflow blobs; do not use a mutable `develop` ref as the candidate. Open or update the one `release/v0.4.28` → `main` promotion PR and make it non-draft only when its exact inputs and authorization are recorded. The normal CI path calls `pre-release.yml` with `qualify: true`; require `PR · Main release checks` and all canonical required jobs to succeed on that exact PR head. Inspect equivalent queued/running work before dispatch. Missing, failing, cancelled or improperly skipped required work blocks. During diagnosis rerun failed or affected tests, not unrelated full matrices.

Only a successful complete qualification produces the `qualified-release-v0.4.28` artifact containing `qualified-release.json`. The manifest must bind the tag, candidate commit and tree, Demo SHA, promotion PR and target, the qualifying integration commit, the archive and runtime checksums, and the signed OCI index digest. The later tag workflow verifies this artifact against the merged PR and tagged tree and promotes the corresponding artifacts. The manifest is evidence, not release authorization. Targeted `only_gates` execution validates only the chosen scope and cannot produce the complete qualification result. A successful CI receipt never authorizes promotion, tagging or publication.

## Publish

Require accepted complete validation and separate Maintainer authorization for promotion, merge, tagging and publication. Use the one reviewed release/promotion PR and verify the resulting Git tree and selected `release.yml` blob against the intended frozen candidate, including main-only hotfixes. Do not promote later unrelated develop changes or bypass actual technical gates.

Before authorizing a tag, reconcile every entry in `TRIAGE-QUEUE.md` line by line. Move resolved entries to “Abarbeitet / abgegeben” with a concise resolution and durable HTTPS evidence (for example, the exact merged PR, candidate run, or release). Keep unresolved and `ZWEIFEL` entries open; a release-relevant unresolved entry needs an explicit Owner disposition before tagging. A candidate-only fix is not resolved for the release unless the exact tagged tree contains it. Do not clear the queue wholesale.

Before completion provide one complete executable tagging block with the actual version and full resulting main SHA. Verify repository/remote, clean state, fetched main/tree and local/remote tag absence. Create an annotated immutable tag on that explicit SHA and push only that tag. If only preparation is authorized, do not execute it. Never move a published tag.

The selected Release workflow validates the tag against the merged promotion PR and its exact successful qualification run, then verifies `qualified-release-v0.4.28/qualified-release.json` and the matching archives before publishing images, binaries, checksums, human release notes and build provenance. It does not start a duplicate full qualification after the tag. A prepared command is not a pushed tag or a verified publication.

## Verify

Complete audit sections 10–13: immutable tag/main/tree, GitHub Release, required archives/checksums and the version and source commit reported by the packaged CLI, build/runtime provenance, matching versioned GHCR image and required compatible/latest channels. Verify actual post-promotion Pages deployment and live EN/DE release notes/navigation/roadmap/references, plus release-mode Demo/consumer dispatch where required. Candidate Pages builds are not live deployment evidence.

Record actual results in the audit and release/task notes; qualify/publish only after the required checks succeed. Reconcile roadmap/current-version/next-release messaging and remove incorporated temporary branches/obsolete PRs under retention rules. Do not call a pushed tag release completion, and do not start duplicate validation while equivalent jobs are running.

## Maintain the cards

After adding a concrete release note or an explicitly scheduled patch version:

```bash
python3 scripts/release_cycles.py sync
python3 scripts/plan.py check
python3 -m unittest discover -s scripts/tests
```

The synchronizer creates missing cards from `templates/release-cycle/`, preserves existing IDs/owners/status/evidence/handoffs, clears obsolete per-feature Prepare dependencies, and refreshes required stage dependencies and views. The validator rejects missing/duplicate stages, missing preparation prerequisites and feature tasks lacking startup intake when required by their version policy. It does not mark any stage accepted. New scope requires another sync; closed readiness must be reopened/requalified when scope changes, never silently grandfathered.

Concrete versions come from numeric `kind: release` notes, explicit task `version` fields and optional `cycle_versions` lists in series notes (v0.5.0 is explicitly scheduled in v0.5.x). Backlog, triage, maintenance and unspecified `x` versions do not invent releases or tags. The six stages also apply to subsequently scheduled hotfixes.

v0.4.26 was already in development when this policy was added. Its two mistakenly introduced startup cards were removed by explicit Maintainer instruction; their IDs remain reserved in Git history and must not be recreated or reused. Its four preparation/qualification/publication/verification cards remain. Unless a version has an explicit parallel-intake rule, future release implementation depends on accepted startup cleanup/updates; no active or accepted v0.4.26 product task is rewritten. No production run, merge, tag or publication was authorized by this planning change.
