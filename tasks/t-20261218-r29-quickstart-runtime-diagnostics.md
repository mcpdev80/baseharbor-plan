---
id: t-20261218-r29-quickstart-runtime-diagnostics
card_number: "0429-036"
card_short_title: "Docker startup diagnostics"
type: task
areas: [platform]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Verify where the supported native Docker Quickstart succeeds or stops, and give the user a concrete next step rather than an…"
kanban_title: "0429-036 · Docker startup diagnostics"
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2195"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2195"]
merge_heads: ["mcpdev80/baseharbor#2195@c1180b810bf748999c9d8edb61261423c652462e"]
---

- [x] t-20261218-r29-quickstart-runtime-diagnostics · Qualify and explain Docker Quickstart startup failures #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2195](https://github.com/mcpdev80/baseharbor/pull/2195)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2195)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2195](https://github.com/mcpdev80/baseharbor/pull/2195)  
**Source:** 
<!-- /generated:links -->

## Goal

Verify where the supported native Docker Quickstart succeeds or stops, and give the user a concrete next step rather than an unexplained wait or generic failure.

## Scope and ownership

Own the native Docker first-start/restart evidence and actionable diagnostics for runtime selection, prerequisite checks and Core readiness. External QA reported an OpenBao verification timeout on first start and a Keycloak JVM crash loop on an emulated VM; this does not establish a native defect, a memory root cause or a need for a longer timeout.

## Acceptance

- On an approved native Linux rootless Docker host, record OS, architecture, Docker/Compose versions, selected engine, resources and exact candidate. Measure cold setup/pull/start and warm restart separately. Record the first command that requires troubleshooting.
- Show a verified PostgreSQL check, OpenBao over trusted HTTPS, functional Identity/OIDC and the sample app's real HTTP response. Distinguish pending, timed out and crashed dependencies; do not report READY or successful deployment on a partial result.
- Explain a rejected runtime and missing ORAS with the precise unmet prerequisite and safe next action (including explicit opt-in when required). Do not silently relax rootless, TLS or consent policy. If native startup fails, record the exact phase and sanitized diagnostic evidence; fix a confirmed in-scope diagnostic defect or link a distinct confirmed product defect before acceptance. Do not prescribe an emulation workaround as a native fix.

## Required checks

- **Test binding: contract.** Keep focused diagnostics in the existing required checks; use the existing native Docker acceptance lane for the live proof and record check, trigger, exact source and execution result. Do not rerun the full stack on each docs change.
