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
prs: []
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c"]
---

- [ ] t-20261216-bughunt-04281-managed-target-ca · HF-17 · Trust the selected Target’s managed operator CA in the standard XDG layout #task #release/v0-4-28-1 #status/active #view/active #area/access #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c)  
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

Managed Keycloak bootstrap writes its CA beneath the selected Target in the default XDG data root. With that file as the sole trust anchor the existing CLI login path produced no authorization URL. The exact local regression also exercises later verification of the persisted operator session. With an explicit installation state directory the existing writer and reader already used the same path.

## Acceptance

- Use the selected Target’s generated CA for managed PKCE login and retrospective session verification. Retain the explicit certificate precedence, installation-local compatibility and verified HTTPS.
- Prove the existing explicit state layout and the selected Target XDG layout in the production login integration test. Verify fresh stock Demo enrollment and its subsequent authenticated CLI calls on both engines.
