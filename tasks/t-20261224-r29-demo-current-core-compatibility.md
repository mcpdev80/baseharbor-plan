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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Qualify and, where required, update the standalone Demo to the exact integrated v0.4.29 Core source and current documented user…"
kanban_title: "0429-054 · Demo/Core compatibility"
priority: high
depends_on: [t-20261224-r29-docker-native-doctor-contract, t-20261224-r29-native-candidate-image-receipt, t-20261224-r29-podman-backend-workload-start, t-20261224-r29-podman-multi-capability-observation]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#222"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor-demo/pull/222", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/51968673319/job/160678280281", "https://github.com/mcpdev80/baseharbor-demo/commit/057413ecc6d560842620163119fcfec56c24449c"]
merge_heads: ["mcpdev80/baseharbor-demo#222@c42f9f288a326e0f2813508b26dfccd556ba869d"]
---

- [x] t-20261224-r29-demo-current-core-compatibility · Demo/Core compatibility #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/docs #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#222](https://github.com/mcpdev80/baseharbor-demo/pull/222)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/pull/222), [proof 2](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51968673319/job/160678280281), [proof 3](https://github.com/mcpdev80/baseharbor-demo/commit/057413ecc6d560842620163119fcfec56c24449c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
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

### Previous source-pair evidence

[Demo PR #222](https://github.com/mcpdev80/baseharbor-demo/pull/222) pairs candidate Demo `aeb2a0f6fa49eb8edfc2260c3d54f7404d946960` (tree `d4481b5c5251f41a3a509d9c941841fe343431ef`) with accepted integrated Core `c10187052dc88f6b3268ceba457980a353cbe758` (tree `ed5c0fb14a9b31980620d3e94b10ceab0d1804e9`). The original Config Matrix runtime cases and lifecycle acceptance now assert the actual consented stop and retained owner/data before the existing restart and readiness steps. At the previous Demo head `29a71b4b4401298bebf0590a17cae7a6f5649313`, the [protected PR Config Matrix](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51944228448/job/160601466348) ran and passed. The exact [init](https://github.com/mcpdev80/baseharbor/actions/runs/51944413225/job/160602129185), [MCP](https://github.com/mcpdev80/baseharbor/actions/runs/51944413192/job/160602123593), [agent](https://github.com/mcpdev80/baseharbor/actions/runs/51944413240/job/160602135546) and [shell UX](https://github.com/mcpdev80/baseharbor/actions/runs/51944413318/job/160602124946) static routes passed.

The previous head also passed the managed-owner Config Matrix natively on Docker and rootless Podman with the exact source pair. The subsequent Guided gate failed on both. The Docker guest exceeded Loki's WAL disk usage threshold, and the Podman guest lacked the single subordinate journal GID required by the Alloy collector. The scoped platform cleanup retained the incomplete application owner on both engines. Both native journeys and cleanup remain required for acceptance.

The [Hosted Guided consent route](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51948169268/job/160613789879) exposed two fixture stubs that did not emit the required typed stop receipt. Demo head `aeb2a0f6fa49eb8edfc2260c3d54f7404d946960` corrected those stubs. All 56 fixture consent and 27 Guided regressions passed locally. The [protected Config Matrix](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51948416909/job/160614563541), [Hosted Guided consent](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51948437086/job/160614635068) and exact static [init](https://github.com/mcpdev80/baseharbor/actions/runs/51948437178/job/160614713007), [MCP](https://github.com/mcpdev80/baseharbor/actions/runs/51948437189/job/160614718845), [agent](https://github.com/mcpdev80/baseharbor/actions/runs/51948437246/job/160614690894) and [shell UX](https://github.com/mcpdev80/baseharbor/actions/runs/51948437159/job/160614707457) checks passed on that pair. The protected run executed the selected Config Matrix and completed cleanup. Native acceptance remains open.

### Current Full Destroy correction

Docker passed the first twelve native gates on Demo `aeb2a0f6fa49eb8edfc2260c3d54f7404d946960`, including actual SQL New/Edit and Backup / Restore. Core reported a complete installation destroy and preserved the operator-held recovery file. The final gate failed because its default-pin branch expected that file to be deleted. Both the accepted Core source and the maintained v0.4.28.1 release implement preservation. The remaining setup diagnostics attempted to authenticate after the installation had already been removed.

Current [Demo PR #222](https://github.com/mcpdev80/baseharbor-demo/pull/222) head `c42f9f288a326e0f2813508b26dfccd556ba869d` (tree `521ddedea23a2536a5df2805b1722be816a896b6`) retains the same integrated Core pin and changes only the Full Destroy assertion and its regression coverage. The updated gate requires both the exact preservation receipt and unchanged file bytes across install modes. The [protected replay](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51968673319) and [Hosted Guided consent route](https://github.com/mcpdev80/baseharbor-demo/actions/runs/51968706093) are bound to that head. The protected replay ran and passed Config Matrix and Full Destroy with terminal cleanup. The corrected managed-owner Docker run passed Config Matrix, Guided, Lifecycle, Backup / Restore and Full Destroy on the exact pair, and restored the rootful/rootless inventory and unit baseline. The operator-held recovery file remained byte-identical. The other Docker results are recorded against the previous unchanged gate inputs.

Podman passed eleven named native gates on the previous Demo head. The session reached its watchdog during Backup / Restore and then completed ordinary scoped cleanup with the native baseline restored. The corrected managed-owner Podman run passed Config Matrix, Guided, Lifecycle, Backup / Restore and Full Destroy on `c42f9f288a326e0f2813508b26dfccd556ba869d`, ending with verified rootless/rootful and user-unit cleanup.

### Accepted native proof and integration

Both corrected native journeys used the independently verified Core/Demo pair and the same stock binary SHA-256 `011407149f9bc0ec8ce608849f98d016bd398d2d3a638fe6c5385a37810107b9`. The real Docker consumer matched `sha256:d1853bc3e5df971fc7a2955ca2347b4c391e82c29f19a654c7623defd2935df6`, and the rootless Podman consumer matched engine image ID `3c942e715d8e5a88f35c17690944ac0ed9eb43d3defaef8b4ef2055c36f24323`. Both scoped destroys passed, retained the operator recovery file with unchanged bytes, and left both native inventories at baseline. Unchanged gate results are identified against the previous exact Demo head; the changed tests and their ordered prerequisites were executed on the final pair.

The [normal Demo merge](https://github.com/mcpdev80/baseharbor-demo/commit/057413ecc6d560842620163119fcfec56c24449c) preserves reviewed Demo tree `521ddedea23a2536a5df2805b1722be816a896b6` and the accepted Core pin. The exact protected Hosted result and four static routes were successful. Release qualification remains a separate stage.
