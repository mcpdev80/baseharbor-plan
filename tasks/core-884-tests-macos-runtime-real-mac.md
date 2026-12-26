---
id: core-884
card_number: "0429-009"
card_short_title: "Real Mac runner smoke"
areas: [testing]
type: acceptance
release: v0.4.29
version: v0.4.29
parent: v0.4.29
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: The Maintainer made native Apple Silicon macOS Dev Local a v0.4.29 release requirement on 2026-12-26. Qualify Docker Desktop and…
kanban_status: closed
kanban_title: 0429-009 · Real Mac runner smoke
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2262"]
sources: ["mcpdev80/baseharbor#884"]
source_updated: "2026-10-15T16:49:18Z"
labels: [kind/acceptance, area/runtime, area/evidence, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2261", "https://github.com/mcpdev80/baseharbor/pull/2262", "https://github.com/mcpdev80/baseharbor/actions/runs/52014989553/job/160836180503", "https://github.com/mcpdev80/baseharbor/commit/447112324800761889621928272524590e9aaac2"]
---

- [x] core-884 · Real Mac runner smoke #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/testing #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2262](https://github.com/mcpdev80/baseharbor/pull/2262)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2261), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2262), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/52014989553/job/160836180503), [proof 4](https://github.com/mcpdev80/baseharbor/commit/447112324800761889621928272524590e9aaac2)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2262](https://github.com/mcpdev80/baseharbor/pull/2262)  
**Source:** [baseharbor#884](https://github.com/mcpdev80/baseharbor/issues/884)
<!-- /generated:links -->

## Goal

The Maintainer made native Apple Silicon macOS Dev Local a v0.4.29 release requirement on 2026-12-26. Qualify Docker Desktop and Podman Machine using the native Darwin CLI. Published Darwin packaging and hosted portability remain separate acceptance requirements.

## Scope and ownership

Own the two local engine authority paths, their shared bootstrap integration, and the bounded native acceptance. Independently prepare the Docker Desktop and Podman Machine changes, then review and integrate them through one normal protected product PR for this card. Reuse the already available dedicated Apple Silicon QA host under an exclusive lease. Preserve the existing Linux and WSL2 authority and the explicit remote and rootful maintenance controls. Do not equate any Linux guest CLI, arbitrary forwarded socket or general remote engine with a verified local Mac runtime.

The first real diagnostic used Core `c059fd3bec34d3d777eedf31ccb124a7f55eb105` and Demo `057413ecc6d560842620163119fcfec56c24449c` on native Apple Silicon. The Darwin CLI, GUI conformance and Demo inspection passed. Both engines independently ran a pinned native-arm64 container. Docker Desktop's local user socket reached the running VM, but CLI first start failed runtime authority. Explicit rootful Target registration required existing operator identity. Podman Machine reported a rootless engine reached through the local Machine connection; the current local authority check rejected its remote-service flag. These are native Dev Local blockers under the updated release requirement.

## Acceptance

- Prove each engine points to the exact selected local VM, with endpoint ownership, server identity, capacity and mounted filesystem boundaries. A wrong socket, foreign Machine, missing runtime or unverified authority must still fail closed.
- On the integrated Mac correction, start the real local Core and run one bounded representative application through the native Darwin CLI on each engine. Verify the actual provider runtime, app/broker wiring, published development HTTPS route with trusted CA, ownership and a real data operation. Verify healthy Core after scoped app destroy and restore the isolated fixture baseline after Core cleanup. Preserve approved manual trust and ordinary authorization.
- Record exact source/tree, Demo pin, macOS and engine versions, native archive or binary identity, runtime image identity, actual results and scoped cleanup. Record these diagnostic results before re-freeze. Repeat the required native journeys on the final frozen release candidate using the qualified archive and image under 0429-013.
- Keep the existing hosted Darwin and all Linux, WSL2, provider, security and publication gates. Support claims are limited to the exact engine and platform combinations exercised.

## Required checks

Run normal protected affected checks and verify genuine Apple Silicon macOS journeys for both Docker Desktop and Podman Machine on the authorized host. These genuine native results are required in addition to hosted Darwin portability and packaging. Preserve evidence before workspace or runner cleanup.

## Release-branch integration

[CI policy PR #2261](https://github.com/mcpdev80/baseharbor/pull/2261) merged normally in `92bc8047de973d421c3601271b2ce70e8521d58a` after the [required checks](https://github.com/mcpdev80/baseharbor/actions/runs/52011597890/job/160815911806) passed. It adds focused source and native onboarding associations for the macOS correction and its documentation. The Mac product changes use the separate protected [PR #2262](https://github.com/mcpdev80/baseharbor/pull/2262).

A later native Apple Silicon Podman Machine diagnostic used Core `5bb84faa28577453d08dd98e782a91ed0b33e69d` and the same Demo pin. With the documented Go and ORAS prerequisites, the local target, Core bootstrap and managed operator OIDC passed. The native app broker used the matching Linux arm64 image. Guided Medium returned ready and verified HTTPS, application Identity, PostgreSQL, Valkey and S3. Scoped app destroy verified app data deletion, removed the exact observed app network and preserved the shared services. The later end-to-end reruns below establish both diagnostic paths. The final candidate requires separate proof with the same qualified artifact inputs on both engines.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules). The [existing Main promotion PR](https://github.com/mcpdev80/baseharbor/pull/2258) stays in draft until accepted corrections are integrated and the candidate is re-frozen. Promote and publish only after every required final gate passes.

### Native diagnostics accepted

On genuine Apple Silicon, Core `0738678be8297da89631d9cfe739ccc3320e6b31` paired with Demo `057413ecc6d560842620163119fcfec56c24449c` proved Docker Desktop cold first start with the signed credential helper, managed operator consent, Guided Medium HTTPS and App Identity, PostgreSQL, Valkey and S3. Scoped app and Core destroy restored the native container, network and volume baseline. The shared Prometheus service reconciled with the same data volume. The authorized fixture retained one private recovery item and separately recorded image caches.

On the same genuine Apple Silicon machine, Core `02eb8e3813aa27ee5d0ff3c0ed229ac77c8f85c2` and the same Demo ran on the verified rootless Podman Machine. The native CLI and actual Linux arm64 broker image matched that Core source. First-owner OIDC, Guided Medium, HTTPS, PostgreSQL, Valkey, S3 and App Identity passed. App destroy removed the app-only footprint, route and all app Quadlet files. Core destroy restored the native resource and guest unit inventories. The Machine was stopped under its exclusive lease.

The correction merged normally in `447112324800761889621928272524590e9aaac2` after all [required product checks](https://github.com/mcpdev80/baseharbor/actions/runs/52014989553/job/160836180503) passed. Both Mac paths remain required on the exact frozen candidate under [0429-013](t-20261017-release-0-4-29-qualify.md).
