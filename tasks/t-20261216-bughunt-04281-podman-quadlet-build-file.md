---
id: t-20261216-bughunt-04281-podman-quadlet-build-file
type: bug
areas: [runtime]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2159", "mcpdev80/baseharbor#2158"]
sources: []
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: HF-36 · Resolve Podman Quadlet build definitions from their context
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49844319338", "https://github.com/mcpdev80/baseharbor/actions/runs/49844283158"]
---

- [ ] t-20261216-bughunt-04281-podman-quadlet-build-file · HF-36 · Resolve Podman Quadlet build definitions from their context #task #release/v0-4-28-1 #status/active #view/active #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49844319338), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact hotfix candidate `971aa78f312b816699a2e25c80b7c7aa5fd27c1f` failed the Config Matrix developer-core case on a native rootless Podman 5.7.0 host. Quadlet invoked the Valkey build with `--file Dockerfile` from the user manager's working directory. Podman read an unrelated Dockerfile there, which expected a Go module, and the Valkey build and dependent service failed. The Valkey definition in the selected build context contains no `COPY go.mod` instruction.

The focused renderer regression failed before the change. With the local corrected renderer, the same retained Target regenerated its native Quadlet with the absolute file under its selected build context. The build finished successfully and the Valkey service started. The developer-core workload reached READY, its preflight and Doctor passed, and normal consented teardown completed. Protected integration still needs its normal verification.

## Acceptance

- Resolve the default and relative definitions against the selected Compose build context and preserve explicitly absolute files.
- Verify the actual generated Quadlet and resulting Valkey service on native rootless Podman, and continue the existing lifecycle on the retained Target.
- Integrate the focused fix and regression on the hotfix and develop branches using the existing selected checks.

## Test binding

`TestRenderComposeProjectQuadletsResolvesDockerfileAgainstBuildContext` is discovered by `go test` in `internal/providers/runtime/podman`. The affected native Podman checks and Demo reference journey exercise the generated build unit with its real runtime.
