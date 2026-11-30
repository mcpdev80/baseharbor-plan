# Historical task disposition — 2026-11-30

These seven original task files are preserved byte-for-byte from Plan PR #139 head `9e238c7a2daea535da8e7f79f7f64bdd8801e9d5`. They were carried in the old #133/#139 stacks and were absent from current Plan main. Their former card numbers are already reused; the files are archived as evidence, not active cards or assignments. Current product and plan state, not the old frontmatter, governs work and acceptance.

An independent read-only assessment at product develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` found:

- `deployment-record-v1-wall`: explicit version 1 is rejected by the version-2 loader; best-effort listing can warn without yielding a usable record. A supported migration or removal path remains to be assessed. The old downgrade assertion was not reverified.
- `destroystep-v1-warning-kind`: best-effort discovery can label a version-related load warning as an incomplete record. This is a warning-accuracy finding, not evidence of unprotected deletion; it relates to the preceding version-1 issue.
- `provider-registry-v1-migration`: explicit version 1 is rejected, whereas omitted version 0 is treated differently. Verify the actual legacy file schema and changelog promise before deciding whether migration is required.
- `runner-openssl-podman-generator`: the examined runtime scripts explicitly address Podman and Quadlet, but no explicit OpenSSL installation or prerequisite check was found in the reviewed setup steps. Verify the affected cells before selecting a fix.
- `keycloak-migration-docs`: current English and German specs describe the supported 26.7.5 to 26.8.0 path and reject unsupported transitions.
- `recover-preflight-and-flag-route`: the previously unreachable recovery flag now reaches a guarded recovery path; the old report does not establish a requirement for an additional release-catalog fetch.
- `trusted-catalog-baseline-identity-tests`: #1857 and #1859 are merged; their different coverage scopes and the reused historical number must not be conflated.

These findings are a read-only triage of historical material, not proof that any product PR is accepted or that the first four topics are fully specified. Follow-up ownership and scope belong on the current board after deduplication and confirmation against current heads. No old card number is reactivated.
