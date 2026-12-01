# 0428-354 — V2 automation handoff 2089: real Codeman SID proof

Date: 2026-12-01. Source: automation handoff 2089 (`0428-354-bound-id-real-codeman-proof`).

The report states a host end-to-end proof for **new test lanes**: a separate Codeman instance with its own port/state/tmux; API create with `parentSessionId` and `openCodeConfig.continueSession`; the exact `ses_` ID in the OpenCode pane argument; and the same ID in `session_v2` after Codeman delivery.

The proof is limited. The OpenCode-v2 background service remained shared despite XDG isolation. Five test-only sessions were removed after exact path/ID checks; the report says zero test sessions remain. Five real workers remain active (5/5). The candidate under `.tmp/354-nonce-candidate` is unintegrated. The report does not establish a safe path for releasing existing lanes, fail-closed error/recovery behavior, or a pinned and reviewed production candidate. It reports no Hosted CI evidence.

## PO disposition

This supersedes only the earlier statement that a real Codeman API/TUI SID binding had not been demonstrated at all: it has now been demonstrated for newly created test lanes. Keep 0428-354 `blocked`; do not activate the unintegrated candidate, release or rotate any existing lane, or alter the five live worker sessions. The remaining blocker is candidate integration/pinning, isolation of the shared OpenCode-v2 background service, a safe exact-identity path for existing lanes, independent pinned review, and the required Hosted Coordinator gate. No large CI run is authorized by this report.
