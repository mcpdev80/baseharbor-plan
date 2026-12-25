---
id: t-20261224-r29-full-observability-current-consent-fixture
card_number: "0429-067"
card_short_title: "Observability consent fixture"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Make the full-stack observability native fixture use its actual current typed repository apply consent instead of precomputing a…
kanban_title: "0429-067 · Observability consent fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2251"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2251"]
merge_heads: ["mcpdev80/baseharbor#2251@0cf40dc3cb04759ada0af501c3dcd5e815e512be"]
---

- [x] t-20261224-r29-full-observability-current-consent-fixture · Observability consent fixture #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2251](https://github.com/mcpdev80/baseharbor/pull/2251)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2251)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2251](https://github.com/mcpdev80/baseharbor/pull/2251)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the full-stack observability native fixture use its actual current typed repository apply consent instead of precomputing a stale acknowledgement before runtime initialization, without relaxing any product guard or downstream observability assertion.

## Scope and ownership

- Exact initial write path [cmd/baha/app_observability_acceptance_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/app_observability_acceptance_test.go) only. At exact Core ac352038, real Docker full observability gate with BASEHARBOR_OBSERVABILITY_ACCEPTANCE=1 and local OCI registry exact image failed 184.54s at line 213 with `provider change: stale-impact-consent` after actual runtime initialization and OpenBao verification. Lines 183–218 resolve and build impact plan before actual app up; live apply obtains a different current incomplete impact plan requiring two confirmations. This is correct fail-closed product behavior and a stale test-fixture acknowledgement.
- Reuse existing test-only `runRepositoryFixtureApply` in `cmd/baha/repository_runtime_fixture_test.go:30–100` for actual `--verbose app up` invocation, typed approval-required current non-destructive impact refusal, exact two-stage acknowledgement and one retry, and separately actual exact candidate digest binding when required. Preserve authenticated test operator and noninteractive context, exact consent and stale refusal, no destructive acknowledgement/new implicit refresh, no hardcoded digest, no change to helper or product authorization, no production implementation, broad workflow/CI edit or helper PR. If a distinct later failure appears, document exact evidence and route separately; do not suppress it.
- Preserve full downstream original observability and native security, provider log ingestion, workload signal and retention/restart assertions, OCI required image provenance and exact isolated authenticated cleanup. No skipped or reduced coverage. One card/one existing product PR.

## Acceptance and required checks

- Focused existing helper/unit regression and ordinary selected source checks; verify the fixture invokes the real command and does not inject a precomputed PlanID, uses existing typed current two-stage non-destructive acknowledgement and separate candidate proof, preserves absent/changed/stale refusal (no automatic stale refresh). No product auth change.
- **Test binding:** actual `TestObservabilityFullStackAcceptanceInCI` with `BASEHARBOR_OBSERVABILITY_ACCEPTANCE=1`, exact local OCI registry/image pin and existing native engine contract, both supported Docker and rootless Podman. Existing trusted `atomic/docker/observability` and `atomic/podman/observability` routes or authorized exclusive disposable-host QA route. Require exact corrected candidate real RUN/PASS of the full test, including all original post-apply checks, not just passing consent, no skip, aggregate-only claim or synthetic witness. Podman counterpart not yet observed; no earlier PASS claim.
- Record exact source SHA, engine, activation, real named outcomes, scoped cleanup and clean isolated native state. Exclusive QA leases only after existing queue terminal; no competing job, no foreign resource cleanup, no CI bypass.

## Evidence and dependencies

See [native observability consent fixture observation](../evidence/v0.4.29-observability-consent-fixture-2026-12-24.md). Separate one-file test scope disjoint from remaining 045/050–066; 066 corrects a distinct shared gateway runtime identity defect, not this consent path. No unproven dependency; mandatory accepted result for 014 before 011 candidate preparation. If the corrected full test reveals a distinct already-planned defect, retain actual evidence and acceptance gate rather than duplicate product work.
