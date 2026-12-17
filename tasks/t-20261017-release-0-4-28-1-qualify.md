---
id: t-20261017-release-0-4-28-1-qualify
type: acceptance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: qualify
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-prepare]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2180"]
sources: []
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49951347233", "https://github.com/mcpdev80/baseharbor/actions/runs/49951347233/job/153971928187", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653"]
kanban_status: closed
kanban_lane: closed
---

- [x] t-20261017-release-0-4-28-1-qualify · v0.4.28.1 · Pre-release: complete required candidate checks #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2180](https://github.com/mcpdev80/baseharbor/pull/2180)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233/job/153971928187), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-prepare](t-20261017-release-0-4-28-1-prepare.md)  
**Required by:** [t-20261017-release-0-4-28-1-publish](t-20261017-release-0-4-28-1-publish.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2180](https://github.com/mcpdev80/baseharbor/pull/2180)  
**Source:** 
<!-- /generated:links -->

## Goal

Obtain complete release-boundary validation for the frozen candidate.

## Scope and acceptance

- Require accepted preparation, acceptance of every scoped implementation/CI/docs/consumer task (including later-added scope), and explicit Maintainer authorization for the complete pre-release. Record that authorization and exact candidate/ecosystem matrix before dispatch.
- Use the existing pre-release workflow, canonical release requirements and original test owners. Inspect queued/running equivalent runs first; do not create a duplicate full run or a new proof system.
- Fix demonstrated failures and rerun only the failed or affected checks during diagnosis. Normal job results determine success; no manifests, evidence reuse or completed-run/job re-verification.
- Targeted/selected runs cover only their chosen scope. Complete validation executes every required test on the frozen ecosystem sources through normal workflow dependencies. No release-approved.json or other approval payload is required.
- Deliver exact approval origin, candidate/consumer SHAs, complete coverage, accepted exceptions if any and remaining failures. Do not claim release-ready with required coverage missing. No promotion or tagging under this card.

## Required checks

Normal required-job result checks and actual Docker/rootless Podman/consumer test execution. Not-required is justified, never synthetic PASS; no repeat whole matrix merely because one gate failed.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#qualify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. All fourteen scoped bug cards and any later-added scope must have accepted evidence or explicit release disposition. Real release binary fresh Docker rootless and Podman rootless, no test-only operator. Use existing candidate qualification, no parallel framework.

## Verified result

The maintainer authorized complete publication on December 16. The normal protected promotion qualified Core `9fa0bf6e7c0458cfd6daa28f73cbd92754792029` with tree `0d40a7900d5e28babeabf1ae1b046fc999fbb5ff` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. Rootless Docker and Podman stock runs each passed 17 groups on the byte-identical product sources before the CI-only fixes. Run 49951347233 accepted 32 authenticated unchanged checks from run 49936000123 and passed its required checks. Artifact 17071216594 binds the exact tree, Demo, PR 2180, target Main, qualified integration `0d217e84edf45de7c4e4b25ee4c1ffdc87ee8ae2`, two archive checksums and signed OCI index. The index hash, both Linux platform entries and the workflow signature were independently verified. [Required Main check](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233/job/153971973035) · [Qualification binding](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233/job/153971928187)
