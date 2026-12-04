---
id: t-20261109-r27-target-policy-presets
card_number: "0427-186"
card_short_title: "Editable Target policy presets"
type: feature
areas: [remote, deployment]
release: v0.4.28
version: ""
parent: v0.4.28
owner: m186-policy-presets (0427-186 lane)
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: "0427-186 · Editable Target policy presets"
priority: high
depends_on: [t-20261017-release-0-4-27-updates, t-20261018-r27-connection-client]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1588]
sources: []
blocker: ""
wait_reason: ""
resolution: "dropped"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1588", "https://github.com/mcpdev80/baseharbor/pull/1588#issuecomment-7069156506", "https://github.com/mcpdev80/baseharbor/commit/28842990d8fe86cc9090b1867c6b503b57adccdc"]
early: true
---
## Owner disposition — 2026-11-21

Eigentümer-Disposition 2026-11-21: Umfang vertagt aus v0.4.28, PR #1588 geschlossen ohne Zusammenführung (Kopf 28842990d8fe86cc9090b1867c6b503b57adccdc bleibt auf lane/0427-186-target-policy-presets erhalten). Begründung: die vier Überprüfungsergebnisse (Anwendungspfad ruft EvaluateDeploymentAdmission(policy, nil) vor dem beweisbaren Artefakt-Abgleich auf, fehlender Kandidaten-Verifizierer für Ziel-Zweig/Remote/Image-Digest-Fakten, fehlender Nachweis-Grenzbereich, fehlende Artefakt-Bestätigungs-Kette) sind im sieben-Dateien-Schnitt nicht reparierbar und erfordern ein eigenes Quellzufluss- und Artefakt-Nachweisedesign. Nichts aus dieser Karte ist angenommen; die Funktion bleibt unimplementiert.

PR #1588 is verified CLOSED without merge at the exact preserved head above. The planning schema requires `resolution` to be one of `accepted`, `superseded` or `dropped`; therefore the canonical value is `dropped`, while the complete Owner disposition is recorded above verbatim.


- [x] t-20261109-r27-target-policy-presets · Target: editable best-practice deployment policy presets #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/deployment #area/remote #kind/feature
    <!-- generated:card -->
    **Owner:** m186-policy-presets (0427-186 lane) · **Priority:** high  
    **PR:** [baseharbor#1588](https://github.com/mcpdev80/baseharbor/pull/1588)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1588), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1588#issuecomment-7069156506), [proof 3](https://github.com/mcpdev80/baseharbor/commit/28842990d8fe86cc9090b1867c6b503b57adccdc)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261017-release-0-4-27-updates](t-20261017-release-0-4-27-updates.md), [t-20261018-r27-connection-client](t-20261018-r27-connection-client.md)  
**Owner:** m186-policy-presets (0427-186 lane)  
**Priority:** high  
**PRs:** [baseharbor#1588](https://github.com/mcpdev80/baseharbor/pull/1588)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Implement the Owner-approved [target-preset decision](../decisions/2026-11-09-r27-local-delta-delivery-and-target-presets.md) for developer/test/staging/production/custom. Presets are **editable starting values**, not imposed global bans; existing Targets remain backward compatible.

## Verified 2026-11-09

- PR [#1514](https://github.com/mcpdev80/baseharbor/pull/1514) is **OPEN**, not merged, and currently **dirty** against develop; the PR describes itself explicitly as a foundation, not feature acceptance.
- Current slice adds policy defaults, CLI target-create overrides and guided Target wizard editing. These require rebasing and fresh full qualifying CI.
- Still missing: authoritative Core-side policy enforcement at ingress for CLI/API/MCP using verified provenance, operator-authorized editing of existing Target rules, and true negative forged-metadata/dirty-source cases.
- Do not mark accepted on unit tests, PR presence, or client-supplied branch/dirty assertions.

## Acceptance

- Presets editable in wizard and CLI with consistent persisted Target rules; unconfigured legacy Targets unaffected.
- Core evaluates real verified source identity/branch/dirty provenance at authorized candidate ingress and refuses forged evidence.
- Operator can edit an existing Target policy without bypassing authorization.
- Exact-head targeted CI, relevant security negatives, and end-to-end acceptance documented before merging and closing.
- Delta/OCI transfer is tracked separately on 0427-187; no release or tag authorized.

## Integration status — 2026-11-09

- [PR #1514](https://github.com/mcpdev80/baseharbor/pull/1514) merged as bounded **foundation** into `develop` at `96ee6a9520e9a32c7193e09d113db67945bf81c9`, after [exact-head PR CI #42707150233](https://github.com/mcpdev80/baseharbor/actions/runs/42707150233) passed at `58963750f5976abbb9e50ac62ffa6a90e238892e`.
- Presets, CLI/Wizard overrides, local protected Target policy edit and fail-closed evaluator are integrated. **Do not equate code merge with complete feature acceptance**: Core-authoritative construction of trusted candidate source provenance, remote operator edit and fully functional protected remote apply are not established by this PR. The evaluator currently refuses restrictive policies when verified evidence is unavailable.
- Historical state recorded 2026-11-09 (superseded by the later Owner disposition dated 2026-11-21 and recorded in commit [`3178a7c301a0897cafee584779dc25cb9417efa0`](https://github.com/mcpdev80/baseharbor-plan/commit/3178a7c301a0897cafee584779dc25cb9417efa0)): Card **0427-186 stayed active** until the remaining Core-side source-proof and remote policy pathways were implemented and verified; 0427-187 was then planned separately. No release/tag.

## Owner closure — 2026-11-13

Owner closure: accepted 2026-11-13. The merged preset foundation and its CI are accepted for this release card. Core-authoritative provenance verification and remote editing of existing policies remain future scope; they are explicitly not claimed as implemented by this closure.

## Reopened after full v0.4.27 audit — 2026-11-13

Historical state recorded 2026-11-13 (superseded by the later Owner disposition dated 2026-11-21 and recorded in commit [`3178a7c301a0897cafee584779dc25cb9417efa0`](https://github.com/mcpdev80/baseharbor-plan/commit/3178a7c301a0897cafee584779dc25cb9417efa0)): merged PR #1514 was documented as a foundation only. Core-verified source provenance and remote editing of existing Target policy were still missing from the accepted task notes and were then part of the Maintainer-selected v0.4.27 release scope. The recorded disposition below later deferred this remaining scope; it did not upgrade the #1514 foundation into full feature acceptance.

## Explicit scope transfer to v0.4.28 — 2026-11-13

Deferred remaining target-policy work: accepted PR #1514 foundation remains in 0.4.27; unverified Core provenance and remote target policy editing must not be claimed complete until 0.4.28 acceptance.

Preserve original card ID/number, prior PR and test history. This is a release-scope move, not acceptance or implementation completion. The Coordinator must inspect current merged Core code, first-party provider contracts, real selected CI, and the existing task before dispatch; Codex independently reviews/merges. Release v0.4.27 cannot claim the deferred feature as complete.


## Review findings — 2026-11-21

Historical review and lane state before the later Owner disposition (dated 2026-11-21 20:58:18Z, recorded in commit [`3178a7c301a0897cafee584779dc25cb9417efa0`](https://github.com/mcpdev80/baseharbor-plan/commit/3178a7c301a0897cafee584779dc25cb9417efa0) on 2026-11-22; superseded below): the exact run was green, but the current candidate was not accepted. Its provenance helper asserted branch, clean-tree, commit, remote and approval facts without verifying them, did not bind the current candidate at the final mutation boundary, and treated a non-empty OCI digest as verified. See [security review evidence](../evidence/closeouts/0427-186-security-review-r1.md). The card was active for a fail-closed correction; the current head was not to be merged.

Historical lane status before that Owner disposition: active -> blocked due to dead owner lane and cross-world security blocker; assignment to Owner in a dedicated worktree was requested, with no lane or second worker.

Historical closure note before that Owner disposition: after the Owner's merge-free PR close, the card was recorded as blocked (not closed, not accepted), with no worker assigned and no Codeman seat used.

## Superseding Owner disposition — 2026-11-21 (recorded 2026-11-22)

The later Owner decision deferred 0427-186 from v0.4.28 and closed PR #1588 without merge at preserved head `28842990d8fe86cc9090b1867c6b503b57adccdc`. The four recorded security/design blockers above were not repaired in that seven-file candidate; the Owner deferred the remaining source-ingress and artifact-verification design to separate future scope. Nothing in 0427-186 was accepted as delivered. The canonical Plan disposition is `resolution: dropped` and status `closed`; this records the Owner's scope decision, not a claim that the outstanding feature was implemented.

The already-merged PR #1514 remains only the bounded preset foundation described above. Its CI and foundation are retained; Core-authoritative provenance verification, remote editing and protected remote apply are not claimed complete. The Owner's 2026-11-14 acceptance of 0427-187 remains an independent historical acceptance, issued while 0427-186 was still open; that acceptance does not upgrade 0427-186 or the #1514 foundation.
