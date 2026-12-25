---
id: t-20261225-r29-trusted-consent-lifecycle
card_number: "0429-071"
card_short_title: "Trusted consent lifecycle"
type: bug
areas: [testing, security, runtime]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Correct a proven, reusable protected CI-policy limitation that prevents required MCP update/repair consent and candidate…"
kanban_title: "0429-071 · Trusted consent lifecycle"
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2252"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2252"]
merge_heads: ["mcpdev80/baseharbor#2252@f67caef528a5dfac439176573285d1c0671fda8f"]
---

- [x] t-20261225-r29-trusted-consent-lifecycle · Trusted consent lifecycle #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2252](https://github.com/mcpdev80/baseharbor/pull/2252)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2252)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-mcp-native-fixture-isolation](t-20261224-r29-mcp-native-fixture-isolation.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2252](https://github.com/mcpdev80/baseharbor/pull/2252)  
**Source:** 
<!-- /generated:links -->

## Goal

Correct a proven, reusable protected CI-policy limitation that prevents required MCP update/repair consent and candidate lifecycle fixes from receiving ordinary trusted coverage. Preserve exact existing checks and protected authority; unknown or mixed changes outside the narrowly reviewed semantic adapter remain unresolved. This is a genuine frozen-release blocker, not a feature or a per-PR approval.

## Scope and ownership

- Write set: `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, and the existing focused tests `scripts/test_pr_gate_plan.py`, `scripts/test_pr_gate_coverage.py`, `scripts/test_pr_native_gate_plan.py`. Do not modify product source, the existing 061 PR, protected workflows/repository rules, variable/minimum approvals, runtime runner, catalog entries or unrelated tests. One independent reusable policy PR, ordinary existing CI and reviewer. No helper PR or one-off path/digest exemption for 061.
- Add a base-owned, fail-closed semantic classifier for the existing typed consent-forwarding seam in `cmd/baha/mcp.go` and `cmd/baha/mcp_tools.go`: only append the exact optional caller-supplied `confirm_candidate` field to the existing typed update/application input and match the exact forwarding statement to the unchanged protected candidate-consent helper in the respective unchanged update/repair handler. Compare exact protected base and actual merged integration blobs, permit only structured field alignment and the matched insertion; preserve all other code, field order/types/tags, tool descriptions, flags, authorization, targets, handler/resolver/application calls and helper implementation byte-for-byte. Require exact existing full MCP fixture path modified and exact base-owned gate/native floor. Allow an independently valid single operation; reject missing/duplicated/unmatched field or forward, invention of a digest, other token/field/code changes, altered helper, missing/deleted/renamed source/fixture, changed target/integration identity, unsafe broad or unsupported route. The candidate cannot approve itself or alter the required native floor. No per-PR SHA patch allowlist or general mixed-file bypass.
- Independently add the reviewed lifecycle family for `cmd/baha/app_update.go` and `cmd/baha/app_doctor_repair.go` to existing protected trusted-family inheritance, with only anchored explicit base names and reviewed platform suffixes, not generic `app_*`, arbitrary splits/suffixes, `_test.go` or unrelated authorization. Require protected exact both-engine atomic lifecycle, backup/restore and data-capability gates plus integration coreless lifecycle, and native both-engine coreless/data-capabilities. Exact existing ownership/minima retain precedence. Each exact gate/native definition and narrow source surface must come from the protected catalog; missing, wrong, duplicate or untrusted routes fail closed. Native selection independently consumes exact trusted planner artifact, rejects stale/missing/incomplete gate identity, no candidate-defined minima. Preserve all prior coverage and required checks.

## Acceptance and required checks

- Reproduce normal self-landing with actual protected develop planner at exact base and actual integration candidate: policy-only changes select existing CI executor/policy/planner/receipt-execution validation, no product source, no product acceptance assertion. All required ordinary hosted checks and focused planner/coverage/native-selector tests green. Baseline-only failures must be distinguished from new regressions, never waive required checks.
- Replay real historical 061 changed source/test blobs from 9a0b4fdf on the exact protected base without changing its live worktree/PR; prior planner unresolved mixed registration, corrected protected classifier resolves only exact typed adapter with unchanged existing static MCP, both atomic data-capabilities, both integration coreless lifecycle and CLI/package/contract checks. Independently verify native matrix includes both engines' coreless/data-capabilities/environment-destroy; no loss of any prior gate. Repeat against current candidate/base identities as necessary. Prove lifecycle family separately selects all exact protected both-engine routes above. No synthetic native PASS or candidate authorization.
- Adversarial regressions cover unknown source, path spoof or unsupported suffix, unrelated mixed token/guard/authority/description or resolver alteration, fabricated digest, missing/unpaired/duplicated field or forwarding, helper mutation, broadened/malformed diff, wrong or stale base/integration/artifact, deleted fixture/source, missing/wrong/duplicate protected surface/gate/runtime and one-engine downgrade. Existing trusted family behavior and coverage precedence preserved.
- After normal accepted policy merge 061 continues its existing #2240, with its exact product scope and independent actual named `TestMCPGenericClientRealApplicationLifecycle` on Docker and Podman (`BASEHARBOR_MCP_LIFECYCLE_ACCEPTANCE=true`), original security/consent/significant negative cases, normal protected CI and review. 071 never satisfies those product tests or permits a product merge. Do not waive explicit missing/stale/foreign candidate consent before mutation or use a test-only workaround.

## Evidence and dependencies

See [protected consent-lifecycle routing evidence](../evidence/v0.4.29-trusted-consent-lifecycle-2026-12-25.md). 071 is the separately required reusable protection-policy defect, demonstrated after scope freeze by actual mixed registration blocker of 061. It has no new product prerequisite. 061 acceptance waits on accepted 071; preserve its same PR and existing worktree. 0429-014 waits on both outcomes; final freeze/qualification/publication remain gated. No v0.4.30 activation.
