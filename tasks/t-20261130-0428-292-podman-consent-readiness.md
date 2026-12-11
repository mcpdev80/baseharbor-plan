---
id: t-20261130-0428-292-podman-consent-readiness
card_number: "0428-360"
card_short_title: "diagnose Podman consent"
type: bug
areas: [cli]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: blocked
kanban_lane: blocked
kanban_summary: The focused rootless Podman remote-consent test reaches application readiness and cleans up only resources created by that test.…
kanban_title: 0428-360 · diagnose Podman consent
priority: critical
depends_on: []
blocked_by: [t-20261211-podman-unit-attribution-review]
kanban_owner_hold: true
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: "Existing evidence does not establish a nonce-safe attribution of the opaque Quadlet unit or isolate the readiness cause; the Owner hold prohibits further PR changes and CI pending a concrete evidence-backed disposition."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46492820308", "https://github.com/mcpdev80/baseharbor/actions/runs/46904885203", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-360-diagnosis-v2.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-360-diagnosis-v3.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-360-diagnosis-v4.md", "https://github.com/mcpdev80/baseharbor/pull/1918", "https://github.com/mcpdev80/baseharbor/actions/runs/46912053011"]
kanban_followup_needed: ""
---

- [ ] t-20261130-0428-292-podman-consent-readiness · 0428-292: diagnose Podman consent readiness #task #release/v0-4-28 #status/blocked #view/blocked #area/cli #kind/bug
    <!-- generated:card -->
    **Priority:** critical  
    **Blocker:** Existing evidence does not establish a nonce-safe attribution of the opaque Quadlet unit or isolate the readiness cause; the Owner hold prohibits further PR changes and CI pending a concrete evidence-backed disposition.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46492820308), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46904885203), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-360-diagnosis-v2.md), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-360-diagnosis-v3.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-360-diagnosis-v4.md), [proof 6](https://github.com/mcpdev80/baseharbor/pull/1918), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46912053011)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Blocker follow-ups:** [t-20261211-podman-unit-attribution-review](t-20261211-podman-unit-attribution-review.md)  
**Priority:** critical  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

The focused rootless Podman remote-consent test reaches application readiness and cleans up only resources created by that test. The candidate digest confirmation, actual remote apply and refusal/no-mutation guarantees remain intact.

## Current disposition — 2026-12-11

[PR #1918](https://github.com/mcpdev80/baseharbor/pull/1918) closed unmerged on 2026-12-06 at `d771b51674c43f65373d4797fcce350b9d4e4443`; it is historical evidence, not an active candidate. The accepted 0428-292 integration does not establish the missing Podman diagnosis for this historical candidate. The Ready note below was premature and is superseded. The Owner hold against further PR changes and CI remains in force, including for any replacement PR; creating one does not lift it.

The next required step is [0428-431](t-20261211-podman-unit-attribution-review.md), a separate read-only examination of the pinned Connector unit generator and existing run artifacts: identify whether an opaque unit can be associated uniquely with the test invocation using a nonce-safe signal, and identify the existing journal or container-history evidence needed to distinguish failed activation from a started-then-removed container. Cite exact source revision and evidence; explicitly report unavailable signals. The accepted [0428-419 review](../evidence/2026-12-02/0428-419-podman-root-cause.md) and subsequent exact-head results already establish the current gap and must not be repeated as fresh work. If existing evidence cannot resolve it, an explicit Owner decision must authorize the precise additional diagnostic signal, write scope and CI execution before any implementation or run. A separate evidence-backed scope decision is required before editing `cmd/baha/app_remote_lifecycle.go` or Connector code. No executable correction is currently authorized.

The scope, acceptance and check requirements below remain historical requirements for a future authorized candidate; references to the open PR, push instructions, ownership and earlier permissions are superseded by this disposition and the later Owner hold.

## Scope

- Overall implementation goal: correct only the evidenced remote Apply/Readiness cause and its focused Podman regression on existing PR #1918.
- Current phase write scope: `cmd/baha/app_remote_candidate_consent_linux_test.go` only; `cmd/baha/app_remote_lifecycle.go` is reserved for a later Coordinator scope decision after the new hosted evidence.
- The PO expands this same-PR slice from test-only to the implicated production lifecycle path plus its test. Preserve exact candidate consent, digest binding, refusal/no-mutation, and bounded test-owned cleanup. `services=[]` is a symptom; do not treat it as the root cause without evidence.
- Current correction round (authorized by PO 2026-12-02): change only `cmd/baha/app_remote_candidate_consent_linux_test.go` to attribute test-created units narrowly. Exclude host-owned Podman units such as `podman-user-wait-network-online.service`; use the test Quadlet directory/FragmentPath, DropInPaths, or this-run nonce/project identity. Keep cleanup bounded to resources created by this test. Exact-head run 46904885203 confirmed this host unit appears during the run but is not a test-created `bh-unit`.
- Do not change `cmd/baha/app_remote_lifecycle.go`, connector/runtime/targetsession code, `scripts/**`, `.github/**`, runner/global state, or consent semantics in this phase. If the evidence identifies a production defect, return the exact logs and proposed minimal file scope to Coordinator before touching another path.
- The Owner transferred this disjoint Podman test work between desktop sessions. PR #1884 is open, but its current remote file list does not include this test file. While this card is claimed, this file is an exclusive write-set; coordinate any later ownership transfer through the Owner.
- Out of scope: other production files, all files shared with PR #1884, `scripts/**`, `.github/**`, runner/global runtime state, other tests, consent/auth behavior changes, and new runtime gates.

## Acceptance

- Phase 3 Hosted evidence distinguishes Quadlet activation failure from a started-then-removed container, or precisely identifies the remaining missing signal without presenting H2 as proven. Record exact head, run/job IDs, unit/process state, and cleanup findings.
- Keep the original acceptance: identify why `TestRemoteApplyCandidateConsentConnectorRuntime` times out and why cleanup reports remaining test-created Quadlet entries; if a product fix is supported, get a separate Coordinator scope decision before editing outside the test file.
- Correct the fixture/readiness/cleanup cause in the single owned test file. Cleanup remains bounded to resources created by the test; no broad reset or removal of unrelated runner resources.
- Preserve positive consent and actual remote apply, exact displayed/accepted candidate digest, refusal/no-mutation assertions, and successful Docker behavior.
- On the final exact PR #1918 head, the existing focused `candidate_remote_consent_podman` gate must execute and pass the exact test. Record run ID, head, test name, result and URL. The existing Docker candidate gate must remain passing on that head.
- Report the exact changed-file set and final PR head to Coordinator. This subtask's gate evidence does not accept or merge PR #1918 or close parent card 0428-292; the parent retains its complete acceptance gates.

## Required checks

- **Test binding (select exactly one):** ☒ normal (Go test in `cmd/baha`) · ☐ contract · ☐ new check. The existing focused `candidate_remote_consent_podman` job already executes the exact test in Run 46492820308; confirm it again on the corrected exact PR head. No CI mapping or workflow changes are authorized in this task.
- **Hosted checks:** trigger the existing focused candidate Docker and rootless Podman jobs through PR #1918. Observe each run to terminal and record exact head, test ID, job, trigger, run URL and result. Do not use local test execution as acceptance evidence.
- **No broadened matrix:** do not add gates or alter workflow files; planner and `PR Selected Checks` blockers outside this file remain with parent card 0428-292.


- Changed test and runtime: `cmd/baha / TestRemoteApplyCandidateConsentConnectorRuntime`, Linux with Docker and rootless Podman/Quadlet.
- Existing CI check: `Candidate gate · candidate_remote_consent_podman`; current trigger: PR #1918 pull_request push. Exact previous execution evidence is Run 46492820308 (failure); corrected exact-head results are required.
- The parent task retains the full PR acceptance and all required-check/independent-review conditions.

## Parallel approval — 2026-12-02

`parallel_with_cards: [0428-292]` is an explicit PO exception for the shared PR #1918. For this correction round, 0428-360 owns only `cmd/baha/app_remote_candidate_consent_linux_test.go`; 0428-292 must not edit that path and continues only on its other owned paths. Serialize pushes and qualify the common final head before either card is accepted. The parent owner and claim remain unchanged.

## PO disposition — latest exact-head result — 2026-12-02

Run 46904885203 at `27318f37dd5bc3365f77f9907e719146868bd34c` completed FAILURE: `candidate_remote_consent_podman` reports the host-owned `podman-user-wait-network-online.service` as an unexpected test unit. This names an in-scope test attribution defect; continue on the existing PR and the single test-file write set. The former Lane claim ended blocked and is cleared. No acceptance or merge; serialize any push with the parent card and qualify the common exact head under the existing gates.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_remote_candidate_consent_linux_test.go` only for the current diagnostic phase.
- Reserved for a later Coordinator scope decision: `cmd/baha/app_remote_lifecycle.go`; do not edit it in this phase.
- Current Phase 3 write-set: `cmd/baha/app_remote_candidate_consent_linux_test.go` only; the lifecycle file is reserved for a later Coordinator decision after the new evidence.
- Shared files: PR #1918 is the shared integration candidate; the parent 0428-292 assignment must exclude these two paths. Serialize pushes, reconcile the latest remote head and current `origin/develop` with normal merges, and never force-push or cherry-pick.

## Handoff

### PO correction after Coordinator Handoff 1019 — 2026-11-30

- Exact PR #1918 baseline is still OPEN at `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`. Verified Hosted run 46492820308, Podman job 142110751702, completed/failure: `Run candidate gate` and `Cleanup Podman runtime` both failed. The test log at 19:18:06Z reports `remote Application readiness failed: context deadline exceeded`, and observations are `[]`; cleanup at 19:18:17Z reports remaining entries under `/run/user/1001/containers/systemd`. The Docker candidate gate in this run succeeded.
- The earlier Phase-1 statement that the baseline gates did not execute is withdrawn. The `if:null/skipped` observation belongs to older run 46486468193 on head `664ca58`, not this baseline.
- Current `/api/sessions` and pool reservation inventory no longer contain a session for that lane. Its old diagnostic and preserved worktree are historical evidence only. Keep the worktree untouched; do not assume END or release from its disappearance.
- Card is returned to planned/Ready with no owner so Coordinator can obtain a fresh CLAIM_READY in an isolated lane and repeat only the bounded read-only Phase 1 diagnosis on the same exact candidate. No edits or Phase-2 GO until Coordinator reviews the revised evidence.
- Verification receipt: the handoff correction record.

- Baseline: PR #1918, head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`, Run 46492820308 failed in `candidate_remote_consent_podman`; readiness timed out and cleanup found test-created Quadlet entries. Docker candidate gate passed.
- This task contributes to the existing PR #1918; do not create a second integration PR. Coordinate the push against the parent Desktop owner's other disjoint PR work.
- Coordinator dispatches only after the Plan card is published and a worker publishes a complete claim for the exclusive file. Coordinator publishes active owner before Coordinator GO. No edits before GO.
- Handoff must include exact new head, branch, changed-file list, test ID, terminal Podman/Docker candidate jobs, and run URLs. Parent PR acceptance remains tracked on 0428-292.


## Coordinator disposition after Coordinator Handoff 1022 — 2026-11-30

The v2 report corrects the baseline run and establishes a safe, test-owned cleanup defect. Once a fresh isolated lane publishes CLAIM_READY and Coordinator publishes the active owner, GO is authorized only for a bounded cleanup correction in `cmd/baha/app_remote_candidate_consent_linux_test.go`: remove entries only when the lane can prove they belong to this nonce-bound test invocation; preserve ambiguous/foreign entries and never recursively reset the shared root. The lane may continue read-only diagnosis of `restoreRemoteApplication -> requireCapability -> LiveCapabilities`; the three candidate explanations remain unproven, so no readiness edit is authorized. Do not commit/push or trigger Hosted CI for a cleanup-only candidate; wait for a separately reviewed readiness cause and one coherent final candidate. The former Lane session is absent from live API/pool; preserve its worktree and do not infer END or authorize cleanup.

## Coordinator-Disposition nach Lane Phase 1 — 2026-11-30

Phase 1 als Diagnose angenommen; H1 ist nur plausibel, kein Root Cause bewiesen. Begrenztes Phase-2-GO read-only für vorhandene Run-Artefakte/Logs und die H1/H2/H3-Unterscheidung. Keine Produktänderung, Cleanup-Korrektur oder CI. Die Karte bleibt active bis Acceptance-Frage geklärt ist. Siehe [0428-360 Phase-1-Evidence](../evidence/2026-11-30/0428-360-diagnosis-v3.md).


Phase-1 ist dokumentiert; mangels aktiver Lane steht die Karte wieder auf Ready für die begrenzte Phase-2-Read-only-Diagnose. Keine Produktänderung oder CI bis zu einem frischen Claim/GO.


## Coordinator-Disposition nach Phase 2 — Owner-Scope-Entscheid offen

Phase 2 zeigt eine kodierte 2-s-Admit-Frist, aber keine Logs zur kausalen Trennung von Race und NAT-Auslöser. `services=[]` ist Symptom, nicht Ursache; Cleanup ist separat. Weil die Karte ausschließlich die Testdatei erlaubt und die Ursache im Produktionspfad liegt, ist sie bis zur Owner-Entscheidung über einen getrennten Produktions-Scope blocked. Keine Produktänderung, kein CI-Rerun, keine Cleanup-only Runde. Siehe [0428-360 Phase-2-Evidence](../evidence/2026-11-30/0428-360-diagnosis-v4.md).

## PO-Disposition — Scope-Erweiterung und Split — 2026-12-02

Die production Apply/Readiness-Pfad-Erweiterung ist innerhalb des gemeinsamen Consent-Ziels autorisiert. 0428-360 besitzt künftig `cmd/baha/app_remote_lifecycle.go` und `cmd/baha/app_remote_candidate_consent_linux_test.go`; die Elternkarte 0428-292 darf diese beiden Pfade nicht mehr bearbeiten. Die Erweiterung löst den bisherigen Owner-Scope-Hold, aber nicht die bestehende Branch-/Owner-Kollision: beide Pfade sind bereits Teil des offenen PR #1918 unter der Elternzuweisung. Karte bleibt deshalb blockiert, bis der Elternowner die Übergabe bestätigt und Coordinator den isolierten Write-Set-Claim reserviert. Keine CI-Ausführung in dieser Handoff-Runde.

2026-12-02 PO decision after worker handoff 3167: exact PR #1918 remains OPEN at bb65fbb4c9ecf19d5561731fa82107b7ac3a7199. Coordinator verified the two owned paths have no overlap with the 11 other open product PRs or active worker lanes. Parent card 0428-292 is retained by its existing desktop owner on the remaining files; 0428-360 exclusively owns the two declared paths. Keep pushes serialized on the shared PR. Dispatch may start on those paths only; preserve existing consent guarantees and all hosted/review gates.


## PO-Disposition after STOP evidence — V2 3247 (2026-12-02)

The STOP evidence proves the container is absent at the readiness timeout and that the Podman reset removes one test-owned network. It does not distinguish a failed/dropped request or Quadlet activation from a container that started and was immediately removed. The worker correctly made no speculative fix.

I created read-only review 0428-419 to trace the existing Podman setup, hosted artifacts and activation call path, with no tests, CI, branch writes or runtime mutation. 0428-360 is unassigned and in `wait` on this review. After 0428-419 is accepted, Coordinator will set the smallest evidence-backed implementation scope; the current two-file 0428-360 write-set remains exclusive and unchanged until then. PR #1918 and the preserved worktree remain untouched.


## Coordinator-Disposition after accepted 0428-419 — V2 3262 (2026-12-02)

0428-419 is accepted and closed; its evidence excludes H1 but cannot separate H2 from H3. The wait condition is resolved. Return this card to planned and authorize a single-file diagnostic update in the existing remote-consent Linux test: capture bounded, nonce-filtered unit journal/state and Podman container history before cleanup. Preserve the current two-file overall implementation scope, but only the test file is writable in this phase. Keep pushes serialized on #1918. After exact-head Hosted Podman/Docker checks, inspect the evidence and return any production-path expansion to Coordinator; no speculative implementation or `.github/**`/`scripts/**` changes.

## PO-Entscheidung nach Scope-Evidence 3284 — 2026-12-02

Der Test-Runner und der per `exec.CommandContext` gestartete Connector laufen auf demselben CI-Host; der Runner erhält `XDG_RUNTIME_DIR` und `DBUS_SESSION_BUS_ADDRESS` aus `ci-core-rootless-runtime.sh`. Damit ist eine lesende User-Systemd-Abfrage aus der bestehenden Testdatei grundsätzlich im freigegebenen Write-Set möglich. Die Annahme der Scope-Evidence, dass Unitstatus nur über eine neue Target-Wire-Operation erreichbar sei, gilt für diesen lokalen Gate-Aufbau nicht.

0428-360 bleibt ausschließlich auf `cmd/baha/app_remote_candidate_consent_linux_test.go`. Vor Cleanup soll der Test die exakten, in diesem Lauf neu erzeugten Quadlet-Dateien anhand eines Vorher/Nachher-Inventars und des eindeutigen Compose-Nonce/Projektlabels bestimmen, dann für genau diese Units begrenzt und read-only `systemctl --user show` (LoadState, ActiveState, SubState, Result, ExecMainStatus) und `journalctl --user-unit` abfragen sowie `podman ps -a` auf das exakte Projektlabel filtern. Ausgabe und Laufzeit begrenzen; Abfragefehler dürfen den ursprünglichen Fehler nicht verdecken und keine Secrets ausgeben.

Ein sofortiger aussagekräftiger Abbruch ist nur zulässig, wenn eine exakt zugeordnete Unit einen eindeutigen terminalen Fehlerstatus liefert; bei fehlender/mehrdeutiger Zuordnung oder transientem Status bleibt der bestehende Readiness-Timeout mit angehängter Diagnose. Keine heuristische Zuordnung nach bloßem Unitnamen. Kein `manager.go`, Connector/Wire, `.github/**`, `scripts/**`, `app_remote_lifecycle.go` oder Consent-Semantik ohne erneute konkrete Evidence und PO-Entscheidung. Wenn die Runner-Systemd-Abfrage nicht verfügbar ist, den fehlenden Signalpfad präzise belegen und erneut vorlegen.

## PO-Nachtrag nach 3303 — exakter Lauf 46899020963

Run `46899020963` auf PR-Head `77095487e6b173c776e2f77a3747a553bd16da4b` ist terminal FAILURE: `PR · Trusted Plan` und Docker bestanden, Podman-Job `143524155079`, `PR · Candidate-added checks` und `PR Selected Checks` schlugen fehl. Keine Abnahme. Das neue Signal zeigt eine Unit `bh-unit-<hash>.service`, die nicht selbst die Nonce trägt, während der exakte Nonce-Drop-in-Pfad im selben Lauf angelegt wurde. Das ist noch kein Beweis, dass die Unit fremd/alt ist.

Test-only Nacharbeit bleibt in `cmd/baha/app_remote_candidate_consent_linux_test.go`: korreliere die opaque Unit read-only über `systemctl --user show` (`FragmentPath`, `DropInPaths`) mit den exakten, im Vorher/Nachher-Inventar neu angelegten Nonce-Drop-ins/Quadlet-Dateien. Eindeutige Zuordnung erlaubt gezielte Unit-Diagnose; fehlende oder mehrfache Zuordnung bleibt ausdrücklich ambiguous und darf weder als fremd behauptet noch gelöscht werden. Kein Produktions-/CI-Scope-Add. Erst nach Korrektur neuer exakter Lauf; Worker beobachtet ihn selbst bis terminal.

## PO-Klarstellung nach 3305 — Terminalmatrix 46899020963

Coordinator bestätigt die vollständige Matrix am exakten Head `77095487e6b173c776e2f77a3747a553bd16da4b`: `PR · Trusted Plan` und Docker SUCCESS; `PR · Candidate-added checks`, `PR Selected Checks`, `PR · Validation · pr-planner-tests` sowie Podman FAILURE. Der Podman-Job meldet einen neu aufgetauchten `bh-unit-<hash>.service` ohne Nonce in Unitname/ExecStart, zugleich aber den exakten Nonce-Drop-in-Pfad. Worker soll diesen Befund über `FragmentPath`/`DropInPaths` korrelieren; bis zur eindeutigen Zuordnung bleibt er ambiguous, nicht als fremd oder alt etikettieren und nicht entfernen. Kein Accept und keine breite Matrix.

## PO-Entscheidung nach 3321 — Unit-Zuordnung bleibt unbewiesen

Run `46902167319` am exakten PR #1918 Head `7e6060ec2cb745f376c15371c1a5755ea1c480b4` ist terminal FAILURE. Trusted Plan, Candidate-added checks und Docker Candidate SUCCESS; Podman Job `143535523777` FAILURE mit der jetzt expliziten Ambiguity: die `bh-unit-<hash>.service` lässt sich weder per FragmentPath noch DropInPaths dem Nonce-Drop-in dieses Laufs zuordnen. `PR · Validation · pr-planner-tests` Job `143534618269` und `PR Selected Checks` Job `143539577584` sind ebenfalls FAILURE; zusätzlich schlagen drei ausgewählte Docker Runtime Jobs fehl. Kein Accept und kein dritter Push.

Die freigegebene Testdatei hat die fehlende Zuordnung nun konkret belegt, kann sie im aktuellen Scope aber nicht herstellen. Nach w631s Abschluss bleibt 0428-360 offen/blockiert auf einen separaten Read-only-Check im gepinnten `baseharbor-node-connector`-Unit-Generator: festzustellen, welches minimale, nonce-sichere Signal eine opaque Unit exakt mit der Test-Invocation verbindet und ob dafür ein eigener Connector-Scope nötig ist. Keine Connector-/Produktänderung, CI oder neuer Push, bevor diese Evidence vorliegt und Coordinator neu dispositioniert.

## PO-Klarstellung nach 3326 — Zeitfolge des dritten Pushs

Remote PR #1918 steht auf `27318f37dd5bc3365f77f9907e719146868bd34c`; dessen Commit-Zeit ist 15:36:48 +01:00. Der spätere Plan-Halt `b722b26b` („kein dritter Push“) wurde um 15:37:33 +01:00 veröffentlicht. Ich klassifiziere den bereits erfolgten Push daher nicht rückwirkend als unautorisiert: er erfolgte unter der vorigen Korrektur-/Exakt-Head-Beobachtungsanweisung. Ab Veröffentlichung von `b722b26b` gilt jedoch strikt: kein weiterer Push, keine Korrektur, PR #1918 bleibt offen und nicht angenommen. Run `46904885203` auf exakt diesem Head war beim Nachweis in progress; der zuständige Worker muss ihn bis terminal beobachten und das Ergebnis sichern. Kein Abbruch oder Zurücksetzen des Remote-Kandidaten.

## PO-Entscheidung nach Run 46912053011 — 2026-12-02

Der exakte Head `d771b51674c43f65373d4797fcce350b9d4e4443` beseitigt den zuvor falsch zugeordneten host-eigenen Podman-Dienst. Run 46912053011 belegt weiterhin den Readiness-Timeout und einen verbliebenen Quadlet-Eintrag, trennt aber nicht die Ursache (Aktivierung/Request oder Produkt-Beobachtungspfad). Das ist keine ausreichende Evidenz für eine Produktionsänderung.

Die spätere Scope-Disposition nach 0428-419 und die konkrete Testdiagnose-Disposition nach Evidence 3284 haben Vorrang vor der früheren „Scope-Erweiterung und Split“-Notiz: In dieser Phase ist ausschließlich `cmd/baha/app_remote_candidate_consent_linux_test.go` freigegeben. Der frühere Halt `b722b26b` gegen weitere Pushes bleibt verbindlich; Run 46912053011 wird nicht rückwirkend zurückgerollt, autorisiert aber keine weitere PR-Änderung oder CI. `cmd/baha/app_remote_lifecycle.go` bleibt gesperrt, bis eine getrennte, bereits vorhandene Read-only-Evidence die Produktionsursache belegt und Coordinator den Scope erneut entscheidet. Falls diese Evidence nicht vorliegt, bleibt die Karte blockiert und meldet die konkreten Datenlücken. Kein Merge oder Task-Acceptance; PR #1918 behält seine bestehenden Gates.


## PO-Status nach END_BLOCKED — 2026-12-02

Automation meldet Lane `w1796223620714-0428-360-autofill` freigegeben und blockiert übergeben. Der exakte Run 46912053011 auf `d771b51674c43f65373d4797fcce350b9d4e4443` ist terminal FAILURE; die Ursache ist damit weiterhin nicht isoliert. Karte auf `blocked` gesetzt und den Worker-Owner entfernt. Der Owner-Halt `b722b26b` gegen weitere #1918-Pushes/Reruns bleibt verbindlich. PR, Branch und Worktree bleiben erhalten; kein Accept/Merge.
Run 46912053011 Check-Run-Korrektur nach Automation 3398: `PR · Trusted Plan`, `PR · Candidate-added checks` und Candidate Docker SUCCESS; Candidate Podman (143571077911), Planner-Tests (143570260100), `PR Selected Checks` (143575577821) sowie Selected Runtime Docker `data-capabilities` (143571342294), `lifecycle` (143571342377) und `guided` (143571342507) FAILURE. Damit ist die Gate-Matrix am exakten Head vollständig bekannt; keine Wiederholung autorisiert.

## Ready — 2026-12-11

Prepared for dispatch: all card dependencies accepted, no open product PR, no active work (verified 2026-12-11 against the published plan, GitHub and Orca worktree state). Remaining work, carried over from the resolved qualification note:

> Run 46912053011 on exact head d771b51674c43f65373d4797fcce350b9d4e4443 failed. The readiness cause and remaining Quadlet residue are unresolved. Diagnose from the source evidence, then qualify the bounded correction on its exact candidate.

Acceptance remains governed by this card's acceptance criteria; this note claims no acceptance.
