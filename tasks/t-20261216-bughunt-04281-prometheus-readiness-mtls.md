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
prs: ["mcpdev80/baseharbor#2129", "mcpdev80/baseharbor#2128", "mcpdev80/baseharbor#2127", "mcpdev80/baseharbor#2126"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153226369332", "https://github.com/mcpdev80/baseharbor/actions/runs/49744074236", "https://github.com/mcpdev80/baseharbor/actions/runs/49744069356", "https://github.com/mcpdev80/baseharbor/actions/runs/49744932198", "https://github.com/mcpdev80/baseharbor/actions/runs/49744933226", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-prometheus-readiness-mtls · HF-26 · Present both credentials for Prometheus management readiness #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/demo #area/runtime #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2129](https://github.com/mcpdev80/baseharbor/pull/2129), [baseharbor#2128](https://github.com/mcpdev80/baseharbor/pull/2128), [baseharbor#2127](https://github.com/mcpdev80/baseharbor/pull/2127), [baseharbor#2126](https://github.com/mcpdev80/baseharbor/pull/2126)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153226369332), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49744074236), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49744069356), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2129](https://github.com/mcpdev80/baseharbor/pull/2129), [baseharbor#2128](https://github.com/mcpdev80/baseharbor/pull/2128), [baseharbor#2127](https://github.com/mcpdev80/baseharbor/pull/2127), [baseharbor#2126](https://github.com/mcpdev80/baseharbor/pull/2126)  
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

The durable Prometheus path mapping merged to the hotfix branch at `d6b6cdb8be582174f500d68785b630415b82f591` and develop at `24984d4bad8df4bcec8605c341960baefc62961f`. Both protected policy runs passed with zero runtime jobs. [Hotfix policy](https://github.com/mcpdev80/baseharbor/actions/runs/49744074236) · [Develop policy](https://github.com/mcpdev80/baseharbor/actions/runs/49744069356)

The two product corrections share protected [Core #2127](https://github.com/mcpdev80/baseharbor/pull/2127) and [develop #2126](https://github.com/mcpdev80/baseharbor/pull/2126). The combined hotfix head is `9a7285bdcc8bf55d1beee408564e2e9ba953a0f8`; the develop head is `87929474171a955e384d4ed77f3be22ea9514b73`. Both retain the original unattended-cleanup commit and the exact durable observability policy as ancestors. The focused union adds two observability jobs to the distinct existing data and Guided routes on the two runtimes. [Hotfix CI](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop CI](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226)

Both protected shared CI runs passed and merged with the exact tested trees. Hotfix Core product merge `d0bde7f3f94472fec3921f27bd3acb52f94259b8` and develop merge `8c4720e39f919a7d74459f22b8ec2285fc0ad893` retain the independently reviewed fixes' ancestry. The final stock runs are verifying the frozen Core and Demo pair. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226) · [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172)

## Exact native acceptance

Both native Guided groups verified metrics ingestion and completed with the authorized mTLS and management path. The earlier real TLS regression retained the 401 response for a request without valid Basic credentials, and the protected product changes are integrated on the hotfix and develop.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
