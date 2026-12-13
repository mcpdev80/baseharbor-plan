---
id: t-20261120-r28-valkey-dashboard-unavailable-only
card_number: 0428-183
card_short_title: valkey dashboards gate
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-183 · valkey dashboards gate
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1714", "mcpdev80/baseharbor#2006"]
merge_heads: ["mcpdev80/baseharbor#1714@67495fde96837846d9d2b26e8db5ad93b7b7c988", "mcpdev80/baseharbor#2006@412b8a71cfd6973317c78e3820d5946d6cb039bc"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-20/hunt-signals-103/round-1.md", "https://github.com/mcpdev80/baseharbor/pull/1734", "https://github.com/mcpdev80/baseharbor/commit/5ca8420c1814f25bea6404e55fd054c60746eae5", "https://github.com/mcpdev80/baseharbor/pull/2006", "https://github.com/mcpdev80/baseharbor/commit/99fb1b15007d886d98b54c46b47b577106fa50df", "https://github.com/mcpdev80/baseharbor/actions/runs/49066775716"]
kanban_followup_needed: ""
kanban_scope: ["Valkey metrics support predicate, backend verification, runtime configuration, and the Perses availability gate and regression"]
kanban_acceptance: ["Only a configured Valkey metrics source with a supported collection path and fresh backend-query evidence for that same source can expose the real Perses dashboard. Missing or invalid evidence keeps DashboardUnavailable.", "Exercise the production runtime configuration and catalog path in the not_configured, configured_unverified, and verified states. Prove the tests reject both a reverted predicate and forced availability.", "Record the tests, CI checks or native gates, triggers, and passing execution against the exact resulting product PR head. Retain the hosted Go-unit result with a durable run link or retained result, obtain affirmative independent Quality acceptance for that head, and verify integration before closure."]
---

- [x] t-20261120-r28-valkey-dashboard-unavailable-only · Perses: new DB/Valkey dashboards reachable only as DashboardUnavailable #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1714](https://github.com/mcpdev80/baseharbor/pull/1714), [baseharbor#2006](https://github.com/mcpdev80/baseharbor/pull/2006)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-20/hunt-signals-103/round-1.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1734), [proof 3](https://github.com/mcpdev80/baseharbor/commit/5ca8420c1814f25bea6404e55fd054c60746eae5), [proof 4](https://github.com/mcpdev80/baseharbor/pull/2006), [proof 5](https://github.com/mcpdev80/baseharbor/commit/99fb1b15007d886d98b54c46b47b577106fa50df), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49066775716)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1714](https://github.com/mcpdev80/baseharbor/pull/1714), [baseharbor#2006](https://github.com/mcpdev80/baseharbor/pull/2006)  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-103 (funded from card t-20261117-hunt-signals-103, AGENTS 3.3.5 finding-to-card duty)

F2 of hunt round-1, measured at develop 96f2ae11a25a: internal/metrics/valkey.go:187, :195, :226, :265 return DashboardUnavailable on every path the hunt could reach, so availability is never true even when the backend is configured and verified.

## Bounded implementation follow-up

Use the normal runtime configuration to resolve the Valkey metrics source and
the Prometheus datasource used by the Perses Valkey catalog. The support
predicate requires an enabled Valkey metrics source with an explicitly configured
Valkey-compatible metrics endpoint for the selected runtime target and a
configured datasource that can query its output. Scope this to the Valkey
availability path and the minimum capability, runtime configuration, and metrics
wiring needed to make that path reachable.

`ObservabilityVerifyBackend` requires a successful query against that
configured Prometheus backend. Require a fresh, successful scrape sample
(`up == 1`) and a fresh backend health sample reporting that the same Valkey
instance is reachable. Bind both samples to the resolved source and target
using labels the runtime actually emits. Declare the supported health metric,
expected labels, and freshness window in the product implementation and
cover them in the regression. A configured service, a descriptor's
verification mode, or a successful scrape alone cannot establish backend
verification.

A disabled or absent source is `not_configured`. An enabled source with an
unsupported collection path, missing datasource, missing, stale or mismatched
sample, unsuccessful scrape, or query error is `configured_unverified`. Both
states return `DashboardUnavailable` with no live panel. For `verified`, return
the real Perses dashboard with a runnable Valkey query scoped to the verified
source and target through that datasource. Loss of verification returns the
catalog to `DashboardUnavailable`.

## Acceptance

1. Drive all three states through the normal runtime configuration and the
   production Valkey catalog resolver. A test may supply a controlled backend
   response through the actual query path. Keep the positive assertion on the
   realized dashboard and runnable query. Negative cases cover expired or
   mismatched evidence and a healthy scrape with an unreachable Valkey instance.
2. Run isolated mutations that revert the support/verification predicate and
   force the availability branch. Show that the regression detects both.
3. Record the exact test names and packages, fixtures, CI check or native gate,
   triggering changes or integration event, and execution result at the exact
   resulting product PR head. Hosted Go-unit evidence must show the regression
   actually ran and passed, with a durable run link or a retained result that
   identifies the PR head, job and executed tests. If the hosted job checks out
   a PR merge candidate, preserve the tested SHA and its association with the
   PR head.
4. Obtain affirmative independent Quality acceptance for that same product PR
   head and record the verified merge witness before closing this card.

- **Test binding (contract/REQUIRED-set).** Add
  `TestPersesValkeyDashboardRuntimeVerification` in `./internal/application`
  to the owning package's equivalent required test set. Exercise the normal
  runtime configuration with an isolated state directory and a controlled
  Prometheus query endpoint. Use the existing hosted
  `PR · Affected Go packages` check (`pr_affected_go`) and show that the
  candidate's Go changes select the owning package and execute the contract
  without skips. Use the existing Docker and rootless Podman observability
  gates for the real Valkey scrape and query on both supported runtimes.
  Include any missing test selection or routing in the same product PR.

## Completed read-only reconciliation

[PR #1714](https://github.com/mcpdev80/baseharbor/pull/1714) merged on
2026-11-22 at 05:40:26 UTC. The verified PR head is
`67495fde96837846d9d2b26e8db5ad93b7b7c988` and the
[merge commit](https://github.com/mcpdev80/baseharbor/commit/5ca8420c1814f25bea6404e55fd054c60746eae5)
is `5ca8420c1814f25bea6404e55fd054c60746eae5`.

At that merge the shipped Valkey metrics descriptor is
`ObservabilityUnsupported` with `ObservabilityVerifyNone`. The runtime workload
metrics registration also uses `ObservabilityVerifyNone`. The production
resolver test asserts unavailable. The positive test supplies supported and
verified inputs directly to the gate. Production reachability remains open.
[Valkey descriptor](https://github.com/mcpdev80/baseharbor/blob/5ca8420c1814f25bea6404e55fd054c60746eae5/internal/capability/reference.go#L58-L60),
[runtime registration](https://github.com/mcpdev80/baseharbor/blob/5ca8420c1814f25bea6404e55fd054c60746eae5/internal/application/runtime_observability.go#L238-L255),
[production resolver test](https://github.com/mcpdev80/baseharbor/blob/5ca8420c1814f25bea6404e55fd054c60746eae5/internal/metrics/perses_dashboards_valkey_test.go#L101-L115),
[injected positive test](https://github.com/mcpdev80/baseharbor/blob/5ca8420c1814f25bea6404e55fd054c60746eae5/internal/metrics/perses_dashboards_valkey_test.go#L228-L242).

The historical GitHub Actions runs `44989324573` and `44853938826` are no
longer retrievable. Acceptance requires hosted evidence from the follow-up.

## Accepted dependency evidence

[0428-212](t-20261121-loki-verify-probe.md) accepted Loki backend verification
in [Core PR #1734](https://github.com/mcpdev80/baseharbor/pull/1734).
[0428-223](t-20261121-develop-full-suite-red.md) accepted the successor CLI-shard
work in [Core PR #1750](https://github.com/mcpdev80/baseharbor/pull/1750).
These accepted outcomes provide completion context for the Valkey follow-up.

## Boundaries

Keep the existing Valkey catalog key and reuse the verified-only semantics
from [0428-078](t-20261114-r28-perses-dashboard-identity.md). Automatic exporter
installation, PostgreSQL and MongoDB dashboards, datasource lifecycle changes,
Tempo, and shared registry ownership or reconciliation changes are outside this
slice. Use existing checks and native gates.

## Acceptance wording corrected by the coordinator (2026-11-20)

Item 2 originally said 'the DB and Valkey faces'. That wording came from my hunt summary, not from the finding: the
finding's only root location is internal/metrics/valkey.go. No DB dashboard catalog exists in internal/metrics at
develop 96f2ae11a25a, and the postgresql/mongodb keys live in internal/capability/perses_selection.go, which the owner
ruled closed for this card. Creating a new postgres catalog here would be new scope no contract asks for (§4.2), so the
card is limited to the Valkey face. If a DB dashboard availability path is genuinely wanted, it needs its own finding
and its own card, which the coordinator would found - not this lane as a side effect.

PR #1714 head c5b810c8cb85, 14 success / 20 skipped / 0 failure am exakten head. unabhaengige abnahme: REQUEST CHANGES - die valkey-verfuegbarkeit ist ein vom aufrufer gesetztes bool, es gibt keinen echten producer, das query spec ist leer, und der PR fuehrte titel/body 'x' (titel habe ich per REST PATCH gesetzt, head unbewegt: c5b810c8cb85 vorher = nachher). korrektur zugestellt.

HANDOFF ABGESCHLOSSEN (dritte runde war ein basis-drift, kein rueckfall): rebase auf develop f5ce95af, damit der 182-contract (RequiresAdapter -> Unsupported) drin ist; der stale test in perses_dashboards_valkey_test.go:178 UND der falsche kommentar in perses_dashboards_valkey.go:33-35 sind berichtigt. PR #1714 head 18e84809634e, branch = refs/pull/1714/head (dieselbe sha gemessen), draft=false, 3 dateien, checks 14 success / 20 skipped / 0 failure, run 44755545566, 'PR · Go unit · packages' completed/success (executed, nicht skipped). akte valkey-dashboard-gate/round-3.md auf main: 0 checkboxen, head 4x, run-id 4x, drift-beleg 6x. hintergrund gegen develop 3653369a4d83 = behind_by 1 (#1717/0428-188), hop vor dem merge, nicht vor der abnahme.

KORREKTURRUNDE nach Ihrem REQUEST CHANGES am exakten head 18e84809634e (verdict-akte evidence/r28-welle4-2026-11-20/codex-review-wave/1714-0428-183.md, main ec59061a9492). drei beleg, alle in DIESEM PR #1714: P1 der positive status war INJIZIERT statt aus dem echten producer - 'Supported' aus dem verfuegbaren availability-/authorized-/verified-pfad ableiten (stelle perses_dashboards_valkey.go:246); P2 das positive panel fuehrt keine daten-query - query-plugin-payload + echte expr in :230-248, regression auf die exported bytes; P3 der vertrags-text nach 0428-182 ist noch veraltet - :188-207, test :40-46 und :149-167. der negative fall bleibt, wie sie bestaetigt haben, richtig fail-closed. basis-hop auf develop 40cb28c vor der arbeit (unsere basis war f5ce95af). akte valkey-dashboard-gate/round-4.md, ein hosted run am exakten head mit 'PR · Go unit · packages' executed.

hop NICHT angekommen, von MIR gemessen: 'merge-base develop head' = 7fbb2d2c6c64 (= merge-commit von #1734, 08:25:49Z), 'rev-list --count head..develop' = 73 — der head ist 73 commits HINTER develop, ihr commit-text 'rebase onto 97b2ba554' ist damit falsch. Der gruene run 44905111045 gilt einem ueberholten stich, nicht dem exakten head (klasse 'ererbtes gruen' aus H-V40/H-V46). Dieselbe lane (1613a991) erhaelt einen NEUEN versuch mit zwei zusätzlichen bewiesen, die bisher fehlten: 'rev-list --count head..develop' = 0 UND 'git log -1 --format=%P' muss mit dem gemessenen develop beginnen; fetch des develop ueber 'refs/temp/develop-now', weil ihr vorhandener remote-tracking stand nachweislich alt war.

hop IST angekommen, von MIR erneut gemessen (nach meiner zurueckweisung): PR #1714 head d0ae338d7d4b, 'git log -1 --format=%P' = 97b2ba5543f0 = der gemessene develop, 'merge-base --is-ancestor develop head' = JA, 'rev-list --count develop..head' = 1, 'rev-list --count head..develop' = 0, mergeable=MERGEABLE. Meine vorige meldung '73 commits hinter develop' galt dem vorheren head 52688ef4c958 (merge-base 7fbb2d2c6 = merge-commit #1734); die lane hatte 13:51 bereits round 2 geschoben — mein lese-zugriff lief gegen den alten stand. Beide staende stehen in der akte, damit die folge nachvollziehbar bleibt. Die karte geht ins review; abnahme folgt in der abhaengigkeits-reihenfolge.

hop angekommen: PR #1714 head d0ae338d7d4b, vater = 97b2ba5543f0 = der gemessene develop, ancestry JA, 'rev-list --count develop..head' = 1, 'rev-list --count head..develop' = 0, mergeable MERGEABLE. Meine fruhere meldung '73 commits hinter develop' galt dem alten head 52688ef4c958 (merge-base 7fbb2d2c6 = merge-commit #1734); die lane hatte 13:51 bereits round 2 geschoben. Der hostete run 44906881418 am neuen head ist in_progress; ist er rot, kommt die karte zurueck auf active.

test hop

hop round 2 war korrekt (parent 97b2ba5543f0, 'rev-list head..develop' = 0, run 44906881418 success). develop bewegt sich: 14:09:38Z landed #1742 als merge-commit ddfa80f7202a, also ist head d0ae338d7d4b wieder vier commits rueckstaendig ('merge-base --is-ancestor develop head' = NEIN, 'rev-list develop..head' = 1). Dieselbe lane erhaelt den zweiten re-hop auf den aktuellen develop, fetch ueber refs/temp/develop-now. karte bleibt active bis der run terminal ist. #1742 ist GEMERGT, karte 0428-217 closed/accepted (https://github.com/mcpdev80/baseharbor/pull/1742).

hop round 3 IST ANGEKOMMEN, von MIR gemessen: PR #1714 head 0afcaf374225, 'git log -1 --format=%P' = dea88c8f2caa = der gemessene develop, 'merge-base --is-ancestor develop head' = JA, 'rev-list --count head..develop' = 0, 'rev-list --count develop..head' = 1, autor 0428-183-hopdev. Alle geforderten checks am EXAKTEN head: 'PR Selected Checks' pass, 'Go unit' cli-0/1/2/3 pass, 'Trusted Plan' pass; run 44911551416 completed/success (event=pull_request). Delta = 'internal/metrics/perses_dashboards_valkey.go' + test + testdata, keine tabu-beruehrung. Akte 'valkey-dashboard-unavailable/round-3-hopdevelop.md' auf origin/main. Damit ist die karte abnahme-reif; der abnahme-sitz ist noch mit H-V48 beschaeftigt und bekommt sie als naechstes.

verdict am head 0afcaf374225: positiver fall synthetisch. Korrektur auf 0428-183-realpos.

korrektur abgeliefert: head bf251b2b083d, PR-head = branch-head, head..develop = 0 (exakte base gegen develop e6c199e7b7dd), eigener run 44920689363 completed/success, 14 checks pass / 0 fail. Positiver fall laeuft jetzt ueber die injectierbare verification, der echte producer liefert auf develop 'unavailable'. Befund an die abnahme: zwei der drei commits tragen die generische 'worker'-identitaet (karte 0428-224).

verdict REQUEST CHANGES (2) an bf251b2b083d: (1) positiver pfad bleibt synthetisch (valkey_test.go:308-312), (2) query up{job="baseharbor-providers", backend="valkey"} (valkey.go:269) traegt ein 'backend'-label, das der provider-target-writer nicht emittiert — belegt durch die korrigierten hosts-dashboards (perses_dashboards_hosts.go:234 nutzt 'up{job=...}' ohne backend-label, :249-251/:276-281 erklaeren genau dieses muster als 'could never resolve against emitted data'). akte review-2.md, plan-sha 7814f2e2d. mein fehler: die mission ging versehentlich an die abnahme-sitzung; ruecknahme zugestellt.

Candidate at Owner's hop head ecff7e2f575fb991fbe5c3c1c5f6785569d70228 on develop d1acf3f31a36 (back=0), exact hosted run 44940738791 completed/success. Lane 47ffdde2 obeyed the stop order, pushed nothing (handoff evidence 6408d1301), so the lane is no longer active and the card moves to review. Content: valkey dashboard availability query label + honest unavailable/verified contract.

review -> wait: verdict REQUEST CHANGES measured at ecff7e2f575, no live session can currently write the branch (spawn admission hold, tooling issue #6)

REQUEST CHANGES der abnahme, ausschliesslich fuer die commit-identitaet (akte evidence/r28-welle4-2026-11-21/valkey-dashboard-unavailable/review-2-headecff7e2f.md): der kandidat traegt zwei autoren ('worker' und '0428-183-realpos') bei einem committer, karte 0428-224 verlangt genau eine identitaet. KEIN inhaltlicher befund: die valkey-verfuegbarkeits-semantik ('unavailable-only') ist geprueft und in ordnung, die vier commits sind linear. entscheidung noetig, wie bei #1596: dokumentierte owner-ausnahme (praedez: evidence/r28-welle4-2026-11-21/org-env-reconciliation/owner-exception-identity-1596.md) ODER history-normalisierung mit frischem exaktem hosted run. rueckstand: back=19 gegen develop 42da7128e72, der gehostete run 44940738791 war auf dem alten head. keine lane schreibt an diesem branch, die lane-sitzung ist freigegeben.

PR 1714 exact run 44981355459 success at head 731302e9a7a (35 jobs, PR Selected Checks success) but base is the previous develop; second additive hop onto 82825e95 dispatched before review

independent review at exact head 277ff976395 gave REQUEST CHANGES: internal/application/runtime_observability.go:253 always passes ObservabilityVerifyNone so the production path cannot reach the verified valkey dashboard; correction round dispatched to seat f0f6c8b4
status_note: "linked PR #1714 MERGED on develop - close-disposition (resolution+evidence lines) reserved for review worker/Owner, coordinator records fact only"


## Stale Ready disposition (2026-12-02)

GitHub confirms PR #1714 merged at 2026-11-22T05:40:26Z; merge commit `5ca8420c1814f25bea6404e55fd054c60746eae5`, PR head `67495fde96837846d9d2b26e8db5ad93b7b7c988`. The merged PR was removed from Ready for implementation. Merge alone does not establish acceptance: The task history records REQUEST CHANGES on the then-current head and explicitly reserved close-disposition; current GitHub review is PENDING and merge-commit status has no checks. No accepted/closed status is asserted.

## In Progress (2026-12-13)

The bounded implementation follow-up named in `kanban_followup_needed` is now the open product PR [#2006](https://github.com/mcpdev80/baseharbor/pull/2006) (head `412b8a71cfd6973317c78e3820d5946d6cb039bc`, base `develop`), so that stale follow-up field is cleared while the implementation is underway. The card moves to the In Progress public milestone; acceptance remains open and unresolved pending durable hosted Go-unit evidence, affirmative independent Quality acceptance on the exact resulting product PR head, and verified integration. Do not mark Done, Review, or accepted on the strength of this status transition. Historical merged PR [#1714](https://github.com/mcpdev80/baseharbor/pull/1714) stays linked for its merge witness.

## Accepted (2026-12-13)

- **Product PR & merge witness:** [PR #2006](https://github.com/mcpdev80/baseharbor/pull/2006) (`mcpdev80/card-0428-183-valkey-backend-verification` -> `develop`) passed independent Quality review (`APPROVE`, no findings) at exact head `412b8a71cfd6973317c78e3820d5946d6cb039bc` and merged normally on 2026-12-13T04:48:51Z with merge commit [`99fb1b15007d886d98b54c46b47b577106fa50df`](https://github.com/mcpdev80/baseharbor/commit/99fb1b15007d886d98b54c46b47b577106fa50df) (base `develop` `f964c536e6607e696529d74120b2a54cb221b830`).
- **Hosted CI & native gates at exact head `412b8a71cfd6973317c78e3820d5946d6cb039bc`:** [Run `49066775716`](https://github.com/mcpdev80/baseharbor/actions/runs/49066775716) completed `success`:
  - `PR Selected Checks` (`150933777895`): `success`
  - `PR · Affected Go packages` (`150930908450`, checked out PR merge candidate `5a5636b279e350d236cb4ce566a3c53c80204777`): executed `github.com/mcpdev80/baseharbor/internal/application` (`ok 2.002s`) and `github.com/mcpdev80/baseharbor/internal/metrics` (`ok 0.554s`)
  - `PR · Selected Runtime (atomic/docker/observability, docker, observability) / Executed docker · observability` (`150931244161`): `success`
  - `PR · Selected Runtime (atomic/podman/observability, podman, observability) / Executed podman · observability` (`150931244063`): `success`
  - `PR · Native · native/docker/perses-runtime-smoke` (`150930953539`): `success`
- **Executed regression & mutation tests:**
  - `internal/application`: `TestPersesValkeyDashboardRuntimeVerification`, `TestPersesValkeyDashboardRuntimeVerificationMutantPredicateRevertedIsolated`, `TestPersesValkeyDashboardRuntimeVerificationMutantAvailabilityForcedIsolated`, `TestValkeyMetricsEndpointsSharedValkeyRegistersNoUnreclaimableEndpoint`
  - `internal/metrics`: `TestPersesValkeyDashboardRuntimeCatalogIsUnavailableWithoutBinding`, `TestPersesValkeyDashboardRuntimeVerificationResolvesEveryState`, `TestPersesValkeyDashboardRuntimeCatalogUsesEmittedLabels`, `TestPersesValkeyDashboardDescriptorStaysUnsupported`, `TestPersesValkeyDashboardRuntimeVerificationMutantPredicateRevertedThroughResolver`, `TestPersesValkeyDashboardRuntimeVerificationMutantAvailabilityForcedThroughResolver`

