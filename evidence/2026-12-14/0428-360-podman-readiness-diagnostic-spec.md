# Podman readiness diagnostic specification

The remote consent test can time out after the Connector accepts a Quadlet request. The recorded failure leaves two possibilities open. Systemd may have failed to activate the service, or the container may have started and disappeared before the readiness check saw it. The fixture needs an attributable observation before it cleans up. [Root-cause review](../2026-12-02/0428-419-podman-root-cause.md) · [Unit attribution review](../../tasks/t-20261211-podman-unit-attribution-review.md)

## Capture point

On a future authorized candidate, capture diagnostics at the final readiness failure in `TestRemoteApplyCandidateConsentConnectorRuntime`, after the last readiness observation and before any cleanup. Use one bounded observation per source and keep the total capture within the fixture’s cleanup budget. Preserve the original failure. Record the exact Core and Connector source revisions with the run and attempt. If the Connector revision cannot be established from the tested build, record it as unavailable. The historical test file in closed PR #1918 is absent from current Core develop. The specification applies to the equivalent failure point in an active, reviewed successor. [Historical Core candidate](https://github.com/mcpdev80/baseharbor/pull/1918)

## Evidence

| Source | Capture | Attribution |
| --- | --- | --- |
| Connector observation | Final `ObservePublished` outcome. On success retain active state, substate, result, execution exit kind and status, and monotonic start and exit timestamps. On failure retain the error class. | The observation must name the unit published for this invocation and validate the immutable content and the Connector ownership receipt. |
| systemd user unit | `LoadState`, `ActiveState`, `SubState`, `Result`, `ExecMainStatus`, `FragmentPath`, and `DropInPaths` for one attributed unit. Report paths relative to the test-owned directory. | Require an exact unit identity from the owned publication or an exact fragment or drop-in path match to the invocation’s nonce-bearing artifact. Record attribution as unavailable if no unique match exists. |
| Podman containers | One read-only inventory including stopped containers, filtered by exact `com.docker.compose.project` label value for this invocation. Retain ID, image, state, status, name and the matching label. | Bind each row to the exact nonce. An empty inventory records that no matching container was visible at capture time. |

Report timeouts, observation errors and truncation explicitly. Collect only the specified status fields and matching container rows. The Connector source that implements the observation is recorded for reference. It is not evidence that the historical failing run used that binary. [Connector observation source](https://github.com/mcpdev80/baseharbor-node-connector/blob/0e16bd1adc5035717109ccafe1812700f8d10383/internal/runtime/quadlet/observation.go#L15-L62)

## Interpretation and release gate

- An attributable activation error with evidence that execution did not start supports activation failure. An unset start time in an incomplete snapshot leaves the start unverified.
- Attributable unit start and exit times establish unit execution. Evidence that the workload container started must come from an attributable container record. A missing row or unit leaves a transient container possible.
- Ambiguous attribution, unavailable evidence or timing gaps leave the diagnosis open. Keep the readiness failure and the capture result together in the existing test output.

The [implementation card](../../tasks/t-20261130-0428-292-podman-consent-readiness.md) remains held. The next Owner decision must name the active Core candidate and authorize the test-only capture at its readiness failure. If existing Connector interfaces expose insufficient evidence, that decision must also include a separate Connector scope. A later run requires authorization for the exact Core and Connector revisions on the existing rootless Podman route.
