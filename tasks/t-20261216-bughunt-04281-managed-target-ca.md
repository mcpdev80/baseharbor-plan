---
id: t-20261216-bughunt-04281-managed-target-ca
type: bug
areas: [access, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2116", "mcpdev80/baseharbor#2118", "mcpdev80/baseharbor#2119"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c"]
---

- [x] t-20261216-bughunt-04281-managed-target-ca · HF-17 · Trust the selected Target’s managed operator CA in the standard XDG layout #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2116](https://github.com/mcpdev80/baseharbor/pull/2116), [baseharbor#2118](https://github.com/mcpdev80/baseharbor/pull/2118), [baseharbor#2119](https://github.com/mcpdev80/baseharbor/pull/2119)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2116](https://github.com/mcpdev80/baseharbor/pull/2116), [baseharbor#2118](https://github.com/mcpdev80/baseharbor/pull/2118), [baseharbor#2119](https://github.com/mcpdev80/baseharbor/pull/2119)  
**Source:** 
<!-- /generated:links -->

## Reproduction

Managed Keycloak bootstrap writes its CA beneath the selected Target in the default XDG data root. With that file as the sole trust anchor the existing CLI login path produced no authorization URL. The exact local regression also exercises later verification of the persisted operator session. With an explicit installation state directory the existing writer and reader already used the same path.

## Acceptance

- Use the selected Target’s generated CA for managed PKCE login and retrospective session verification. Retain the explicit certificate precedence, installation-local compatibility and verified HTTPS.
- Prove the existing explicit state layout and the selected Target XDG layout in the production login integration test. Verify fresh stock Demo enrollment and its subsequent authenticated CLI calls on both engines.

## Evidence

The package regression fails without the selected Target CA mapping and passes against the corrected production path in both state layouts. The protected CI registration runs planner and policy checks without container jobs. The product checks select the existing native onboarding and lifecycle jobs on both engines. [Protected coverage registration](https://github.com/mcpdev80/baseharbor/actions/runs/49723636389) · [Exact Core product checks](https://github.com/mcpdev80/baseharbor/actions/runs/49724069311)

The protected pair on both rootless engines verified the managed first owner in the selected fixture Target and passed the native Config Matrix using authenticated CLI app operations. The later issuer form failure occurs during renewal after those commands and is tracked under HF-21. The production CA-path regression and both native onboarding and lifecycle checks passed independently. [Docker stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)
