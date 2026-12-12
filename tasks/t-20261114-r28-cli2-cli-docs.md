---
id: t-20261114-r28-cli2-cli-docs
card_number: 0428-070
card_short_title: Document and test guided paths
type: task
areas: [cli, architecture]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Document existing guided CLI paths in EN/DE. This slice is Ready for independent implementation and acceptance.
kanban_title: 0428-070 · Document and test guided paths
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2000"]
merge_heads: ["mcpdev80/baseharbor#2000@318067ec2e41551f0708f28fabffec0048601a42"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2000", "https://github.com/mcpdev80/baseharbor/commit/5348f2b8977d5444d4caaba2c5547ff4340192b3", "https://github.com/mcpdev80/baseharbor/actions/runs/48899601235"]
kanban_scope: [docs/cli/core.md, docs/de/cli/core.md, docs/cli/applications.md, docs/de/cli/applications.md, docs/cli/targets.md, docs/de/cli/targets.md, docs/tutorials/getting-started.md, docs/de/tutorials/getting-started.md, docs/how-to/local-remote-team-workflow.md, docs/de/how-to/local-remote-team-workflow.md, docs/how-to/remote-workstation.md, docs/de/how-to/remote-workstation.md, docs/how-to/environments.md, docs/de/how-to/environments.md]
kanban_acceptance: ["Accept the EN/DE existing-command documentation and relevant examples independently after exact-candidate docs validation.", "Keep shared help, completion and the final command index open until 0428-069 registers the unified command tree."]
---

- [x] t-20261114-r28-cli2-cli-docs · CLI redesign: Document and test guided paths #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2000](https://github.com/mcpdev80/baseharbor/pull/2000)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2000), [proof 2](https://github.com/mcpdev80/baseharbor/commit/5348f2b8977d5444d4caaba2c5547ff4340192b3), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/48899601235)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261109-r31-cli-manpage-after-consolidation](t-20261109-r31-cli-manpage-after-consolidation.md), [t-20261114-r28-cli2-final-acceptance](t-20261114-r28-cli2-final-acceptance.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2000](https://github.com/mcpdev80/baseharbor/pull/2000)  
**Source:** 
<!-- /generated:links -->

## Goal

Document existing guided CLI paths in EN/DE. This slice is Ready for independent implementation and acceptance.

## Scope

- Local setup uses `baha new application`, `baha init`, `baha app init --quick`, `baha plan` and `baha up -e ENV`.
- Team enrollment uses `baha onboard --invite`, `baha onboard --import FILE` and `baha workstation new`. Treat invitations as private.
- App source updates use `baha app pull`. Describe the verified legacy `baha workspace update` only where its mapped Git fast-forward behavior is relevant.
- Environment inspection and deletion use `baha env show` and `baha env destroy NAME [--keep-data|--delete-data --confirm-delete-data] [--yes]`. Explain the KEEP and DELETE scopes, separate data-deletion consent and the role of `--yes`. Distinguish application-scoped `baha app destroy NAME` from installation-wide `baha destroy`.
- Limit writes to `docs/cli/{core,applications,targets}.md` and their `docs/de/cli/` counterparts, plus relevant existing code examples in the EN/DE pairs for `tutorials/getting-started.md` and `how-to/{local-remote-team-workflow,remote-workstation,environments}.md`.

## Acceptance

- Verify the updated examples and command semantics against the built CLI on the docs candidate. EN/DE instructions agree on command scope, protection and confirmation.
- Keep command-index pages, shared help/parser/registration, completion and unreleased `env new`/`env edit` out of this slice. Shared help, completion and the final command index remain open until [0428-069](t-20261114-r28-cli2-cli-integration.md) registers the unified command tree. The full card stays open.

## Required checks

- **Test binding (normal, existing docs validation).** No test changes. The smallest existing check is `documentation-audit` (`bash scripts/documentation-audit.sh`). Product `docs/**/*.md` changes select the existing docs checks, including the audit and both strict MkDocs builds, through PR Validation. Record the selected docs results at the exact product candidate SHA. Product checks have yet to run for this slice.

<details>
<summary>Interne Notiz</summary>

Quellenstand `b5c6d05663071ff0b00d053d6fa5e98e801ca1dd`. Registrierung und Hilfe bestätigen die Befehle einschließlich des alten Workspace-Updates. `env show` liest die gewählte Umgebung ohne Positionsargument. [Registrierung](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/cmd/baha/commands.go), [CLI-Hilfe](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/cmd/baha/testdata/cli-help-golden.txt#L4142), [Env-Dispatch](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/cmd/baha/env_destroy.go#L25), [Docs-Auswahl](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/scripts/pr-gate-plan.py#L1379).

Der [Arbeitsauftrag](../evidence/cli-redesign-20261114/brief.md), die [Befehlszuordnung](../evidence/cli-redesign-20261114/command-map.md) und der [Code-Index](../evidence/cli-redesign-20261114/code-entry-index.md) gelten weiter für den [CLI-Umbau](t-20261114-r28-cli-command-semantics.md). 0428-069 sperrt nur den Restumfang.

</details>
