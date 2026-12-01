---
id: w541-0428-385-diag1862
card_number: "0428-385"
lane: w541-0428-385-diag1862
action: read-only diagnosis
status: diagnosis-complete
evidence: [https://github.com/mcpdev80/baseharbor/pull/1862, https://github.com/mcpdev80/baseharbor/actions/runs/45933999005]
---

# Diagnosis: PR #1862 `PR · Trusted Plan` failure (0428-385)

> Read-only diagnosis. No product / test / catalog / workflow / branch / plan edits.
> Evidence written only in an isolated worktree: `baseharbor-plan`, branch
> `lane-0428-385-diag1862`. Baseharbor working tree left untouched.

## TL;DR (root cause)

The failure is **candidate content, not a policy bug or stale base**.

At PR head `5c20c2e322c5a2bf465b101d843be2f358e7da5a` the trusted PR gate planner
(`scripts/pr-gate-plan.py`) rejects the PR because `internal/runtimeexecutor/compose.go`
(and `compose_test.go`) changed but were **not registered in `scripts/pr-gate-coverage.json`**.
The revert commit at the head removed the single commit that had registered those two
sources, so the catalog no longer declares the changed source.

## Exact facts

- PR: [#1862](https://github.com/mcpdev80/baseharbor/pull/1862), OPEN (never merged),
  branch `lane-0428-318-lowpair` -> `develop`. Author mcpdev80. Created 2026-11-26,
  last updated 2026-11-27.
- Run: [45933999005](https://github.com/mcpdev80/baseharbor/actions/runs/45933999005)
  (`CI · PR #1862`), run_attempt 1 / run_number 7952. `status=completed`,
  `conclusion=failure`, head `5c20c2e322c5a2bf465b101d843be2f358e7da5a`, event `pull_request`.
- Job/step: job **`PR · Trusted Plan`** (id 140292877390), failing step
  **"Resolve exact immutable PR inputs using trusted base policy"** (exit 1).
- Chain effect: this failure set `PR Selected Checks` (id 140293003170) to
  **failure**, and skipped every candidate-added shard (`PR · Draft Go`,
  `Targeted HA · docker`, `PR · Go unit`, `PR · Candidate-added checks (advisory)`, …).
  Non-candidate checks (`PR · Native gate plan`, `PR · Source format`, `Workflow policy`)
  passed. So the missing "Go shard coverage" is a downstream consequence of the gate
  reject, not a separate defect.

## Failing step output (verbatim, from run 45933999005 logs)

```
[36;1mFile "/home/runner/work/_temp/pr-gate-plan.py", line 1952, in plan
[0m         'invalid trusted PR gate coverage catalog: '
ValueError: invalid trusted PR gate coverage catalog: uncataloged source change,
no declared runtime gate owner: internal/runtimeexecutor/compose.go
(id source.internal_runtimeexecutor_compose_go): add this source with its surfaces
to scripts/pr-gate-coverage.json, e.g. {"id": "source.internal_runtimeexecutor_compose_go",
"path": "internal/runtimeexecutor/compose.go",
"surfaces": ["source.gate.atomic.docker.data.capabilities", "source.gate.atomic.podman.data.capabilities"]};
internal/runtimeexecutor/compose_test.go
(id source.internal_runtimeexecutor_compose_test_go): add this source with its surfaces
to scripts/pr-gate-coverage.json, e.g. {"id": "source.internal_runtimeexecutor_compose_test_go",
"path": "internal/runtimeexecutor/compose_test.go",
"surfaces": ["source.gate.atomic.docker.data.capabilities", "source.gate.atomic.podman.data.capabilities"]}
```

## Evidence for the classification

- At head `5c20c2e322c5a2bf465b101d843be2f358e7da5a`, `scripts/pr-gate-coverage.json`
  contains **0** references to `internal_runtimeexecutor` (grep count 0). The two
  source-change entries the gate names are absent.
- The commit just below the head, `2fcf326092e4066f71d3ed7641ed231ce49a55dc`
  ("chore(ci): catalog runtimeexecutor compose sources in pr-gate-coverage.json"),
  **added** exactly those two entries under `scripts/pr-gate-coverage.json`:
  ```
  +    {
  +      "id": "source.internal_runtimeexecutor_compose_go",
  +      "path": "internal/runtimeexecutor/compose.go",
  +      "surfaces": ["source.gate.atomic.docker.data.capabilities", "source.gate.atomic.podman.data.capabilities"]
  +    },
  +    {
  +      "id": "source.internal_runtimeexecutor_compose_test_go",
  +      "path": "internal/runtimeexecutor/compose_test.go",
  +      "surfaces": ["source.gate.atomic.docker.data.capabilities", "source.gate.atomic.podman.data.capabilities"]
  +    },
  ```
- The head commit `5c20c2e3…` is a **revert** of that catalog commit
  (commit message "revert catalog: remove compose.go sources (owner-baseline finding)").
  Reverting it removed the only registration of the changed source, which is precisely
  what the gate flags.
- The source change itself is real and intentional: `compose.go` adds a
  `runtimeImageRegex` allow-list (FUND-C) and an S3 admin credential projection assertion
  (FUND-D); `compose_test.go` adds unit tests for both. Two files changed, +109/-2.

## Card 0428-318 context (read-only)

- PR #1862 is the work of lane `w335-0428-318-lowpair` (0428-318, "low-severity pair").
- The revert note "owner-baseline finding" matches prior evidence that a catalog lift
  (`tasks/t-20261129-trusted-catalog-lift-open-prs.md`, owner Luna) carried an
  **Owner-Hold** and explicitly did **not** treat catalog edits as a fixed solution for
  trusted-plan failures. So removing the catalog registration was an owner-directed
  cleanup, not a mistake — but it leaves the gate red.

## Exactly one next action (owner / file boundary)

**Register the two changed sources back in `scripts/pr-gate-coverage.json` of PR #1862,
then re-run / re-push that PR.** This is a **product-PR** edit (`baseharbor#1862`),
owned by lane `w335-0428-318-lowpair` (card 0428-318, owner per plan). The file is
`baseharbor/scripts/pr-gate-coverage.json` and the exact entries to add are the two
blocks from commit `2fcf326092…` above (ids `source.internal_runtimeexecutor_compose_go`
and `source.internal_runtimeexecutor_compose_test_go`, path + `docker.data.capabilities`
+ `podman.data.capabilities` surfaces). This is **not** a baseharbor-plan / planner /
`scripts/pr-gate-plan.py` change — the gate correctly enforced an existing rule.

Owner boundary: this edit belongs in the baseharbor PR #1862, not in any planning repo
or in `scripts/pr-gate-plan.py`. If the owner intends the revert to stand, the
alternative is to change the source so it no longer needs cataloging — an owner
decision, not something this read-only task performs.

## Outstanding / left for the owner

- After the catalog fix lands on the PR head, re-run run 45933999005 (or push a new
  attempt) and confirm `PR · Trusted Plan` passes and the Go candidate shards are no
  longer skipped. Not run here (read-only scope; no CI triggers/reruns).

## Method / witnesses

- `gh pr view/1862`, `gh api …/actions/runs/45933999005`,
  `gh api …/actions/runs/45933999005/logs` (extracted zip),
  `gh api …/pulls/1862/files`, `gh api …/compare ……2fcf326092`,
  `gh api …/contents/scripts/pr-gate-coverage.json?ref=5c20c2e3`.
- No code executed, no build, no test, no CI trigger. Read-only throughout.
