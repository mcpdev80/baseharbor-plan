---
id: t-20261017-release-0-4-28-1-updates
type: maintenance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: updates
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-28-1-updates · v0.4.28.1 · Release start: reconcile applicable dependency updates #task #release/v0-4-28-1 #status/planned #view/waiting #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-28-1-cleanup](t-20261017-release-0-4-28-1-cleanup.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-cleanup](t-20261017-release-0-4-28-1-cleanup.md)  
**Required by:** [t-20261017-release-0-4-28-1-prepare](t-20261017-release-0-4-28-1-prepare.md), [t-20261215-bughunt-0428-ancestor-manifest-init-hijack](t-20261215-bughunt-0428-ancestor-manifest-init-hijack.md), [t-20261215-bughunt-0428-app-setup-new-error-paths](t-20261215-bughunt-0428-app-setup-new-error-paths.md), [t-20261215-bughunt-0428-devcontainer-source-selection](t-20261215-bughunt-0428-devcontainer-source-selection.md), [t-20261215-bughunt-0428-env-show-always-json](t-20261215-bughunt-0428-env-show-always-json.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md), [t-20261215-bughunt-0428-inspect-ambiguity-no-selection-path](t-20261215-bughunt-0428-inspect-ambiguity-no-selection-path.md), [t-20261215-bughunt-0428-inspect-env-port-wrong](t-20261215-bughunt-0428-inspect-env-port-wrong.md), [t-20261215-bughunt-0428-inspect-walk-permission-denial](t-20261215-bughunt-0428-inspect-walk-permission-denial.md), [t-20261215-bughunt-0428-inspect-yaml-error-raw](t-20261215-bughunt-0428-inspect-yaml-error-raw.md), [t-20261215-bughunt-0428-no-input-exit-code-flip](t-20261215-bughunt-0428-no-input-exit-code-flip.md), [t-20261215-bughunt-0428-podman-host-docker-default](t-20261215-bughunt-0428-podman-host-docker-default.md), [t-20261216-bughunt-04281-app-up-bare-auth-error](t-20261216-bughunt-04281-app-up-bare-auth-error.md), [t-20261216-bughunt-04281-keycloak-native-tls-umask](t-20261216-bughunt-04281-keycloak-native-tls-umask.md), [t-20261216-bughunt-04281-local-tenant-owner-membership](t-20261216-bughunt-04281-local-tenant-owner-membership.md), [t-20261216-bughunt-04281-openbao-probe-timeout-podman](t-20261216-bughunt-04281-openbao-probe-timeout-podman.md), [t-20261216-bughunt-04281-stamped-build-runtime-image-tag](t-20261216-bughunt-04281-stamped-build-runtime-image-tag.md), [t-20261216-hotfix-ci-operatorauth-mixed-runtime-coverage](t-20261216-hotfix-ci-operatorauth-mixed-runtime-coverage.md), [t-20261216-hotfix-demo-reference-docs](t-20261216-hotfix-demo-reference-docs.md), [t-20261216-hotfix-release-metadata-ci-routing](t-20261216-hotfix-release-metadata-ci-routing.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Complete dependency intake before feature development.

## Scope and acceptance

- Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in the active BaseHarbor and Demo product repositories; include this plan repository when applicable.
- Process and integrate all applicable pending updates first through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land is an explicit blocker until fixed or the Maintainer explicitly decides its documented exclusion; remaining unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Inventory pending updates but only integrate a dependency correction essential to this hotfix. Record explicit Maintainer disposition of unrelated updates; do not silently broaden scope.

- 2026-12-16: The hosted full Demo reference journey failed at the initial Core readiness assertion on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49686628187) and [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49686627812), using Demo `1dbe4f036a9fa15d9d67ae4c4b80aff75f450fa4`. A separate native Docker reproduction on Core `279899d795ec4b9ed6393deb8ac92010f70ff0b4` returned exit zero with `ready: true` in JSON and a human line starting with `Local Core`. The Demo script expected the first line to start with `READY`. The full journey and all atomic groups still require an exact candidate rerun.

- 2026-12-16: Demo readiness repair [Demo #200](https://github.com/mcpdev80/baseharbor-demo/pull/200) passed its selected PR checks and merged to Demo develop at `73ad7e99ae51b47d637f893ba7b8948dc3de24d0`. Early full-inventory batch [49691260186](https://github.com/mcpdev80/baseharbor/actions/runs/49691260186) passed initial static gates and both native guided gates. The targeted full reference journeys against the merged Demo started on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49693520540) and [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49693520994). The final exact frozen Core/Demo pair and release authorization remain pending.
