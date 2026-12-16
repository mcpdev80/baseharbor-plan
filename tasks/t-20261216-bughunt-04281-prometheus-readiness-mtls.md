---
id: t-20261216-bughunt-04281-prometheus-readiness-mtls
type: bug
areas: [security, runtime, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2129", "mcpdev80/baseharbor#2128"]
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153226369332"]
---

- [ ] t-20261216-bughunt-04281-prometheus-readiness-mtls · HF-26 · Present both credentials for Prometheus management readiness #task #release/v0-4-28-1 #status/active #view/active #area/demo #area/runtime #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2129](https://github.com/mcpdev80/baseharbor/pull/2129), [baseharbor#2128](https://github.com/mcpdev80/baseharbor/pull/2128)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153226369332)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2129](https://github.com/mcpdev80/baseharbor/pull/2129), [baseharbor#2128](https://github.com/mcpdev80/baseharbor/pull/2128)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The repeated exact rootless Podman stock journey passed the Config Matrix, managed owner renewal, Guided cleanup, fresh owner enrollment, and interactive capability selection. After staged consent the application reached metrics reconciliation. Its Prometheus `/-/ready` request failed with `tls: certificate required`. The development management path configured HTTP Basic authentication and its HTTP client dropped the identity required by the existing mutual TLS gateway. [Hosted job](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153226369332)

## Acceptance

- Preserve the Prometheus gateway's verified mutual TLS and the native management Basic authentication. Use both credentials on the authorized readiness request.
- Exercise the actual production client with generated provider credentials and an in-process endpoint that verifies transport and management authentication. Preserve unauthenticated rejection.
- Register the existing verification path in the protected Docker and Podman observability scopes. Use the affected package and runtime checks and verify full stock Guided on the corrected pair. Forward-port the product correction to develop.

## Evidence

The production readiness client reproduced the missing certificate against a real local mutual TLS listener. The corrected client returns HTTP 200 after presenting both credentials. A client with mutual TLS alone returns HTTP 401. The existing member health credential regression also passes.
