---
id: t-20261017-release-0-4-29-updates
card_number: "0429-014"
card_short_title: "integrate Renovate updates"
type: maintenance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: updates
parent: v0.4.29
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Complete dependency intake before feature development.
kanban_status: closed
kanban_title: "0429-014 · integrate Renovate updates"
priority: high
depends_on: [core-884, t-20261017-release-0-4-29-cleanup, t-20261224-caddy-image-pin, t-20261224-docs-dependencies-update, t-20261224-github-actions-sha-pin, t-20261224-go-modules-minor-update, t-20261224-go-toolchain-127, t-20261224-keycloak-image-pin, t-20261224-observability-image-pins, t-20261224-r29-core-shared-network-native-fixture, t-20261224-r29-coreless-secrets-materialization, t-20261224-r29-demo-current-core-compatibility, t-20261224-r29-docker-native-doctor-contract, t-20261224-r29-full-observability-current-consent-fixture, t-20261224-r29-installation-destroy-native-fixture, t-20261224-r29-mcp-native-fixture-isolation, t-20261224-r29-native-candidate-image-receipt, t-20261224-r29-native-core-stop-operator-fixture, t-20261224-r29-native-full-reset-empty-fixture, t-20261224-r29-native-restart-failure-cleanup, t-20261224-r29-openbao-backup-delete-diagnostics, t-20261224-r29-podman-backend-workload-start, t-20261224-r29-podman-loki-alloy-provision, t-20261224-r29-podman-multi-capability-observation, t-20261224-r29-podman-openbao-ha-recovery, t-20261224-r29-podman-prometheus-fixture-storage, t-20261224-r29-podman-renovate-valkey-ref, t-20261224-r29-shared-http-gateway-nonroot, t-20261224-renovate-json-ecosystem-split, t-20261224-seaweedfs-image-pin, t-20261225-r29-scoped-runtime-destroy-inventory, t-20261225-r29-trusted-atomic-native-family, t-20261225-r29-trusted-consent-lifecycle, t-20261226-r29-repository-probe-image-refs, t-20261226-r29-trusted-compose-resource-family]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor-plan/commit/4025d239110267fa148e18ddf4106936f8586707", "https://github.com/mcpdev80/baseharbor/commit/c10187052dc88f6b3268ceba457980a353cbe758", "https://github.com/mcpdev80/baseharbor-demo/commit/057413ecc6d560842620163119fcfec56c24449c", "https://github.com/mcpdev80/baseharbor/pull/2248", "https://github.com/mcpdev80/baseharbor/pull/2262", "https://github.com/mcpdev80/baseharbor/actions/runs/52014989553/job/160836180503", "https://github.com/mcpdev80/baseharbor/commit/447112324800761889621928272524590e9aaac2", "https://github.com/mcpdev80/baseharbor/pull/2267", "https://github.com/mcpdev80/baseharbor-demo/pull/223", "https://github.com/mcpdev80/baseharbor/actions/runs/52054652598/job/160962518876", "https://github.com/mcpdev80/baseharbor/commit/c0c2c2eb96c018d8443d4015d6f84da279b13339", "https://github.com/mcpdev80/baseharbor/pull/2272", "https://github.com/mcpdev80/baseharbor/actions/runs/52062922563/job/160989129395", "https://github.com/mcpdev80/baseharbor/commit/06903ecd36d387f235d900b77b842c5cc68edb3b", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/52070377860/job/161003599835", "https://github.com/mcpdev80/baseharbor/pull/2273", "https://github.com/mcpdev80/baseharbor/actions/runs/52071510102/job/161007423968"]
---

- [x] t-20261017-release-0-4-29-updates · v0.4.29 · Release start: integrate Renovate updates before candidate preparation #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/commit/4025d239110267fa148e18ddf4106936f8586707), [proof 2](https://github.com/mcpdev80/baseharbor/commit/c10187052dc88f6b3268ceba457980a353cbe758), [proof 3](https://github.com/mcpdev80/baseharbor-demo/commit/057413ecc6d560842620163119fcfec56c24449c), [proof 4](https://github.com/mcpdev80/baseharbor/pull/2248), [proof 5](https://github.com/mcpdev80/baseharbor/pull/2262), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/52014989553/job/160836180503), [proof 7](https://github.com/mcpdev80/baseharbor/commit/447112324800761889621928272524590e9aaac2), [proof 8](https://github.com/mcpdev80/baseharbor/pull/2267), [proof 9](https://github.com/mcpdev80/baseharbor-demo/pull/223), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/52054652598/job/160962518876), [proof 11](https://github.com/mcpdev80/baseharbor/commit/c0c2c2eb96c018d8443d4015d6f84da279b13339), [proof 12](https://github.com/mcpdev80/baseharbor/pull/2272), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/52062922563/job/160989129395), [proof 14](https://github.com/mcpdev80/baseharbor/commit/06903ecd36d387f235d900b77b842c5cc68edb3b), [proof 15](https://github.com/mcpdev80/baseharbor-demo/actions/runs/52070377860/job/161003599835), [proof 16](https://github.com/mcpdev80/baseharbor/pull/2273), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/52071510102/job/161007423968)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [core-884](core-884-tests-macos-runtime-real-mac.md), [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md), [t-20261224-caddy-image-pin](t-20261224-caddy-image-pin.md), [t-20261224-docs-dependencies-update](t-20261224-docs-dependencies-update.md), [t-20261224-github-actions-sha-pin](t-20261224-github-actions-sha-pin.md), [t-20261224-go-modules-minor-update](t-20261224-go-modules-minor-update.md), [t-20261224-go-toolchain-127](t-20261224-go-toolchain-127.md), [t-20261224-keycloak-image-pin](t-20261224-keycloak-image-pin.md), [t-20261224-observability-image-pins](t-20261224-observability-image-pins.md), [t-20261224-r29-core-shared-network-native-fixture](t-20261224-r29-core-shared-network-native-fixture.md), [t-20261224-r29-coreless-secrets-materialization](t-20261224-r29-coreless-secrets-materialization.md), [t-20261224-r29-demo-current-core-compatibility](t-20261224-r29-demo-current-core-compatibility.md), [t-20261224-r29-docker-native-doctor-contract](t-20261224-r29-docker-native-doctor-contract.md), [t-20261224-r29-full-observability-current-consent-fixture](t-20261224-r29-full-observability-current-consent-fixture.md), [t-20261224-r29-installation-destroy-native-fixture](t-20261224-r29-installation-destroy-native-fixture.md), [t-20261224-r29-mcp-native-fixture-isolation](t-20261224-r29-mcp-native-fixture-isolation.md), [t-20261224-r29-native-candidate-image-receipt](t-20261224-r29-native-candidate-image-receipt.md), [t-20261224-r29-native-core-stop-operator-fixture](t-20261224-r29-native-core-stop-operator-fixture.md), [t-20261224-r29-native-full-reset-empty-fixture](t-20261224-r29-native-full-reset-empty-fixture.md), [t-20261224-r29-native-restart-failure-cleanup](t-20261224-r29-native-restart-failure-cleanup.md), [t-20261224-r29-openbao-backup-delete-diagnostics](t-20261224-r29-openbao-backup-delete-diagnostics.md), [t-20261224-r29-podman-backend-workload-start](t-20261224-r29-podman-backend-workload-start.md), [t-20261224-r29-podman-loki-alloy-provision](t-20261224-r29-podman-loki-alloy-provision.md), [t-20261224-r29-podman-multi-capability-observation](t-20261224-r29-podman-multi-capability-observation.md), [t-20261224-r29-podman-openbao-ha-recovery](t-20261224-r29-podman-openbao-ha-recovery.md), [t-20261224-r29-podman-prometheus-fixture-storage](t-20261224-r29-podman-prometheus-fixture-storage.md), [t-20261224-r29-podman-renovate-valkey-ref](t-20261224-r29-podman-renovate-valkey-ref.md), [t-20261224-r29-shared-http-gateway-nonroot](t-20261224-r29-shared-http-gateway-nonroot.md), [t-20261224-renovate-json-ecosystem-split](t-20261224-renovate-json-ecosystem-split.md), [t-20261224-seaweedfs-image-pin](t-20261224-seaweedfs-image-pin.md), [t-20261225-r29-scoped-runtime-destroy-inventory](t-20261225-r29-scoped-runtime-destroy-inventory.md), [t-20261225-r29-trusted-atomic-native-family](t-20261225-r29-trusted-atomic-native-family.md), [t-20261225-r29-trusted-consent-lifecycle](t-20261225-r29-trusted-consent-lifecycle.md), [t-20261226-r29-repository-probe-image-refs](t-20261226-r29-repository-probe-image-refs.md), [t-20261226-r29-trusted-compose-resource-family](t-20261226-r29-trusted-compose-resource-family.md)  
**Required by:** [t-20261017-release-0-4-29-prepare](t-20261017-release-0-4-29-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Complete dependency intake before feature development.

## Scope and acceptance

- Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in the active BaseHarbor and Demo repositories; include this plan repository when applicable.
- Process and integrate all applicable pending updates before Prepare through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land blocks Prepare until fixed or deliberately excluded by the Maintainer. It blocks individual development only where there is a concrete technical dependency. Unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

### Frozen exit scope

Apply the [v0.4.29 scope freeze and release exit decision](../releases/v0.4.29.md#scope-freeze-and-release-exit-decision). Complete every already required corrective card through 0429-070, including the 070 reproducible scoped Podman cleanup defect, and resolve or explicitly exclude applicable existing Renovate items using their actual evidence. No new feature, unrelated cleanup/refactor or ordinary post-freeze dependency update is admitted. Forward non-blocking discoveries to inactive v0.4.30 or later; only a documented, reproducible genuine blocker to the current supported contract or required qualification may extend this release's prerequisite chain. Do not waive unresolved release-critical defects or infer acceptance from green unrelated checks. Keep the existing dependencies and independent active work.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Record the exact affected card and dependency when an update prevents development. Independent increments remain available; the release baseline must still be reviewed before Prepare. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Accepted on 2026-12-26. Every required intake and corrective card in the frozen scope is accepted, including the final Demo/Core compatibility card. The accepted protected Core Develop integration is `c10187052dc88f6b3268ceba457980a353cbe758` and the accepted Demo Develop merge is `057413ecc6d560842620163119fcfec56c24449c`. Both affected managed-owner native journeys recorded terminal cleanup, with the individual gate provenance on the compatibility card. The only open grouped dependency update is the explicitly deferred Core #2248 below. Prepare may now assemble and freeze the exact release candidate.

### Scoped release dependency intake

The nine approved product increments 0429-041 through 0429-049 must each have accepted product evidence before this coordination phase can be accepted. Publishing task definitions is not completed product intake. Go toolchain qualification 0429-045 follows Actions and Go module updates 0429-043/044; other cards can run independently within their exact scopes. Do not create a dependency from child product cards back to 0429-014. The existing final candidate preparation remains gated on this phase. Unapproved major, control-plane, Perses, OpenBao and catalog-only helper changes remain excluded unless separately decided.


### Native runtime bug-hunt acceptance

The observed native Docker and Podman findings at exact development SHA `ac352038a16ea44dbdca061f147801ffcc60d9f3` are mandatory v0.4.29 readiness corrections, not extra Renovate intake or an authorization to release. Cards 0429-050 through 0429-054 (including exact Demo source-pair compatibility) must reach actual accepted product or evidence outcomes before this coordination phase completes and before 0429-011 prepares the candidate. Their prerequisite graph permits independent diagnosis and serializes only shared workflow ownership and exclusive native host use. The full runtime/consumer qualification remains separate; no inferred PASS, waived gate or duplicate helper PR. See [native bug hunt](../evidence/v0.4.29-native-runtime-bughunt-2026-12-24.md).

### Native provider deadline follow-up

Cards 0429-055 (independent authenticated fixture cleanup), 0429-056 (OpenBao HA recovery) and 0429-057 (Loki/Alloy provider provisioning), and 0429-058 (Renovate pinned-image fixture reference) are separate mandatory v0.4.29 acceptance outcomes. 056/057/058 are disjoint initial source scopes and may start in parallel; the native fixture leases must remain exclusive. Do not equate clean teardown with primary recovery or log-ingestion PASS. Neither 056 nor 057 is complete on aggregate green, missing native route or only the opposite engine passing. See [native provider deadline evidence](../evidence/v0.4.29-native-provider-deadlines-2026-12-24.md). Candidate preparation remains gated on accepted results.

### Prometheus native fixture follow-up

0429-059 records the verified Podman test fixture environment mismatch as a separate one-file test correction. Release readiness requires actual native both-engine acceptance of the original two-app scrape test. No duplicate product or CI helper PR. See [Prometheus native fixture storage observation](../evidence/v0.4.29-prometheus-fixture-storage-2026-12-24.md).


### Coreless Secrets native product follow-up

0429-060 records the verified first-materialization ordering defect in repository app up, separate from HA recovery and fixture cleanup. Both actual named selective/shared Secrets native tests must pass on both engines without authentication, ownership or consent weakening, with normal protected CI. This independent product acceptance is mandatory before 014 completes and 011 prepares the candidate. See [native coreless Secrets materialization observation](../evidence/v0.4.29-coreless-secrets-materialization-2026-12-24.md).


### Native fixture routing follow-up

Cards 0429-061 through 0429-063 are independent native test fixture corrections (MCP isolation, full reset empty target, Core stop authenticated operator and bounded cleanup); all are mandatory accepted outcomes before 014 completes and 011 prepares the candidate. Do not waive original isolation/security/consent assertions, reuse only existing fixture helpers, require exact named full both-engine RUN/PASS and ordinary protected CI. See [native fixture routing observations](../evidence/v0.4.29-native-fixture-routing-2026-12-24.md).


### Native owner fixture follow-up

0429-064 (installation destroy shared scope and exact own-endpoint cleanup ordering) and 0429-065 (explicit local coreless shared network fixture) are independent corrections. Both actual native named outcomes on both engines with existing ownership, consent, network/data/security and failure-path preservation must be accepted before 014 completes and 011 prepares the candidate. See [native owner fixture observations](../evidence/v0.4.29-native-owner-fixtures-2026-12-24.md).


### Managed HTTP gateway identity follow-up

0429-066 is the proven shared gateway nonroot product correction, separate from 059 Prometheus fixture environment. Its independent actual both-engine gateway security/scrape and representative native results are mandatory; 059 final full original native both-engine acceptance follows accepted 066, allowing ongoing independent fixture implementation and avoiding cyclic dependencies. Both accepted before 014/011 and final 013 qualification. See [native shared HTTP gateway identity observation](../evidence/v0.4.29-shared-http-gateway-identity-2026-12-24.md).

### Protected consent-lifecycle routing blocker

071 is an independently reproduced genuine frozen-release blocker: the existing 061 required product fix cannot receive a valid protected planner route. Accept the reusable 071 policy correction and 061's own actual native product acceptance before 014/011. No new feature, one-off helper PR or bypass. See [protected routing evidence](../evidence/v0.4.29-trusted-consent-lifecycle-2026-12-25.md).

### Post-merge required repository-probe correction

The [exact merged-candidate required Podman failure](../evidence/v0.4.29-repository-probe-image-resolution-2026-12-26.md) establishes the narrowly scoped genuine release blocker [0429-072](t-20261226-r29-repository-probe-image-refs.md), not an optional feature or a replacement for the existing 052 evidence. 014 remains blocked on the accepted corrected named Docker and Podman results. Preserve every other prerequisite and final integrated qualification.

### Maintainer disposition for grouped Renovate intake

On 2026-12-26 the Maintainer excluded the open grouped [Core Renovate PR #2248](https://github.com/mcpdev80/baseharbor/pull/2248) from v0.4.29. Its observed head was `e6afd4b6e0290c2483f47accca662c9f8da27afd` with [failed hosted validation](https://github.com/mcpdev80/baseharbor/actions/runs/51890080616). The PR remains open for later intake. The individually accepted dependency cards keep their existing merge and acceptance evidence. The 0429-014 gate remains open until its product and Demo prerequisites are accepted.

### Maintainer decision on Mac Dev Local

The earlier accepted dependency intake and candidate preparation remain historical evidence. The 2026-12-26 Maintainer decision reopens readiness for [0429-009](core-884-tests-macos-runtime-real-mac.md). Accept the Mac correction and its integrated native diagnostics before freezing the replacement candidate.

### Reopened readiness accepted

The Mac correction and both native diagnostic journeys are accepted under [0429-009](core-884-tests-macos-runtime-real-mac.md). The normal protected release branch now points to `447112324800761889621928272524590e9aaac2`. The [required checks](https://github.com/mcpdev80/baseharbor/actions/runs/52014989553/job/160836180503) completed on the exact product head. The existing update and security requirements remain part of the frozen qualification.

### Scoped corrective acceptance before the final freeze

The protected product correction passed on `9e724197497fa770d0314a10ae6d878f58ae2fd9`. A dedicated rootless Podman source replay passed Config Matrix and all Guided branches, including New/Edit. Verified readiness completed within the existing window. The stock cleanup preparation and ordinary installation destroy succeeded, removed 62 owned resources, and restored the native and systemd boot inventories. The approved Demo fix and trusted exact source bindings are integrated into the release source. [Core correction](https://github.com/mcpdev80/baseharbor/pull/2267) · [Protected checks](https://github.com/mcpdev80/baseharbor/actions/runs/52054652598/job/160962518876) · [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/223)

### Managed reference results and Core correction

The protected Core correction `37940084099842ac01fe81dda5a7a885e2bc7780` completed its required checks and merged as `5cbc232cec9b95c5a473012af71e723596c70a43`. Rootless Docker and Podman executed the Loki and Backup/Restore checks successfully. The required Linux ARM64 job must run on the next frozen candidate with the updated test deadline. [Core correction](https://github.com/mcpdev80/baseharbor/pull/2272) · [Required checks](https://github.com/mcpdev80/baseharbor/actions/runs/52062922563/job/160989129395)

### Frozen Core and Demo after managed reference corrections

Demo #224 completed its protected native Docker connectivity check and merged at `ba413661be50d76cc1a572defeffe84e8f1df16d`. The unchanged Demo Core source pin is `c10187052dc88f6b3268ceba457980a353cbe758`. Core pin-only #2273 then completed its required checks and merged to the v0.4.29 release branch. The Core update and Demo fixtures are ready for full qualification through the sole Main promotion PR #2258. [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/224) · [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/52070377860/job/161003599835) · [Core pin](https://github.com/mcpdev80/baseharbor/pull/2273) · [Pin checks](https://github.com/mcpdev80/baseharbor/actions/runs/52071510102/job/161007423968)
