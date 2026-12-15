---
id: t-20261215-bughunt-0428-podman-host-docker-default
card_number: "0429-032"
card_short_title: "Podman-only host defaults to"
type: bug
areas: [cli, platform]
release: v0.4.29
version: ""
parent: ""
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: planned
kanban_summary: "On a host with a working rootless Podman and no Docker installed, BaseHarbor detects or offers the available runtime instead of…"
kanban_title: 0429-032 · Podman-only host defaults to
priority: normal
depends_on: [t-20261017-release-0-4-29-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261215-bughunt-0428-podman-host-docker-default · Bug Hunt v0.4.28: Podman-only host defaults to docker runtime with no detection path #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/cli #area/platform #kind/bug
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

On a host with a working rootless Podman and no Docker installed, BaseHarbor detects or offers the available runtime instead of silently defaulting the implicit local Target to docker and advising to "configure the Target's Docker endpoint". Today `target show local` reports Runtime docker, an empty Docker endpoint and "Docker unavailable", while the documented escape `target new --runtime-provider podman` is blocked by the operator-auth gate (see 0428-461) — leaving no path to a working container Target on Podman-only hosts.

## Scope

- In scope: implicit local-Target runtime defaulting/detection (`runtime_provider: docker` hardcoded assumption), `target show` remediation text on runtime-less hosts, docs/cli/targets.md local-Podman path (currently only `platform node add --runtime podman` for remote hosts is documented).
- Out of scope: the operator-auth gate itself (0428-461), Node Connector workflow, new runtimes.
- Handoff: dossier `~/dev/Tests/Baha-Bug-03-podman-host-docker-default.md` (baha 0.4.28-dev+9b3aa25; VM 192.168.6.148, Podman 5.7.0, docker absent; reproduced always; inspect-parity to the Docker VM documented as positive).

## Acceptance

- `target show`/`target list` on a Podman-only host report the detected runtime (podman) or a clear "no local runtime detected, Podman found" state — never a confident "docker" with an empty endpoint.
- The remediation names Podman-capable options when Podman is the installed runtime.
- A Podman Target can be created on the local host through a documented path (works today only behind the 0428-461 gate; this card fixes detection/text, the gate stays with 0428-461).
- Regression test: Podman-only fixture host (no docker binary) resolves runtime to podman; docker-only fixture unchanged.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Public status history and evidence must identify exact source SHA, test → CI gate → trigger → actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and scope

- Product prerequisites:
- Scope boundaries:

## Public status history and evidence

- Public status transitions, linked PRs and verification evidence. Keep internal assignments and handoffs in Symphony.
