# 0428-317 — H-V43 Docker path/config disposition

[0428-317](../../tasks/t-20261125-hunt43-docker-path-config.md) is closed as **dropped**. The original 2026-11-27 H-V43 source record (`4b5f99f45`, referenced under `evidence/r28-welle6-2026-11-27/`) is absent. The available reports could not reconstruct its original file and line and establish no concrete live defect. [2026-11-30 report](../2026-11-30/0428-317-dockpath.md) · [2026-12-01 report](../2026-12-01/0428-317-docker-path-config.md)

Item 80 recorded a local read-only inspection of `mcpdev80/baseharbor` develop at `5348f2b8977d5444dcaaba2c5547ff4340192b3`. That SHA is unavailable in the published product repository. GitHub returned HTTP 422 for the commit API request and HTTP 404 for the file URLs. The references below come from Item 80’s local inspection and cannot be independently verified against the published source at that SHA.

- `internal/repositoryinspect/compose_detection.go:116` and `:290` for the volume reference assignment and the `composeReferenceValues` helper.
- `internal/repositoryinspect/compose_detection.go:371`, `:377` and `:399–402` for the rendered mount fields, `UnmarshalJSON` and single-token mount handling.
- `internal/repositoryinspect/compose_detection.go:507` for `/docker-entrypoint-initdb.d` detection.

Item 80 also recorded a possible coverage gap for anonymous single-token mounts in `internal/repositoryinspect/compose_volume_test.go`. Any test or implementation for that case requires a separate Maintainer disposition.
