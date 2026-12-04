# 0428-328 / Core #1869 — false-path disposition

## Decision

Drop 0428-328 from active product planning. Core #1869 is closed unmerged; its patch, regression test, and catalog additions are not salvageable. Do not treat this as acceptance of #1868 or any other product card.

## Exact live PR state

GitHub `GET /repos/mcpdev80/baseharbor/pulls/1869` reports PR #1869 `closed`, `merged_at: null`, head `467913b72f07ed9ee0ebbe3e981682e83753cbce`, base `5a37ddbd9a06dd44f6068d3266ff2ed853a84a74`.

The independently reviewed complete three-file PR patch proposed a blanket skip for a child named `never-delivered` under the scanned `deployments/` tree, a regression fixture writing `runtime.env` there, and two catalog rows (including one for an unmodified test file). The patch is not being reused or partially salvaged.

## Actual product paths

- Writer: `targets/<target>/never-delivered/<applicationID>/<environment>.json`.
- Scanner: `DamagedDeploymentNamespace` enumerates `targets/<target>/deployments/` only.
- Therefore the proof namespace is a sibling of `deployments/`, not its child. A fixture at `targets/<target>/deployments/never-delivered/runtime.env` is not a state produced by the proof writer.
- A blanket scan skip would hide a protected damaged artifact in the scanned Deployment tree; it would weaken damage detection.
- Existing per-application proof verification is separate from skipping a name in the Deployment namespace.

No product code, test, or catalog row from #1869 is needed. The previously reported #1869-to-#1918 catalog dependency disappears with the invalid patch. This does not resolve other independently active catalog work.

## Remaining genuine work

The genuine one-shot proof consumption requirement remains on [0428-326 / #1868](../../tasks/t-20261126-hunt46-never-delivered-proof-leak.md). Live API at review time reports #1868 open at head `4ea555ea092674002308257813a7e995212a364d`, base `df7b974c0a3c4dc67d7595465f27bc710509acb8`. This report does not claim that its current candidate is qualified, accepted, or merged.

Source and full-diff basis: independent read-only review of the public [Core #1869 PR](https://github.com/mcpdev80/baseharbor/pull/1869), its complete patch, and current develop writer/reader paths. No Core tests or remote action were started for this Plan update.
