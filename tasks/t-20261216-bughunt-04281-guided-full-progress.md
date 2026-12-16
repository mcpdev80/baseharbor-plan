---
id: t-20261216-bughunt-04281-guided-full-progress
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#208"]
sources: []
kanban_status: review
kanban_lane: review
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-demo/pull/208"]
---

- [ ] t-20261216-bughunt-04281-guided-full-progress · HF-25 · Allow the complete Guided fixture to finish active convergence #task #release/v0-4-28-1 #status/review #view/review #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor-demo#208](https://github.com/mcpdev80/baseharbor-demo/pull/208)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/pull/208)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor-demo#208](https://github.com/mcpdev80/baseharbor-demo/pull/208)  
**Source:** 
<!-- /generated:links -->

## Reproduction

A dedicated native rootless Docker fixture enrolled the managed operator and drove the stock Guided flow through full capability selection and exact staged consent. The confirmed application up verified actual S3, Keycloak, SQL, Valkey, AMQPS, MongoDB, OTLP and the runtime broker. At 589 seconds the harness reported zero seconds without output. While metrics were reconciling, the fixture's hard 600-second PTY deadline stopped the application up. HF-20 covers the separately reproduced queue prompt timeout.

## Acceptance

- Give the full stock fixture the existing 900-second PTY convergence allowance. Preserve the 120-second no-output watchdog and the 600-second standalone atomic allowance.
- Preserve exact candidate consent, READY assertions, provider behavior and cleanup. Exercise the initial and confirmed command paths in the focused regression.
- Verify protected Demo CI and the exact stock Guided result on each supported engine.

## Regression evidence

The actual Guided consent driver supplied 600 seconds in both full managed paths before the change. The new focused test failed on that path and passed with the full fixture allowance while verifying the atomic and synthetic paths and the unchanged silence watchdog. All 25 Guided regressions passed locally.

The protected Demo run passed on the exact source and merged at `be4fa19be39e1051d66d6c554efddcc006c96010`. The full stock runtime still needs the corrected pinned pair. [Protected Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49742876715)
