---
id: 2026-12-01-owner-priority-order
status: accepted
sources: []
---

# Owner priority order for v0.4.28 — 2026-12-01

Source: visible Owner input in the Flash coordinator pane, verified by Luna on 2026-12-01 and relayed in V2 handoff 1313. Exact order: **#1918 > #1901 > #1868 > #1891 > #1890**. Continue independent work in parallel; this order controls prioritization when work becomes dispatchable.

## Current card mapping

- #1918: 0428-292 / 0428-360 — `critical`. 0428-360 remains `blocked` on its explicit Owner-scope decision. This priority order is not a GO or scope authorization; do not resume until the required explicit authorization is received.
- #1901: 0428-351 — `high`; current read-only diagnosis continues under w483.
- #1868: 0428-326 — `normal`; remains waiting on the active 0428-367 dispatcher fix.
- #1891: 0428-348 — `low`; remains blocked on the Owner runner correction and 0428-367 executable declaration.
- #1890: 0428-327 — priority unset (last in this order); remains blocked on the Owner runner shell correction.

No existing lane changes assignment. 0428-322 and 0428-366 continue independently. The category vocabulary is `critical/high/normal/low`; the explicit ordered list above governs the tie at the low end without altering blocker or dependency gates.
