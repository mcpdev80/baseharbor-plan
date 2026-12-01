# 0428-291 (w492-0428-291-capperms) — capability-permissions analysis + evidence

Card: t-20261116-r28-bug-capability-permissions (bounded-scope, priority high)
Lane: w492-0428-291-capperms
PR: #1864 (OPEN), branch w333-0428-291-capperms-fix
Task note (contract): baseharbor-plan planning vault, not in product repo — mission file is authoritative.

## Write-set (only these three files) — card contract
- cmd/baha/app_init_detection.go
- cmd/baha/app_init_selection.go
- cmd/baha/app_init_runtime_permission_scope_test.go

## Supporting edit (outside card's three Owned files, purpose-activated)
- cmd/baha/app_init_wizard.go:1 (appProjectDetection struct field
  `MessagingQueueInstances []string`) — required data-carrier so the detection
  path can pass detected messaging-queue instance names into the guided
  selection prompt (app_init_selection.go). No behavior change on its own;
  purely enables the three-file contract. Card's "Owned files" lists only the
  three paths; this is an in-package activation field, documented here per
  Owner rule (purpose-bound addition to satisfy a granted card is allowed and
  must be documented, not silently merged).

## Contract (from mission)
- Positively-identified replaceable RabbitMQ Messaging Queue with reason -> preselect it.
- Missing/ambiguous evidence -> leave optional, untouched.
- Provider suggestions + default selection consistent with confidence + visible reasoning.
- Runtime operations least-privilege + observability-bound.
- Preserve safety/immutable-candidate-consent/source-ownership/shared-provider-isolation;
  never bypass preflight, never delete foreign resources.

## Finding (the gap)
detectAppProject captures SQL (d.SQLInstances, line 110) and cache (d.CacheInstances, line 121)
instance names from finding.Name and passes them as guided-prompt defaults. Messaging queue is
hardcoded to nil in app_init_selection.go line 109 (promptServiceInstances(reader, out, "Messaging queue", nil)).
So a positively-identified RabbitMQ messaging queue is never preselected.

Messaging queue findings reach detection via:
1. Compose infrastructure class "messaging" -> capability "messaging", Name = component ID
   (capabilityFindingForInfrastructureClass, inspect.go:476/516-517). Compose rabbitmq service
   (compose_detection.go:78/93 RabbitMQ, component InfrastructureClass="messaging").
2. Declared-intent AMQP/RABBITMQ env (AMQP_URL, RABBITMQ_URL, RABBITMQ_CA_FILE) or dependency
   bindings (amqp091-go, amqplib, pika, quarkus-messaging-rabbitmq) -> "messaging.queue" finding,
   Confidence=ConfidenceDetected, Name = declared intent name (declared_intent_evidence.go).

## Implementation approach
- Add MessagingQueueInstances []string to appProjectDetection, populated in detectAppProject for
  detected "messaging.queue" (and messaging-capability with a name) findings where finding.Name != "".
- Pass d.MessagingQueueInstances as the default in app_init_selection.go messaging-queue prompt
  (replace the nil), mirroring SQL/cache. Only preselect when positive (ConfidenceDetected) and
  a single unambiguous name; keep the prompt still-optional (Enter for none / existing default).
- Add visible reasoning: label the prompt / hint with the detected source when preselecting.
- runtime.create least-privilege path (app_init_runtime_permission_scope_test.go) left intact;
  that test pins object-storage.s3/runtime.create scoping, unchanged.

## Baseline
- go test ./cmd/baha/ -run TestRuntimePermission|TestQuickRuntimePermission|TestGuidedRuntimePermission -> ok

## CI (pending push)
- Run Hosted CI on the exact new HEAD; classify baseline-red vs candidate-green.
- Two Run-IDs + affected Go package names + terminal outcomes in END key w492-291-end.

## Status
Commit 63a2d9df5103b5bd93fd8a76792bf4bc69a50e93 pushed to w333-0428-291-capperms-fix (PR #1864).
CI running at 2026-12-01; gofmt + Affected Go packages + Focused Python PASS; Go unit cli-0..3 / cli-vet / cli-build in progress.
Watch to terminal; record two Run-IDs + affected Go package names in END key w492-291-end.

## END (2026-12-01) — nacharbeit (author identity corrected)
- PR: #1864 (OPEN), branch w333-0428-291-capperms-fix
- Candidate HEAD: 882ad82bd31da37e84ae8d6b78ebf2441330684e
  (author = w492-0428-291-capperms@users.noreply.github.com; content identical to
  forward-parent 63a2d9df5103b5bd93fd8a76792bf4bc69a50e93, a no-op author-identity
  forward commit; base is merge 78dff8fb = origin/develop 96f18baaf).
- Changed files: cmd/baha/app_init_detection.go, cmd/baha/app_init_selection.go,
  cmd/baha/app_init_runtime_permission_scope_test.go, cmd/baha/app_init_wizard.go
- Merge: none (single PR branch commit; first push after baseline).
- Run 46574545161 (https://github.com/mcpdev80/baseharbor/actions/runs/46574545161)
  conclusion: completed. 30 check-runs = 16 success, 14 skipped, 0 failure/error.
- Baseline vs candidate: push of the corrected commit started this run; candidate
  is the only new candidate after the 78dff8fb develop merge. gofmt/cli-vet/
  cli-build/Go unit cli-0..3/Affected Go packages/Focused Python all green;
  native Docker/Podman/HA gates skipped (not impact-selected, Go-only change).
- Affected Go package (CI): github.com/mcpdev80/baseharbor/cmd/baha
  (Go unit cli-0..3 + validations ran; PR · Affected Go packages completed).
- Native Docker/Podman/HA runtime gates: skipped (not impact-selected — Go-only
  app-init change; no runtime realization path touched).
- Identity-contamination note: original commit 63a2d9df5 carried author
  w424-0428-324-scrubfresh (foreign worktree config.worktree). Forward commit
  882ad82b restores the w492-0428-291-capperms identity with identical content;
  no rewrite/force.
- Required checks actually executed: yes (Go unit + validations ran and passed).
- Outstanding: none. No Accept/Merge/Thread comment. Board status -> Flash/Luna.
