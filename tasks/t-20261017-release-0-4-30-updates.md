---
id: t-20261017-release-0-4-30-updates
card_number: "0430-005"
card_short_title: "integrate Renovate updates"
type: maintenance
areas: [release]
release: v0.4.30
version: v0.4.30
release_stage: updates
parent: v0.4.30
owner: ""
kanban_lane: planned
kanban_summary: Complete dependency intake before feature development.
kanban_status: planned
kanban_title: "0430-005 · integrate Renovate updates"
priority: high
depends_on: [t-20261017-release-0-4-30-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo, mcpdev80/baseharbor-console, mcpdev80/baseharbor-node-connector]
prs: ["mcpdev80/baseharbor#2248"]
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/issues/889", "https://github.com/mcpdev80/baseharbor/actions/runs/52050356782/job/160939707095"]
---

- [ ] t-20261017-release-0-4-30-updates · v0.4.30 · Release start: integrate Renovate updates before feature work #task #release/v0-4-30 #status/planned #view/waiting #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2248](https://github.com/mcpdev80/baseharbor/pull/2248)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-30-cleanup](t-20261017-release-0-4-30-cleanup.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/issues/889), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52050356782/job/160939707095)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.30](../releases/v0.4.30.md) (v0.4.30)  
**Depends on:** [t-20261017-release-0-4-30-cleanup](t-20261017-release-0-4-30-cleanup.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-connector-stream-bounds](t-20261224-r30-connector-stream-bounds.md), [t-20261224-r30-control-plane-api-resource-bounds](t-20261224-r30-control-plane-api-resource-bounds.md), [t-20261224-r30-keycloak-login-abuse](t-20261224-r30-keycloak-login-abuse.md), [t-20261224-r30-keycloak-native-tls](t-20261224-r30-keycloak-native-tls.md), [t-20261224-r30-loki-access-protection](t-20261224-r30-loki-access-protection.md), [t-20261224-r30-management-openbao-single-tls](t-20261224-r30-management-openbao-single-tls.md), [t-20261224-r30-management-postgres-single-tls](t-20261224-r30-management-postgres-single-tls.md), [t-20261224-r30-native-tls-rule](t-20261224-r30-native-tls-rule.md), [t-20261224-r30-otlp-native-tls](t-20261224-r30-otlp-native-tls.md), [t-20261224-r30-prometheus-native-tls](t-20261224-r30-prometheus-native-tls.md), [t-20261224-r30-rabbitmq-native-tls](t-20261224-r30-rabbitmq-native-tls.md), [t-20261224-r30-service-http-bounds](t-20261224-r30-service-http-bounds.md), [t-20261224-r30-surface-threat-owner-matrix](t-20261224-r30-surface-threat-owner-matrix.md), [t-20261224-r30-target-gateway-abuse-trust](t-20261224-r30-target-gateway-abuse-trust.md), [t-20261224-r30-target-gateway-boundary](t-20261224-r30-target-gateway-boundary.md), [t-20261224-r30-tempo-access-protection](t-20261224-r30-tempo-access-protection.md), [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md), [t-20261224-r30-valkey-shared-native-tls](t-20261224-r30-valkey-shared-native-tls.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2248](https://github.com/mcpdev80/baseharbor/pull/2248)  
**Source:** 
<!-- /generated:links -->

## Goal

Complete dependency intake before feature development.

## Scope and acceptance

- Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in all four product repositories; include this plan repository when applicable.
- Process and integrate all applicable pending updates first through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land is an explicit blocker until fixed or the Maintainer explicitly decides its documented exclusion; remaining unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Initial inventory found one open grouped dependency PR, Core #2248. Its last protected Trusted Plan failed on five unmapped provider paths, and its required aggregate is red. Local merge simulation against the proposed release baseline found no source conflict. Review exact Go/module, image, workflow/toolchain changes and source routing once the Develop baseline is accepted, then run the ordinary affected checks. No open update PRs were present in Demo, archived Console, archived Node Connector, or Plan at the initial inventory. Core's dashboard has an optional automated configuration migration notice and package inventory, alongside the grouped PR. Intake remains open. [Core dashboard](https://github.com/mcpdev80/baseharbor/issues/889) · [Grouped dependency PR](https://github.com/mcpdev80/baseharbor/pull/2248) · [Trusted plan result](https://github.com/mcpdev80/baseharbor/actions/runs/52050356782/job/160939707095)
