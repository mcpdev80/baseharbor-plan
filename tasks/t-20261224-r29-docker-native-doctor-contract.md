---
id: t-20261224-r29-docker-native-doctor-contract
card_number: "0429-051"
card_short_title: "Docker empty-host Doctor"
type: bug
areas: [ci, runtime]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Restore the existing native Docker acceptance workflow's actual empty-host engine/installation readiness preflight without…"
kanban_title: "0429-051 · Docker empty-host Doctor"
priority: high
depends_on: [t-20261224-r29-native-candidate-image-receipt]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2254"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2254"]
merge_heads: ["mcpdev80/baseharbor#2254@09e5a4550d4ea92abb0aa3f91e5a3684252f0f9d"]
---

- [x] t-20261224-r29-docker-native-doctor-contract · Docker empty-host doctor contract #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/ci #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2254](https://github.com/mcpdev80/baseharbor/pull/2254)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2254)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261224-r29-native-candidate-image-receipt](t-20261224-r29-native-candidate-image-receipt.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-demo-current-core-compatibility](t-20261224-r29-demo-current-core-compatibility.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2254](https://github.com/mcpdev80/baseharbor/pull/2254)  
**Source:** 
<!-- /generated:links -->

## Goal

Restore the existing native Docker acceptance workflow's actual empty-host engine/installation readiness preflight without weakening its positive rootless engine identity checks. Separate from 0429-050's image handoff.

## Scope and write ownership

- Allowed implementation paths: `.github/workflows/docker-runtime-acceptance.yml` (both doctor preflight/verification stanzas only), `scripts/test_ci_docker_runtime_doctor.py`, existing Docker engine/Doctor observation diagnostic fixtures, and the narrow actual `cmd/baha/doctor.go`/Doctor observation path if required to expose the existing selected-engine contract. Determine exact source/test paths and coordinate any scope expansion before implementation. Do not rewrite CLI application Doctor semantics, Go pins, image handoff receipt stanzas, broader install behavior or other workflows.
- `baha app doctor --json` requires an application and fails from clean VM rc2; `baha platform local doctor --json` succeeds but lacks the expected `docker_engine` field. Fix the real selected runtime/engine observation contract and both workflow consumers; a blind command swap or removing the engine assertion is insufficient.
- Preserve independent verified rootless engine identity (same selected socket/context/daemon ID before and after cleanup), required readiness fields, absent Core observation, no fallback to another privileged daemon, explicit typed failure when endpoint cannot be positively verified. No skipped gate, injected evidence, or alternate CI helper.

## Acceptance and required checks

- Reproduce old exact failure from an empty selected rootless Docker installation and prove actual current canonical Doctor/engine evidence against the expected schema. Positive genuine empty-host + verified engine scenario proceeds; wrong daemon, rootful host, missing/invalid/ambiguous engine identity, missing Core-readiness fact or unexpected installed Core fail closed. Verify both former call sites, not just one.
- **Test binding:** contract — extend the existing `scripts/test_ci_docker_runtime_doctor.py` contract and existing relevant CLI Doctor tests; preserve their current registration, select CI-policy/actionlint/planner and appropriate native Docker runtime route. Name exact tests, prove relevant and unrelated path selection, execute native empty-host preflight and same-engine readback on exact candidate, then existing affected acceptance. No fake green workflow or blanket CI rerun.

## Evidence and dependencies

See [native bug hunt](../evidence/v0.4.29-native-runtime-bughunt-2026-12-24.md). Wait for 0429-050 because it owns the same workflow file, itself following the running 0429-045. Use one product PR and ordinary protected review, no separate helper PR or release authorization. No dependency back on 0429-014.

### Exact native Docker witness (2026-12-26 UTC)

- Candidate `mcpdev80/baseharbor#2254@09e5a4550d4ea92abb0aa3f91e5a3684252f0f9d`, tree `d22d3abfe69e75f0f6d7c38769eebb3fad1bcab4`, current `develop` `fd263f71dd257d8f1dbf8bf2871a7b73c8843490`. Native dedicated Docker QA VM3101, exclusive lease, non-root selected rootless daemon, complete empty rootful/rootless container/volume inventory and default networks before/after. Go 1.27.5, exact stamped candidate binary `49bcd6c31ddb8b7f42973fb2e99a575e276a1e12ab0e12a4221f6b75fa45f1e8`, candidate runtime image `sha256:2428cf856d32f6abf256b6d5e734477646a277ac7b68304d982c5180edd8c6a2`, in-image checksum and version verified.
- Both exact current workflow shell bodies (only private output destinations relocated) actually passed: `runtime_preflight` 04:05:03Z and `runtime_detection` 04:05:24Z. Independent actual selected Docker daemon ID identical before/after reset; exact selected rootless Unix socket; both Doctor JSON reports byte-identical SHA-256 `6596cbe7d55459fd8a8fb03c5e47501f00e50af7b2f3e050dc0c9aeff3dd5fe2`, `docker_engine.verified=true`, `mode=rootless`, same daemon and endpoint, report `ready=false`, exactly unique `os`, `Docker engine`, `core-deployment` checks all `ready=true`. Historical 050 clean-host app Doctor rc2 evidence remains distinct; this is actual current corrected positive witness, not a forged hosted workflow result.
- Actual affected native named tests, same exact candidate: `TestRepositoryComposeWorkloadOnlyLifecycleInCI` **PASS 261.86s** (previous failing lifecycle case), `TestRepositoryWorkflowRealLifecycle` **PASS 178.20s**, `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI` **PASS 301.82s**, `TestRepositoryBuildWorkloadRebuildsSourceChangesInCI` **PASS 221.66s**. Original local wrapper's fifth selector targeted the wrong package (`./cmd/baha`: no tests to run; overall rc1, verified clean teardown 04:23:19Z); subsequent malformed `-p1` invocation was setup-only too. Both negative setup receipts are retained, neither counts as execution. Correct exact canonical package `./internal/application`, `go test -p 1 ...`, `TestMultiInstanceComposeLifecycleInCI` **RUN/PASS 21.63s**, rc0, verified cleanup and release 04:33:14Z. The separately isolated fifth uses the same canonical source tree and independently reverified same selected daemon; it does not consume a candidate image. No successful test was repeated.
- Native raw witness: dedicated Docker QA artifact `baseharbor-051-native.uaiXAe1A` (`preflight/docker-engine-preflight.json`, `preflight/docker-doctor.json`, `candidate-runtime-receipt/runtime-image-receipt.json`, `source.txt`, `results.tsv`, named per-test `artifacts/*/gate.log`, corrected fifth `artifacts/TestMultiInstanceComposeLifecycleInCI-canonical-invocation/{gate.log,run.log,cleanup-verified}`, original wrong selector/setup logs preserved). Normal hosted required checks and independent reviewer/merger remain authoritative; these local actual target-specific witnesses are not full hosted release qualification or permission to merge. No lane/acceptance/resolution change.
