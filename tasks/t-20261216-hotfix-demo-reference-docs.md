---
id: t-20261216-hotfix-demo-reference-docs
type: bug
areas: [docs, demo]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#202"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-demo/actions/runs/49714809393", "https://github.com/mcpdev80/baseharbor-demo/commit/7322fa6ee21f4c74f549c4243581bd5b5a28a750"]
---

- [x] t-20261216-hotfix-demo-reference-docs · Correct Demo source selection and managed onboarding instructions #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/demo #area/docs #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor-demo#202](https://github.com/mcpdev80/baseharbor-demo/pull/202)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49714809393), [proof 2](https://github.com/mcpdev80/baseharbor-demo/commit/7322fa6ee21f4c74f549c4243581bd5b5a28a750)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor-demo#202](https://github.com/mcpdev80/baseharbor-demo/pull/202)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the Demo README describe the current hotfix pair and give executable instructions for the managed first-owner and acceptance journeys.

## Reproduction and scope

- The README at Demo commit `0a6f133713a8005da4b9f3bf97d9ea86051b3e39` names v0.4.27, advertises a published-release check which passes the default reference as `BASEHARBOR_SOURCE_REF`, and starts a fresh Demo before documenting the first managed operator. The installer takes its source-build branch for any explicit source reference. The documented example therefore does not select the published release.
- Document explicit published-tag mode, exact candidate SHA mode, and local managed enrollment on the correct Target. Explain where the immutable Demo pin lives. Retain the Demo's existing default Core pin and avoid circular release pins.
- Keep the implementation and native coverage in the existing reference runner and dedicated team-authority workflow.

## Required checks

- **Test binding:** existing Demo documentation-diff selection and source check. Compare the documented variables against the installer, run Bash syntax validation of the examples, and require the protected Demo PR aggregate.
- The release preparation uses the exact merged Demo source and existing complete native runs on Docker and Podman.

## Public status history and evidence

- 2026-12-16: Historical compatibility text and incorrect release-mode invocation verified directly in the [Demo README](https://github.com/mcpdev80/baseharbor-demo/blob/0a6f133713a8005da4b9f3bf97d9ea86051b3e39/README.md) and [installer](https://github.com/mcpdev80/baseharbor-demo/blob/0a6f133713a8005da4b9f3bf97d9ea86051b3e39/scripts/install-baseharbor.sh).

- 2026-12-16: [Demo #202](https://github.com/mcpdev80/baseharbor-demo/pull/202) corrected the examples on candidate `7e13c3c060103d3d0e0c70a9d6883ca1c9eb8eaa`. Every Bash example parsed. Technical self-review checked fresh managed enrollment against the Core guide and published-tag versus source behavior against the actual installer. [Protected Demo PR Selected Checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49714809393/job/153143822874) passed, selecting the existing documentation-only route. The release freeze will use merged Demo revision [7322fa6](https://github.com/mcpdev80/baseharbor-demo/commit/7322fa6ee21f4c74f549c4243581bd5b5a28a750), whose tree matches the tested head and differs from the prior Demo revision only in the README.
