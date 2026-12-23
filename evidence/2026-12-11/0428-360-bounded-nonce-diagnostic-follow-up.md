# 0428-360: bounded nonce-scoped diagnostic follow-up

**Document status:** draft for a separate decision. This document leaves 0428-360 unchanged and on hold.

## Goal

Specify the smallest additional diagnostic record that could distinguish a failed unit activation from a container that started and was removed, while attributing every collected host-level record exclusively to the single failed remote-consent test invocation.

This document authorizes neither implementation nor tests or fixture changes, runtime changes, CI changes or CI execution, nor any PR action. A separate decision is required before implementation or CI.

## Bounded capture procedure

Use the test invocation's existing unique Compose project nonce as the sole attribution key. Capture only after that invocation reaches its existing readiness failure/timeout and immediately before its existing cleanup begins. Do not retry the operation or extend the readiness wait to collect diagnostics.

1. Preserve the original test failure and its timestamp. At the final failed observation, record the `ObservePublished` result returned by that invocation: `SubState`, `Result`, and `ExecMainStatus`. Also record whether the observation succeeded, failed, or returned no state, plus a bounded error string if it failed. Do not replace or obscure the original failure with a diagnostic error.
2. Before cleanup, run `systemctl --user show` only for unit names that can be tied to this exact nonce by an explicit nonce-bearing unit identity or by the exact nonce-bearing `FragmentPath`/`DropInPaths` mapping established by this invocation. Request only `LoadState`, `ActiveState`, `SubState`, `Result`, `ExecMainStatus`, `FragmentPath`, and `DropInPaths`. Keep command duration and output bounded; record timeout/exit status and truncation explicitly. Do not query all user units and then infer ownership from timing or a similar unit name.
3. Before cleanup, collect `podman ps -a` with the exact filter `label=com.docker.compose.project=<this-invocation-nonce>`. Record only container ID, image, state/status, names, and the matching project label. Do not issue an unfiltered listing or broaden the filter when it returns no rows.
4. Attach the bounded results to the failing test output before cleanup. If any collection fails or exceeds its bound, record that fact and continue the existing cleanup and original failure path unchanged.

## Required record fields

- **Invocation:** test name, invocation nonce, capture timestamp in UTC, and phase (`final readiness failure`, `pre-cleanup`). Do not include unrelated environment variables or credentials.
- **ObservePublished:** success/error/no-state outcome and the three returned fields `SubState`, `Result`, `ExecMainStatus`; preserve empty values as empty rather than inventing defaults.
- **systemd:** exact queried unit name; the seven requested fields above; command exit status, timeout/truncation indicators, and any bounded error. Include a unit only when the nonce attribution rule above is satisfied.
- **Podman:** exact label filter used; for each result the five requested fields above; command exit status, timeout/truncation indicators, and any bounded error.
- **Original failure:** original readiness failure/timeout and its timestamp, kept distinct from all diagnostic collection outcomes.

## Attribution boundary and interpretation

The test invocation's own `ObservePublished` return is attributable to that invocation as an operation result. Its fields describe observed published state; by themselves they do not prove that a particular opaque host unit belongs to the invocation.

Host unit data is attributable only when the exact nonce appears in the unit identity or the unit's reported `FragmentPath`/`DropInPaths` establishes an exact mapping to a nonce-bearing artifact created by this invocation. A name match, appearance during the time window, presence in a broad listing, or absence from a nonce-filtered Podman result does not establish ownership. If no exact mapping exists, do not query or report an opaque unit as invocation-owned; record attribution as unavailable. Podman rows are invocation-scoped only through the exact project-label filter.

## Evidence limits

- A point-in-time `systemctl show` result cannot establish the complete activation history or explain why activation failed.
- `podman ps -a` can show matching containers still represented in Podman's listing at capture time; it cannot prove that a transient container never existed or reconstruct a container already removed from that listing.
- A successful `ObservePublished` observation does not alone prove a container was created or remained running. A failed or empty observation does not distinguish activation failure from start-then-removal.
- Missing, ambiguous, expired, or inaccessible nonce-bearing metadata leaves the unit attribution unresolved. Do not infer H2 or H3 from missing rows or a temporal coincidence.
- This diagnostic record may narrow the next investigation; it is not itself a root-cause finding or authorization to change production behavior.

## Next step

Obtain a separate decision on whether and how to implement this diagnostic scope. Until that decision, 0428-360 remains unchanged and on hold; no implementation or CI is authorized by this draft.
