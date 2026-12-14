---
id: t-20261214-config-matrix-fixture-authorization
card_number: "0428-449"
card_short_title: Config Matrix fixture auth
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-449 · Config Matrix fixture auth
---

- [ ] t-20261214-config-matrix-fixture-authorization · Authenticate Config Matrix fixtures #task #release/v0-4-28 #status/active #view/active #area/ci #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261214-demo-unified-cli-fixture](t-20261214-demo-unified-cli-fixture.md)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Make the existing Config Matrix executable on the release candidate. The affected static gate needs an isolated source fixture for adoption and plan inspection. The Docker acceptance fixture needs the masked application environment probe. Use the existing separately built test-only operator. Limit it to the exact fixture Target and exact commands. Preserve ordinary authentication, candidate confirmation and credential reveal requirements.

## Required checks and acceptance

- **Test binding** — Existing tagged CI operator seam checks. `TestCIIntegrationOperatorStaticConfigMatrixAdmitsOnlyFixturePlanAndAdoption` and `TestCIIntegrationOperatorRuntimeConfigMatrixAllowsOnlyMaskedEnvironment` cover the admitted commands and rejected variants.
- Require the selected Core checks, successful static Config Matrix execution with the candidate fixture, and a matching merge tree. The Demo pairing card verifies the real Docker profiles on its pinned Core revision. Execute the affected static gate in normal release qualification.
