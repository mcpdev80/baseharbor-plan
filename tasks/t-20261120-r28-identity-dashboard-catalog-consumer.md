---
id: t-20261120-r28-identity-dashboard-catalog-consumer
card_number: 0428-181
card_short_title: identity catalog consumer
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
early: true
kanban_summary: ""
kanban_title: 0428-181 · identity catalog consumer
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1819", "mcpdev80/baseharbor#1820"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-20/codex-review-wave/1650-0428-078-r7.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle5-2026-11-24/w54-0428-181-export/0428-181-evidence.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/luna-wait-reconcile.md"]
active_pr: 1820
head_sha: abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97
kanban_acceptance: ["Continue only the existing content successor PR #1820 after a normal merge of current develop 567b072639f163c286646979d092f4fa5bd27777. Preserve the owner-authored workflow file and released worktree/handoff; do not fold in the disjoint 0428-271 broker candidate.", "After synchronization, inspect the exact resulting diff and current guard/test behavior, then run the ordinary required Hosted checks on that exact head. Every required check must succeed; the historical run 46183163003 is red and cannot qualify a new head.", "Obtain an independent review of the exact resulting head, then record its SHA, base SHA, changed files, review and required-check evidence here. No acceptance or merge is implied by this planning update."]
---

- [ ] t-20261120-r28-identity-dashboard-catalog-consumer · Identity dashboard catalog has zero production consumers (P4 of review 1650) #task #release/v0-4-28 #status/planned #view/ready #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1819](https://github.com/mcpdev80/baseharbor/pull/1819), [baseharbor#1820](https://github.com/mcpdev80/baseharbor/pull/1820)  
    **Ready to assign** · prerequisites accepted  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-20/codex-review-wave/1650-0428-078-r7.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle5-2026-11-24/w54-0428-181-export/0428-181-evidence.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/luna-wait-reconcile.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1819](https://github.com/mcpdev80/baseharbor/pull/1819), [baseharbor#1820](https://github.com/mcpdev80/baseharbor/pull/1820)  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-103 (funded from card t-20261117-hunt-signals-103, AGENTS 3.3.5 finding-to-card duty)

CODEX-REVIEW of PR #1650 (evidence/r28-welle4-2026-11-20/codex-review-wave/1650-0428-078-r7.md, P4) found that git grep at the candidate head shows no production call site for PersesIdentityDashboardAvailability / identityDashboardCatalog - every use is inside the new tests. The reviewer states plainly: a test-only golden is not a release proof. 0428-078 asked whether to widen her write-set into internal/capability/perses_selection.go or internal/application/perses_runtime.go; the coordinator refused both (perses_selection.go is closed by owner ruling, and #1684 is live in perses_runtime.go), and shrank her PR to the predicate-only write-set the owner already ruled.

## Acceptance

1. Wire the catalog into the Perses provision/export path that actually runs, so a dashboard is emitted only for a verified current signal.
2. Byte/hash-stability proof against the pinned Perses schema or a real export (not a hand-written fixture).
3. If the catalog stays unwired for this release: remove it from the tree in a follow-up commit, and record that decision here so no dead 500-line package ships.

## Boundaries

internal/metrics/** plus the one call site in internal/application/perses_runtime.go or internal/capability/perses_selection.go needed to attach it. SEQUENCING: wait until 0428-083 (#1684) is merged, because it writes the same file; if it is still open, this card stays blocked - owner ruling 2026-11-20.

## Premise corrected by the coordinator (2026-11-20, measured, status unchanged)

The card text says the catalog "exists but is unwired". Measured on develop `f5ce95afce1c` both files are ABSENT:

```
git cat-file -e refs/heads/tmp-dev3:internal/metrics/perses_identity_dashboards.go  -> FEHLT
git cat-file -e refs/heads/tmp-dev3:internal/metrics/perses_identity_witness.go      -> FEHLT
```

They are absent because the owner's 0428-078 takeover removed the zero-consumer catalog from PR #1650 (the witness stayed,
with its consumer at `cmd/baha/app_status_result.go:343`), and #1650 is not merged. Acceptance item 3 ("remove it from the
tree") is therefore already satisfied and is NOT the work. The work is item 1 in its full form: add the catalog AND its
consumer in one card, so the tree never again carries a dashboard file that nothing calls.

Declared dependency `t-20261114-r28-perses-datasources` (#1684): that PR is open and its lane is writing
`internal/application/perses_runtime.go` - the file this card's call-site work would also touch. Start here only after #1684
lands, or report the conflict instead of editing the same file twice (AGENTS 4.3).

Dep-free now (#1810 probe merged 951014e9; 0428-083 on develop). w54 dispatched: wire PersesDashboardCatalog/identity selection witness into production provision/export path in internal/application/perses_runtime.go + regression proving keycloak identity dashboard reaches Perses. Write-set CONSTRAINED to perses_runtime.go; MUST NOT edit internal/metrics/perses_dashboards* / app_status_result.go (#1650/w078 owns them) — post QUESTION if needed there. This is the Option-A full-delivery consumer #1650 depends on. no merge; no Codex.

Design decision made (contract silent on export target): Option 1 — provisioning/dashboards/ under providers/management-ui/perses (mirrors globaldatasource/), registered via config.yaml file provider so Perses LOADS them; gated by #1810 PersesBackendAnswersStatusNow + identity witness. Option 2 rejected (Owner Option-A = real delivery, not status-only). Write-set constrained vs #1650/w078. Documented in evidence for Owner/CODEX review. exact-head Hosted; no merge; no Codex.

Owner keeps PR open; coordinator books accepted/closed only on owner exact-diff accept+merge. Target-bound ruling is the linchpin for #1819 + #1818.

TARGET-BOUND RESOLVED (owner question ruled target-bound, secure-by-design; matches coordinator recommendation). Head 69f76b94: exact canonical Keycloak source selector + documented http_server_requests_seconds_count, REAL production eligibility path + fail-closed witness regression (replaces :353 unqualified query + direct-projection bypass). Next: lane marks PR ready -> full hosted checks. Once green -> Owner exact-diff accept+merge #1819 (producer), THEN #1818 (consumer) dependency satisfied. No merge (frost).

Exact JSON entries are in run 45320885286 Trusted Plan log (the error prints them). Owner: file a #1817-style catalog PR; then w54 rebases + reruns.

Rebased onto develop 90086a1f9, head ff261fce9 terminal-green (18 PASS/0 FAIL), MERGEABLE. Handed to CODEX-REVIEW+MERGE. target-bound producer; keycloak-identity NOT in observability catalog.

CODEX-REVIEW verdict CHANGES REQUESTED (not merged, develop 90086a1f9). RC1: producer-path fail-closed regression (unqualified identity witness -> no keycloak-identity.json, via persesDashboardProvisionForLifecycle). RC2: byte/hash stability proof vs pinned Perses schema / real export in CI. Correction round on w54.

RC1+RC2 correction landed: head 92ce49501 terminal-green (18 PASS/0 FAIL) on base develop 05ef48536. Re-handed to CODEX-REVIEW+MERGE (verify producer-path fail-closed regression + byte/hash stability proof).

CODEX re-review: RC1+RC2 fixes correct (run 45375290795) but head 92ce49501 behind develop 05ef48536 (#1821 merged). w54 rebase-onto-05ef48536 + rerun + link RC2 run/hash on card.

## Current PR state — 2026-11-30

GitHub confirms [#1819](https://github.com/mcpdev80/baseharbor/pull/1819) CLOSED without merge at head `b3c5055ad2566b639c2b0d4f4c2848b045221ebf` on 2026-11-27. The historical wait text referring to an open, behind head is no longer actionable. Compare its implementation and card acceptance against current develop and related open Perses work, including #1855 and #1818, before choosing a successor or declaring completion; overlap has not yet been established. No acceptance, duplicate dispatch or change to those PRs is implied.

## Content-successor review — 2026-11-30

Independent read-only comparison identifies open [#1820](https://github.com/mcpdev80/baseharbor/pull/1820) head `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97` as the explicit content successor of closed #1819 head `b3c5055ad2566b639c2b0d4f4c2848b045221ebf`: the closure comment records four identical changed file blobs. Despite its broker title, its actual diff contains the Perses consumer, lifecycle hook, tests and workflow. Current develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` does not contain that provisioner. #1818 and #1855 do not themselves provide the consumer. Before acceptance, reconcile #1820 with current develop and verify target-scoped authorization against the #1855 witness, relevant tests, independent review and exact required CI. Run [46183163003](https://github.com/mcpdev80/baseharbor/actions/runs/46183163003) failed on the historical head. The related broker task 0428-271 remains separately open; the current #1820 content does not establish its implementation. No owner/status change or product mutation is implied.


## Queue disposition — 2026-12-02

The recorded dependency on 0428-271 was a stale ownership assumption: PR #1820 is the content successor for this card, while 0428-271's preserved local candidate has a disjoint source-file set. The previous Codeman claim `7ff307e2-1f64-4716-895c-c8ad1ca9ef12` is released; its preserved worktree is `/home/marcel/dev/baseharbor-ecosystem/workers/worktrees/vn-7ff307e2-1f64-4716-895c-c8ad1ca9ef12` on branch `vn/7ff307e2-1f64-4716-895c-c8ad1ca9ef12`, with handoff retained. This card is Ready to continue the existing #1820 candidate after a normal current-develop merge and exact qualification. Do not edit the owner-authored workflow file or discard the released worktree.

## Preserved dependency record

PR #1820 is the content successor for this card. Its workflow change is owner-authored; the separate local 0428-271 broker candidates touch disjoint product files. Keep those candidate histories separate and do not infer acceptance of either card from the shared PR title.

## Current exact-head reconciliation — 2026-12-03

Fresh GitHub inspection confirms #1820 is OPEN at head `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97`, based on `6944e8761af6f07b801f55e39bb9a5409226c10b`; it is marked BEHIND but GitHub reports it mergeable. It is 19 commits ahead / 50 behind current develop `567b072639f163c286646979d092f4fa5bd27777` (merge base `6944e8761af6f07b801f55e39bb9a5409226c10b`). The actual four-file diff is `.github/workflows/pre-release-runtime-suite.yml`, `internal/application/runtime_postgres.go`, `internal/metrics/perses_dashboard_provision.go` and its test. This is the Perses content successor for this card even though the PR title/body says “fix for 0428-271”; the changed files do not implement 0428-271's broker-readiness contract. Do not assign #1820 to 0428-271 or add a dependency between the cards.

Latest recorded exact-head run [46183163003](https://github.com/mcpdev80/baseharbor/actions/runs/46183163003) completed FAILURE. Trusted Plan, PR Selected Checks prerequisites, source-format, runner, candidate and Go-unit checks passed, but selected Docker and Podman runtime checks failed for connectivity, full-destroy, policy and reconciliation; PR Selected Checks consequently failed. These results belong only to the recorded head/base and do not qualify any synchronized candidate. GitHub has no independent review decision for the current PR head. Normal current-develop synchronization must preserve the owner-authored workflow change; after it, inspect the exact diff and guard/test behavior, run required Hosted checks on the resulting head, and obtain an independent exact-head review. Keep the released 7ff Codeman worktree and handoff intact. No product repository was changed by this reconciliation.
