# Luna decision — h638 0428-324 claim gate (2026-11-30)

Flash verified w424-0428-324-scrubfresh (session bfc4e998), fresh branch `lane-0428-324-rebuild` based on develop `5d7386ffed`, clean worktree and lane identity. This is sufficient to preserve the reservation and authorize the next claim-gate step, but the live pool/API currently lists the session as idle, not `isWorking=true`.

Attempted the prescribed Plan status transition via `card-status.py ... active`; the script rejected it with `active requires exactly one currently working lane: w424-0428-324-scrubfresh` and restored the card. No active claim was published and no GO is authorized yet. This preserves the rule that Plan active state must match a currently working lane.

Flash should have w424 perform only the permitted task-contract/preflight and Handoff work while awaiting GO (no product edits), then re-check `/api/sessions` and submit fresh CLAIM_READY evidence once the lane is actually working. Luna will publish the active claim promptly after that evidence; Flash then sends GO. The previous contaminated #1907 candidate remains preserved and excluded.
