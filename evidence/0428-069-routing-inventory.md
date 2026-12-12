# 0428-069 Read-only Routing Inventory Baseline

## Pinned inputs

- Core `develop` baseline: `8141ea8f3096624db2027826f10b4f3c66863442` (read-only exact-head baseline).
- Plan: baseharbor-plan `main` at `3559e1d1d8d28641d396b38b5bdd2df24960c0e5` (after PR #365), card `tasks/t-20261114-r28-cli2-cli-integration.md`.
- Sources used exactly as the card requires: `cmd/baha/testdata/cli-help-golden.txt` (185 help paths), `cmd/baha/commands.go`, `cmd/baha/completion.go`, `cmd/baha/machine_coverage.go`, plus `cmd/baha/app.go`; plan evidence `evidence/cli-redesign-20261114/{brief.md,command-map.md,code-entry-index.md,contract/cli-command-contract-v1.md}`; check routing `scripts/pr-gate-plan.py`, `scripts/pr-gate-coverage.json`, `scripts/pr-go-unit-shard.py`, `.github/workflows/ci.yml`.

## Exact-head reconciliation and current check routes

At Core `8141ea8f3096624db2027826f10b4f3c66863442`, the exact path-set comparison found all 185 golden help paths in this 185-entry Plan inventory, with no missing or extra paths. The generated `docs/reference/cli-machine-coverage.md` (blob `b2ae9e289a9dcf77142dc0a523160fca08708759`) has 187 data rows: 104 semantic, 64 presentation, 17 excluded and 2 aliases. The two additional rows are the aliases `baha app workspace paths` and `baha workspace paths` of their canonical `... path` commands. These are separate counts for the executable help-path inventory and the generated machine-coverage reference.

`app maintenance` is implemented at `cmd/baha/app_maintenance_client.go:31` but is not registered in `rootCommand`/`appCommand` and appears in neither the golden help inventory nor the generated coverage reference. It remains an implemented-but-unregistered routing gap. Completion still hard-codes `dev`, `test` and `prod` environment candidates at `cmd/baha/completion.go:84-89`.

Existing check routes for a future registration candidate are: the trusted selector's registration/mixed-source handling at `scripts/pr-gate-plan.py:1352-1378`; help-surface and related source mappings in `scripts/pr-gate-coverage.json`; required client test binding beginning at `scripts/pr-go-unit-shard.py:15`; `PR · Go unit` selection for non-draft develop pull requests at `.github/workflows/ci.yml:1668`; and the generic `cli-guided-tests` command's `^TestGuided` restriction at `.github/workflows/ci.yml:1757`. These routes are evidence for future candidate qualification, not checks run by this read-only inventory update.

## 1. Three destroy paths (baseline first entries)

### 1.1 Root `baha destroy` — whole installation

- Registration: `rootCommand()` child at `cmd/baha/commands.go:94-101`; Run delegates to `runtimeDestroyCommand` (`cmd/baha/runtime_destroy_all.go:39`).
- Handler flow: JSON mode parses `--yes`, `--all` (compat alias; installation scope is now default), `--delete-data` -> `withSelectedCoreDataDeletion` -> `destroyInstallation`/`destroyControlPlane`; text mode `runtimeDestroyAll` -> `destroyInstallation`.
- Target/environment selection: operates across all configured Targets; per-deployment target override via `withTargetOverride`; no environment selection.
- Mutation and consent boundary: `authorizeCurrentMCPContext(parent, "installation.destroy", ...)`; concrete impact plan rendered then `authorizeRuntimeDestroyImpact` with stale-impact-consent recheck (plan ID + mutation revision); per-deployment `executeApplicationDestroyLifecycle(NAME --environment ENV --yes --full-reset)`; blocked Targets and Targets whose inventory was unavailable left untouched with ownership state retained for retry; host-CA anchors removed only after successful runtime cleanup, unverified anchors PRESERVED; local XDG state removed only when zero blockers.
- Machine classification: semantic operation `control-plane.destroy` (`machine_coverage.go` `cliMachineOperations["baha destroy"]`); semantic-mode note: always whole installation regardless of repository.
- Proposed destination: `system destroy` (contract §133) / `platform destroy` group shorthand (contract §63); command-map: `baha destroy` -> `baha platform destroy`.
- Existing check routes: changes to `cmd/baha/commands.go`/`machine_coverage.go` together with `env_destroy.go` + `env_destroy_integration_test.go` select the `env-destroy-registration` area (`scripts/pr-gate-plan.py:1352-1375`) requiring CODE_CHECKS + CLI_CHECKS + integration/docker|podman coreless-lifecycle; otherwise shared-registration changes are mixed source requiring independent diff review. Coverage rows: `gate.full-destroy`, `installation.destroy-retry`, native `podman.installation-destroy-tests` (`cmd/baha/installation_destroy_native_test.go`), `source.gate.atomic.docker|podman.full.destroy` (`scripts/pr-gate-coverage.json`).
- Unresolved disposition: `--all` explicitly kept as compatibility alias (registered decision in help text); no other open decision on this path.

### 1.2 `baha app destroy` — single application

- Registration: appended by `configuredApplicationCommand` at `cmd/baha/commands.go:249` (`appDestroyCommand(store)`); base group `appCommand` at `cmd/baha/app.go:21`.
- Handler: `appDestroyCommand` at `cmd/baha/app_lifecycle.go:285` -> `executeApplicationDestroyLifecycle`; remote AccessProvider targets route to `remoteApplicationDestroyCLI`; uninitialized repositories short-circuit via `finishUninitializedRepositoryDestroy`.
- Target/environment selection: `effectiveTarget(ctx)`; application identity by NAME, `--uuid DEPLOYMENT-ID` (accepted per 0427-175 as the only unambiguous identity on a poisoned registry) or repository-bound resolution.
- Mutation and consent boundary: JSON unconfirmed emits preview only (`buildApplicationRuntimeRetirementPlan`, or `buildApplicationDestructionPlan` with `--full-reset`); confirmed run requires `authorizeApplicationDestruction` (`cmd/baha/application_destroy_authorization.go:222`) with stale-impact-consent fail-closed (line 263); provider changes and permanent data deletion require explicit approval of the current plan; shared, foreign and ambiguously owned resources preserved and reported; stop-mode variant via `applicationStopModeKey` (used by env destroy KEEP).
- Machine classification: semantic operation `destroy` (`cliMachineOperations["baha app destroy"]`).
- Proposed destination: `baha app setup destroy` (command-map; contract §177).
- Existing check routes: coverage row `source.cmd_baha_app_destroy_volumes_recovery_backup_test_go` (`cmd/baha/app_destroy_volumes_recovery_backup_test.go`, atomic docker|podman data-capabilities); commands.go registration edits fall under the shared-registration mixed-source rule; `PR · Go unit` package discovery covers `./cmd/baha`.
- Pending: destination group `app setup` is candidate-only; app-data card 0428-064 is still `planned` at the pinned plan main, so no accepted handler exists for the destination yet.

### 1.3 `baha env destroy` — environment-scoped

- Registration: `envDestroyCommand()` (`cmd/baha/env_destroy.go:26`) returns the new top-level `env` group (owner ruling 2026-11-16, card 0428-055) with a `destroy` child; registered as a root child at `cmd/baha/commands.go:141`. Sibling `env show` handled by `inspectEnvCommand`.
- Handler: `envDestroyCommandRun` (`cmd/baha/env_destroy.go:85`); argument parsing `parseEnvDestroyArgs`.
- Target/environment selection: `resolveEnvSelection` — Target from context override / `BASEHARBOR_TARGET` / configured default; environment from positional NAME or `BASEHARBOR_ENVIRONMENT`; missing selection fails with an actionable conflict error.
- Mutation and consent boundary: `deployment.CollectEnvironmentDestroyScope`; fail-closed on unknown ownership/impact (`machine.ErrorOwnershipAmbiguous`, denial audited); per-deployment owner verification (OwnerVerified, scoped, environment binding) before each lifecycle step; KEEP (default) stops runtimes retaining data/recovery/owners via app-stop semantics; `--delete-data` requires separate explicit consent — typed `DELETE` interactively or `--confirm-delete-data` non-interactively (which requires `--delete-data`); each member verified present/absent after processing; identity removed only after all steps succeed, retained for retry on failure; audit event `env.destroy` recorded best-effort with authorization-decision precedence rules.
- Machine classification: presentation — `cliPresentationCommands["baha env destroy"]`: "no machine tool yet (pending semantic MCP coverage). The --json surface exposes the plan." Explicit unresolved machine-coverage decision.
- Proposed destination: the brief taxonomy keeps `env` top-level and the contract routes env delete there (guided delete with Keep/Delete data choice); no literal command-map row for `baha env destroy` exists — disposition gap to record in the plan card.
- Existing check routes: `env-destroy-registration` trusted-plan area (pr-gate-plan.py:1352); coverage rows `source.cmd.baha.commands.env.destroy`, `source.cmd.baha.env.destroy`, `source.cmd.baha.env.destroy.integration.test` (required test `TestEnvironmentDestroyNativeLifecycle`, `cmd/baha/env_destroy_integration_test.go:23`), `source.cmd.baha.machine.coverage.env.destroy`, EN/DE `docs/cli|de/cli/command-index.md`, `docs/reference/cli-machine-coverage.md`, `internal/deployment/environment_destroy_scope.go(+test)` — all selecting integration/docker|podman coreless-lifecycle gates.

## 2. Remaining legacy routes (inventory)
The table below inventories all 185 golden help paths (columns: path | shipped usage/flags | machine classification | proposed destination). Classification source: `cmd/baha/machine_coverage.go` (`cliMachineOperations` = semantic with operation ID, `cliExcludedCommands` = deliberately outside the machine boundary, `cliPresentationCommands` = CLI-only presentation, otherwise command group/gap pending #787). Root-namespace `workspace` clones classify through their canonical `app workspace` twins. Destinations from plan `command-map.md` (all proposed names pending the contract task; existing behavior is not replaced). Handler entry points and per-entry option clues are additionally documented in the plan's `code-entry-index.md` (generated at Core cd77e20e; re-verify against this baseline before wiring).

Notable registrations for the later tree (all in `cmd/baha/commands.go` root Children, lines 34-169): new(34), open(35), init(36-42), list(43-56), inspect(57-62), backup(63-68), restore(69-74), up(75-85), down(86-93), destroy(94-101), plan(102-112), logs(113-122), status(123), doctor(124-136), provider(137), stack(138), workspace(139), target(140), env(141), use(142), node(143), onboard(144), workstation(145), user(146), dev(147), config(148), context(149), shell-init(150), prompt(151), policy(152), access(153), agent(154), mcp(155), serve(156), app(157), connect(158), disconnect(159), connections(160), openbao(161), trust(162), login(163), logout(164), whoami(165), update(166), version(167), then tui/completion/__complete appended at 169. App children appended in `configuredApplicationCommand` (commands.go:218-256), with the 0428-063 urls append block conflict-free after the reserved list.

| Path | Shipped usage and flags | Machine classification | Proposed destination |
| --- | --- | --- | --- |
| `baha` | `baha <command> [options]` | presentation | — |
| `baha access` | `baha access assign\|--assign PERSON [--json] \| baha access offboard\|--offboard PERSON [--json]` | group/gap | baha access grant |
| `baha access assign` | `baha access assign PERSON [--json]` | excluded | baha access grant assign |
| `baha access offboard` | `baha access offboard PERSON [--json]` | excluded | baha access grant remove |
| `baha agent` | `baha agent describe [-o json\|--output json]` | group/gap | baha system agent |
| `baha agent describe` | `baha agent describe [-o json\|--output json]` | presentation | baha system agent describe |
| `baha app` | `baha app <command> [options]` | group/gap | baha app |
| `baha app apply` | `baha app apply [NAME] [--skip-memory-preflight] [--confirm-candidate <digest>] [--workload-port NAME=PORT]` | semantic:apply | baha app up |
| `baha app backup` | `baha app backup [NAME] [--output FILE] [--password-file FILE] [--include-state CLASS] [--exclude-state CLASS]` | semantic:backup | baha app data backup |
| `baha app cache` | `baha app cache [INSTANCE] [--app NAME]` | excluded | baha app data cache |
| `baha app create` | `baha app create NAME [--environment ENV] [--sql\|--sql-instance NAME] [--cache\|--cache-instance NAME] [--key-value\|--key-value-instance NAME] [--document-db\|--document-db-instance NAME] [--messaging-queue\|--messaging-queue-instance NAME] [--messaging-pubsub\|--messaging-pubsub-instance NAME] [--messaging-stream\|--messaging-stream-instance NAME] [--s3\|--s3-bucket NAME] [--secrets\|--require-secret NAME]...` | semantic:app.create | — |
| `baha app creds` | `baha app creds postgres\|valkey [INSTANCE] [--app NAME] [--reveal]` | semantic:app.connection | baha app data services |
| `baha app destroy` | `baha app destroy [NAME] [--uuid DEPLOYMENT-ID] [--yes]` | semantic:destroy | baha app setup destroy |
| `baha app doctor` | `baha app doctor [NAME] [--fix --yes]` | semantic:doctor | baha app doctor |
| `baha app down` | `baha app down [NAME] [--yes]` | semantic:app.stop | baha app down |
| `baha app edit` | `baha app edit [NAME] [-e ENV\|--environment ENV]` | semantic:app.edit | baha app setup edit |
| `baha app env` | `baha app env [NAME] [--format dotenv\|shell\|json\|yaml] [--reveal] [--path]` | semantic:app.environment | baha app data env / app data services |
| `baha app evidence` | `baha app evidence [NAME] [-e ENV\|--environment ENV] [-o json\|--output json]` | semantic:evidence | baha app data export |
| `baha app exec` | `baha app exec [--app NAME] [-e ENV\|--environment ENV] [COMPONENT\|-c NAME] [--cmd CMD\|COMMAND [ARG...]]` | excluded | baha app exec |
| `baha app export` | `baha app export [NAME] [--include STATE]... --password-file FILE [--output FILE]` | presentation | — |
| `baha app footprint` | `baha app footprint show [NAME] [-o json\|--output json] [--details]` | group/gap | baha app plan |
| `baha app footprint show` | `baha app footprint show [NAME] [-o json\|--output json] [--details]` | semantic:app.footprint.show | baha app plan |
| `baha app init` | `baha app init --agents [--json] \| baha app init [--quick] [--json] \| baha app init [--input NAME=VALUE]... [--hostname HOST] [--tls acme\|existing\|local] [--cert-dir DIR] [--yes] \| baha app init [NAME] [-e ENV\|--environment ENV] [--sql\|--sql-instance NAME] [--cache\|--cache-instance NAME] [--key-value\|--key-value-instance NAME] [--document-db\|--document-db-instance NAME] [--messaging-queue\|--messaging-queue-instance NAME] [--messaging-pubsub\|--messaging-pubsub-instance NAME] [--messaging-stream\|--messaging-stream-instance NAME] [--s3\|--s3-bucket NAME] [--secrets\|--require-secret NAME] [--workload-component NAME]... [--workload-source KIND:PATH]` | semantic:app.adopt | baha app setup init |
| `baha app inspect` | `baha app inspect [PATH] [--verbose] [-o json\|--output json\|--json]` | semantic:inspect | baha app setup inspect |
| `baha app list` | `baha app list [--all-targets]` | semantic:app.list | baha app list |
| `baha app logs` | `baha app logs [COMPONENT] [--follow] [--tail N] [-c NAME]... [--app NAME] [-e ENV\|--environment ENV] [--json]` | excluded | baha app logs |
| `baha app new` | `baha app new [NAME] [--directory PARENT] [--stack go\|nextjs\|python\|quarkus \| --stack-profile NAME] [--emit-backstage --backstage-owner OWNER [--backstage-lifecycle LIFECYCLE]] [-e ENV\|--environment ENV] [--http] [--sql] [--cache] [--key-value] [--document-db] [--queue] [--pubsub] [--stream] [--s3] [--secrets] [--require-secret NAME]... [--telemetry] [--all] [-o json\|--output json]` | semantic:app.new | baha app setup new |
| `baha app perses` | `baha app perses <command> [NAME] [--json]` | presentation | — |
| `baha app perses disable` | `baha app perses disable [NAME] [--json]` | semantic:app.perses.disable | — |
| `baha app perses enable` | `baha app perses enable [NAME] [--json]` | semantic:app.perses.enable | — |
| `baha app perses remove` | `baha app perses remove [NAME] [--json]` | semantic:app.perses.remove | — |
| `baha app perses status` | `baha app perses status [NAME] [--json]` | semantic:app.perses.status | — |
| `baha app plan` | `baha app plan [NAME] [-o json\|--output json]` | semantic:plan | baha app plan |
| `baha app preflight` | `baha app preflight [NAME]` | semantic:app.preflight | baha app plan |
| `baha app prune` | `baha app prune <name>` | semantic:app.prune | baha app setup prune |
| `baha app pull` | `baha app pull [-c COMPONENT[,COMPONENT...]] [--up] [--check] [--manifest PATH] [-o json\|--output json]` | semantic:app.pull | — |
| `baha app restore` | `baha app restore [BACKUP] [NAME] [--password-file FILE] [--json]` | semantic:restore | baha app data restore |
| `baha app runtime-identity` | `baha app runtime-identity <rotate\|revoke> [NAME] [--yes]` | group/gap | baha app data secrets identity |
| `baha app runtime-identity revoke` | `baha app runtime-identity revoke [NAME] [--yes]` | semantic:runtime-identity.revoke | baha app data secrets identity revoke |
| `baha app runtime-identity rotate` | `baha app runtime-identity rotate [NAME] [--yes]` | semantic:runtime-identity.rotate | baha app data secrets identity rotate |
| `baha app secret` | `baha app secret <command> [options]` | group/gap | baha app data secrets |
| `baha app secret delete` | `baha app secret delete [NAME] KEY [--yes]` | semantic:secret.delete | baha app data secrets delete |
| `baha app secret list` | `baha app secret list [NAME]` | semantic:secret.list | baha app data secrets list |
| `baha app secret set` | `baha app secret set [NAME] KEY [--stdin \| --file PATH]` | semantic:secret.set | baha app data secrets set |
| `baha app secret tls-set` | `baha app secret tls-set [NAME] --cert-file PATH --key-file PATH [--chain-file PATH]` | semantic:secret.tls-set | baha app data secrets set (TLS-validiertes Paar) |
| `baha app secure-profile` | `baha app secure-profile export [NAME] --password-file FILE --output FILE` | group/gap | baha app data export |
| `baha app secure-profile export` | `baha app secure-profile export [NAME] --password-file FILE [--output FILE]` | presentation | baha app data export |
| `baha app shell` | `baha app shell [COMPONENT] [-c NAME] [--app NAME] [-e ENV\|--environment ENV]` | excluded | baha app exec |
| `baha app show` | `baha app show [NAME]` | semantic:app.show | baha app status |
| `baha app sql` | `baha app sql [INSTANCE] [--app NAME]` | excluded | baha app data sql |
| `baha app status` | `baha app status [NAME] [-c COMPONENT[,COMPONENT]] [-o json\|--output json]` | semantic:status | baha app status |
| `baha app stop` | `baha app stop [NAME] [--yes]` | semantic:app.stop | baha app down |
| `baha app tls` | `baha app tls <command>` | group/gap | baha app data tls |
| `baha app tls update` | `baha app tls update [--check]` | semantic:tls.update | baha app data tls (Wizard/Flags) |
| `baha app up` | `baha app up [NAME] [--yes\|-y] [--skip-memory-preflight]` | semantic:apply | baha app up |
| `baha app update` | `baha app update [--check] [--backup-password-file FILE \| --no-backup]` | semantic:update | baha app pull --up |
| `baha app urls` | `baha app urls [NAME] [-c NAME]... [--print] [--json] [-e ENV\|--environment ENV]` | excluded | — |
| `baha app version` | `baha app version [NAME] [-c COMPONENT[,COMPONENT]] [-o json\|--output json]` | presentation | baha app status / app source list |
| `baha app versions` | `baha app versions [--all-targets] [-c COMPONENT[,COMPONENT]] [-o json\|--output json]` | semantic:app.versions | baha app list --all-targets / app status |
| `baha app workspace` | `baha app workspace [<init\|map\|show\|resolve\|status\|update\|path\|source\|component> [options]]` | presentation | baha app source |
| `baha app workspace component` | `baha app workspace component <list\|add\|remove> [options]` | presentation | — |
| `baha app workspace component add` | `baha app workspace component add COMPONENT SOURCE[@SUBPATH] [--manifest PATH] [-o json]` | presentation | — |
| `baha app workspace component list` | `baha app workspace component list [COMPONENT] [--manifest PATH] [--source ID] [-o json]` | presentation | — |
| `baha app workspace component remove` | `baha app workspace component remove COMPONENT [--manifest PATH] [-o json]` | presentation | — |
| `baha app workspace init` | `baha app workspace init [--manifest PATH] --source ID=REPOSITORY [--source ...] [--local ID=PATH] [--local ...] [--oci ID=IMAGE] --component COMPONENT=SOURCE[@SUBPATH]... [-o json]` | semantic:workspace.init | baha app setup init / app source add |
| `baha app workspace map` | `baha app workspace map SOURCE PATH [--manifest PATH] [-o json]` | semantic:workspace.map | baha app source path |
| `baha app workspace path` | `baha app workspace path SOURCE [PATH] [--manifest PATH] [--show-current] [-o json]` | semantic:workspace.map | — |
| `baha app workspace resolve` | `baha app workspace resolve [--manifest PATH] [-o json\|--output json]` | semantic:workspace.resolve | baha app source component list |
| `baha app workspace show` | `baha app workspace show [--manifest PATH] [-o json\|--output json]` | semantic:workspace.show | baha app source list |
| `baha app workspace source` | `baha app workspace source <add\|remove> [options]` | presentation | — |
| `baha app workspace source add` | `baha app workspace source add [--manifest PATH] [--source ID=REPOSITORY] [--local ID=PATH] [--oci ID=IMAGE] [-o json]` | presentation | — |
| `baha app workspace source remove` | `baha app workspace source remove SOURCE [--manifest PATH] [--keep-components] [-o json]` | presentation | — |
| `baha app workspace status` | `baha app workspace status [--manifest PATH] [--fetch] [-o json\|--output json]` | semantic:workspace.status | baha app source list (Statusdetails) |
| `baha app workspace update` | `baha app workspace update [--manifest PATH] [--check] [-o json\|--output json]` | semantic:workspace.update | baha app pull |
| `baha backup` | `baha backup [options]` | semantic:backup | baha app data backup |
| `baha completion` | `baha completion bash\|zsh\|fish` | presentation | baha system shell completion |
| `baha config` | `baha config prompt [options]` | group/gap | baha platform organization / system shell prompt |
| `baha config organization` | `baha config organization set\|show\|check\|update [options]` | group/gap | baha platform organization |
| `baha config organization check` | `baha config organization check [-o json]` | semantic:organization.check | baha platform organization check |
| `baha config organization set` | `baha config organization set --source oci\|git\|local\|system [--location LOCATION] [--requested TAG\|REF] [--environment ENV] [-o json]` | semantic:organization.set | baha platform organization set |
| `baha config organization show` | `baha config organization show [--environment ENV] [--preferences FILE] [-o json]` | semantic:organization.inspect | baha platform organization show |
| `baha config organization update` | `baha config organization update --yes [--environment ENV] [-o json]` | semantic:organization.update | baha platform organization update |
| `baha config prompt` | `baha config prompt [--enable\|--disable] [--preset minimal\|compact\|accessible\|detailed\|none] [--position before-path\|after-path\|right] [--environment never\|critical-only\|always] [--show-application\|--hide-application] [--text-only\|--color-output] [--prod-indicator TEXT] [--label TARGET=LABEL] [--color KEY=VALUE]` | presentation | baha system shell prompt |
| `baha connect` | `baha connect SOURCE TARGET` | semantic:connectivity.connect | baha app connection add |
| `baha connections` | `baha connections` | semantic:connectivity.list | baha app connection list |
| `baha context` | `baha context use [--shell bash\|zsh\|fish] TARGET \| clear \| show` | presentation | — |
| `baha context clear` | `baha context clear [--shell bash\|zsh\|fish]` | presentation | — |
| `baha context show` | `baha context show` | presentation | — |
| `baha context use` | `baha context use [--shell bash\|zsh\|fish] TARGET` | presentation | — |
| `baha destroy` | `baha destroy [--yes]` | semantic:control-plane.destroy | baha platform destroy |
| `baha dev` | `baha dev <credentials\|domain\|hosts\|cleanup>` | group/gap | baha system domain / credentials / hosts / cleanup |
| `baha dev cleanup` | `baha dev cleanup --yes` | excluded | baha system cleanup |
| `baha dev credentials` | `baha dev credentials [--reset] [--username USER] [--password-file FILE]` | semantic:dev.credentials | baha system credentials |
| `baha dev domain` | `baha dev domain [DOMAIN]` | semantic:dev.domain | baha system domain |
| `baha dev hosts` | `baha dev hosts <status\|sync\|remove> [--yes]` | excluded | baha system hosts |
| `baha disconnect` | `baha disconnect SOURCE TARGET` | semantic:connectivity.disconnect | baha app connection remove |
| `baha doctor` | `baha doctor [--fix --yes] [-o json\|--output json]` | semantic:control-plane.doctor | baha app doctor / platform local doctor |
| `baha down` | `baha down [options]` | semantic:control-plane.stop | baha app down / platform local down |
| `baha env` | `baha env [show\|destroy <NAME>] [-o json\|--output json\|--json]` | presentation | — |
| `baha env destroy` | `baha env destroy [NAME] [--keep-data \| --delete-data [--confirm-delete-data]] [--yes \| --no-input] [-o json\|--output json\|--json]` | presentation | — |
| `baha init` | `baha init --agents [--json] \| baha init [--quick] [--json] [--input NAME=VALUE]... [--yes]` | semantic:app.adopt | baha app setup init |
| `baha inspect` | `baha inspect [options]` | semantic:inspect | baha app setup inspect |
| `baha list` | `baha list [--all-targets]` | semantic:app.list | baha app list |
| `baha login` | `baha login -e ENV\|--environment ENV [--init-tenant] [--tenant-slug SLUG] [--tenant-name NAME] [--ca FILE] [--auth-code-file FILE] [--no-browser]` | excluded | baha access login |
| `baha logout` | `baha logout -e ENV\|--environment ENV` | excluded | baha access logout |
| `baha logs` | `baha logs [SERVICE] [--follow] [--app NAME]` | excluded | baha app logs |
| `baha mcp` | `baha mcp serve` | group/gap | baha system mcp |
| `baha mcp serve` | `baha mcp serve` | presentation | baha system mcp serve |
| `baha new` | `baha new [application\|stack\|target\|provider\|workspace] [options]` | presentation | baha guided task selection → app setup new / target new / platform stack new / platform provider author init / app setup init |
| `baha node` | `baha node [add\|connect\|list\|status\|disconnect]` | group/gap | baha platform node |
| `baha node add` | `baha node add [NODE] --runtime docker\|podman [--target NAME] [--core-url https://HOST:PORT] [--core-address HOST:PORT] [--ca-file FILE] [--tenant-id UUID] [--environment ENV] [--output FILE] [--json]` | semantic:node.add | baha platform node add |
| `baha node connect` | `baha node connect [ENROLLMENT-FILE] [--connector-bin FILE] [--json]` | semantic:node.connect | baha platform node connect |
| `baha node disconnect` | `baha node disconnect TARGET --yes [--json]` | semantic:node.disconnect | baha platform node disconnect |
| `baha node list` | `baha node list [--json]` | semantic:node.list | baha platform node list |
| `baha node status` | `baha node status TARGET [--json]` | semantic:node.status | baha platform node status |
| `baha onboard` | `baha onboard [--target NAME] [--json] \| baha onboard --import PRIVATE_FILE [--target-name NAME] [--trust-host-ca\|--skip-host-trust] [--configure-hosts\|--skip-hosts] \| baha onboard --invite [--name PERSON] [--login LOGIN] [--email EMAIL] [--station DEVICE] [--certificate-ttl 5y] [--output PRIVATE_FILE] \| baha onboard --init-tenant [-e ENV] [--tenant-slug SLUG --tenant-name NAME]` | presentation | baha platform remote connect / access user invite / access tenant init |
| `baha open` | `baha open [--print] [--json]` | presentation | baha app urls |
| `baha openbao` | `baha openbao <command> [options]` | group/gap | baha platform secrets |
| `baha openbao bootstrap` | `baha openbao bootstrap --recovery-file PATH` | semantic:openbao.bootstrap | baha platform secrets bootstrap |
| `baha openbao rotate` | `baha openbao rotate --recovery-file PATH` | semantic:openbao.rotate | baha platform secrets rotate |
| `baha openbao status` | `baha openbao status` | semantic:openbao.status | baha platform secrets status |
| `baha openbao unseal` | `baha openbao unseal --recovery-file PATH` | semantic:openbao.unseal | baha platform secrets unseal |
| `baha plan` | `baha plan [NAME] [-o json\|--output json]` | semantic:plan | baha app plan |
| `baha policy` | `baha policy <check\|explain> [NAME] [-e ENV\|--environment ENV] [-o json\|--output json]` | group/gap | baha app policy |
| `baha policy check` | `baha policy check [NAME] [-e ENV\|--environment ENV] [-o json\|--output json]` | semantic:policy.check | baha app policy check |
| `baha policy explain` | `baha policy explain [NAME] [-e ENV\|--environment ENV] [-o json\|--output json]` | semantic:policy.explain | baha app policy explain |
| `baha provider` | `baha provider <command> [options]` | group/gap | baha platform provider + platform provider author |
| `baha provider add` | `baha provider add ID [--descriptor DIR \| --provider-id ID --kind KIND --capability NAME] --endpoint URL [trust options] [-o json]` | semantic:provider.add | baha platform provider add |
| `baha provider init` | `baha provider init ID [--path DIR] [-o json\|--output json]` | semantic:provider.init | baha platform provider author init |
| `baha provider inspect` | `baha provider inspect ID [-o json]` | semantic:provider.inspect | baha platform provider show |
| `baha provider list` | `baha provider list [-o json]` | semantic:provider.list | baha platform provider list |
| `baha provider remove` | `baha provider remove ID --yes [-o json]` | semantic:provider.remove | baha platform provider remove |
| `baha provider test` | `baha provider test [PATH] [-o json\|--output json]` | semantic:provider.test | baha platform provider author test |
| `baha provider verify` | `baha provider verify ID [-o json]` | semantic:provider.verify | baha platform provider verify |
| `baha restore` | `baha restore [options]` | semantic:restore | baha app data restore |
| `baha serve` | `baha serve` | excluded | baha platform local serve |
| `baha shell-init` | `baha shell-init bash\|zsh\|fish` | presentation | baha system shell init |
| `baha stack` | `baha stack list\|show\|create` | group/gap | baha platform stack |
| `baha stack create` | `baha stack create [NAME --component ID:ROLE:STACK ...] [--extends NAME] [--scope user\|repository] [-o json\|--output json]` | semantic:stack.create | baha platform stack new |
| `baha stack list` | `baha stack list [-o json\|--output json]` | semantic:stack.list | baha platform stack list |
| `baha stack show` | `baha stack show NAME [-o json\|--output json]` | semantic:stack.show | baha platform stack show |
| `baha status` | `baha status [-o json\|--output json]` | semantic:control-plane.status | baha app status / platform local status |
| `baha target` | `baha target [list\|show\|policy\|create\|delete\|activate\|deactivate] [-o json\|--output json\|--json]` | semantic:target | baha target |
| `baha target activate` | `baha target activate NAME` | presentation | baha context use |
| `baha target create` | `baha target create NAME --runtime-provider PROVIDER --access ACCESS --access-provider PROVIDER --reference REFERENCE [--scope SCOPE] [--tenant-id UUID] [--deployment-preset development\|test\|staging\|production\|custom] [--default] [--docker-endpoint SOCKET \| --docker-context CONTEXT] [--docker-mode rootless\|rootful]; baha target create NAME --from-recovery PATH` | semantic:target.create | baha target new |
| `baha target deactivate` | `baha target deactivate` | presentation | baha context clear |
| `baha target delete` | `baha target delete NAME` | semantic:target.delete | baha target remove |
| `baha target list` | `baha target list [-o json\|--output json\|--json]` | semantic:target.list | baha target list |
| `baha target policy` | `baha target policy <show\|set> NAME` | group/gap | baha target policy |
| `baha target policy set` | `baha target policy set NAME [--deployment-preset development\|test\|staging\|production\|custom\|none] [--deployment-branches BRANCHES] [--deployment-dirty yes\|no] [--deployment-commit yes\|no] [--deployment-remote-commit yes\|no] [--deployment-approval yes\|no] [--deployment-image-digest yes\|no]` | presentation | baha target policy edit |
| `baha target policy show` | `baha target policy show NAME` | semantic:target | baha target policy show |
| `baha target show` | `baha target show [NAME] [-o json\|--output json\|--json]` | semantic:target | baha target show |
| `baha trust` | `baha trust <status\|export\|install\|uninstall> [options]` | group/gap | baha system trust |
| `baha trust export` | `baha trust export --output PATH` | semantic:trust.export | baha system trust export |
| `baha trust install` | `baha trust install --yes` | semantic:trust.install | baha system trust install |
| `baha trust status` | `baha trust status` | semantic:trust.status | baha system trust status |
| `baha trust uninstall` | `baha trust uninstall [--yes] [--json]` | semantic:trust.uninstall | baha system trust uninstall |
| `baha tui` | `baha tui [--json]` | presentation | baha system tui |
| `baha up` | `baha up [NAME] [-e ENV\|--environment ENV] [--yes] [--skip-memory-preflight] [--control-plane-only] [--ha] [--trust-host-ca] [--postgres-port PORT] [--openbao-port PORT] [--recovery-file PATH]` | semantic:control-plane.up | baha app up / platform local up |
| `baha update` | `baha update [--check] [--yes] [--channel stable\|rc \| --version VERSION] [--recover]` | semantic:release.check | baha system update |
| `baha use` | `baha use [TARGET]` | presentation | baha context use |
| `baha user` | `baha user list \| baha user offboard LOGIN [--yes]` | presentation | baha access user |
| `baha user list` | `baha user list` | presentation | baha access user list |
| `baha user offboard` | `baha user offboard LOGIN [--yes]` | excluded | baha access user offboard |
| `baha version` | `baha version [-o json\|--output json\|--json]` | presentation | baha system version |
| `baha whoami` | `baha whoami -e ENV\|--environment ENV` | semantic:operator.identity | baha access whoami |
| `baha workspace` | `baha workspace [<init\|map\|show\|resolve\|status\|update\|path\|source\|component> [options]]` | presentation | baha app source |
| `baha workspace component` | `baha workspace component <list\|add\|remove> [options]` | presentation | — |
| `baha workspace component add` | `baha workspace component add COMPONENT SOURCE[@SUBPATH] [--manifest PATH] [-o json]` | presentation | — |
| `baha workspace component list` | `baha workspace component list [COMPONENT] [--manifest PATH] [--source ID] [-o json]` | presentation | — |
| `baha workspace component remove` | `baha workspace component remove COMPONENT [--manifest PATH] [-o json]` | presentation | — |
| `baha workspace init` | `baha workspace init [--manifest PATH] --source ID=REPOSITORY [--source ...] [--local ID=PATH] [--local ...] [--oci ID=IMAGE] --component COMPONENT=SOURCE[@SUBPATH]... [-o json]` | semantic:workspace.init | baha app setup init / app source add |
| `baha workspace map` | `baha workspace map SOURCE PATH [--manifest PATH] [-o json]` | semantic:workspace.map | baha app source path |
| `baha workspace path` | `baha workspace path SOURCE [PATH] [--manifest PATH] [--show-current] [-o json]` | presentation | — |
| `baha workspace resolve` | `baha workspace resolve [--manifest PATH] [-o json\|--output json]` | semantic:workspace.resolve | baha app source component list |
| `baha workspace show` | `baha workspace show [--manifest PATH] [-o json\|--output json]` | semantic:workspace.show | baha app source list |
| `baha workspace source` | `baha workspace source <add\|remove> [options]` | presentation | — |
| `baha workspace source add` | `baha workspace source add [--manifest PATH] [--source ID=REPOSITORY] [--local ID=PATH] [--oci ID=IMAGE] [-o json]` | presentation | — |
| `baha workspace source remove` | `baha workspace source remove SOURCE [--manifest PATH] [--keep-components] [-o json]` | presentation | — |
| `baha workspace status` | `baha workspace status [--manifest PATH] [--fetch] [-o json\|--output json]` | semantic:workspace.status | baha app source list (Statusdetails) |
| `baha workspace update` | `baha workspace update [--manifest PATH] [--check] [-o json\|--output json]` | semantic:workspace.update | baha app pull |
| `baha workstation` | `baha workstation new \| baha workstation list \| baha workstation revoke NAME [--yes]` | presentation | baha access workstation |
| `baha workstation list` | `baha workstation list` | presentation | baha access workstation list |
| `baha workstation new` | `baha workstation new [--user LOGIN] [--name DEVICE] [--certificate-ttl 5y] [--output PRIVATE_FILE]` | excluded | baha access workstation new |
| `baha workstation revoke` | `baha workstation revoke NAME [--yes]` | excluded | baha access workstation revoke |

## 3. Pending handlers and unresolved decisions (explicit)

- 0428-064 app-data: `planned` at pin. Blocks wiring of `app env`, `app creds`, `app secret`, `app tls` destinations (`app data …`); Core registers them separately today (commands.go app children).
- 0428-066 wizard-env: `planned` at pin. Core PR #1999 (head 207685a8) changes commands.go, app.go, machine_coverage.go; its trusted-plan native minima failed and need independent exact PR/base/head approval. Blocks env wizard / app setup destinations.
- The other six prerequisites (app-export, app-interact, app-status, context-shell, source-pull, wizard-platform) are `closed` at the pinned plan main.
- `baha env destroy` has no machine tool yet (presentation classification); semantic MCP coverage decision pending.
- `baha env destroy` has no command-map destination row; disposition must be recorded.
- Completion hard-codes `{dev,test,prod}` environment candidates (completion.go:128-132) — a name-semantic special case the contract flags for removal pending explicit policy/authorization behavior.
- Compatibility aliases to preserve through the agreed period: root `destroy --all`, `app destroy --uuid`, legacy shorthands `plan/logs/status/doctor/down` (repository-aware routing in commands.go).
- Shared help, completion, and generated help/command indexes are deferred to the integrated tree (0428-070 owns EN/DE guidance independently).

## 4. Verification seams for the future integration candidate

`TestCLIHelpGoldenMatchesEveryExecutableHelpInvocation` (help_golden_invocation_test.go:15; golden + test map to both data-capabilities gates, pr-gate-coverage.json:3410-3427), `TestCompletionAfterSubcommandSpaceReturnsChildren` (completion_test.go:108), `TestMachineDocumentationTracksRegistryAndCommandTree` (machine_documentation_test.go:16), `TestCorelessPlanCLIJSONMCPParityAndStableIdentity` (app_coreless_machine_test.go:14), `TestEnvironmentDestroyNativeLifecycle` (env_destroy_integration_test.go:23). `cli-guided-tests` runs only `^TestGuided` (ci.yml:1757). `REQUIRED_CLIENT_TESTS` in scripts/pr-go-unit-shard.py:15 currently binds only the five client-commands parity tests; any contract tests added for this card must be added there in the same product PR.

## Method note
Read-only throughout: no files changed in the Core worktree (verified `git status` clean before and after), no commits, PRs, CI runs or integration work. The 185-row table was generated by parsing the checked-in golden file and the three machine_coverage.go maps; spot-checked against commands.go/app.go registrations and the contract.
