# Luna-Disposition 0428-401 — 2026-12-02

Karte 0428-401 is accepted and closed as a read-only diagnosis. No product change and no follow-up card are warranted.

The report's alleged FD leak is contradicted by the exact source at develop `64a16557d2a1493a15acbb8dffb464866c2471ee`: `internal/application/runtime_contract.go:757-759` closes the listener before `:760-762` checks the exclusion and continues. Thus each collision releases its listener. The loop performs 16 immediate attempts with no sleep and returns a bounded error.

The lack of `context.Context` propagation is a structural property, but no user-visible cancellation or liveness defect is demonstrated for this brief local port probe. The report's broader Context/FD fix and tests are therefore not authorized as a product task.
