---
id: t-20261224-r29-demo-current-core-compatibility
card_number: "0429-054"
card_short_title: "Demo/Core compatibility"
type: bug
areas: [testing, docs]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: "Qualify and, where required, update the standalone Demo to the exact integrated v0.4.29 Core source and current documented user…"
kanban_title: "0429-054 · Demo/Core compatibility"
priority: high
depends_on: [t-20261224-r29-docker-native-doctor-contract, t-20261224-r29-native-candidate-image-receipt, t-20261224-r29-podman-backend-workload-start, t-20261224-r29-podman-multi-capability-observation]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#222"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-demo-current-core-compatibility · Demo/Core compatibility #task #release/v0-4-29 #status/active #view/active #area/docs #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#222](https://github.com/mcpdev80/baseharbor-demo/pull/222)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261224-r29-docker-native-doctor-contract](t-20261224-r29-docker-native-doctor-contract.md), [t-20261224-r29-native-candidate-image-receipt](t-20261224-r29-native-candidate-image-receipt.md), [t-20261224-r29-podman-backend-workload-start](t-20261224-r29-podman-backend-workload-start.md), [t-20261224-r29-podman-multi-capability-observation](t-20261224-r29-podman-multi-capability-observation.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#222](https://github.com/mcpdev80/baseharbor-demo/pull/222)  
**Source:** 
<!-- /generated:links -->

## Goal

Qualify and, where required, update the standalone Demo to the exact integrated v0.4.29 Core source and current documented user journeys. The existing pinned Demo Core source is historical and not an ancestor of the observed current Core develop; the exact candidate pair must be established, not inferred from a historical success.

## Scope and ownership

- Demo repository only (`mcpdev80/baseharbor-demo`), one product PR. Review `baseharbor-core.ref`, README compatibility/quickstart instructions and existing acceptance/setup scripts and test fixtures. Allowed starting paths: `baseharbor-core.ref`, `README.md`, `scripts/install-baseharbor.sh`, `scripts/acceptance.sh`, and only the specific Demo journey/test/docs files whose actual incompatibility is established. Use existing Demo workflows and gate inventory; coordinate explicit bounded expansion before editing. No Core edits, no Console/Connector revival, no invented API or fake acceptance.
- Observed Demo develop [d70b0b6d](https://github.com/mcpdev80/baseharbor-demo/commit/d70b0b6d2ab5164e7112a4cda15460fe18e0abc6) and main [7dc361ec](https://github.com/mcpdev80/baseharbor-demo/commit/7dc361ec559a3c44a40c40bf85910d4adaa6dfb3) have identical tree `85b09bc611077039686c7268874fe0cb5380e47d`; their [baseharbor-core.ref](https://github.com/mcpdev80/baseharbor-demo/blob/d70b0b6d2ab5164e7112a4cda15460fe18e0abc6/baseharbor-core.ref) specifies `e9ee63808b3bc467c2dd2fd54cb7cef150b2d484`, not an ancestor of observed Core develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`. Existing README compatibility describes v0.4.28.1. The source-pair verifier requires exact source equality, so observed current pair is not qualified by the default old pin. This is a source pairing observation, not proof that Demo runtime behavior is broken.
- Expanded native QA may independently test immutable current Core + Demo develop with the supported explicit `BASEHARBOR_SOURCE_REF` override and exact product binary/image provenance; never publish a misleading pin or call old evidence new. Product-compatible fixes to Demo are based on observed failure and current required contract. Set the default Core pin only to an actual integrated, verified Core SHA after the pending release-blocking fixes (including Go toolchain through 0429-050) and test that exact pair. Final release candidate pin/freeze/authorization remains with the existing release lifecycle, not this card.

## Acceptance and required checks

- Verify current real documented Demo quickstart from pristine clone: Core install/managed owner setup, ordinary repository adoption, application start/status/Doctor, actual backend and workload behavior, safe recovery/cleanup and current supported Docker/rootless Podman pathways. Review current docs and CLI flags against real command output. Correct only actual stale Demo behavior; preserve managed identity, ownership, approval/consent, and private-data boundaries.
- **Test binding:** contract — use the existing Demo `tests/gates.json`, `scripts/acceptance.sh`, `pr-config-matrix.yml` and `pr-guided-consent.yml` routes. Static gates once: config-matrix, init, MCP, agent, shell-ux. Real applicable Docker and Podman runtime gates: guided, lifecycle, data-capabilities, observability, policy, identity, connectivity, security, reconciliation, failure, backup-restore, full-destroy; separately isolated team-authority where required. Keep actual per-gate results and complete consumer source/binary/image identity proof. Use existing exact paired Core/Demo qualification workflow for evidence where applicable; no duplicate full release matrix as a PR workaround and no skipped/absent test as PASS.
- Record exact source pair, product binary image proof, actual test IDs/gates, selection and outcomes. Verify the default pin and source-pair compatibility command against the accepted current pair; do not falsely declare supported behavior based solely on a ref edit or an old test. Existing 0429-011/013 retain official candidate freeze and qualification.

## Dependencies and scope

0429-050 through 0429-053 are mandatory Core readiness corrections; 0429-050 already follows toolchain card 0429-045. Wait for those real accepted Core results before publishing the new default pin, but independent read-only Demo QA on the exact current pair is already permitted. No dependency back on 0429-014. Native Demo tests must honor the real exclusive disposable host lease; no interference with currently leased broader QA, no concurrent tests on the same host. One owning Demo PR only; no mixed Core/Demo PR and no helper PR.

## Release coordination

The managed-owner fixture and paired source-provenance checks are in preparation. The Demo default pin will be selected after the integrated Core candidate is accepted, including [0429-060](t-20261224-r29-coreless-secrets-materialization.md). Record the real Docker and rootless Podman outcomes and the exact pair before acceptance.

### Exact source pair under review

[Demo PR #222](https://github.com/mcpdev80/baseharbor-demo/pull/222) pairs candidate Demo `29a71b4b4401298bebf0590a17cae7a6f5649313` (tree `0ce329428e289cca74acc84c492aa19af517e358`) with accepted integrated Core `c10187052dc88f6b3268ceba457980a353cbe758` (tree `ed5c0fb14a9b31980620d3e94b10ceab0d1804e9`). The original Config Matrix runtime cases and lifecycle acceptance now assert the actual consented stop and retained owner/data before the existing restart and readiness steps. The normal protected check, exact static routes and both native managed-owner journeys are in progress. This pair is under test.
