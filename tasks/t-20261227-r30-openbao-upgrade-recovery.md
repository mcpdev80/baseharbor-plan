---
id: t-20261227-r30-openbao-upgrade-recovery
card_number: "0430-025"
card_short_title: "Qualify OpenBao 2.7.3"
type: task
areas: [security, runtime, release]
release: v0.4.30
version: ""
owner: "mcpdev80"
kanban_status: active
priority: high
depends_on: [t-20261017-release-0-4-30-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2295"]
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/52101344145/job/161103011299", "https://github.com/openbao/openbao/releases/tag/v2.7.2", "https://github.com/openbao/openbao/releases/tag/v2.7.3"]
kanban_title: 0430-025 · Qualify OpenBao 2.7.3
kanban_lane: active
---

- [ ] t-20261227-r30-openbao-upgrade-recovery · Qualify OpenBao 2.7.3 bootstrap, upgrade and recovery #task #release/v0-4-30 #status/active #view/active #area/release #area/runtime #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2295](https://github.com/mcpdev80/baseharbor/pull/2295)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/52101344145/job/161103011299), [proof 2](https://github.com/openbao/openbao/releases/tag/v2.7.2), [proof 3](https://github.com/openbao/openbao/releases/tag/v2.7.3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Depends on:** [t-20261017-release-0-4-30-updates](t-20261017-release-0-4-30-updates.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2295](https://github.com/mcpdev80/baseharbor/pull/2295)  
**Source:** 
<!-- /generated:links -->

## Goal

Integrate and qualify OpenBao 2.7.3 through the protected Core provider upgrade lifecycle before v0.4.30 Prepare. The grouped Renovate intake retained the qualified 2.7.1 baseline after the proposed image change broke Core bootstrap on Docker and Podman.

## Scope

- Start from the accepted Develop baseline. Update the owned OpenBao image and version bindings, validate immutable manifest and image digests for supported architectures, and keep fresh-render and existing-installation inventory coherent. Use the existing explicit provider upgrade transaction for installed deployments, including its backup, preflight, ownership and recovery controls.
- Review the [Core provider update contract](https://github.com/mcpdev80/baseharbor/blob/develop/docs/spec/core-provider-update-v1.md) and the official [2.7.2](https://github.com/openbao/openbao/releases/tag/v2.7.2) and [2.7.3](https://github.com/openbao/openbao/releases/tag/v2.7.3) security notes. Record which shipped modes are affected by GHSA-736f-82w7-hj22, GHSA-q824-44ff-f5j5, GHSA-h76r-48x5-36hg, GHSA-5pmx-2p74-x478, GHSA-fgmw-h9wp-wc7g and GHSA-h8fh-pmch-cjww. Verify supported behavior and existing safeguards using isolated fixtures.
- Coordinate shared OpenBao Compose and endpoint changes with 0430-012. Preserve that card’s endpoint decisions and keep the provider-version transaction independently reviewable. The ongoing product cards retain their dependency graph.

## Acceptance

- On native Docker and rootless Podman, verify fresh Core bootstrap with the exact 2.7.3 image, PostgreSQL-backed Secrets, TLS identity, unseal, manager AppRole and scoped application secret read/write.
- On both engines, upgrade an owned 2.7.1 fixture with populated state to 2.7.3 using the normal transaction and verified recovery material. Prove native recovery after a controlled interruption with preserved SQL and Secrets state, ownership and authorization. Verify correctness after retry and demonstrate cleanup of the isolated fixture. Cover both shipped topology modes affected by shared pins and record the actual matrix.
- Preserve the exact base, candidate, image digests, test names, triggers, run URLs and outcomes. Publish the scoped security assessment and upgrade constraints before acceptance.

## Required checks

- **Test binding — existing gate catalog.** Select the existing affected Core bootstrap and native provider lifecycle checks on both engines. Wire the exact versioned upgrade and recovery cases into the existing gate catalog and executors in the same product PR if the current routes lack those cases. Package tests are supplementary to the native evidence.
- Require the protected current-head PR checks and actual execution of every named native case before closing this card. Prepare depends on this acceptance.

## Dependencies and scope

- Start from the accepted 0430-005 dependency intake. 0430-002 Prepare requires acceptance of this upgrade qualification. Coordinate shared OpenBao Compose and endpoint changes with 0430-012 and keep the provider-version transaction independently reviewable.

## Public status history and evidence

- The proposed OpenBao 2.7.3 image failed native Core bootstrap in the grouped dependency candidate. The delegated Maintainer kept the qualified 2.7.1 image in #2248 and assigned 2.7.3 its own blocking qualification before Prepare. [Bootstrap diagnosis](https://github.com/mcpdev80/baseharbor/actions/runs/52101344145/job/161103011299) · [Merged Renovate intake](https://github.com/mcpdev80/baseharbor/pull/2248)
