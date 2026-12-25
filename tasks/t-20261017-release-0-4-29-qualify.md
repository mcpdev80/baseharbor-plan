---
id: t-20261017-release-0-4-29-qualify
card_number: "0429-013"
card_short_title: "complete required candidate"
type: acceptance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: qualify
parent: v0.4.29
owner: ""
kanban_lane: planned
kanban_summary: Obtain complete release-boundary validation for the frozen candidate.
kanban_status: planned
kanban_title: "0429-013 · complete required candidate"
priority: normal
depends_on: [core-817, t-20261017-release-0-4-29-prepare, t-20261122-r29-target-policy-source-ingress-attestation-design]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-29-qualify · v0.4.29 · Pre-release: complete required candidate checks #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-prepare](t-20261017-release-0-4-29-prepare.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [core-817](core-817-audit-host-portability-architecture.md), [t-20261017-release-0-4-29-prepare](t-20261017-release-0-4-29-prepare.md), [t-20261122-r29-target-policy-source-ingress-attestation-design](t-20261122-r29-target-policy-source-ingress-attestation-design.md)  
**Required by:** [t-20261017-release-0-4-29-publish](t-20261017-release-0-4-29-publish.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Obtain complete release-boundary validation for the frozen candidate.

## Scope and acceptance

- Require accepted preparation, the platform audit, the scoped design deliverable and explicit Maintainer authorization for the complete pre-release. Record that authorization and exact candidate/ecosystem matrix before dispatch.
- Use the existing pre-release workflow, canonical release requirements and original test owners. Inspect queued/running equivalent runs first; do not create a duplicate full run or a new proof system.
- Fix demonstrated failures and rerun only the failed or affected checks during diagnosis. Normal job results determine success; no manifests, evidence reuse or completed-run/job re-verification.
- Targeted/selected runs cover only their chosen scope. Complete validation executes every required test on the frozen ecosystem sources through normal workflow dependencies. No release-approved.json or other approval payload is required.
- Deliver exact approval origin, candidate/consumer SHAs, complete coverage, accepted exceptions if any and remaining failures. Do not claim release-ready with required coverage missing. No promotion or tagging under this card.

### Mandatory fresh final v0.4.29 Bug Hunt

This is an additional explicit release-acceptance condition within the existing Qualification card, not an implementation card or a second product PR. After the current exploratory QA run has ended, its owned test resources are reconciled and its leases released, and every existing required finding through 0429-070 and any subsequent genuine release blocker under the frozen scope has accepted evidence and is integrated into the frozen Core/Demo candidate from 0429-011, run a fresh complete native Bug Hunt. Do not start it on a partially fixed tree. Use the existing separately authorized dedicated disposable Docker and rootless Podman test hosts under their normal exclusive leases; no concurrent tests on the same host, no production changes and no cleaning unrelated resources. Both independent engine lanes may run in parallel when their leases permit. Verify clean baseline resource ownership, exact engine identity/versions, selected runtime, candidate binary/image revision and digest, Core commit/tree and Demo source/Core pin; record test environment and toolchain. Private lab identifiers, credentials and raw sensitive logs stay outside the public planning repository.

- Derive a concrete complete per-engine execution checklist from the current frozen release requirements, exact product/Demo workflows and the prior QA inventory, including distinct native original, provider and supplemental/targeted gates, not just the PR-selected subset or the tests that previously failed. On both actual supported engines run the repository lifecycle, backend-ready workload, workload-only lifecycle, rebuild and multi-instance tests (the five original named tests in [the native Bug Hunt](../evidence/v0.4.29-native-runtime-bughunt-2026-12-24.md)); reproduce the clean-host engine/Doctor and exact candidate image handoff. Include all existing applicable provider gates (including real OpenBao HA and single-control-plane recovery, Loki/Alloy log ingestion, all data providers, auth/identity, observability and resource/security/cleanup suites), supplemental native/Core-less tests (including the activated Renovate volume recovery fixture), and the standalone paired Demo's full applicable static and real Docker/Podman application journeys and acceptance gates. Include all other required supported platform checks through their existing routes, retaining genuine WSL2 and Darwin portability boundaries, not inventing deferred Mac runtime support. Inventory newly required cases from accepted product fixes; retain exact regression and genuine negative-path assertions.
- Include the complete actual developer-facing CLI journeys on both supported native engines using only currently supported commands and ordinary documented authorization: fresh install, Doctor, init, plan, up, status, inspect, update, backup, isolated restore, down and destroy (including real supported Demo/application flows, content/data verification and scoped cleanup). Derive exact supported command forms from the final source and current documented contract; verify actual effect and expected negative cases, not a help screen, mock or old candidate result. Preserve the final test inventory and separate any unsupported command explicitly rather than inventing support.
- Produce a per-row actual checklist: Core SHA/tree and Demo pin/SHA, binary/image digest, runtime/engine, named gate and test/command, existing activation/trigger, start/end, native execution and result, and sanitized assertion/evidence link. For every required native test, actual RUN/PASS (or structured equivalent for non-Go journeys) is mandatory, including actual Podman when Docker passed. Missing/unselected/skipped/cancelled or opaque aggregate green is not acceptance. Record expected negative-case behavior without treating an actual unexpected failure as PASS. The existing hosted release qualification and all required protected checks remain mandatory; local Bug Hunt evidence is not a substitute or authorization to release. Use the one existing full hosted candidate qualification for that frozen candidate, not an additional identical hosted run or unrelated product CI after every fix.
- If a new defect is found, record the exact primary failure and cleanly distinguish secondary residue/infrastructure and unproven hypotheses. Under the frozen release scope, move non-blocking discoveries to inactive v0.4.30 or later. Only a documented and reproduced genuine blocker to the existing supported contract or required qualification may use the existing technical decision and bounded product workflow to extend 0429-014's prerequisite chain, reopen previously accepted 014/011/013 as needed, and retain 012 blocked. No duplicate helper PR, fabricated PASS, skipped test, arbitrary timeout expansion or manual bypass. Allow other independent product cards/engine tests to continue. After fixes are actually merged and accepted, rebuild and re-freeze exact integrated Core/Demo inputs; rerun failed/affected checks during diagnosis, then complete fresh Bug Hunt coverage on the resulting final frozen candidate. Prior candidate runs cannot establish the final candidate's complete coverage. Do not repeat an identical completed or equivalent in-progress full run on the same exact candidate. Keep explicit status for outstanding gates, concrete owner and next resumption condition; do not close this card merely because one report was delivered.
- Final acceptance requires the full fresh Bug Hunt and complete normal protected candidate qualification both accepted for the same final immutable inputs, zero unresolved release-critical defects, no failed required protected check and no missing native evidence. Publish only the evidence/acceptance disposition in this card; separate explicit Maintainer promotion/tag/publication approval remains mandatory. This condition is not a new release authorization.

## Required checks

Normal required-job result checks and actual Docker/rootless Podman/consumer test execution. Not-required is justified only outside the required scope, never synthetic PASS; the mandatory fresh full final Bug Hunt must cover every required gate on the exact final candidate. No repeat whole matrix merely because one gate failed during diagnosis.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#qualify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Run the one existing full hosted candidate qualification only once for a frozen candidate, plus the required fresh complete native Bug Hunt after all findings are integrated. Use their actual distinct results; use targeted diagnosis for affected failures, never another helper PR. A changed candidate needs fresh required final coverage; identical completed or equivalent running work is not duplicated. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
