---
id: t-20261214-targeted-full-destroy-runtime
card_number: "0428-446"
card_short_title: Prepare Full Destroy image
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2034]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49371095945/job/151944085607", "https://github.com/mcpdev80/baseharbor/actions/runs/49372365623"]
kanban_title: 0428-446 · Prepare Full Destroy image
---

- [ ] t-20261214-targeted-full-destroy-runtime · Prepare the Full Destroy runtime image #task #release/v0-4-28 #status/active #view/active #area/ci #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2034](https://github.com/mcpdev80/baseharbor/pull/2034)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49371095945/job/151944085607), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49372365623)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261129-full-destroy-candidate-consent](t-20261129-full-destroy-candidate-consent.md)  
**Priority:** high  
**PRs:** [baseharbor#2034](https://github.com/mcpdev80/baseharbor/pull/2034)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

The targeted Full Destroy job must supply an exact candidate artifact to the existing acceptance workflow. The previous dispatch built an engine-local image and failed when Core attempted ORAS verification before the test. Keep the existing isolated OCI registry, source verification, and test assertions. Limit the artifact build to targeted Full Destroy.

## Required checks and acceptance

- **Test binding** — Existing workflow validation. `WorkflowWiring.test_targeted_full_destroy_passes_one_exact_candidate_to_the_runtime_suite` checks that the staged artifacts and selected runtime use the same verified source.
- Require the selected workflow and aggregate checks on the Core PR. Record the targeted Docker run showing the exact Core and Demo commits, successful local OCI verification, and actual Full Destroy execution. Card 0428-358 retains the paired Podman Observability requirement.
