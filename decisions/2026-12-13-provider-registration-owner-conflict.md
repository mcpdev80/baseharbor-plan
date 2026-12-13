---
id: 2026-12-13-provider-registration-owner-conflict
status: accepted
sources: []
---

# Provider registration owner-conflict rollback

Decision date: 2026-12-13
Decision authority: Architecture review

## Context

At Core `develop` commit
[`99fb1b15007d886d98b54c46b47b577106fa50df`](https://github.com/mcpdev80/baseharbor/commit/99fb1b15007d886d98b54c46b47b577106fa50df),
`RegisterProviderSignals` rebooks legacy and pre-target sources inside the
registry mutation before checking whether a different non-empty
`OwnerApplication` already holds the same `(ID, provider)`. On that conflict,
the callback currently returns the rebooked sources with no callback error,
then the function returns a registration error. The rebookings can therefore
persist despite rejection.

## Decision

- Reject a same-`(ID, provider)` registration held by a different non-empty
  owner with an error. Do not silently skip an ownership conflict.
- Treat the conflicting registration call as one atomic mutation. If legacy or
  pre-target rebooking or any other mutation occurred before the conflict,
  roll it all back and leave the persisted registry unchanged.
- Keep the 0428-078 target/state-root schema unchanged.

## Rationale

An owner mismatch is an ownership conflict, not a tolerable non-applicability.
Returning an error after persisting part of the rejected operation violates
fail-closed, all-or-nothing behavior. The regression should seed a rebookable
legacy entry and a conflicting owner entry, call registration, then assert the
error and unchanged persisted registry contents.

## Source

- [`RegisterProviderSignals`](https://github.com/mcpdev80/baseharbor/blob/99fb1b15007d886d98b54c46b47b577106fa50df/internal/observability/provider_registration.go#L97-L151)
- [`mutateChanged`](https://github.com/mcpdev80/baseharbor/blob/99fb1b15007d886d98b54c46b47b577106fa50df/internal/observability/registry.go#L627-L696)
