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
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2034]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2034@d90509ff3bc576b8b2d195512af6e4de41ceb7b4"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49371095945/job/151944085607", "https://github.com/mcpdev80/baseharbor/actions/runs/49372365623", "https://github.com/mcpdev80/baseharbor/actions/runs/49377479194/job/151968401813", "https://github.com/mcpdev80/baseharbor/commit/6f8b06deceb8f8e069c132d769b4ebf1e51a82f2"]
kanban_title: 0428-446 · Prepare Full Destroy image
---

- [x] t-20261214-targeted-full-destroy-runtime · Prepare the Full Destroy runtime image #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2034](https://github.com/mcpdev80/baseharbor/pull/2034)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49371095945/job/151944085607), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49372365623), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49377479194/job/151968401813), [proof 4](https://github.com/mcpdev80/baseharbor/commit/6f8b06deceb8f8e069c132d769b4ebf1e51a82f2)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261129-full-destroy-candidate-consent](t-20261129-full-destroy-candidate-consent.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2034](https://github.com/mcpdev80/baseharbor/pull/2034)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

The targeted Full Destroy job must supply an exact candidate artifact to the existing acceptance workflow. The previous dispatch built an engine-local image and failed when Core attempted ORAS verification before the test. Keep the existing isolated OCI registry, source verification, and test assertions. Limit the artifact build to targeted Full Destroy.

## Required checks and acceptance

- **Test binding** — Existing workflow validation. `WorkflowWiring.test_targeted_full_destroy_passes_one_exact_candidate_to_the_runtime_suite` checks that the staged artifacts and selected runtime use the same verified source.
- Require the selected workflow and aggregate checks on the Core PR. Record the targeted Docker run showing the exact Core and Demo commits, successful local OCI verification, and actual Full Destroy execution. Card 0428-358 retains the paired Podman Observability requirement.

## Exact runtime witness

[Core #2034](https://github.com/mcpdev80/baseharbor/pull/2034) passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49372343440/job/151949860335) at `4170b9ed67700a6e8d59cdc9ba82a4f2c03f5728`. The [targeted Docker run](https://github.com/mcpdev80/baseharbor/actions/runs/49372365623/job/151949756549) built and loaded the runtime artifact for Core integration `da87aa510b5b337284b99e00004bdf6bfe285adf` and used Demo `1424693feab626a2f9ad813a90054e5014558bbd`. The job verified the image through ORAS, observed the refusal of an unconfirmed candidate before mutation, and passed the actual Full Destroy fixture. The [paired Podman Observability result](https://github.com/mcpdev80/baseharbor/actions/runs/49371048111/job/151944987534) used the same Core and Demo revisions.

The workflow and its regression test were unchanged when #2034 was refreshed to head `d90509ff3bc576b8b2d195512af6e4de41ceb7b4` on accepted Core `2e5e75f7511c1dc1d22781ae43894478430afdf8`. The [required aggregate check](https://github.com/mcpdev80/baseharbor/actions/runs/49377479194/job/151968401813) passed. The protected [merge](https://github.com/mcpdev80/baseharbor/commit/6f8b06deceb8f8e069c132d769b4ebf1e51a82f2) has the tested tree `4d9cf742b805d1b2c502bb41170f0f3d217a581e`.
