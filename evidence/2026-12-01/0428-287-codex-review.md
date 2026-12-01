# Codex read-only review — baseharbor#1927

- **Reviewed candidate:** `70324d8ea3d151a08d9f69fd6c1d08fb600202e4`
- **PR state:** OPEN; base `develop`; branch `lane-0428-287-reset-w529`
- **Task:** `t-20261116-r28-bug-installation-reset-recovery` / 0428-287
- **Review scope:** exact PR diff and task contract; no source, PR, CI, or merge actions performed.

## Decision

**BLOCK**

The fix detects an unfinished deployment (`Observed.State != ""`, `Ready == false`) with an absent runtime file and routes full reset to incomplete-inventory recovery. The recovery path omits provider retirement impact, preserves shared/foreign/unclassifiable provider resources, and uses the existing strongest acknowledgement path. The code keeps operation authorization and provider-intent revalidation ahead of the new branch (`cmd/baha/application_destroy_authorization.go:42-66`). The added tests exercise the stuck-apply reset, idempotent rerun, and preservation of a shared provider and its binding.

The task contract requires independent native Docker **and rootless Podman** evidence for common lifecycle behavior. The exact-head hosted run has Docker `data-capabilities` PASS, but Podman qualification is not evidenced. In run `46689498605`, `Targeted HA · podman` and `Candidate gate · candidate_remote_consent_podman` are skipped; `candidate_remote_consent_docker` is skipped as well. The required rootless-Podman evidence gap blocks acceptance. The PR’s consent tests inject the consent object in-process; the skipped candidate consent gates do not provide remote-consent qualification.

## Hosted checks and evidence

Exact-head run **46689498605** — `CI · PR #1927`, event `pull_request`, SHA `70324d8ea3d151a08d9f69fd6c1d08fb600202e4`, terminal **SUCCESS**: https://github.com/mcpdev80/baseharbor/actions/runs/46689498605

- `PR Selected Checks`: **PASS** (job `142817240160`).
- Go unit shards `cli-0`–`cli-3`: **PASS**; affected Go packages: **PASS**; exact candidate, source contracts, vet, gofmt and build: **PASS**.
- `PR · Selected Runtime (atomic/docker/data-capabilities, docker, data-capabilities) / Executed docker · data-capabilities`: **PASS** (job `142802588254`).
- `Targeted HA · podman`: **SKIPPED**; `Candidate gate · candidate_remote_consent_podman`: **SKIPPED**; `Candidate gate · candidate_remote_consent_docker`: **SKIPPED**.
- Run `46687180470` on the test-only SHA `6893927fc4165f10ecc1914c274d91f705288f10` is **CANCELLED**. The PR description claims the three regression tests were RED on base `64a16557d2`, but no completed hosted RED run or run evidence was found. The current successful exact-head run establishes candidate GREEN for discovered Go unit tests, not the missing rootless-Podman proof.
- No CI was triggered or rerun during this review.

## Findings

1. **Blocking — rootless Podman qualification absent.** Contract acceptance explicitly requires independent native rootless-Podman evidence; the available Podman gate is skipped. No reportable Podman run ID exists in the inspected exact-head run.
2. **Blocking — hosted RED evidence not established.** The PR description states a baseline RED result, but the test-only PR run was cancelled and the inspected history has no completed hosted RED run. Treat the author’s statement as unverified evidence, not a confirmed hosted result.
3. **No confirmed auth/consent regression in inspected diff.** Authorization and intent revalidation remain before the new routing branch. Existing tests pass on the final candidate, but candidate consent qualification gates are skipped as noted above.

## Disposition

Do not accept this candidate until required rootless-Podman qualification is supplied and the task’s red-first evidence is made inspectable. This is a review disposition only; it does not authorize or perform CI, PR, merge, or planning changes.
