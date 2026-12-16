---
id: t-20261216-bughunt-04281-perses-alert-readiness
type: bug
areas: [cli, observability, runtime]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49789490428/job/153393259028", "https://github.com/mcpdev80/baseharbor/actions/runs/49789506974/job/153393228699"]
---

- [ ] t-20261216-bughunt-04281-perses-alert-readiness · HF-32 · Keep optional Perses alert evaluation out of application readiness #task #release/v0-4-28-1 #status/active #view/active #area/cli #area/observability #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49789490428/job/153393259028), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49789506974/job/153393228699)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact Docker and Podman stock reference journeys pass the Config Matrix, managed authorization, metrics ingestion and canonical route reconciliation. Guided apply then reports a degraded application and blocks the remaining lifecycle. A disposable Docker follow-up captured the failing in-process check as `management-ui/perses/alert-evaluator` in state `not_configured`. The app requests the Prometheus management UI and leaves Perses unselected. The alert-evaluator observation still folds into mandatory readiness.

The historical [0428-152](t-20261119-r28-perses-alert-verifier-caller-wiring.md) introduced honest Perses state reporting. This hotfix card covers the distinct regression in application readiness aggregation. The [HF-28](t-20261216-bughunt-04281-development-route-deadline.md) work owns Prometheus browser transport and authority.

## Acceptance

- Preserve the existing evaluator check and its truthful `not_configured`, `configured_unverified` and independently verified states. This optional observation must leave aggregate application readiness untouched.
- Keep ordinary failed or unverified required checks effective. The operator boundary, actual Perses verifier, and existing report fields remain in force. Exercise the real status collector and serialized status result in the regression.
- Demonstrate the failure before the correction, pass the affected CLI and existing selected runtime checks, and forward-port through normal protected CI. Verify the complete stock lifecycle on native Docker and Podman with the exact source pair before closing release preparation.
