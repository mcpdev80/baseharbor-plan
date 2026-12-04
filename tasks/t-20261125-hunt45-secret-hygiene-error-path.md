---
id: t-20261125-hunt45-secret-hygiene-error-path
card_number: 0428-324
card_short_title: scrub external runtime stderr
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Secret hygiene on the CLI error path: scrub known secret values from external runtime stderr before it becomes a user-facing…"
kanban_title: 0428-324 · scrub external runtime stderr
priority: ""
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1911"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md"
  - "https://github.com/mcpdev80/baseharbor/pull/1901"
  - "https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47264268349"
  - "https://github.com/mcpdev80/baseharbor-plan/actions/runs/47270710943"
  - "https://github.com/mcpdev80/baseharbor/pull/1911"
  - "https://github.com/mcpdev80/baseharbor/pull/1907"
  - "https://github.com/mcpdev80/baseharbor/pull/1902"
  - "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md"
  - "https://github.com/mcpdev80/baseharbor/commit/fedf1fec3bcbe75e8497b51330676a2c73b4dc71"
  - "https://github.com/mcpdev80/baseharbor/commit/fb246180c1a794c0fe97f95f62d2842e4f54dbde"
  - "https://github.com/mcpdev80/baseharbor/commit/e81f3da0f837efb440092f58750ca08a386765b6"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861627"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861961"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861979"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928862040"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861996"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928937000"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928937192"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144929540284"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144929540997"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144939467644"
kanban_scope:
  - cmd/baha/dev_access.go
  - cmd/baha/dev_access_scrub_test.go
  - internal/apierror/scrub.go
  - internal/apierror/scrub_test.go
  - internal/runtime/compose_command.go
  - internal/runtime/compose_files.go
  - internal/runtime/compose_scrub_test.go
  - scripts/pr-gate-coverage.json
kanban_acceptance: ["Continue only the existing PR #1911 with a normal forward merge onto current develop. Do not create a replacement PR or reuse the #1907/#1902 patches.", "For the explicit human reveal, render from one command-owned mutable []byte buffer and clear that exact buffer on every return path, including the JSON path. Preserve the existing human reveal; JSON must continue omitting the password. Make no claim that the source Go string or other heap copies are zeroed.", "Scrub the actual synthetic credential value received through the child process environment at all five existing Compose stderr capture sites. Preserve useful command/argument and non-secret diagnostic context; do not broaden the scrubber to arbitrary opaque values.", "Replace the helper-only credential tests with tests that exercise the real render path and assert buffer clearing, human reveal, and password-free JSON. Correct the existing fake-runtime tests so the poisoned value is set in the environment actually passed to the child and is present in its stderr output; retain the empty-secret positive control.", "Add exactly four production source rows to scripts/pr-gate-coverage.json: cmd/baha/dev_access.go, internal/apierror/scrub.go, internal/runtime/compose_command.go, and internal/runtime/compose_files.go. Each row may select only the existing Docker and Podman data-capabilities routes. Add no test-file rows and no new gates or broader surfaces.", "Verify standard Go package discovery executes the named tests in cmd/baha, internal/apierror, and internal/runtime; verify the exact candidate selects the existing Atomic and native Docker/Podman data-capabilities checks. Acceptance requires passing exact-head Hosted results and an independent review; this card update itself is not acceptance."]
kanban_followup_needed: ""
active_pr: 1911
head_sha: fb246180c1a794c0fe97f95f62d2842e4f54dbde
merge_heads: ["mcpdev80/baseharbor#1911@fb246180c1a794c0fe97f95f62d2842e4f54dbde"]
---

- [x] t-20261125-hunt45-secret-hygiene-error-path · CLI: scrub external runtime stderr and clear the owned reveal buffer #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1911](https://github.com/mcpdev80/baseharbor/pull/1911)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1901), [proof 3](https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349), [proof 5](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47270710943), [proof 6](https://github.com/mcpdev80/baseharbor/pull/1911), [proof 7](https://github.com/mcpdev80/baseharbor/pull/1907), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1902), [proof 9](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md), [proof 10](https://github.com/mcpdev80/baseharbor/commit/fedf1fec3bcbe75e8497b51330676a2c73b4dc71), [proof 11](https://github.com/mcpdev80/baseharbor/commit/fb246180c1a794c0fe97f95f62d2842e4f54dbde), [proof 12](https://github.com/mcpdev80/baseharbor/commit/e81f3da0f837efb440092f58750ca08a386765b6), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861627), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861961), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861979), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928862040), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861996), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928937000), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928937192), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144929540284), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144929540997), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144939467644)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1911](https://github.com/mcpdev80/baseharbor/pull/1911)  
**Source:** 
<!-- /generated:links -->

## Goal

Secret hygiene on the CLI error path: scrub known secret values from external runtime stderr before it becomes a user-facing error. For the explicit human reveal, clear only the command-owned mutable render buffer after use. This does not claim that Go strings or unrelated heap copies are zeroed. Hunt H-V45 F5.

## Scope

- Work only on the seven owned product/test files listed in `kanban_scope` and the released four-row reservation in `scripts/pr-gate-coverage.json`. Continue the existing PR #1911; normally merge current `develop` forward before qualifying the new exact head.
- In `cmd/baha/dev_access.go`, use one command-owned mutable `[]byte` buffer for the explicit human reveal and clear that exact buffer on every return path. Keep the current JSON contract, which omits the password. Keep the source `Credentials.Password` string reference release accurately described; do not claim its backing memory or other copies were erased.
- In `internal/runtime/compose_command.go` and `internal/runtime/compose_files.go`, redact the known credential value actually passed in the child process environment at all five existing stderr capture sites. Preserve useful command/argument context and non-secret diagnostic details. Do not mask arbitrary opaque values.
- Keep the existing explicit human reveal and other intentional secret-reveal behavior unchanged. `.github/**`, new CI frameworks, new gates, unrelated CLI/API behavior, and sibling-card scopes remain out of scope.

## Acceptance

- A command-owned password `[]byte` is the buffer actually written by the explicit human reveal path and is cleared on success and error returns. JSON continues to omit the password and clears the same locally owned buffer on return. No claim is made about zeroing the source Go string or other heap copies.
- Each of the five existing Compose stderr capture sites redacts a synthetic credential value that the test actually passes to the child process and that the child emits to stderr. Assertions retain command/argument context and useful non-secret diagnostics; an empty-secret positive control preserves the original message.
- Tests exercise the render and runtime call paths rather than only a clearing helper. In `cmd/baha`, cover human reveal, JSON omission, and buffer clearing on both normal and error exits. In `internal/runtime`, cover `directOutput`, `outputProjectInput`, `outputProjectInputProgress`, `outputProjectFilesInputEnv`, and `outputProjectFilesEnvProgress` with the actual synthetic child-environment value. In `internal/apierror`, retain focused known-value and non-secret-context controls.
- Add exactly four production source rows for `cmd/baha/dev_access.go`, `internal/apierror/scrub.go`, `internal/runtime/compose_command.go`, and `internal/runtime/compose_files.go`. Each selects only the existing Docker and Podman data-capabilities surfaces. Register these source IDs with the existing native Docker and Podman data-capabilities checks as required by the current planner. Do not add test-file rows, lifecycle/full-matrix routes, or new gates.
- Verify normal Go package discovery covers `cmd/baha`, `internal/apierror`, and `internal/runtime`, and the exact candidate selects the existing Atomic and native Docker/Podman data-capabilities checks. Record test → package/check → PR trigger → exact-head Hosted result. This Plan change is not product acceptance; acceptance requires all applicable exact-head checks to pass and independent review.

## Required checks

- In the three existing test files, cover the render-buffer, JSON, error-exit, all five child-process stderr paths, and empty-secret behavior described above. Record the test names used by the final candidate.
- Bind these ordinary auto-discovered Go tests to the existing `cmd/baha` CLI unit path and affected-Go package path for `internal/apierror` and `internal/runtime`. Bind the four production source rows to the existing Atomic and native Docker/Podman data-capabilities checks. No per-test registration list, workflow edit, new gate, or broad PR matrix.
- Required evidence is an exact current PR #1911 head, positive and negative planner selection, and passing applicable Hosted checks on that exact head. A skipped, failed or stale check is not a pass. Do not rerun unaffected checks.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/dev_access.go`, `cmd/baha/dev_access_scrub_test.go`, `internal/apierror/scrub.go`, `internal/apierror/scrub_test.go`, `internal/runtime/compose_command.go`, `internal/runtime/compose_files.go`, and `internal/runtime/compose_scrub_test.go`.
- The 0428-351 reservation was released when #1901 was accepted and merged. The only permitted shared-file write is the four production source rows described above in `scripts/pr-gate-coverage.json`; no test rows or unrelated catalog changes.
- Shared files: docs/reference/cli.md and docs/reference/errors.md are shared with the sibling H-V45 cards (0428-321/322/323) - coordinate to avoid overlapping rewrites.

## Intake handoff (historical)

- Original intake from bug hunt H-V45 (Funde->Karte-Pflicht), evidence `evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/intake-1.md`, anchor develop `2a141387dbbaf24f52501a0f66f1abf61cf8fcda`. The no-branch/no-PR note below describes intake only; #1911 is now the sole active candidate.

## Claim transfer — 2026-11-30

Flash verified CLAIM_READY for w424-0428-324-scrubfresh (session bfc4e998), live and working; mission matches 0428-324 and base is current origin/develop `5d7386ffed`. GO follows this published claim. The previous w419 worktree, PR and incorrect-identity commits remain preserved as historical evidence; this fresh lane rebuilds from the current base with its own Git identity.


## PO disposition — clean rebuild and coverage dependency — 2026-11-30

PR #1907 at `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a` is preserved as historical evidence and is not a qualification candidate because its commit history has a foreign-author implementation commit and an unauthorized catalog-only commit. No history rewrite, cherry-pick, or reuse of that branch as the merge candidate.

Rebuild the same card from current `develop` in a fresh isolated worktree and new branch with verified lane-local identity. Reimplement only the card's product files and focused tests. Do not edit `scripts/pr-gate-coverage.json` until 0428-351 lands; then add this card's own exact rows to the new candidate and qualify the resulting exact head. No local tests.

The current w424 tree was prepared from the contaminated branch, so it is not a valid CLAIM_READY for this rebuild. Flash must submit a fresh CLAIM_READY for an isolated worktree rooted at current `origin/develop`, including session, branch, exact base/head, lane-local identity and clean porcelain. Luna then republishes the active claim before Flash GO.

No acceptance or merge for PR #1907. Exact-head Hosted qualification and independent review are required for a clean replacement candidate.

PO h629 decision published in evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md.

PO h629 decision published in evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md.

Flash verified fresh CLAIM_READY from w424-0428-324-scrubfresh on isolated rebuild branch lane-0428-324-rebuild based on current develop 5d7386ffed, empty porcelain and verified effective lane identity. Live API now reports the session isWorking=true. Prior contaminated #1907 candidate remains preserved and excluded; Flash may issue GO.

## PO disposition — preserved idle handoff — 2026-11-30

Flash has created a read-only handoff package under `coordinator/evidence/handoff-2026-11-30-sicherung-w424/` with porcelain, tracked patch, four new files, base SHA and checksums. The current live API reports w424 working again, so keep this same card active and continue the assigned commit/push/Hosted-CI handoff. Preserve the original unclean worktree; do not clean it, edit the reserved catalog, or assign a second lane. Local test execution remains a recorded policy deviation and cannot satisfy acceptance. Full receipt: [656/657 disposition](../evidence/r29-welle6-2026-11-30/0428-325-324-355-disposition.md).

2026-11-30 PO-Entscheidung zu Handoff 666: Abdeckungszeilen nur für internal/runtime/compose_command.go, internal/runtime/compose_files.go, internal/apierror/scrub.go und cmd/baha/dev_access.go. Je Zeile ausschließlich source.gate.atomic.docker.data.capabilities und source.gate.atomic.podman.data.capabilities; keine breiteren oder Full-Matrix-Surfaces. Testdateien werden nicht als zusätzliche Quellzeilen aufgenommen. PR #1911 Head f2be7d04655465e4138250ee9988f95e62344e4e bleibt offen und unqualifiziert; #1907 bleibt historischer, kontaminierter Kandidat und wird nicht wiederverwendet. Nach #1901: normalen Forward-Merge von origin/develop, nur die vier eigenen Zeilen ergänzen, Planner-Auswahl validieren, erforderliche Hosted-Gates am exakten neuen Head laufen lassen. Da die Karte bis dahin auf die Katalogabhängigkeit wartet, darf Flash w424 nach gesichertem Handoff freigeben und nur auf eine andere konfliktfreie, tatsächlich ausführungsreife Karte setzen.

2026-12-02 PO-Abgleich: keine Live-Session w424. #1901 ist weiterhin OPEN; #1911 steht weiterhin auf f2be7d04655465e4138250ee9988f95e62344e4e, #1907 bleibt historischer Kandidat. Ghost-Owner entfernt. Keine neue Lane bis 0428-351 die gemeinsame Datei freigibt.

2026-12-02 PO disposition: Ghost-Owner w424 entfernt. #1907 bleibt historisch/contaminiert; kein Wiederverwenden. Keine neue Lane bis 0428-351 die gemeinsame Datei freigibt.


## Queue disposition (historical as of 2026-12-02)

The clean replacement PR #1911 must wait for 0428-351 to release the shared scripts/pr-gate-coverage.json row reservation. Product and test paths are disjoint, but this card is explicitly held until the shared catalog can be integrated in the same PR. Keep existing #1911 and its worktree preserved; this is a dependency hold, not an acceptance or a new worker task.

## Preserved dependency record (historical)

The clean replacement PR #1911 must wait for 0428-351 to release the shared scripts/pr-gate-coverage.json row reservation. Product and test paths are disjoint, but this card is explicitly held until the shared catalog can be integrated in the same PR.

## Verified owner disposition and candidate lineage — 2026-12-04

Owner h629 authorized the card's own coverage rows after #1901 landed. 0428-351 is accepted, and PR #1901 is integrated as `e2d6abec6ee343a7acb40c553b129eba4c58620b`; its exact Core run `47264268349` and the public Plan acceptance run `47270710943` succeeded. The shared-file reservation is therefore released for the four exact production sources in this card, and only the data-capabilities routes described above. This receipt does not accept 0428-324.

### Historical pre-merge candidate snapshot: #1911

At this earlier snapshot, PR #1911 was open at head `f2be7d04655465e4138250ee9988f95e62344e4e`; run `46377869340` failed Trusted Plan and PR Selected Checks. That pre-merge state is historical and is superseded by Stage A below. PR #1911 remains the sole authoritative candidate; no replacement PR was created.

### Historical PR #1907 — preserve, do not reuse

PR #1907 at `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a` and branch `lane-0428-324-scrubfresh` remain unchanged as historical evidence. Owner h629 excludes this head because its history contains a foreign-author implementation commit and an unauthorized catalog-only commit. The catalog diff adds six component rows, including two test-file rows; the authorized follow-up permits only the four production source rows. None of the seven overlapping product/test blobs is identical to #1911. Do not qualify, rewrite, cherry-pick, reuse, merge, or close this historical candidate under this card.

### Historical PR #1902 — separate disposition

PR #1902 at `59318e2ea3d1aa4c6f9c893e01f3b91eb3dd0570` and branch `lane-0428-324-scrubstderr` remain a superseded historical record, not a candidate. Its catalog diff contains 4,403 insertions and 4,355 deletions, including broad reformatting, a different `internal/apierror/error.go` source, and Compose lifecycle mappings outside the allowed data-capabilities routes. Its `zeroBytes([]byte(credentials.Password))` clears only a new byte-slice copy. None of its five overlapping product/test blobs is identical to #1911. The final correction in the linked 0428-380 evidence rejects the earlier worker suggestion to close this PR; this card records no PR or branch mutation.

## Stage A — Review, nicht Annahme — 2026-12-04

Core PR [#1911](https://github.com/mcpdev80/baseharbor/pull/1911) ist gemergt. Der exakte geprüfte PR-Head `fb246180c1a794c0fe97f95f62d2842e4f54dbde` basierte auf `67b33edca4d39848231b30fe68dcf632d52f5367` und wurde mit Merge-Commit [`e81f3da0f837efb440092f58750ca08a386765b6`](https://github.com/mcpdev80/baseharbor/commit/e81f3da0f837efb440092f58750ca08a386765b6) integriert. Die GitHub-Merge-API bestätigt die geordnete Parentfolge (Base, PR-Head) und den Merge-Tree `db95ce23e682070f6bf414945e061d8739ca715f`.

Die unabhängige Quellenreview genehmigte den Vorgänger `fedf1fec3bcbe75e8497b51330676a2c73b4dc71`. Vergleich der effektiven Diffs auf den jeweiligen Basen `07fb6c7f` und `67b33edc` bestätigt dieselben acht geänderten Pfade und identische Blob-SHAs für alle acht Dateien an genehmigtem und aktuellem Head. Die GitHub-PR-Review-API enthält keine formale Review-Einreichung; diese Stage-A-Notiz behauptet keine solche GitHub-Freigabe.

Der exakte normale PR-Lauf [47299964699](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699) lief auf `fb246180…`; [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144939467644) ist erfolgreich. Die betroffenen Unit-Routen sind ebenfalls erfolgreich: [Affected Go packages](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928861627) deckt `internal/apierror` und `internal/runtime` ab. Die vier CLI-Shard-Jobs `144928861961`, `144928861979`, `144928862040` und `144928861996` sind erfolgreich.

Die genauen Regressionstests im CLI-Shard-Log sind `TestDevAccessHumanRevealClearsOwnedRenderBuffer`, `TestDevAccessJSONOmitsPasswordAndClearsOwnedRenderBuffer`, `TestDevAccessJSONWriterErrorClearsOwnedRenderBuffer` und `TestDevAccessHumanRenderErrorClearsOwnedRenderBuffer`. Die vorhandenen Package-Tests der beiden betroffenen Packages heißen `TestScrubSecretReplacesPoisonedValue`, `TestScrubSecretEmptyInputsAreNoOp`, `TestScrubSecretTrimsWhitespace`, `TestScrubSecretsRedactsKnownValuesAndPreservesContext`, `TestComposeDirectOutputScrubsActualChildEnvSecret`, `TestComposeOutputProjectInputScrubsActualChildEnvSecret`, `TestComposeOutputProjectInputProgressScrubsActualChildEnvSecret`, `TestComposeOutputProjectFilesInputEnvScrubsActualChildEnvSecret`, `TestComposeOutputProjectFilesEnvProgressScrubsActualChildEnvSecret` und `TestComposeScrubNoOpWhenSecretEmpty`; der Package-Job meldet `internal/apierror` und `internal/runtime` erfolgreich.

Alle vier echten Runtime-Gates sind erfolgreich: [Atomic Docker](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144929540284), [Atomic rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144929540997), [Native Docker](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928937000) und [Native rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/47299964699/job/144928937192).

Stage A setzt diese Karte auf Review und bindet `merge_heads` an genau `mcpdev80/baseharbor#1911@fb246180c1a794c0fe97f95f62d2842e4f54dbde`. #1902 und #1907 bleiben als getrennte historische Referenzen unverändert. Diese Stufe schließt oder akzeptiert die Karte nicht; Stage B folgt erst nach öffentlichem Stage A mit separat verifiziertem Merge-Witness.


## Stage B — Live-Merge-Witness und Annahme — 2026-12-04

`python3 scripts/witness.py write mcpdev80/baseharbor 1911 --head fb246180c1a794c0fe97f95f62d2842e4f54dbde` hat die Live-GitHub-API abgefragt und PR #1911 als `closed`/`merged` mit exakt diesem Head bestätigt. Der Witness zeichnet Merge-Commit `e81f3da0f837efb440092f58750ca08a386765b6`, Base-Ref `develop` und Merge-Zeit `2026-12-04T09:07:01Z` in `migration/witness/records.json` auf; `merge_heads` bleibt an den geprüften Head gebunden.

0428-324 ist angenommen und geschlossen. Diese Annahme betrifft ausschließlich den hier belegten #1911-Scope. #1902 und #1907 bleiben getrennte historische Referenzen ohne Änderung ihrer Disposition.
