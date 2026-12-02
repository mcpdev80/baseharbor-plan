---
id: t-20261202-hunt42-keycloak-timeout-semantics-audit
card_number: "0428-406"
card_short_title: "Keycloak timeout audit"
type: review
areas: [identity, runtime]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Resolve H-V42's reported mismatch between the four-minute Keycloak endpoint readiness bound and a 30-second client-secret…"
kanban_title: 0428-406 · Keycloak timeout audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/identityprovider/keycloak_driver.go#L680-L740
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-406-keycloak-timeout-semantics-audit.md
---

## Goal

Resolve H-V42's reported mismatch between the four-minute Keycloak endpoint readiness bound and a 30-second client-secret propagation bound, and determine whether those bounds govern the same operation in current code.

- [x] t-20261202-hunt42-keycloak-timeout-semantics-audit · 0428 hunt H-V42: resolve Keycloak readiness/secret timeout semantics #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/identity #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/identityprovider/keycloak_driver.go#L680-L740), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-406-keycloak-timeout-semantics-audit.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO disposition)  
**Priority:** low  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Scope

- Execution: read-only.
- Inspect the current Keycloak driver, callers, secret propagation path, and focused existing tests at current develop; search for the reported timeout symbol and any replacement/inline bound.
- Trace endpoint readiness and client-secret propagation as separate or shared phases, their context ancestry, actual maximum wait, and surfaced timeout outcome.
- Recommend one bounded follow-up with exact source/tests only if a current defect is demonstrated; otherwise document why the reported pair is stale or semantically distinct.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and identify whether `keycloakClientSecretPropagationTimeout` exists; if absent, identify the current propagation bound or caller behavior.
- Explain whether the four-minute readiness timeout and secret propagation wait cover the same operation and how caller cancellation reaches each.
- Save the report at `evidence/2026-12-02/0428-406-keycloak-timeout-semantics-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, phase/context trace, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

H-V42 finding F4 cited `identityEndpointReadyTimeout=4m` and `keycloakClientSecretPropagationTimeout=30s` in `internal/identityprovider/keycloak_driver.go`. Current develop retains the former but the named 30-second constant is not found; this card determines whether propagation moved, was removed, or was bounded elsewhere.


## Luna-Disposition — 2026-12-02

Die Diagnose ist angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Die H-V42-30s-Voraussetzung ist veraltet: der 30-s-Secret-Propagation-Timeout ist weiterhin vorhanden und begrenzt eine spätere, getrennte Phase vom 4-minütigen Endpoint-Readiness-Check. Beide leiten sich vom Caller-Context ab. Quelle: `evidence/2026-12-02/0428-406-keycloak-timeout-semantics-audit.md`.


## Luna-Disposition — 2026-12-02

Die Diagnose ist angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Die H-V42-30-s-Voraussetzung ist veraltet: der 30-s-Secret-Propagation-Timeout ist weiterhin vorhanden und begrenzt eine spätere, getrennte Phase vom 4-minütigen Endpoint-Readiness-Check. Beide leiten sich vom Caller-Context ab. Quelle: `evidence/2026-12-02/0428-406-keycloak-timeout-semantics-audit.md`.
