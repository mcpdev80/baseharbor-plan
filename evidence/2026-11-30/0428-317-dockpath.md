# w471-0428-317-dockpath — read-only Docker pathfinding diagnosis

- **Lane:** w471-0428-317-dockpath
- **Card:** 0428-317 · hunt43-docker-path-config (tasks/t-20261125-hunt43-docker-path-config.md)
- **Slice:** H-V43 compose/docker volume-pathfinding
- **Modus:** read-only. No write-set. Anchor = develop tip.
- **develop tip measured:** `59205b274d004dc7c71bd6e114660e9c73440267` (git ls-remote origin develop)
- **Time (UTC):** 2026-11-30T22:2xZ

## Method

Read-only inspection via `git --no-pager show origin/develop:<path>` and `git ls-tree`. No checkout, no worktree on the shared tree, no test run, no CI. All evidence is quoted source from the measured develop tip.

## Original finding (context)

Card 0428-317 was cast on 2026-11-27 as the "MEDIUM docker path" fund from hunt slice H-V43 (coordinator note PROTOCOL.md:1111). The original H-V43 akte is referenced only as `evidence/r28-welle6-2026-11-27/` in acceptance.json (w178-0428-224-hunt-v43, blob 4b5f99f45) and in coordinator/PROTOCOL.md:1111 — that directory is **not physically present** in the live workspace (verified: no match under `coordinator/evidence/`, `coordinator/evidence-staging/`, or anywhere under `coordinator/`). The card body itself is the empty canonical template (no file:line recorded). So the exact original file:line is **not reconstructable from this workspace**; the reconstruction below is based on the current develop source + the documented MEDIUM docker-pathfinding class.

## Teilfrage answers

### Q1: Does the described path/config error still exist today (file:line + behaviour)?

**Partly yes, partly not reproducible from today's source.** Today's develop has a substantial, internally-consistent compose pathfinding implementation — but with two residual classification behaviours that match the MEDIUM "pathfinding" class:

- **`internal/repositoryinspect/compose_detection.go:512-528` (`composeUsesDatabaseInitDirectory`)** — correctly flags `/docker-entrypoint-initdb.d` bind + short/volume syntax. This is sound and unchanged.
- **`internal/repositoryinspect/compose_detection.go:290` (`composeReferenceValues`) + `compose_detection.go:116` (`item.Volumes`) + `compose_detection.go:147` (`item.Volumes = uniqueSorted(...)`)** — volumes are stored as **flat raw strings** (`[]string`), e.g. `database-data:/var/lib/postgresql/data`, with **no structured Type/Source/Target split**. This means the *analysis* layer cannot tell a named volume from a bind mount on its own.
- **The Type classification (named-volume vs bind-mount) only reappears in the render layer**: `internal/runtimeexecutor/compose.go:205-226` (`renderedComposeVolumeMount.UnmarshalJSON`) reconstructs `Type` from the raw string by splitting on `:` and testing `filepath.IsAbs(Source) || ./ ../`. This reconstruction lives in an `UnmarshalJSON` that parses a *rendered* model — i.e. it only runs after `docker compose config` output is decoded, never on the raw developer compose. If a service uses the **anonymous single-token** form (`- /var/lib/postgresql/data` with no `:`), `composeReferenceValues` yields the string as-is, and the analysis layer loses the target entirely.

So: a *specific* original defect (an exact file:line where the wrong host path / named volume was chosen or a bind-mount was mislabelled as named) **cannot be reproduced** — no such concrete locus exists in the current source or in any accessible akte. The classification logic is internally consistent (bind vs named via `IsAbs`/prefix), so the **structural gap is a latent property, not a live failing path** at this tip.

### Q2: Is it already fixed (which commit)?

**Not addressable** — there is no evidence of a concrete defect that a commit "fixed". The `renderedComposeVolumeMount` bind/named split (compose.go:205-226) appears present and intact; nothing in history indicates a regression fix. `git log -- internal/repositoryinspect/compose_detection.go` shows the last substantive touch was `f4cf147aa` (release: prepare qualified v0.4.24 on develop #878, 2026-10-11). No commit references a docker-pathfinding fix for 0428-317 (grep `--all --grep` for 0428-317/hunt43/docker-path/pathfinding in baseharbor history = empty).

### Q3: Can it be reconstructed from today's source?

**Yes — the codebase is reconstructable, but the specific finding cannot be reproduced** (see Q1). Today's develop has:
- compose detection: `internal/repositoryinspect/compose_detection.go`
- reclaim/render model: `internal/runtimeexecutor/compose.go` (compose.go:249-340), `internal/runtime/compose_files.go`, `internal/runtime/compose.go`
- volume tests: `internal/repositoryinspect/compose_volume_test.go` (covers named-volume reclaim + short syntax)

## Count / verdict per question

- Q1 (still present): **latent classification gap only** (analysis layer stores raw volume strings; bind/named split deferred to render-layer JSON unmarshal, lost for anonymous single-token form). No concrete live defect reproduced at the measured tip.
- Q2 (fixed): **N/A — no concrete defect to have been fixed.**
- Q3 (reconstructable): **yes**, source present and coherent; **finding: cannot be reproduced** as a concrete file:line from this workspace + measured source.

## Verdict (headline)

**Finding cannot be reproduced as a concrete defect at develop tip `59205b274d004dc7c71bd6e114660e9c73440267`.** The MEDIUM docker-pathfinding class is a *latent structural property* (raw-string volume storage + deferred bind/named classification), not a live failing path today. The original H-V43 akte that named the exact locus is **not physically present** in the workspace (phantom `evidence/r28-welle6-2026-11-27/` path in acceptance.json + PROTOCOL.md:1111), and the card body is the empty canonical template. No product change was made (read-only).

## Proposed follow-up (propositional only — NOT implemented; decision template for Luna)

1. Reconcile the phantom akte path: `evidence/r28-welle6-2026-11-27/` exists in acceptance.json/PROTOCOL.md but not on disk — either restore it or correct the references so the original H-V43 docker-path locus is not permanently lost.
2. If 0428-317 is to be closed as "cannot reproduce", add a targeted contract test asserting the anonymous single-token volume form (`- /var/lib/postgresql/data`) is parsed into a structured `Type/Source/Target` at detection, not silently dropped — i.e. close the latent gap identified here rather than hunt a ghost.

## Cleanliness

Read-only throughout. No git checkout beyond `git ls-remote`/`git ls-tree`/`git show` against `origin/develop`. No worktree created on the shared tree. No test, CI, PR or file change. No containers touched. Workspace untouched.

## repo-rule compliance

Mission scope = bounded read-only diagnosis. No write-set. No commit/push/CI. No subagent/delegation. Evidence stored under `coordinator/evidence/handoff-2026-11-30/` (not `/tmp`). All quoting from measured develop tip only.
