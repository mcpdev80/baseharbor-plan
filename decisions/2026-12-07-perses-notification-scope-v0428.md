---
id: 2026-12-07-perses-notification-scope-v0428
status: accepted
sources: []
---
# v0.4.28 Perses notification scope reduction

The original [Perses replacement decision](2026-11-14-perses-replaces-grafana-v0428.md) required alert evaluation and notification routing to use a supported, approved architecture. The later opt-in destination decision on [0428-074](../tasks/t-20261114-r28-perses-contact-routing.md) did not authorize a custom router or new infrastructure.

The [read-only compatibility inspection](../evidence/2026-11-30/0428-074-alertmanager-preflight.md) found no compatible Alertmanager or other notification route in the inspected Core candidate. The existing contract provides Prometheus rule evaluation and expressly has no notification route. No authorized implementation path for opt-in delivery exists within the current release scope.

Therefore, v0.4.28 deliberately drops 0428-074 with `resolution: dropped`. This is a scope decision, not technical acceptance or proof of a routing feature. Prometheus rule evaluation remains in scope. [0428-087](../tasks/t-20261114-r28-perses-native-proof.md) must verify real rule evaluation and, while no route exists, the absence of external notifications on the exact native Docker and rootless Podman candidate. It cannot report notification delivery as passed without an implemented route. Its other product dependencies and native requirements remain.

Any later notification feature requires a separate evidenced architecture and product decision identifying a compatible target and a permitted integration path consistent with Service-Access, TLS and Secrets contracts. This decision authorizes no custom router, new infrastructure, paid service, release qualification, promotion, tagging or publication.
