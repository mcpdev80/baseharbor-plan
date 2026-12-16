---
id: t-20261216-bughunt-04281-demo-managed-owner-renewal
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: []
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49728432516/job/153188569911"]
---

- [ ] t-20261216-bughunt-04281-demo-managed-owner-renewal · HF-21 · Reauthenticate the managed owner before Guided cleanup #task #release/v0-4-28-1 #status/active #view/active #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49728432516/job/153188569911)  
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

The corrected exact Docker stock run passed managed enrollment and Config Matrix. Guided entered its owned cleanup before pristine initialization. The existing managed owner driver found no reusable authenticated session and started browser-based login. Browser authentication failed at the recorded `verified-browser-flow` phase. Later stock groups were blocked. The separate Docker VM previously completed repeat login following logout. The specific browser substep failing after Config Matrix is under investigation.

## Acceptance

- Identify the failed browser step with safe fixture diagnostics that exclude credentials, authorization values and raw HTML.
- Preserve real TLS-verified OIDC with the same managed principal through the Config Matrix to Guided transition. Preserve the current ownership and consent checks.
- Verify the affected Docker journey and confirm any affected Podman tests on the corrected pair.
