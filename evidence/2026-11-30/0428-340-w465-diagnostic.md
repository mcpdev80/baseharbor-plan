# 0428-340 — archived gate validator diagnosis

- Task: `t-20261128-hunt49-archived-gates-validator-blindspot` (0428-340)
- Worker report: `coordinator/evidence/handoff-2026-11-30/w465-340-gateblindspot.md`
- Execution: read-only; no tests, edits, CI, or PR actions.
- Source: `mcpdev80/baseharbor` `develop` at `59205b274d004dc7c71bd6e114660e9c73440267`, verified against `origin/develop` with `git ls-remote` and local `origin/develop`.

## Findings with source locations

The release requirements retain three historical gate IDs, each with `required_for` ending at v0.4.26: `integration/docker/remote-target` (lines 1166-1176), `integration/podman/remote-target` (1183-1193), and `integration/static/live-console` (1200-1210) in `scripts/release-requirements.json`. They are valid historical entries, not unknown IDs.

`scripts/pre-release-check-plan.py` computes available gate IDs from the target release's applicable releases (lines 42-44). `select()` validates explicit selections against that active set and raises on an unavailable ID (lines 47-62). Thus naming one of the three for v0.4.27 or v0.4.28 fails visibly; selecting it for v0.4.26 remains valid.

`scripts/validate-pr-gate-coverage.py` builds `catalog_ids` from all release-requirement rows (lines 268-270). A coverage row naming a truly unknown ID fails at lines 360-363. It then requires all gates active for the coverage release and rejects seen rows outside the active set (lines 392-410). But it does not flag an inactive historical row merely because that ID remains in the requirements catalog and is absent from coverage: the row remains a known catalog ID and is not in the active set. `scripts/pr-gate-plan.py` likewise derives its release catalog from `required_for` (lines 849-852).

The hosted pre-release runtime workflow requires an exact matching ID with the target tag in `required_for` before execution; on mismatch it emits “Missing release-gate catalog entry” at `.github/workflows/pre-release-runtime-suite.yml:238-240`.

## Disposition

The proposed concern is partly confirmed: unknown or explicitly selected inactive IDs fail closed; there is no silent executor path. The narrower blind spot is catalog hygiene: an unreferenced historical row that has become obsolete is not independently identified as obsolete by coverage validation. Preserve the three historical rows and their v0.4.26 use.

| Question | Result |
|---|---|
| Unknown ID in coverage | Rejected (`validate-pr-gate-coverage.py:360-363`) |
| Historical ID selected for a newer release | Rejected by the active release selector (`pre-release-check-plan.py:42-62`) and runtime catalog guard (`pre-release-runtime-suite.yml:238-240`) |
| Historical row left unused in requirements | Not independently classified as stale by coverage validation |
| Silent execution / false green | Not found; the selector and runtime guard fail closed |

## Follow-up proposal for Luna (not implemented)

Add a focused catalog lifecycle validation and regression case that distinguishes intentionally historical rows from obsolete unreferenced rows, while preserving historical releases. An explicit lifecycle marker or equivalent rule should make the stale-row failure name the exact gate ID and catalog row. This is a proposal only; this read-only card makes no gate-policy or catalog edits.

## Plan disposition

The worker report was complete in substance; Luna added the exact source line references required by the task contract. Move the card to `review`, retain the worker owner pending Maintainer disposition, and release the idle worker after this evidence is published.
