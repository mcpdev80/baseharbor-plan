# Handoff — w437-0428-359-legacytriage · Triage legacy findings (card 0428-359)

- Card: `t-20261130-legacy-upgrade-runtime-findings` / 0428-359 · Triage legacy findings
- Lane: `w437-0428-359-legacytriage`
- Session: `ses_dd425465dffeZqHnt3K1BvpUvQ`
- Task: read-only triage of the four independent findings carried from historical Plan PRs #133/#139
- Basis (product develop): `00093abcedbbf7bb5992256bccfe9732d9ecf83f` (measured via GitHub API at task start; worktree HEAD confirms `00093abce`)
- Plan board at `4e23a0d1` per Flash GO (owner `w437-0428-359-legacytriage`, `active`), re-verified against `origin/main`
- Mode: read-only isolated worktree `workers/worktrees/w437-0428-359-legacytriage` from product develop; own commit identity `w437-0428-359-legacytriage <w437-0428-359-legacytriage@users.noreply.github.com>`; no commits, no pushes, no product/plan changes

## Scope (disjoint, per mission)
1. deployment-record version 1 — accessibility + the related misleading destroy warning (warning vs. unsafe-deletion claim)
2. provider-registry — whether explicit version 1 files actually match the old supported schema before migration is decided
3. OpenSSL prerequisites of the affected runtime cells (do not repeat the documented Podman/Quadlet work)
4. Keycloak docs, recovery flag, identity catalog — already classified in the linked evidence; reopen only with contrary current evidence

## Findings

### Finding 1 — deployment-record version 1 + destroy warning (Finding 1 & 2 together)
Status: **erledigt / superseded by card 0428-200 (PR #1728, accepted).**

Evidence (current develop `00093abce`):
- `internal/deployment/deployment_store.go:19` `const DeploymentRecordVersion = 2`
- `saveDeploymentRecord` rejects anything else: `internal/deployment/deployment_store.go:421` `if record.Version != DeploymentRecordVersion { return ... "unsupported deployment record version %d" ... }`
- `loadDeploymentRecordFile` raises a typed mismatch: `internal/deployment/deployment_store.go:661-670` `Kind="deployable_version_mismatch"` with message "deployment record version %d is not the supported version %d ... not loadable by this version"
- The masked-"no registered deployment" defect was fixed in card 0428-200 / PR #1728 (merged `4fa5293a49b7a6cd74c6513cf329dec15d08cfa9`, CI 44892854823). At current head `cmd/baha/app_context.go:453-462` maps `deployable_version_mismatch` to an explicit `machine.ErrorInternal` `CauseCode="deployment_record_version_mismatch"`:
  - message: "deployment %s/%s/%s was written by an older BaseHarbor (record version %d); this version supports version %d and refuses to load or migrate it", `Next: "Run the same or a newer BaseHarbor that wrote this deployment's state to inspect or remove it."`
  - helper `parseDeploymentRecordVersionMismatch` at `cmd/baha/app_context.go:612`, extracted in `internal/deployment/deployment_version_mismatch.go`
- Destroy re-resolves via `app_context.go` (so `baha app destroy olddeploy --yes` surfaces the same mismatch, not a deletion hint); `cmd/baha/app_destroy_lifecycle.go:317` keeps a distinct "Core cleanup state is incomplete" preflight check (Core ownership state, not a version-1 record).

Disposition: the v1 record is genuinely rejected by the v2 loader (no usable record), and the warning surfaced to the operator is a **version/mismatch warning, not an unsafe-deletion claim**. The historical finding is correctly closed in the current board; no re-triage required. Superseding card 0428-200 carries the fix.

### Finding 2 — provider-registry version 1
Status: **erledigt / verified against current code (no migration required).**

Evidence (current develop `00093abce`):
- `internal/capability/registry.go:16` `const RegistryVersion = 2`
- `Registry.Validate()` rejects a wrong registry version: `internal/capability/registry.go:395-397` `if r.Version != RegistryVersion { return ... "unsupported provider registry version %d" ... }` → explicit version 1 files are refused, exactly like the deployment record.
- `RegistryStore.Load()` (`internal/capability/registry.go:448-463`) returns `NewRegistry()` (empty) only on `os.ErrNotExist`; any present file must pass `Validate()`, so a v1 file does not load.
- Changelog line 370 ("existing environmentless v1 entries remain readable and migrate during reconciliation") refers to **environmentless bindings** in the v1 identity format, not the registry `version` field — the registry `version` field itself is 2. Verified: reconciliation/`Validate()` keys on binding `Environment`, not on a v1 registry marker.

Disposition: explicit version 1 provider-registry files do **not** match the supported (v2) schema and are refused before any migration decision. The historical finding is correctly closed; no migration is required at this head.

### Finding 3 — OpenSSL prerequisites of affected runtime cells
Status: **verifiziert — kein offener Fehler (historischer Befund bestätigt, kein Fix nötig).**

Evidence (current develop `00093abce`):
- `openssl` appears only in Keycloak internals: `internal/identityprovider/keycloak_database_reload.go:123-138` (cert reload + TLS probe) and its tests. It is an implementation detail, not a runtime prerequisite check.
- No `openssl` installation or prerequisite check exists in the runtime cells: `deploy/` (`deploy/control-plane/{Dockerfile,Dockerfile.binary,assets.go}`, `deploy/postgres/roles.sql`) and `scripts/` (e.g. `scripts/ci-runtime-reset.sh`, `scripts/v0.4.20-runtime-smoke.sh`, `scripts/ci-core-rootless-runtime.sh`) are clean of `openssl`.
- The documented Podman/Quadlet work (`internal/runtime/remoteprojection/quadlet*.go`, `internal/providers/runtime/podman/`, `cmd/baha/podman_doctor_checks.go`) is unchanged by this triage and was explicitly out of scope to repeat.

Disposition: the historical "no explicit OpenSSL installation/prerequisite check in the reviewed setup steps" finding holds at the current head. It is a documentation/gap observation, not a defect this triage is meant to fix; no follow-up card is assigned by this task. Podman/Quadlet work stays with its own ownership.

### Finding 4 — Keycloak docs, recovery flag, identity catalog
Status: **bereits klassifiziert, keine Nacharbeit nötig.**

Evidence (current develop `00093abce`):
- Keycloak: `docs/spec/core-provider-update-v1.md:65` (EN) / `docs/de/spec/core-provider-update-v1.md:65` (DE) state the supported path is the single-Core 26.7.5 → 26.8.0 transition; other minor/major paths are refused before mutation. Confirmed against the historical classification.
- Recovery flag: the previously unreachable flag now reaches a guarded recovery path — `cmd/baha/commands.go:78` exposes `--recovery-file PATH`, wired through `cmd/baha/core_installation.go:121`, `cmd/baha/openbao.go:85`, and guarded at `cmd/baha/machine_http_rotation.go:47-52` (`resolveTargetRecoveryFile` + `platformopenbao.ValidateRecoveryFile`). No additional release-catalog fetch is required.
- Identity catalog: requested #1819 catalog rows are already present exactly once through BaseHarbor PR [#1822](https://github.com/mcpdev80/baseharbor/pull/1822) (merged `90086a1f938e106171b08c76e9bcbc98d89d1de4`); no further catalog edit needed. Card `0428-181` (`t-20261120-r28-identity-dashboard-catalog-consumer`, owner w54) is `wait` behind the #1812→#1819→#1820 chain; card `t-20261118-app-env-recovery-flags-claim` (0428-117) is `closed/accepted`.

Disposition: all three items are already classified in the linked evidence; no contrary current evidence was found. Reopen only if the #1812 chain changes identity-catalog ownership.

## Superseding work documented
- Findings 1 & 2: card `0428-200` (`t-20261120-deployment-version-mismatch-masked`), accepted, PR #1728 merged into develop at `4fa5293a49b7a6cd74c6513cf329dec15d08cfa9`.
- Finding 4 identity catalog: PR #1822 merged at `90086a1f938e106171b08c76e9bcbc98d89d1de4`; card `0428-181` `wait`.
- Finding 4 recovery flag: card `0428-117` `closed/accepted`.

## Boundaries honored
- No product change, no plan edit, no commit, no push (read-only triage).
- No historic card number reused, no current owner overwritten, no product-fix claimed.
- Existing assignments (0428-200, 0428-181, 0428-117) preserved.
