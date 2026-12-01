# 0428-354 — V2 2115/2119/2120: state reconciliation and candidate triage

Date: 2026-12-01. Sources: automation 2115 and 2120; Flash 2119; independent Luna read-only process/API and static-source checks.

## Shared Codeman state

The Owner has already SIGSTOPed the old Ralph planner PID 728346 after the report that it had zero running tasks; no worker was stopped. The report says the webserver rewrote the state snapshot and all nine API session IDs now match the state file. Flash reports the old `ralphLoop.lastCheckAt` had been from 2026-11-29 and considers stale-Ralph save-overwrite a plausible cause. Luna independently verified PID 728346 remains stopped, the webserver PID 2472796 remains running, both use `HOME=/home/marcel`, the live API currently returns nine sessions, the audit backup directory exists, and the worker pool remains 5/5. State and backup contents were not read. These checks do not prove which process wrote the prior snapshot, so the cause remains plausible rather than proven. Keep PID 728346 stopped; do not signal, restart, or mutate shared state.

## Candidate snapshot

The following six files were hashed immediately before and after the read-only source scan; each digest matched across the scan:

- `bound_spawn.py`: `9da2146056500cc77fc9d8ee0360172c95ec0b6223434b65fd4c3f69d915d9b2`
- `nonce_map.py`: `9b0c567570ac4c9217d4a883bdb3c4a19affb3321daf0b437a28e29faf3f8a4b`
- `probe_persisted_binding.py`: `f9f79cf7217e0ef16bece2ccee5eec304826da659dfc9df7101920bcc2b90ce2`
- `probe_real_codeman.py`: `861a0f5829699fcf4495e089fab088266cf3e30ff0a4d8a27ee394650d2254bb`
- `test_bound_spawn.py`: `5ca38b6b9ae3d6a64e59c0eaf7f03832acae4d8d6f1698732fb1369cc38a6bd5`
- `test_nonce_map.py`: `b0eb23941846df6fcfd9bf94e84931d06e83d26829d5aa8f0e30eb1f1f59f0b8`

This is a local content pin for PO triage, not a Git commit or formal independent Codex review. An earlier digest observed for `bound_spawn.py` differed, so only this stable before/after snapshot is considered here.

### Preliminary, non-acceptance findings

- `spawn()` and `recover_started()` write binding state `verified` after pane-command verification. The full `session_v2` row check is performed separately by `resolve_verified()`. Any eventual release adapter must call `resolve_verified()` at the destructive boundary; a stored `verified` state by itself is insufficient.
- `recover_created()` first matches persisted Codeman JSON, then checks the exact current API identity before recording `created`; the JSON match alone must not be used as release evidence. `find_persisted_binding()` assumes `openCodeConfig` is a mapping; a malformed value can raise uncaught `AttributeError`, which should fail cleanly before integration.
- No production call site for this candidate was found in `release-lane.py` or `worker-cleanup.sh`. Current `_main()` defaults `allow_handoff=False` and rejects `--handoff` while that remains false. The feature remains disabled and 0428-354 remains unintegrated.

No tests or CI were run. This PO source triage does not replace the required separate independent review or Hosted Coordinator gate. Keep 0428-354 blocked; no `--handoff`, `auto-release`, worker stop, restart, or session rotation.
