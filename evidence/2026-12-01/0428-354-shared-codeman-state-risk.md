# 0428-354 — V2 handoff 2112: shared Codeman HOME/state risk

Date: 2026-12-01. Source: automation handoff 2112; independent Luna read-only process/API metadata check.

## Findings

- The automation report says `/home/marcel/.codeman/state.json` represents one old session while the live Codeman API has nine, and reports a Ralph `lastCheckAt` refresh. The JSON contents were not read.
- PID 728346 has command-shape consistent with the older `codeman` Ralph CLI (`--min-hours`, `--no-auto-generate`); it is in Linux stopped state `Tsl`, parent PID 1. PID 2472796 has command-shape consistent with the Codeman web server (`--host`/`--port`) and is running. Both processes independently report `HOME=/home/marcel` and cwd `/home/marcel`.
- A direct read-only `GET /api/sessions` returned nine entries. At the checks, `state.json` metadata was owner `marcel`, mode `0664`, size 4201 bytes, mtime 17:47:09 +0100; an earlier same-turn metadata check saw mtime 17:46:27 +0100. No open FD to that exact state file was visible for either process at the later snapshot. These observations do not attribute the writer or explain the API/state divergence.
- Pool reconciliation remains 5/5 working, with no free seats. 0428-354 is blocked.

## PO disposition

Preserve both processes, all work, claims, reservations and sessions. Do not stop, continue, restart or otherwise mutate either process or the shared state. Do not activate `release-lane --handoff` or `auto-release`; keep 0428-354 blocked. Treat shared HOME and divergent inventories as a confirmed identity/recovery risk, but cause and safe remediation remain unproven. Any follow-up must be read-only and must establish which component owns/writes the state and a safe isolated recovery path before any restart/release decision.
