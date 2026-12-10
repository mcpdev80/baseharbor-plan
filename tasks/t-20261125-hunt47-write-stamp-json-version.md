---
id: t-20261125-hunt47-write-stamp-json-version
card_number: "0428-347"
card_short_title: "stamp writer release in state"
type: bug
areas: [cli, deployment]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: review
kanban_lane: review
kanban_summary: Version-gate diagnostics can name the release that wrote the state. Candidate-version verification is tracked independently in…
kanban_title: 0428-347 · stamp writer release in state
priority: low
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1985"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/develop/cmd/baha/update_mutation.go
---

- [ ] t-20261125-hunt47-write-stamp-json-version · 0428 hunt H-V47: versioned state does not identify the release that wrote it #task #release/v0-4-28 #status/review #view/review #area/cli #area/deployment #kind/bug
    <!-- generated:card -->
    **Priority:** low  
    **PR:** [baseharbor#1985](https://github.com/mcpdev80/baseharbor/pull/1985)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/develop/cmd/baha/update_mutation.go)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Priority:** low  
**PRs:** [baseharbor#1985](https://github.com/mcpdev80/baseharbor/pull/1985)  
**Source:** 
<!-- /generated:links -->

## Summary

Version-gate diagnostics can name the release that wrote the state. Candidate-version verification is tracked independently in 0428-418.

## Scope

- In scope:
  - A `written_by` release field (or reuse of an existing digest-bearing structure) on the versioned state writers: `internal/deployment/target.go:19` (config), `deployment_store.go:19` (record), `internal/capability/registry.go:16`, `internal/hosttrust/hosttrust.go:20`, `internal/externalprovider/store.go:16`, `internal/runtime/control_plane_credentials.go:132-155`, `internal/application/{backup,update,recovery}_metadata.go`, `internal/devgateway/gateway.go:23`, `internal/exposure/caddy.go:25`, `internal/serviceaccess/pki.go:525`. Intake witness: `git grep -l written_by` hits ONLY `cmd/baha/agent.go` (the agent report struct), never a state writer.
  - Version-gate errors include the writer stamp when present; keep this portion dependent on 0428-351's message-surface work.
- Out of scope:
  - Direction/next-action wording of the gates themselves (0428-345 — dependency).

## Acceptance

- State writers persist the release identity they were written by; loaders surface it in mismatch diagnostics (no behavior change for matching versions).
- No format break for existing files: unknown/missing stamp loads as "unrecorded" (forward-compatible `omitempty`).
- Candidate machine-version verification was split into independent card 0428-418, which owns `cmd/baha/update_mutation.go` and `cmd/baha/update_mutation_test.go`.

## Required checks

- **Modified features:** save/load round-trip suites in internal/deployment, internal/capability and the metadata packages.
- **New tests:** writer-stamp round-trip tests in the affected packages; auto-discovered unit lane.
- **CI integration and mapping:** no `.github/**` change; package selection via existing pr-gate-plan mapping.
- **Mapping selection proof:** plan artifact.
- **Hard acceptance gate:** SHA -> test ID -> gate -> run URL.

## Dependencies and file ownership

- Owned files or areas: the writer sites above only. `cmd/baha/update_mutation.go` and `cmd/baha/update_mutation_test.go` belong to 0428-418.
- Shared files: gate message helpers from 0428-345 (depends edge pins the order).

## Handoff

- Cast from hunt H-V47 (akte `evidence/r28-welle6-2026-11-27/bughunt-hv47-upgrade-migration/`, origin/main 59a288736, anchor develop 99d9ddebc). BF-47-8 LIVE at intake with the corrected premise note: the two human formats ALREADY differ (main.go:139 vs commands.go:205) and `verifyCandidateVersion` matches the commands.go form — today consistent; the brittleness and the missing writer stamp are the defect. All file:line cites re-verified at 99d9ddebc.
- Current state, branch, PR and evidence links. Newest first.

<!-- public-finding:begin -->

## Prüfbefund

- PR #1985 verified merged 2026-12-08 (merge 1ed1beac58ba, head c1a9561f57bd; records.json merge witness present). Private review-service APPROVE present for the exact head `c1a9561f` (review file `~/.local/state/baseharbor-cloud-review/0428-347-c1a9561f57bd3ca283f287d786a420cb52381cb7.json`, model gemini-4-hydrogen, verdict APPROVE, merge_intent true). CI at exact head green; the card's round-trip tests `TestConfigWriterReleaseRoundTrip`/`TestDeploymentRecordWriterReleaseRoundTrip` run under the green `deployment-package-tests` check at the merge commit. Merge confirmed. The card's prior closeout hold ("card is not eligible for Plan closeout") was the `planned`/`ready` status, not a PR-identity gap; the card is now in the reviewed `review` lane with accepted dependencies and exact PR identity, so the Plan-closeout eligibility gate is satisfied and the plan_coordinator can execute the closeout from the verified APPROVE + merge. Acceptance pending the published closeout record.

**Closeout 2026-12-09:** Plan-closeout executed on basis of verified APPROVE (head c1a9561f, review-service gemini-4-hydrogen) and merge witness (1ed1beac58ba). Card moved to done; acceptance established per plan closeout gate.

<!-- public-finding:end -->
