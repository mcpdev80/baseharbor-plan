# 0428-406 — Keycloak timeout semantics diagnosis (Hunt42 / H-V42)

- Lane: `w575-0428-406-keycloak`
- Card: `0428-406 · Keycloak timeout audit` (task `t-20261202-hunt42-keycloak-timeout-semantics-audit`)
- Execution: **read-only diagnosis** (Luna-Disposition 2537, nach 405 Prioritaet). No source/test/PR/CI change, no runtime launch, no subagents.
- Measured develop SHA: `64a16557d2` (`Merge pull request #1925 from lane-0428-370-persesiso-w489`)
- Evidence anchor for the claim: `baseharbor` @ `64a16557d2`
- Board: `f31a92bb`

## ZIEL

Resolve H-V42's reported mismatch between the 4-minute Keycloak endpoint-readiness bound and a 30-second client-secret propagation bound, and determine whether both bounds govern the same operation in current source.

## Befund (datei:zeile)

The claimed 30s constant `keycloakClientSecretPropagationTimeout` **still exists** on the current
develop HEAD — the H-V42 precondition ("the named 30-second constant is not found") is **stale**.

- `internal/identityprovider/keycloak_secret_rotation_driver.go:260`
  `const keycloakClientSecretPropagationTimeout = 30 * time.Second`
- `internal/identityprovider/keycloak_secret_rotation_driver.go:262`
  `func waitForKeycloakClientSecretAuthentication(...)` — 30s overall wait, 5s per-attempt (`:270`),
  500ms ticker.
- `internal/identityprovider/keycloak_secret_rotation_driver.go:288`
  `func waitForKeycloakClientSecretRejection(...)` — 30s overall wait, 5s per-attempt, 6 consecutive
  rejections required.

Readiness bound (unchanged, same file H-V42 cited):

- `internal/identityprovider/keycloak_driver.go:704`
  `const identityEndpointReadyTimeout = 4 * time.Minute`
- `internal/identityprovider/keycloak_driver.go:706` `func waitIdentityEndpoint(...)` — polls
  `…/realms/master/.well-known/openid-configuration` for up to 4m (500ms ticker).
- `internal/identityprovider/keycloak_driver.go:330` `func (d *KeycloakDriver) adminClient(ctx)` calls
  `waitIdentityEndpoint(ctx, …)` at `:335`; the same ctx then reaches a 20s login converge (`:349`).

Both bounds are derived from the **same caller ctx** (`context.WithTimeout(ctx, …)`), so they share
caller cancellation and a common ancestry, but they bound **different operations**:

1. Endpoint readiness — `waitIdentityEndpoint` (4m): a public/OIDC-config HTTP probe that the
   admin client needs before it can even log in. Caller: `adminClient` (`keycloak_driver.go:335`) and
   `operatorKeycloakAdmin` (`internal/identityprovider/operator.go:310`).
2. Client-secret propagation / convergence — `waitForKeycloakClientSecretAuthentication` /
   `Rejection` (30s) and `waitForClientSecretRotationState` / `retireRotatedClientSecret` (30s,
   `keycloak_secret_rotation.go:64,109`). Caller: `RotateClientSecret`
   (`keycloak_secret_rotation_driver.go:25`), which first calls `adminClient` (hence the 4m readiness
   probe) **and then** runs the 30s secret-wait as a later, distinct phase.

## Konflikt oder keine (Semantik)

**Kein Widerspruch** — separate phases in a fixed sequence, not one operation with two contradictory
magnitude bounds.

- Readiness (4m) gates "is the Keycloak admin OIDC endpoint reachable" before any admin login.
- Secret propagation (30s) gates "has the newly/rotated client secret been accepted and the retired
  one rejected" after login. They do not compete for the same operation; a caller runs readiness
  first and the secret-wait after, never both on the same call.
- H-V42's F4 framing ("endpoint-ready 4m far exceeds secret-propagation 30s; a caller expecting both
  to bound the same readiness may be surprised") describes a magnitude observation, not a latent
  defect: the two constants legitimately govern different phases, and both are still present on the
  current HEAD.

## Erwartete Regression-Form (falls Folgekarte)

If a follow-up normalizes the two 30s propagation bounds (`:260` and
`keycloak_secret_rotation.go:64/109`) to one named var, the regression is a Go unit test in
`internal/identityprovider/` asserting the public constant name exists and is `30 * time.Second`, plus
the existing `keycloak_secret_rotation_test.go` / `keycloak_admin_readiness_test.go` still green.
No runtime/CI launch required. (Reported only; no edit made — out of scope for this read-only lane.)

## Disposition

**No product change.** The reported pair is semantically distinct (readiness vs. secret propagation)
and both bounds still exist on the current HEAD; the H-V42 precondition that the 30s constant was
removed is stale. Recommend: fold the stale precondition into the H-V42 writeup; hold for a follow-up
only if a future audit wants the three 30s occurrences deduplicated into one named constant (bounded,
unit-test-only follow-up, above).

## Belege / Nachweis

- `internal/identityprovider/keycloak_secret_rotation_driver.go:260,262,288`
- `internal/identityprovider/keycloak_secret_rotation.go:64,109`
- `internal/identityprovider/keycloak_driver.go:330,335,704,706,734,736`
- `internal/identityprovider/operator.go:310`
- Existing tests: `keycloak_admin_readiness_test.go`, `keycloak_secret_rotation_test.go`
- H-V42 findings: `baseharbor-plan/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md` (F4)

## Repo-Regel Compliance

- Read-only; no edits, builds, test runs, CI, PR operations, or runtime launches.
- No subagents or delegation (AGENTS §4.8).
- Isolated worktree `w575-0428-406-keycloak` at `64a16557d2`; all other worktrees/branches preserved.
