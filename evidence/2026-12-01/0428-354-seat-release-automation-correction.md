# 0428-354 — V2 corrections 2105/2107: assignment vs seat release

Date: 2026-12-01. Sources: automation handoff 2105 and Flash handoff 2107 (reporting the Owner correction 2106).

## Correction

Automatic claim publication and V2 message delivery are active. **Automatic seat release/rotation is not active**: `release-lane --handoff` remains locked and `auto-release` is not scheduled. These are separate capabilities. The prior 0428-354 runtime note's phrase “assignment/handoff automation” refers only to claim and message delivery, not to seat release or rotation; the live seat-release gap remains.

## PO disposition

Keep 0428-354 blocked. Do not activate `--handoff`, schedule/enable `auto-release`, release, or rotate w533/w535. Retain all live work and reservations under the identity halt. The card's exact identity, preservation/receipt, independent review, and Hosted Coordinator requirements remain outstanding. Pool remains 5/5 per current reconciliation. Continue claim/event delivery and independent work; no blanket CI pause applies to unrelated tasks.
