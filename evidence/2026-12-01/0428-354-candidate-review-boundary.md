# 0428-354 — V2 handoffs 2091–2093: review boundary and PO disposition

Date: 2026-12-01. Sources: automation handoff 2091 and Flash handoffs 2092/2093.

## Reported facts

- Automation 2091 reports that a separate Codeman test instance created a worker with a fixed `ses_` ID and correct parent; the exact ID appeared in the pane and `session_v2`, and test sessions were removed. The candidate `.tmp/354-nonce-candidate/bound_spawn.py` still has no live adapter or crash reconciliation; existing older lanes still lack this binding.
- Flash 2092 reports all five seats occupied: w528/w529/w530 doing product work; w533/w535 read-only probes. 0428-293 awaits two terminal runs at its new exact head; 0428-287 awaits the RED run followed by GREEN.
- Flash 2093 reports that `release-lane.py` still differs from the v5 pin (`4b1e3932`) and `auto-release.py` is `a5e73fff`; no new pin or release has been established.

## PO decision

The new Codeman proof is a scoped positive result for newly created test lanes. It does not qualify the local candidate for integration or establish a safe release path for existing lanes. Keep 0428-354 blocked and do not activate, integrate, release, or rotate lanes. Formal independent review waits for a stable, complete candidate pin that includes the live adapter and crash reconciliation, and must precede the required Hosted Coordinator gate. No large CI run is authorized. No new lane is dispatched while the five seats are occupied.

The 0428-293 and 0428-287 checks remain with their current owners and are monitored by Flash; no duplicate dispatch. Preserve the observed v5 pin drift as a review input; do not reconcile or release based on a report alone.
