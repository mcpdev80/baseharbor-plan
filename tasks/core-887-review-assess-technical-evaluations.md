# core-887 — assess technical project

**Status:** planned / backlog · **Priority:** normal · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

Keep the two technical evaluations supplied on 2026-10-14 and our assessment of them on record, so their claims can be checked later. This is review/planning material: no release approval and no automatic extension of any release scope. The original evaluations are not independently reproduced audit results.

## Requirements and scope

**Original title:** Review: assess technical project evaluations

### Scope

### Assessment of the evaluations

| Evaluation | Basis | Assessment |
| --- | --- | --- |
| Audit 1: 5.0/10 | Explicitly the published v0.4.24, main `287e75e9`; tests not run by the author (per the author) | Useful criticism of scope, coupling, stabilization and independent trial use. Some factual claims and conclusions are too sweeping. |
| Audit 2: 8.48/10 | No exact commit, no traceable execution and no resolved source list in the supplied text | Describes plausible design strengths but does not sufficiently support the high quality, security and maturity scores. |

Do not average the scores. Rate architecture quality, evidenced implementation quality and operational maturity separately.

### Verified corrections and limits of the evaluations

- Audit 1 claims missing published resource measurements. Its own audited commit already contains [Docker/Podman measurements with idle usage, start peaks and limits](https://github.com/mcpdev80/baseharbor/blob/287e75e9/docs/explanation/core-resources.md).
- Audit 2 contains a calculation error: weights sum to **110 %**, unrounded contributions to **9.475**; normalized about **8.61/10**, not 8.48. The corrected arithmetic does not make the individual scores reliable either.
- A Console exists: [baseharbor-console](https://github.com/mcpdev80/baseharbor-console). Its actual qualification level is the relevant question; "no GUI" as a blanket claim is false.
- Size of the Go `package main` is a maintainability/coupling topic, not proof that isolated tests are impossible in principle.
- Stars/forks measure public visibility, not the number of actual installations or users.
- Strict gates and many tests alone prove neither high coverage nor reliable releases. Judge development/negative tests, targeted diagnostic runs and published release candidates separately.
- Ten consecutive fully green pre-release runs are not a sensible blanket acceptance condition. Deterministic regressions, unchanged inputs and targeted repetition of affected gates are what matter.
- Provider-neutral application code does not prove automatic data migration or unrestricted interchangeability of all provider features.
- The mandatory infrastructure stack in the v0.4.24 audit must not be reused unchanged as a description of the capability-first v0.4.25 candidate.
- "Zero Trust", "enterprise security", "unique", production suitability and market forecasts need concrete evidence; modern libraries or version numbers are not enough.
- The actually failed [Docker/Podman journeys](https://github.com/mcpdev80/baseharbor/actions/runs/38634676648) show the gap between security/readiness design and fully qualified implementation. Current repairs and approvals were tracked in PR #881 and #872 (both closed).

### Original evaluations

Archived unchanged in the [source snapshot](../migration/source-snapshot/baseharbor/887.json) (German). Their numbers, source markers, ratings and recommendations remain statements of the respective evaluation, not confirmed project facts. They are not maintained planning text and are therefore not translated.

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [backlog](../releases/backlog.md)
- **Depends on:** none
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#887](https://github.com/mcpdev80/baseharbor/issues/887)

### Dependencies and file ownership

- Unscheduled (`status/backlog`). Overlaps with core-862 (quality) and core-903 (security); do not duplicate.

## Acceptance criteria

### Acceptance

Review after stabilization, prioritized:
- [ ] AC-001 — Check claims against exact code/consumer SHAs; separate finding, interpretation and unconfirmed assumption.
- [ ] AC-002 — Assess quality scans/vulnerability checks with a traceable baseline and proportionate CI gating.
- [ ] AC-003 — Measure coverage transparently first; derive sensible thresholds from risk and test quality.
- [ ] AC-004 — Check TLS readiness, trust verification and READY semantics against real consumers and negative tests.
- [ ] AC-005 — Check supply-chain protection (image/action pins, attestations and installer verification) on the then-current state.
- [ ] AC-006 — Measure domain logic in `cmd/baha` against concrete coupling/maintenance problems; small justified extractions instead of a blanket architecture/CLI-framework rebuild.
- [ ] AC-007 — Align platform, compatibility, resource and marketing statements with each other.
- [ ] AC-008 — Organize independent reviews and a few real developer onboardings; observe reproducibility, onboarding and value.
- [ ] AC-009 — Assess market position and, where relevant, score interoperability against concrete target groups/use cases, not star counts alone.

## Tests and verification

### Required checks

- None until scheduled.

## Implementation and evidence

### Handoff

- Not scheduled. Per #155 this is review/backlog material, not automatic release scope.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "core-887"
card_number: "core-887"
project: "baseharbor"
card_short_title: "assess technical project"
type: "test"
areas: ["quality"]
iteration: null
card_kind: "evidence"
release: null
version: null
parent: null
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "normal"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#887","uri":"https://github.com/mcpdev80/baseharbor/issues/887"}]
early: false
blocker: null
wait_reason: null
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-887","areas":["quality"],"type":"review","release":"backlog","version":"","parent":"","owner":"","kanban_lane":"backlog","kanban_summary":"Keep the two technical evaluations supplied on 2026-10-14 and our assessment of them on record, so their claims can be checked…","kanban_status":"backlog","kanban_title":"Review: assess technical project evaluations","depends_on":[],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#887"],"source_updated":"2026-10-15T16:49:00Z","labels":["kind/meta","area/evidence","status/backlog"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"2e5eb4b2893ae665649cbd9be2d9bf3e6fca862a5cb51377f859e17e27bc6ad3"}
-->
