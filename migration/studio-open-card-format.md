# Studio open-card migration candidate

Source: BaseHarbor Plan `420536b94fdad640212c268bcfcc690db99c3e79`.
Target: Developer Studio Human-First v1 contract at pinned revision
`048c073fa9e191bbcc3971127104845810aa594b`. Scope: the **189 open cards
only**; all 845 terminal historical task files retain their original bytes.

This change is a document-format migration, not a lifecycle transition,
release, dispatcher start, or acceptance claim. Existing stable IDs,
card numbers, scoped repository references, PR associations, dependency
edges, authored content, original metadata and reported evidence remain.
Missing iteration is genuinely unassigned (`null`). Seven old unnumbered
cards use their existing stable ID as display number. Unset historical
priority maps to the neutral Studio default `normal`; the old value is
retained in migration metadata. Release lifecycle stages and explicit
acceptance cards remain gates, review tasks remain evidence tasks, and
unassigned cross-repository triage remains planning; do not infer a
single product owner or new PR for those scopes. Previously published
statuses are projected into Studio lanes without activating any release.
A prior unstarted dependency wait stays waiting, an unstarted future
release stays queued, an explicit Wait stays waiting. All original
acceptance bullets become pending criteria, never synthetic passes.
Original evidence references with no independently verified observation
are typed as `observation`/`reported`/`unknown`, with unknown timestamp.
Original metadata and source checksum are preserved in namespaced
extensions for audit, not a second source of runtime state.

Current candidate: planned/waiting 148, planned/queued 23, planned/backlog
9, active 6, blocked 2, review 1. No new Ready or Done cards. Historical
closed records stay read-only. The narrow Studio compatibility fix was
qualified against the exact migrated 1,034-card fixture after the private
Gitea QA workflow 1996 passed. The installed Studio m2.73 candidate
(source `78797dbe179806d7f0d15cf4022e65fde491ea5a`, tree
`c7c0a5f9683032554090b247a476dd7ae3332e01`, package SHA256
`7112702ab04e0fb39e2f625ad4f95be11f8b2f4ff5d68081a93f99b69ee81f6d`)
returned 189 valid v1 and 845 immutable historical records, zero
invalid notes and zero graph errors; the packaged HTTP read returned
200 and 1,034 exact existing DTO records. A synthetic board→plan→staging
publication carried only the modern card and denied a historic edit.
All 1,034 source SHA256 values remained unchanged during testing. The
package proof is tied to that exact source and does not assert that a
historical source record or a product card is newly accepted. No live
workflow was dispatched, and no deployment or release is implied.

The existing BaseHarbor Plan reader accepts both current v1 notes and
historical frontmatter; unchanged legacy checks and generated Markdown
views are retained. The renderer never rewrites v1 cards as legacy.
Legacy status-writing and dependency-changing paths reject v1 writes,
instead of bypassing Studio's revision, evidence and acceptance controls;
unchanged release-cycle dependency synchronization is still idempotent.
New v1 status or dependency edits must go through reviewed Studio edits.
Obsidian native Bases is a frontmatter reader, not the canonical UI for
open v1 cards. Existing historical cards remain readable. Continue to
use the generated Plan views (read-only) until the approved Studio candidate and this migrated Plan are installed
and bound to the intended project.
