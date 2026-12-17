---
id: t-20261217-hotfix-release-qualification-manifest
type: bug
areas: [testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: critical
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2182", "mcpdev80/baseharbor#2181"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-46 · Require the release qualification manifest
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49936000123", "https://github.com/mcpdev80/baseharbor/pull/2180", "https://github.com/mcpdev80/baseharbor/actions/runs/49951347233", "https://github.com/mcpdev80/baseharbor/actions/runs/49951347233/job/153971928187", "https://github.com/mcpdev80/baseharbor/actions/runs/49954165132"]
---

- [x] t-20261217-hotfix-release-qualification-manifest · HF-46 · Require the release qualification manifest #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2182](https://github.com/mcpdev80/baseharbor/pull/2182), [baseharbor#2181](https://github.com/mcpdev80/baseharbor/pull/2181)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49936000123), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2180), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233/job/153971928187), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49954165132)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2182](https://github.com/mcpdev80/baseharbor/pull/2182), [baseharbor#2181](https://github.com/mcpdev80/baseharbor/pull/2181)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The first promotion run completed successfully on the frozen v0.4.28.1 Core and Demo. The job that binds the candidate tree, Demo pin, archives and signed OCI index into the qualification manifest was skipped. The required Main check nevertheless succeeded, leaving the publication workflow without the mandatory manifest. The same symptom occurred in v0.4.28. Its historical one-release recovery remains documented separately. [v0.4.28 recovery](t-20261215-recover-release-artefact-binding.md)

## Acceptance

- Allow the binding job to run after every required input succeeds, including when unrelated optional checks were skipped.
- Fail the required promotion check if GitHub Actions did not upload the mandatory qualification manifest.
- Preserve immutable source, tree, Demo and artifact verification. Reuse authenticated unchanged runtime evidence and record any checks that still execute.
- Forward-port the fix to develop. Verify the manifest and normal protected promotion before tagging.

## Verified result

Hotfix and Develop merged with their protected checks green. The formal binding job uploaded qualification artifact 17071216594. The protected Main release check passed after verifying its reported artifact ID. The tag workflow used the same exact qualification and published successfully. [Qualification](https://github.com/mcpdev80/baseharbor/actions/runs/49951347233) · [Publication](https://github.com/mcpdev80/baseharbor/actions/runs/49954165132)
