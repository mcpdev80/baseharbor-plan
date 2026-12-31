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
closed records stay read-only; the current Studio installed board accepts
the two migrated pilot cards but its graph cannot resolve a dependency to
the unchanged accepted legacy record. The Python vault reader also
requires a narrow mixed-format historical compatibility fix. Neither a
filter nor invented acceptance can substitute for this. Do not start a
workflow or cut over the live Plan until the Studio historical graph,
reader, and edit/publish paths pass actual tests together.

The existing BaseHarbor Plan reader accepts both current v1 notes and
historical frontmatter; unchanged legacy checks and generated Markdown
views are retained. The renderer never rewrites v1 cards as legacy.
Legacy status-writing and dependency-changing paths reject v1 writes,
instead of bypassing Studio's revision, evidence and acceptance controls;
unchanged release-cycle dependency synchronization is still idempotent.
New v1 status or dependency edits must go through reviewed Studio edits.
Obsidian native Bases is a frontmatter reader, not the canonical UI for
open v1 cards. Existing historical cards remain readable. Continue to
use the generated Plan views (read-only) while the Studio live bridge is
qualified.
