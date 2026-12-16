---
id: t-20261216-bughunt-04281-keycloak-prometheus-ingestion
type: bug
areas: [core, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49750243172/job/153259713295"]
---

- [ ] t-20261216-bughunt-04281-keycloak-prometheus-ingestion · HF-27 · Verify Keycloak metrics ingestion in the complete Guided journey #task #release/v0-4-28-1 #status/active #view/active #area/core #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172/job/153259713295)  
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

The exact Podman stock pair passed Config Matrix, the Guided consent regressions, managed login renewal and workload startup. Prometheus API access also reached metrics ingestion, after the readiness transport was corrected in HF-26. The Keycloak provider remained without a successful scrape for the verification window, which blocked the remaining stock groups.

The isolated rootless Docker fixture confirmed that Prometheus projects `keycloak:9000` on the consumer network, where the member does not participate. The actual Keycloak member was on the identity internal network and served `/metrics` over verified HTTPS on port 9000. The verification used the provisioned CA and the native server name.

## Acceptance

- Confirm the scrape failure against a native runtime and identify its transport and network cause.
- Converge the owned scrape endpoint and Prometheus target while retaining strict certificate validation, scoped attribution and the separation between management and sign-in endpoints.
- Prove a real Keycloak `up=1` sample on rootless Podman and Docker and preserve the existing registry and dashboard expectations.
- Verify the fixed Guided journey on the updated protected pair; keep complete stock acceptance as a Prepare prerequisite.
