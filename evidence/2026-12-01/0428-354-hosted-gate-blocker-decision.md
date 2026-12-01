# 0428-354 PO decision: required hosted gate unavailable

## Evidence

Flash reports that the card's required focused tests cannot run through an existing hosted Coordinator gate: no Coordinator workflow or test-gate reference was found in the repository workflow inventory. The isolated w517 lane reports no Git repository/remote or PR transport for the Coordinator code. The coordinator working tree has no configured remote. Therefore the task's stated hosted test route is not presently available.

## Decision

Option (a) is the governing path; the requested PO exception for local-only tests is denied. Current Coordinator rules require hosted test evidence and reserve `.github/**` changes to the Owner. No local test run, new workflow, or local-only acceptance evidence is authorized by this disposition.

Flash was instructed under V2 handoff 1858 to preserve all current worker changes and artifacts, stop further edits/test runs/commits/pushes, verify the lane state, and return a precise Owner-scope requirement for a reviewable repository/remote and hosted gate path. Do not mark the implementation accepted or reviewed. Keep the task's active status only until Flash verifies the stop and preserved handoff; then move it to blocked with the missing repo/gate path as blocker. Owner resolution of repository/Hosted-CI scope is the next trigger.

This decision does not authorize or modify any workflow, repository authority, test policy, or product/CI scope.
