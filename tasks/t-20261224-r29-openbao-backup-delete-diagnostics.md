---
id: t-20261224-r29-openbao-backup-delete-diagnostics
card_number: "0429-068"
card_short_title: "OpenBao backup delete failure"
type: bug
areas: [runtime, security, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Preserve a safe finite cancellation/deadline diagnosis for failed managed OpenBao document deletion and correct the…
kanban_title: "0429-068 · OpenBao backup delete failure"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2250"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2250"]
merge_heads: ["mcpdev80/baseharbor#2250@763946cf31706221c8ccf17b68fd6f27e6e7f2c1"]
---

- [x] t-20261224-r29-openbao-backup-delete-diagnostics · OpenBao backup delete failure #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2250](https://github.com/mcpdev80/baseharbor/pull/2250)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2250)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2250](https://github.com/mcpdev80/baseharbor/pull/2250)  
**Source:** 
<!-- /generated:links -->

## Goal

Preserve a safe finite cancellation/deadline diagnosis for failed managed OpenBao document deletion and correct the independently reproduced native application backup/restore failure without weakening the secret boundary or hiding a real operation failure.

## Scope and ownership

- Exact initial write paths: [internal/openbao/application_scope.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/openbao/application_scope.go), existing `internal/openbao/application_scope_test.go`, and `internal/openbao/application_secret_backup_integration_test.go`. Exact Core ac352038, real rootless Podman `TestApplicationSecretBackupRestoreRealOpenBao` RUN/FAIL 200.44s at line 108, `delete managed OpenBao application secret document failed`; Docker same test PASS121.87s. `application_scope.go:197–200` discards the actual execWithToken error. This verified product diagnostic defect prevents distinguishing cancellation, deadline and unknown failure. No raw provider error/output, token, identity, document/key path or secret value may be included in the replacement; preserve existing safe generic unknown error, fail closed, expose only finite safe cancellation/deadline category (with safe standard semantic classification where compatible). Do not alter broader secret error policy, authorization, deletion scope, role/policy/recovery handling or retry side effects.
- The integration test line 27 uses one 3-minute context for bootstrap, write/export, cross-identity rejection and destroy/recreation/restore. Cleanup began about 180.033s after inferred start, consistent with deadline expiration, but the prior generic error and absent ctx.Err leave the cause unproved. Instrument finite phase/timing and actual ctx.Err/classification with no secret/path material. The independently observed protected planner refuses the current candidate's new integration-fixture change (`application_secret_backup_integration_test.go`) without an existing trusted source/status binding; same-PR candidate planner edits cannot authorize their own route. Keep the product finite error classification and focused unit tests in the same #2250. Prefer the already covered exact application-scope test seam and independently captured named native phase/timing/classification evidence when these prove the actual hypothesis without modifying that integration fixture; this is not a substitute for its full real native run. If reproduction proves cumulative fixture deadline and changing the native fixture is genuinely necessary, use individually bounded per-operation contexts under the existing overall test ceiling, preserving cancellation and independent bounded cleanup, and obtain an exact protected reviewed routing mechanism without weakening or self-authorizing any gate. Remove candidate-only routing changes that are not needed by the actual final product/test delta. No blanket timeout increase or product deadline change, no extra helper PR. If exact native evidence proves a separate delete defect within these paths, fix it narrowly under this card; otherwise record exact cause for separately scoped decision, do not claim passed. No overlap with 055 restart cleanup or 056 HA member rotation; no helper PR/workflow bypass.

## Acceptance and required checks

- Focused application scope tests for executor cancellation, deadline and unknown failure (including untrusted secret/path/token-containing provider error), prove exact safe finite classification, no raw message or secret material, unknown fail-closed and no further deletion steps after failure. Successful normal deletion, foreign application/identity protection, metadata/role/policy semantics unchanged. Existing ordinary source and selected CI checks pass.
- **Test binding:** actual full `TestApplicationSecretBackupRestoreRealOpenBao` on both supported Docker and rootless Podman with `BASEHARBOR_OPENBAO_BACKUP_ACCEPTANCE=true`, exact native engine contract, existing targeted integration openbao-backup or approved exclusive QA route. Verify actual named RUN/PASS exact corrected candidate, full export, cross-application rejection, original values and category validation, scope destroy/recreate and rotating SecretID, typed/legacy restore, no omitted subsequent assertion. Record phase timing and proof whether original deadline hypothesis holds; no synthetic substitute/skip/aggregate-only pass.
- Record exact source SHA, engine, activation, real named outcomes and clean scoped native state. Exclusive QA leases after existing jobs terminal; no competing job, no foreign resource cleanup, no CI bypass.

## Evidence and dependencies

See [native OpenBao restore deletion observation](../evidence/v0.4.29-openbao-backup-delete-2026-12-24.md). Separate scope and failure phase from other 045/050–067; no artificial dependency, mandatory accepted result for 014 before 011 candidate preparation.
