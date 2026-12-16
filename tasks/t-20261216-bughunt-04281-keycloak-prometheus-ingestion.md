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
prs: ["mcpdev80/baseharbor#2132", "mcpdev80/baseharbor#2133", "mcpdev80/baseharbor#2134", "mcpdev80/baseharbor#2135", "mcpdev80/baseharbor#2136"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49750243172/job/153259713295", "https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153264320102", "https://github.com/mcpdev80/baseharbor/actions/runs/49754729067", "https://github.com/mcpdev80/baseharbor/actions/runs/49754743781", "https://github.com/mcpdev80/baseharbor/actions/runs/49755380192", "https://github.com/mcpdev80/baseharbor/actions/runs/49756788163", "https://github.com/mcpdev80/baseharbor/actions/runs/49756784955", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-keycloak-prometheus-ingestion · HF-27 · Verify Keycloak metrics ingestion in the complete Guided journey #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/core #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2132](https://github.com/mcpdev80/baseharbor/pull/2132), [baseharbor#2133](https://github.com/mcpdev80/baseharbor/pull/2133), [baseharbor#2134](https://github.com/mcpdev80/baseharbor/pull/2134), [baseharbor#2135](https://github.com/mcpdev80/baseharbor/pull/2135), [baseharbor#2136](https://github.com/mcpdev80/baseharbor/pull/2136)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172/job/153259713295), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153264320102), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49754729067), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49754743781), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49755380192), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49756788163), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/49756784955), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2132](https://github.com/mcpdev80/baseharbor/pull/2132), [baseharbor#2133](https://github.com/mcpdev80/baseharbor/pull/2133), [baseharbor#2134](https://github.com/mcpdev80/baseharbor/pull/2134), [baseharbor#2135](https://github.com/mcpdev80/baseharbor/pull/2135), [baseharbor#2136](https://github.com/mcpdev80/baseharbor/pull/2136)  
**Source:** 
<!-- /generated:links -->

## Reproduction

Both native stock journeys passed Config Matrix, the Guided consent regressions, managed login renewal and workload startup. Prometheus API access also reached metrics ingestion, after the readiness transport was corrected in HF-26. The Keycloak provider remained without a successful scrape for the verification window, which blocked the remaining stock groups. [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172/job/153259713295) · [Docker retry](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153264320102)

The isolated rootless Docker fixture confirmed that Prometheus projects `keycloak:9000` on the consumer network, where the member does not participate. The actual Keycloak member was on the identity internal network and served `/metrics` over verified HTTPS on port 9000. The verification used the provisioned CA and the native server name.

## Acceptance

- Confirm the scrape failure against a native runtime and identify its transport and network cause.
- Converge the owned scrape endpoint and Prometheus target while retaining strict certificate validation, scoped attribution and the separation between management and sign-in endpoints.
- Prove a real Keycloak `up=1` sample on rootless Podman and Docker and preserve the existing registry and dashboard expectations.
- Verify the fixed Guided journey on the updated protected pair; keep complete stock acceptance as a Prepare prerequisite.

## Implementation and test binding

- The Keycloak members and Prometheus use a dedicated internal metrics network. The collector verifies the provider-specific server name and CA. Prometheus and the Perses dashboard use the same validated source identity. The management port stays private. The product heads are `a04e26692f7855ef3d33ed192e48b04c8b4423ad` for the hotfix and `370c5150bb61097ddb9ac3c49a7d006bb7f29c1d` for develop. Mandatory runtime execution remains in progress. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49756784955) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49756788163)
- Normal auto-discovery covers the affected Go packages `internal/identityprovider` and `internal/metrics`. `TestKeycloakManagementNetworkIsPrivate`, `TestKeycloakSignalRegistrationRegistersNativeMetricsSignal`, and `TestKeycloakProviderMetricsRenderPrivateHTTPSTarget` fail with the original code and pass with the correction. The full affected package suites and the shared Perses projection test passed locally. The product PRs select package tests, both native-engine atomic identity and observability, and the existing dashboard coverage.
- The protected source catalog checks passed with zero runtime jobs. The matching permanent check mapping is now trusted on the release branch at `7bde3280c2dd1fc27a2e3feaf2d24942e753ed44` and develop at `1d7eafce64dd4c941447cacfaecb0ed87eae491a`. EN/DE release notes, audit and Pages candidate checks passed separately. [Release mapping](https://github.com/mcpdev80/baseharbor/actions/runs/49754729067) · [Develop mapping](https://github.com/mcpdev80/baseharbor/actions/runs/49754743781) · [Docs](https://github.com/mcpdev80/baseharbor/actions/runs/49755380192)
- The initial product checks exposed a catalog mismatch for the two existing HA identity gates. The PR advisory then confirmed those gates have executors in the formal release workflow. The current candidates retain both in the release selector and keep the existing executable PR runtime union. Both local exact gate advisory runs and all three focused catalog regressions passed. [Initial hotfix CI](https://github.com/mcpdev80/baseharbor/actions/runs/49755684062) · [Advisory failure](https://github.com/mcpdev80/baseharbor/actions/runs/49756222107/job/153279935645)
- The exact protected product heads passed all required checks, including Docker and Podman Identity and Observability, Docker Data Capabilities, and native Perses. The hotfix and develop merges have the exact tested trees and identical implementation blobs. The two complete stock journeys now exercise the updated pair, including the actual Prometheus witness after Guided workload startup. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49756784955) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49756788163) · [Docker stock](https://github.com/mcpdev80/baseharbor/actions/runs/49760180610) · [Podman stock](https://github.com/mcpdev80/baseharbor/actions/runs/49760257618)
- The exact Docker stock job completed `Verifying metrics ingestion` successfully, including the previously failing Keycloak provider verification. Its subsequent gateway verification error is tracked in HF-28. The exact Podman stock run stopped earlier at the managed-session handoff tracked in HF-21. Positive stock Podman evidence for HF-27 remains open. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49760180610/job/153293007566) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49760257618/job/153293290240)

## Exact native acceptance

Both native Guided jobs verified metrics ingestion with the real Keycloak scrape selected, then completed the stock workload. Protected Docker and Podman observability and identity checks and the exact implementation parity are recorded above.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
