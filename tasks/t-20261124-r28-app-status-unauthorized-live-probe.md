---
id: t-20261124-r28-app-status-unauthorized-live-probe
card_number: 0428-266
card_short_title: status probes without operator
type: bug
areas: [cli, observability]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Align the baha app status --json Perses probe with the operator-context contract. Witnessed on develop 3ebfb90d:"
kanban_title: 0428-266 · status probes without operator
priority: high
depends_on: [t-20261120-r28-perses-status-never-verified, t-20261124-r28-perses-witness-producer-cli]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1994"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1994", "https://github.com/mcpdev80/baseharbor/commit/7b16ac904f63c53ace775361bae652a2f5646f9c", "https://github.com/mcpdev80/baseharbor/actions/runs/48293810905"]
merge_heads: ["mcpdev80/baseharbor#1994@e727f6f47f6e5fe1fcfdcb83fca1f3e6aac2cd1a"]
---

- [x] t-20261124-r28-app-status-unauthorized-live-probe · baha app status --json runs the live Perses HTTP probe with no operator authorization while perses status gates it. #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/observability #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1994](https://github.com/mcpdev80/baseharbor/pull/1994)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1994), [proof 2](https://github.com/mcpdev80/baseharbor/commit/7b16ac904f63c53ace775361bae652a2f5646f9c), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/48293810905)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261120-r28-perses-status-never-verified](t-20261120-r28-perses-status-never-verified.md), [t-20261124-r28-perses-witness-producer-cli](t-20261124-r28-perses-witness-producer-cli.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1994](https://github.com/mcpdev80/baseharbor/pull/1994)  
**Source:** 
<!-- /generated:links -->

Source: bughunt-hv25 F3 dossier adc07163d (akte `evidence/r28-welle6-2026-11-24/bughunt-hv25-status-obs-desk/round-1.md`, develop 3ebfb90d)

## Goal

Align the `baha app status --json` Perses probe with the operator-context contract. Witnessed on develop 3ebfb90d:

- `cmd/baha/app_status_result.go:294-317`: the status render calls `metricsprovider.PersesBackendAnswersStatusNow` (line 314), which performs real HTTP (`internal/metrics/perses_backend_status.go:52-60`).
- `collectApplicationStatus` (`cmd/baha/app_observe.go:32`) and the render path issue no `authorizeApplicationOperation` / operatorauth gate; by contrast `reportPersesSurfaceStatus` (`cmd/baha/perses_lifecycle.go:351-358`, `baha app perses status`) DOES call `authorizeApplicationOperation` before any observation.
- The contract at `internal/capability/perses.go:213-214` says `verified` requires an authenticated operator context; the machine-JSON path has no such gate, so the surface discloses live-backend reachability (and can report `verified`) in a context the contract says cannot produce it.

## Acceptance

1. Either the `app status` Perses probe runs only behind the same authorization seam `reportPersesSurfaceStatus` uses (unauthorized callers get the fail-closed `configured_unverified`, no live HTTP), or the contract documents an explicit allow-anonymous-read ruling in `docs/spec/management-access-v1.md` (EN + DE). No undocumented divergence between the two surfaces.
2. One executable regression in `cmd/baha` (wired into the CI group covering `cmd/baha` — "PR · Go unit"): in an unauthorized context the probe seam is not invoked (or the verdict is the documented fail-closed one) — asserting the chosen contract, fail-closed.
3. Evidence names the CI job and trigger that run the test (AGENTS 5.3).


## Owner decision — 2026-11-25

The live Perses probe requires an authenticated, authorized operator. An unauthorized `baha app status --json` call must return the documented fail-closed `configured_unverified` result without issuing the live HTTP probe. Do not add an anonymous-probe exception.

## Boundaries

`cmd/baha/app_status_result.go` probe call site, `cmd/baha/app_observe.go`, `internal/capability/perses.go` comments or the spec doc. No change to the authorization implementation itself (owned by the operator-auth cards).

## Related

- F3 verified real on develop 3ebfb90d (see goal).
- Same surface family under repair: [0428-263](t-20261124-r28-perses-backend-status-real-probe.md) (probe definition), [0428-265](t-20261124-r28-perses-witness-producer-cli.md) (witness producer). This card gates WHO may run the probe, not WHAT it probes; start after 0428-263/265 so the authorization seam wraps the final probe wiring.

## Ready preparation — 2026-12-02

On the current develop commit, trace the live Perses HTTP call from both `app status --json` and `perses status`. Report file and line evidence for the authenticated operator check, its absence or presence at each entry point, and the narrowest regression test seam that proves no live probe is attempted for an unauthorized caller. Include the current focused `cmd/baha` check mapping. Read source and existing evidence only. The existing probe and witness prerequisites remain binding for implementation and acceptance.

<!-- public-workflow:begin -->

## Aktueller Stand

- Beareditng begun: gate the app status Perses probe behind the operator-auth seam (fail-closed configured_unverified, no live HTTP for unauthorized callers).

<!-- public-workflow:end -->
