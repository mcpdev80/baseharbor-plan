---
id: t-20261116-r28-bug-capability-permissions
card_number: "0428-291"
card_short_title: "Scope inferred provider grants"
type: bug
areas: [security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: "Luna (handoff; no active worker)"
kanban_status: wait
kanban_lane: wait
kanban_summary: RabbitMQ is listed as replaceable Compose infrastructure yet Messaging Queue was not preselected; baha app init proposed…
kanban_title: 0428-291 · Scope inferred provider grants
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1865", "mcpdev80/baseharbor#1864"]
sources: []
blocker: ""
wait_reason: "PR #1864 needs a safe clean candidate and qualification."
resolution: ""
evidence: []
---

- [ ] t-20261116-r28-bug-capability-permissions · Scope inferred provider grants #task #release/v0-4-28 #status/wait #view/wait #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** Luna (handoff; no active worker) · **Priority:** high  
    **PR:** [baseharbor#1865](https://github.com/mcpdev80/baseharbor/pull/1865), [baseharbor#1864](https://github.com/mcpdev80/baseharbor/pull/1864)  
    **Waiting:** PR \#1864 needs a safe clean candidate and qualification.  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (handoff; no active worker)  
**Priority:** high  
**PRs:** [baseharbor#1865](https://github.com/mcpdev80/baseharbor/pull/1865), [baseharbor#1864](https://github.com/mcpdev80/baseharbor/pull/1864)  
**Source:** 
<!-- /generated:links -->

## Goal

RabbitMQ is listed as replaceable Compose infrastructure yet Messaging Queue was not preselected; `baha app init` proposed `object-storage.s3/v1 runtime.create` for all 12 workload services despite no identified S3 capability. Distinguish a conservative optional toggle from a false detection; avoid universal runtime grants.

## Reproduction (2026-11-16 J-Commerce live test)

Init J-Commerce and inspect queue default, Runtime API operation discovery and list of services allowed to use `runtime.create` including caddy/cadvisor/prometheus.

## Acceptance

- When replaceable RabbitMQ is positively identified, preselect Messaging Queue with a reason; absent or ambiguous evidence leaves it optional and unselected. Queue selection must not broaden runtime.create grants.
- Ensure provider suggestions and default selections are consistent with confidence and show why. Runtime operation grants are least privilege, tied to observed consumers or affirmative explicit selection. No automatic broad permission to unrelated services; negative security tests.
- Preserve existing BaseHarbor safety, immutable candidate consent, source ownership and shared-provider isolation. Never bypass preflight or delete foreign resources.
- Include positive/negative regressions and classify baseline-red vs candidate-green.

## Required checks and CI mapping

- Discover all affected existing tests; implement smallest causal regression and register it in existing package tests / PR-gate selection. Prove touched paths select the test and unrelated paths do not trigger unnecessary full native gates.
- Capture exact SHA, test ID, actual CI check/trigger and passing run URL. Where behavior is common to Docker and rootless Podman, produce independent native evidence in existing appropriate integration/release qualification gates. No separate CI framework.
- Reproduction is local user evidence; its observations must be verified in code before declaring a product fix.

## Mandatory regression and existing-green-test audit

- **Investigate the green-test gap before implementing the fix:** identify all existing unit, contract, integration, native Docker, native rootless Podman and release/guided journey tests that *claim or should claim* this behavior; record exact test IDs, assertions, fixtures, mocks, skipped paths, CI selectors, job names and actual run evidence. Do not infer coverage from a green check.
- Prove whether the existing green test path actually executed the failing behavior and rejected it (including Compose detection -> generated manifest -> apply/preflight -> interrupted deployment -> app destroy -> installation destroy where relevant). Classify each gap: missing test, too-weak assertions, fixture mismatch, skipped/conditional path, wrong CI mapping, or actual product regression.
- **Red-first proof is mandatory:** add a deterministic reproduction that fails against the affected current baseline with the exact J-Commerce failure mode, then passes on the candidate. A test that remains green on the broken baseline cannot close the bug.
- Validate the changed test is discovered and executed in the *real* appropriate hosted CI check with a positive path-selection proof; show that unrelated changes do not relaunch costly native suites. Capture exact commit SHA, test ID, check name, selector/trigger, run URL and assertion result. Never count a skipped, mocked-only or non-executed assertion as native PASS.
- Where lifecycle behavior is supported for both engines, provide independent native Docker and rootless Podman verification, using existing acceptance/release qualification runs rather than adding duplicate heavyweight PR gates. Do not change gate/permission/security semantics merely to turn tests green.

## Dependencies and file ownership

- Coordinate shared CLI, wizard, lifecycle and provider files with existing v0.4.28 CLI redesign owners; no competing writes or blanket permissions.

## Handoff

- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.
status_note: "owner-verified order 06:5xZ: #1865 ACCEPT c651db3/run 45868149534 (merge HELD under freeze, comment 7199319282); consumer chain #1864 <- #1865: requalify #1864 only after actual baseline landing + fresh consumer exact-head CI"

## Handoff to Codeman (2026-11-29)

PR #1864 is open at b9675cc0b6dc and behind develop. The prior handoff flags foreign commits and disjoint ancestry. Inspect the protected workspace and consider a fresh replacement branch/PR under repository rules; no force push. Preserve original evidence.

## Historical Plan acceptance disposition — 2026-11-30

Plan PR #144 proposed the explicit RabbitMQ criterion above; it is recorded here without changing this card’s existing owner or wait state. Product PR #1864 remains open and requires its own current candidate and qualification.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#144](https://github.com/mcpdev80/baseharbor-plan/pull/144) was closed after its intended RabbitMQ criterion was added to this current card and the unrelated old stack was separately dispositioned. Its head `1f577784798154c2edc8aee59bcdfe7fc577fea9` and branch history remain available. Product #1864 remains open and unaccepted.
