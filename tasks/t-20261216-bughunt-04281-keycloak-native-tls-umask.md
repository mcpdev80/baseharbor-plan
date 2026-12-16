---
id: t-20261216-bughunt-04281-keycloak-native-tls-umask
type: bug
areas: [runtime, security]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-fresh-host-auth-deadend]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2098"]
sources: []
kanban_status: planned
kanban_lane: planned
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261216-bughunt-04281-keycloak-native-tls-umask · HF-16 · Keep the native Keycloak TLS projection readable under restrictive umask #task #release/v0-4-28-1 #status/planned #view/waiting #board/planned #area/runtime #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2098](https://github.com/mcpdev80/baseharbor/pull/2098)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2098](https://github.com/mcpdev80/baseharbor/pull/2098)  
**Source:** 
<!-- /generated:links -->

## Reproduction

Start a clean rootless Docker Core with the CLI process under umask 077. Native Keycloak fails to read `/run/baseharbor/tls/server.pem` and restarts. On the isolated test host the native TLS projection has mode 0600. The successful baseline core created the same derived file with mode 0644. The restrictive process mask was set in the test shell while authoritative installation state remained protected.

Observed with candidate `77a2d20eaad873f84d8afe87570067f6376f904b`. The unmodified production projection uses `os.WriteFile` with the nominal runtime file mode. The local package regression reproduces unrepaired 0600 mode when the projection already exists.

## Acceptance

- Preserve the authoritative PKI private-key permissions and existing protected state ownership. Write derived runtime files atomically at the existing container-readability mode, including replacement under a restrictive umask and recovery of a previously blocked install.
- Verify focused red and green tests and native rootless first-start/retry without permission workarounds. The tests must distinguish the protected PKI sources from the read-only runtime mount.
- Record exact source and current protected check evidence and leave publication gated on Marcel's later authorization.
