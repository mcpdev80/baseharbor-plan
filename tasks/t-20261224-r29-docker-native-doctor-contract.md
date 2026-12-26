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
kanban_status: review
kanban_lane: review
kanban_summary: "Restore the existing native Docker acceptance workflow's actual empty-host engine/installation readiness preflight without…"
kanban_title: "0429-051 · Docker empty-host Doctor"
priority: high
depends_on: [t-20261224-r29-native-candidate-image-receipt]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2254"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-docker-native-doctor-contract · Docker empty-host doctor contract #task #release/v0-4-29 #status/review #view/review #area/ci #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2254](https://github.com/mcpdev80/baseharbor/pull/2254)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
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
