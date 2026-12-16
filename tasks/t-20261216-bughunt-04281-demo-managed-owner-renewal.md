---
id: t-20261216-bughunt-04281-demo-managed-owner-renewal
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#206", "mcpdev80/baseharbor-demo#209", "mcpdev80/baseharbor#2131", "mcpdev80/baseharbor-demo#210", "mcpdev80/baseharbor-demo#215", "mcpdev80/baseharbor-demo#216", "mcpdev80/baseharbor-demo#217", "mcpdev80/baseharbor-demo#219"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49728432516/job/153188569911", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49735099837", "https://github.com/mcpdev80/baseharbor/actions/runs/49736856907", "https://github.com/mcpdev80/baseharbor/actions/runs/49736906326", "https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153259619694", "https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627", "https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658", "https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163", "https://github.com/mcpdev80/baseharbor/actions/runs/49812087183/job/153473570181", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49844288155", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-demo-managed-owner-renewal · HF-21 · Reauthenticate the managed owner before Guided cleanup #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#206](https://github.com/mcpdev80/baseharbor-demo/pull/206), [baseharbor-demo#209](https://github.com/mcpdev80/baseharbor-demo/pull/209), [baseharbor#2131](https://github.com/mcpdev80/baseharbor/pull/2131), [baseharbor-demo#210](https://github.com/mcpdev80/baseharbor-demo/pull/210), [baseharbor-demo#215](https://github.com/mcpdev80/baseharbor-demo/pull/215), [baseharbor-demo#216](https://github.com/mcpdev80/baseharbor-demo/pull/216), [baseharbor-demo#217](https://github.com/mcpdev80/baseharbor-demo/pull/217), [baseharbor-demo#219](https://github.com/mcpdev80/baseharbor-demo/pull/219)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49728432516/job/153188569911), [proof 2](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49735099837), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153259619694), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/49812087183/job/153473570181), [proof 10](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49844288155), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#206](https://github.com/mcpdev80/baseharbor-demo/pull/206), [baseharbor-demo#209](https://github.com/mcpdev80/baseharbor-demo/pull/209), [baseharbor#2131](https://github.com/mcpdev80/baseharbor/pull/2131), [baseharbor-demo#210](https://github.com/mcpdev80/baseharbor-demo/pull/210), [baseharbor-demo#215](https://github.com/mcpdev80/baseharbor-demo/pull/215), [baseharbor-demo#216](https://github.com/mcpdev80/baseharbor-demo/pull/216), [baseharbor-demo#217](https://github.com/mcpdev80/baseharbor-demo/pull/217), [baseharbor-demo#219](https://github.com/mcpdev80/baseharbor-demo/pull/219)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The corrected exact Docker stock run passed managed enrollment and Config Matrix. Guided entered its owned cleanup before pristine initialization. The existing managed owner driver found no reusable authenticated session and started browser-based login. Browser authentication failed at the recorded `verified-browser-flow` phase. Later stock groups were blocked. The separate Docker VM previously completed repeat login following logout. The specific browser substep failing after Config Matrix is under investigation.

## Acceptance

- Identify the failed browser step with safe fixture diagnostics that exclude credentials, authorization values and raw HTML.
- Preserve real TLS-verified OIDC with the same managed principal through the Config Matrix to Guided transition. Preserve the current ownership and consent checks.
- Verify the affected Docker journey and confirm any affected Podman tests on the corrected pair.

## Verified implementation and exact retest

An isolated Docker fixture independently reproduced managed session expiry during the developer-core variant of Config Matrix. The next stock preflight entered interactive login and waited. The fixture then verified the same issuer and subject through real TLS-verified PKCE, and verified preflight, ready status, Doctor, environment, restart and scoped destroy. The previous hosted failure supplied only a broad phase, so its specific HTTP substep remains unknown.

The Demo correction includes targeted verification and renewal checkpoints after operations that can outlast the session. Browser diagnostic output reports only a fixed phase and optional numeric HTTP status. The protected Demo checks passed, including the consent and real-vs-synthetic fixture regressions. [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49735099837)

The new exact Docker and Podman stock runs will verify the affected flow end to end. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326)

The next hosted Podman attempt passed Config Matrix and received HTTP 400 while submitting the managed login before Guided cleanup. The browser followed redirects in this phase, so the exact responding endpoint is pending isolation. The separate JSON cleanup guard returned the expected authentication error immediately and the runner reset succeeded. [Podman reference job](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153216213655)

A targeted retry of the same frozen Podman pair passed the earlier managed renewal, owned Guided cleanup, fresh managed enrollment and interactive capability selection. The stock run then reached an independent metrics failure, recorded in HF-26. The earlier HTTP 400 did not recur in the retry or isolated Docker reproduction. [Podman retry](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/job/153226369332)

The current frozen Docker job verified the initial managed operator, both Config Matrix profiles, and all 25 Guided consent and New/Edit regressions. The subsequent Guided cleanup again required renewal. The more precise phase identified the issuer login form as the source of HTTP 400, before the loopback callback. The reason for the issuer response is open. Guided recorded an error and the 15 later groups were blocked. The dedicated runner reset passed. [Docker exact attempt 1](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153259619694) · [Docker exact retry](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153264320102)

An isolated native Docker fixture removed only the initial browser session cookie before submitting the form to actual Keycloak. The baseline stopped at issuer HTTP 400. The new driver opened one fresh browser session, completed verified TLS and CLI PKCE, and verified the same issuer and subject. Unknown errors, callback errors and first-owner registration still fail closed. Demo #209 passed its selected checks and was pinned on the release branch via Core #2131. The specific reason for the original hosted issuer response remains unconfirmed. [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49752403711) · [Exact pin check](https://github.com/mcpdev80/baseharbor/actions/runs/49752790854/job/153268169446)

The next exact Podman stock run admitted the real owner, then got the typed authentication-required error during a Config Matrix provider-plan acknowledgement. The fixture did not check the session again between the received plan and its confirmed execution. Demo #210 verifies the same owner at that boundary and preserves the exact plan and candidate challenges. The focused case fails before the change and passes afterward. [Podman result](https://github.com/mcpdev80/baseharbor/actions/runs/49760257618/job/153293290240) · [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49762614372)

All 45 fixture tests and the selected CI checks passed for Demo #210. The protected Demo merge `c841c385b50d5af4e8a7a07cd6c7cc94baa84a17` has the same tree as the tested PR head. The immutable hotfix pin and the exact native stock journeys verify the result in Core context. [Demo fix](https://github.com/mcpdev80/baseharbor-demo/pull/210) · [Core pin](https://github.com/mcpdev80/baseharbor/pull/2140)

Both exact native journeys passed Config Matrix and all 25 Guided consent and New/Edit regressions. Both then reported the same issuer login form HTTP 400 before the Guided pristine cleanup, and subsequent stock groups were blocked. The existing browser-only retry did not classify this response as a transient session failure. The reason for the issuer response remains unconfirmed. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)

Demo #211 handles a rejection on the exact recorded managed issuer and login form by closing the pending callback and starting one new CLI PKCE challenge with a fresh browser session. The fixture still requires the same issuer and subject before it proceeds. A repeated rejection, initial registration failure, callback error or different issuer stays a failure. The focused case reproduces the original driver's failure and all 46 fixture tests pass after the change. [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/211)

The focused fixture and Guided regressions passed in hosted Demo CI. The tested tree merged at `51ba51c0154bfb72f43a8569c764723d20342251` and the Core source-pin check verified that exact commit. Both exact full journeys are in progress. [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49769610401) · [Core pin](https://github.com/mcpdev80/baseharbor/pull/2142) · [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49770355351) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49770402761)

The protected Docker and Podman stock jobs verified the same managed operator at the previously failing Config Matrix to Guided boundary. Podman logged the rejected form, started a fresh CLI challenge and verified the owner immediately after the retry. Both jobs continued through Guided workload startup and metrics ingestion. Their later gateway failure is tracked under HF-28. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49770355351/job/153327368093) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49770402761/job/153327503418)

## Exact stock follow-up

Both native runs on Core `954ff1c43e3f98c35cdc8e938cc38b302e9ce9f2` and Demo `cbbb026c4ba2dfdf8211847b654c8dbfc6f88db9` passed the managed setup, previously failing source-only groups and actual Guided application READY. The earlier session was unavailable at the next `system domain` invocation after Doctor. The initial teardown plan hit the same managed boundary. Reopened for checks before each affected Guided CLI invocation and the initial positive fixture plan, while preserving the explicit consent and same enrolled identity. [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/215) [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658)

## Confirmed on the latest protected candidate

The exact Docker and Podman reference jobs passed Guided on Core `971aa78f312b816699a2e25c80b7c7aa5fd27c1f` and Demo `af32dff59f7c942a0d3ffbb93b36a40fb493677e`. Podman also completed the first `app down` and `app up` and the following Doctor. Its second `app up` obtained an exact source candidate. The fixture then refused the confirmed invocation with exit 78 because its same-owner verification failed. The published output only contains the wrapper's refusal. The failed owner check needs a controlled diagnostic category to distinguish the cause while preserving the existing authority and exact confirmation. Remaining Podman reference groups were blocked. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163) · [Podman retry](https://github.com/mcpdev80/baseharbor/actions/runs/49812087183/job/153473570181)

On the retained rootless Podman Target, Lifecycle passed the read-only diagnostics and Down / Up. The focused run then deliberately signed out only its disposable operator session after obtaining the exact candidate for the idempotency check. The fixture verified the same issuer and subject, started the CLI with the exact confirmation, and passed Idempotency with READY. Data Capabilities then started. The new controlled error category reports a fixed phase on any failed renewal. The cause of the earlier hosted owner failure remains unconfirmed.

The same native run encountered another verified issuer form rejection during the following Data Capabilities journey. The existing bounded retry started a new CLI challenge and verified the same managed operator through the private PKCE callback.

## Hosted Podman Lifecycle read

The frozen hosted run reached human Plan successfully but the immediately following JSON Plan returned the typed missing-operator boundary for the same target/environment. [Run 49861768758](https://github.com/mcpdev80/baseharbor/actions/runs/49861768758). Demo PR #217 verifies the same managed operator immediately before the JSON request and retries only the typed read once. The existing consent recovery and identity checks remain required.

## Exact native acceptance

The exact managed journeys passed the post-Doctor domain lookup and later authorized stages, including owned cleanup. The native Docker regression deliberately removed the disposable session, verified the denial, renewed the same issuer and subject before the domain lookup, and proved normal consented teardown renews before its first plan. [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/215)

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
