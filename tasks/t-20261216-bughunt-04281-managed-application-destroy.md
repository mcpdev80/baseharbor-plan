---
id: t-20261216-bughunt-04281-managed-application-destroy
type: bug
areas: [access, cli, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2127", "mcpdev80/baseharbor#2126", "mcpdev80/baseharbor-demo#207"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49736856907/job/153215997820", "https://github.com/mcpdev80/baseharbor/actions/runs/49741117458", "https://github.com/mcpdev80/baseharbor/actions/runs/49741116310", "https://github.com/mcpdev80/baseharbor/actions/runs/49744932198", "https://github.com/mcpdev80/baseharbor/actions/runs/49744933226"]
---

- [x] t-20261216-bughunt-04281-managed-application-destroy · HF-24 · Keep unattended application destroy from waiting for browser login #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2127](https://github.com/mcpdev80/baseharbor/pull/2127), [baseharbor#2126](https://github.com/mcpdev80/baseharbor/pull/2126), [baseharbor-demo#207](https://github.com/mcpdev80/baseharbor-demo/pull/207)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907/job/153215997820), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49741117458), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49741116310), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2127](https://github.com/mcpdev80/baseharbor/pull/2127), [baseharbor#2126](https://github.com/mcpdev80/baseharbor/pull/2126), [baseharbor-demo#207](https://github.com/mcpdev80/baseharbor-demo/pull/207)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact Docker stock journey verified the managed first operator and reached Config Matrix application cleanup. The actual `baha app setup destroy --yes --json` process waited 900 seconds. JSON application destroy parsed machine output without setting the noninteractive context used by the shared authentication boundary. Plain commands with pipe input can also enter automatic login if the managed provider is configured. HF-22 separately corrected the JSON installation destroy command. [Exact Docker job](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907/job/153215997820)

## Acceptance

- Return the normal authentication-required result promptly for unattended application or installation destroy without an authenticated session. Keep authorized cleanup, explicit headless completion, terminal login and ownership checks intact.
- In the stock Config Matrix, verify or renew the managed session after Doctor before destructive cleanup. Preserve the existing consent and application ownership assertions.
- Verify focused CLI and fixture regressions, protected hotfix and develop checks, and the affected exact native Demo flow.

## Regressions

The production CLI entry points reproduced the callback wait with a configured issuer. The corrected CLI returned the existing authentication error promptly across JSON, JSON with a headless code-file setting, and plain output with pipe input. Existing explicit login and verified-session tests passed. The fixture shell regression reproduced session expiry across Doctor and then passed after adding the owner checkpoint. All 42 fixture tests passed.

The protected Demo fix has merged at `8c139e4c99abea7e610ce16c29495ddea01d16ff`; its tree equals the exact tested head. It verifies the managed session immediately before Config Matrix application destroy and keeps the existing consent path. [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49741089414)

The two product corrections share protected [Core #2127](https://github.com/mcpdev80/baseharbor/pull/2127) and [develop #2126](https://github.com/mcpdev80/baseharbor/pull/2126). The combined hotfix head is `9a7285bdcc8bf55d1beee408564e2e9ba953a0f8`; the develop head is `87929474171a955e384d4ed77f3be22ea9514b73`. Both retain the original unattended-cleanup commit and the exact durable observability policy as ancestors. The focused union adds two observability jobs to the distinct existing data and Guided routes on the two runtimes. [Hotfix CI](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop CI](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226)

Both protected shared CI runs passed and merged with the exact tested trees. Hotfix Core product merge `d0bde7f3f94472fec3921f27bd3acb52f94259b8` and develop merge `8c4720e39f919a7d74459f22b8ec2285fc0ad893` retain the independently reviewed fixes' ancestry. The final stock runs are verifying the frozen Core and Demo pair. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226) · [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172)

The two exact native stock jobs passed the complete Config Matrix, including both runtime profiles and the scoped machine-output application destroy after Doctor. The later Guided renewal failed before its separate cleanup under HF-21. The unattended cleanup regression and protected release and develop checks are already verified. [Docker stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)
