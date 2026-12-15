---
id: t-20261109-r31-cli-manpage-after-consolidation
card_number: "0431-008"
card_short_title: "CLI man page after cleanup"
type: task
areas: [cli, docs]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Once the v0.4.28 CLI consolidation and final command ordering/hierarchy are complete and approved, deliver an installable,…"
kanban_title: 0431-008 · CLI man page after cleanup
priority: normal
depends_on: [t-20261114-r28-cli2-cli-docs, t-20261114-r28-cli2-cli-integration, t-20261214-cli-manual-check-routing]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2038]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2038@44a27a56b7f64d1240f778ac2b7b9d782a1c52f1"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49395573492/job/152035091438", "https://github.com/mcpdev80/baseharbor/commit/dde4275d9c0393ee92fb2dd5789a9f0ab7e08750"]
---

- [x] t-20261109-r31-cli-manpage-after-consolidation · CLI: provide a man page after the final command organization #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/docs #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2038](https://github.com/mcpdev80/baseharbor/pull/2038)  
    **Needs:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49395573492/job/152035091438), [proof 2](https://github.com/mcpdev80/baseharbor/commit/dde4275d9c0393ee92fb2dd5789a9f0ab7e08750)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-cli-docs](t-20261114-r28-cli2-cli-docs.md), [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md), [t-20261214-cli-manual-check-routing](t-20261214-cli-manual-check-routing.md)  
**Required by:** [t-20261114-r28-cli2-final-acceptance](t-20261114-r28-cli2-final-acceptance.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2038](https://github.com/mcpdev80/baseharbor/pull/2038)  
**Source:** 
<!-- /generated:links -->

## Goal

Once the v0.4.28 CLI consolidation and final command ordering/hierarchy are complete and approved, deliver an installable, maintained `man baha` manual for the **shipped** CLI. Do not document a provisional command layout or prematurely freeze aliases.

## Sequencing

- **Start only after the final human CLI surface is accepted**, including the consolidated command names/groups, help output and task-oriented wizard routes (source scope core #603 / #846 and the v0.4.28 CLI contract acceptance).
- [0428-070](t-20261114-r28-cli2-cli-docs.md) accepted the existing-command documentation. [0428-069](t-20261114-r28-cli2-cli-integration.md) accepted the unified command tree and its verified help. [0428-448](t-20261214-cli-manual-check-routing.md) established the required planner route for the manual and archive configuration.
- Finish before v0.4.28 release qualification/publication; coordinate documentation and packaging with the release owner.

## Scope

- POSIX man page for `baha(1)` with NAME, SYNOPSIS, DESCRIPTION, COMMANDS (hierarchical command groups and all shipped subcommands), OPTIONS, configuration/environment, examples, exit/error behavior, security/authorization notes and SEE ALSO as relevant.
- Consistent command order/names between `baha --help`, subcommand `--help`, official CLI docs and the man page.
- Source-controlled documentation and reproducible build (prefer generation from the same canonical CLI command metadata/help definitions to prevent drift; no duplicate manually maintained command registry).
- Package/install `baha.1` into the appropriate `man1` directory for supported Linux distributions/package channels; usable via `man baha` without relying on network access.
- Explicitly identify applicable platforms: man is a Unix/Linux documentation format; WSL2/macOS integration follows supported packaging and availability.

## Acceptance

1. Command names, hierarchy, examples and flags match the **final approved** v0.4.28 CLI (no legacy pre-freeze aliases introduced for documentation convenience).
2. `man baha` renders correctly and is installed by the supported package/distribution path; source and generated artifact are versioned/reproducible.
3. Automated CI checks generate/validate the man page and detect command/flag/help drift, including newly added/removed command groups; `mandoc`/equivalent lint when available.
4. Smoke proof for installed package or release candidate: `man baha`, command inventory parity and at least one documented task-oriented path validated against the CLI.
5. Security-sensitive and destructive flags are accurately documented (no hint suggesting bypass of approval, identity, or confirmation gates).
6. Evidence records the exact source commit, packaging mode, test output and relevant installation proof; mark accepted only after verified checks.

## Ownership boundaries

CLI command taxonomy and its tests belong to the CLI consolidation scope. This task documents and packages its final output, avoiding parallel command renames or `.github/**` edits without CI-owner coordination.

## Scope move (2026-11-14)

Owner moved CLI implementation and its installable manual into v0.4.28. Existing card ID and 0431-008 number are retained for traceability; v0.4.31 retains cross-release semantic acceptance, not a duplicate manual implementation. This is a planned move, not proof of delivery.

## Test binding

`TestCLIManPageMatchesHelp` is part of the existing CLI required-test set and checks the versioned manual against the public command tree. The release archive preparation uses the same manual for each Linux architecture. Verify the archive contents, checksum, installation and the documented CLI help with the expected candidate build.

## Exact integration evidence

Core [#2038](https://github.com/mcpdev80/baseharbor/pull/2038) at head `44a27a56b7f64d1240f778ac2b7b9d782a1c52f1` passed the [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49395573492/job/152035091438), including the CLI suite, both strict site builds and documentation audit. The protected [merge](https://github.com/mcpdev80/baseharbor/commit/dde4275d9c0393ee92fb2dd5789a9f0ab7e08750) has the tested tree `e25db991f9d10fdb65aec036c02abb10329206f6`. The Linux amd64 and arm64 archive preparation and installed `man baha` were verified locally. `TestCLIManPageMatchesHelp` passed again on the integrated revision.
