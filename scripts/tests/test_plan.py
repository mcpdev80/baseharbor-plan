"""Positive and negative fixtures for scripts/plan.py.

Each test builds a small vault in a temporary directory, so no fixture files
with checkboxes live in the real vault.
"""
import contextlib
import hashlib
import io
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import plan  # noqa: E402
import witness  # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[2]


def task_note(tid, title, status="planned", release="v1.0", extra="", deps="[]", done=False, tags=None):
    box = "x" if done else " "
    tag = tags if tags is not None else (f" #status/{status}" if status else "")
    return f"""---
id: {tid}
type: task
release: {release}
parent: ""
owner: {extra or '""'}
depends_on: {deps}
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#{tid.split('-')[1]}"]
blocker: ""
resolution: ""
evidence: []
---

- [{box}] {tid} · {title} #task #release/{release.replace('.', '-')}{tag}

## Goal

Something.
"""


class Fixture:
    def __init__(self):
        self.dir = pathlib.Path(tempfile.mkdtemp())
        for d in ("tasks", "releases", "epics", "decisions", "views", "templates"):
            (self.dir / d).mkdir()
        (self.dir / "releases" / "v1.0.md").write_text(
            "---\nid: v1.0\nkind: release\ntitle: Test\nstatus: active\norder: 1\nsources: []\nevidence: []\n---\n\n# v1.0\n")
        (self.dir / "releases" / "v2.0.md").write_text(
            "---\nid: v2.0\nkind: release\ntitle: Later\nstatus: planned\norder: 2\nsources: []\nevidence: []\n---\n\n# v2.0\n")
        shutil.copy(REPO / "templates" / "task.md", self.dir / "templates" / "task.md")
        cb = self.dir / ".obsidian" / "plugins" / "card-board"
        cb.mkdir(parents=True)
        cfg = json.loads((REPO / "scripts/tests/fixtures/legacy-cardboard-settings.json").read_text())
        cfg["data"]["boardConfigs"] = [{
            "columns": [{"tag": "namedTag", "data": {"collapsed": False, "name": "Planned", "tag": "status/planned"}},
                        {"tag": "completed", "data": {"collapsed": False, "index": 1, "limit": 5, "name": "Closed"}}],
            "filters": [{"tag": "tagFilter", "data": "task"}], "filterPolarity": "Allow",
            "filterScope": "TopLevelOnly", "name": "All", "showColumnTags": False, "showFilteredTags": False}]
        (cb / "data.json").write_text(json.dumps(cfg))
        og = self.dir / ".obsidian" / "plugins" / "obsidian-git"
        og.mkdir(parents=True)
        shutil.copy(REPO / ".obsidian/plugins/obsidian-git/data.json", og / "data.json")
        self.sources = []

    def add_task(self, tid, text):
        (self.dir / "tasks" / f"{tid}-x.md").write_text(text)
        self.sources.append(f"mcpdev80/baseharbor#{tid.split('-')[1]}")

    def finish(self, extra_sources=()):
        snap = self.dir / "migration" / "source-snapshot"
        (snap / "baseharbor").mkdir(parents=True)
        entries = []
        for src in list(self.sources) + list(extra_sources):
            num = src.split("#")[1]
            f = snap / "baseharbor" / f"{num}.json"
            f.write_text(json.dumps({"source": src}))
            entries.append({"source": src, "title": "t", "updated_at": "2026-01-01T00:00:00Z", "comments": 0,
                            "file": str(f.relative_to(self.dir)),
                            "sha256": hashlib.sha256(f.read_bytes()).hexdigest()})
        (snap / "inventory.json").write_text(json.dumps({
            "captured_at": "2026-01-01T00:00:00Z", "repositories": ["mcpdev80/baseharbor"],
            "open_issues": entries, "open_pull_requests": []}))
        return self

    def run(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = plan.main(["--root", str(self.dir)] + list(args))
            except SystemExit as error:
                code = error.code
        return code, out.getvalue()

    def checked(self):
        self.run("render")
        return self.run("check")


class PlanTests(unittest.TestCase):
    def fixture(self):
        f = Fixture()
        self.addCleanup(shutil.rmtree, f.dir)
        return f

    def assertCheckFails(self, f, needle):
        code, out = f.checked()
        self.assertEqual(code, 1, out)
        self.assertIn(needle, out)

    def test_valid_vault_passes_and_derives_ready(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "Area: first"))
        f.add_task("core-2", task_note("core-2", "Area: second", deps="[core-1]"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        _, listing = f.run("list", "--ready")
        self.assertIn("core-1", listing)
        self.assertNotIn("core-2", listing)

    # ---- 0428-221: fail-closed merge-evidence guard (acceptance/closure) ----

    def _witness_fixture(self):
        f = self.fixture()
        (f.dir / "releases" / "v0.4.28.md").write_text(
            "---\nid: v0.4.28\nkind: release\ntitle: v0.4.28\nstatus: active\norder: 3\nsources: []\nevidence: []\n---\n\n# v0.4.28\n")
        return f

    def _witness_dir_and_store(self, f):
        wdir = f.dir / "migration" / "witness"
        wdir.mkdir(parents=True, exist_ok=True)
        return wdir

    def _write_witness_store(self, f, records):
        # Write the witness store before finish() so it is part of the source
        # snapshot and survives the check run.
        wdir = self._witness_dir_and_store(f)
        store = wdir / "records.json"
        store.write_text(json.dumps({"captured_at": "2026-01-01T00:00:00Z", "count": len(records), "records": records}))
        return store

    def _accepted_note(self, number=930):
        # A PR-linked task in the FRESH acceptance/closure transition: checked
        # (accepted now, resolution=accepted) yet still shown in `#status/review`.
        # This in-flight state is exactly what the fail-closed witness guard
        # gates (0428-221 / Luna-3076). It is NOT yet #status/closed, so the
        # check must still require the remote merge witness here.
        note = task_note("core-1", "A: a", status="review", done=True, tags=" #status/review", extra="tester", release="v0.4.28")
        note = note.replace('resolution: ""', 'resolution: accepted')
        note = note.replace("evidence: []", 'evidence: ["https://example.org/proof/930"]')
        return note.replace("prs: []", f'prs: ["mcpdev80/baseharbor#{number}"]\nmerge_heads: ["mcpdev80/baseharbor#{number}@{"a" * 40}"]')

    def _historical_accepted_note(self, number=930):
        # An ALREADY-closed accepted card (resolution=accepted, #status/closed).
        # It was gated at its own transition; the ongoing check never re-opens
        # it (historical, no backfill). It must stay valid even without a
        # witness in the current store.
        note = task_note("core-1", "A: a", status="review", done=True, tags=" #status/closed", extra="tester", release="v0.4.28")
        note = note.replace('resolution: ""', 'resolution: accepted')
        note = note.replace("evidence: []", 'evidence: ["https://example.org/proof/930"]')
        return note.replace("prs: []", f'prs: ["mcpdev80/baseharbor#{number}"]\nmerge_heads: ["mcpdev80/baseharbor#{number}@{"a" * 40}"]')

    def _pending_review_note(self, number=930):
        return task_note("core-1", "A: a", status="review", extra="tester", release="v0.4.28").replace(
            "prs: []", 'prs: ["mcpdev80/baseharbor#930"]')

    def _witness_records(self, verdict, number=930):
        return {"mcpdev80/baseharbor#%d" % number: {
            "repo": "mcpdev80/baseharbor", "number": number, "state": "closed",
            "verdict": verdict, "base_ref": "develop", "head_sha": "a" * 40,
            "merge_commit": "b" * 40, "merged_at": "2026-12-02T10:00:00Z"}}

    def test_accepted_pr_without_witness_fails_closed(self):
        # Acceptance criterion 1: an accepted PR-linked task with no remote
        # merge witness must reject the acceptance/closure transition.
        f = self._witness_fixture()
        f.add_task("core-1", self._accepted_note())
        self._write_witness_store(f, {})  # empty store -> no witness
        f.finish()
        self.assertCheckFails(f, "PR mcpdev80/baseharbor#930 has no merge witness")

    def test_accepted_pr_with_unmerged_witness_fails_closed(self):
        # An accepted task whose PR witness is unmerged-closed must reject.
        f = self._witness_fixture()
        f.add_task("core-1", self._accepted_note())
        self._write_witness_store(f, self._witness_records("unmerged-closed"))
        f.finish()
        self.assertCheckFails(f, "witness does not prove a merge")

    def test_accepted_pr_with_valid_witness_passes(self):
        # An accepted task with a valid merged witness passes.
        f = self._witness_fixture()
        f.add_task("core-1", self._accepted_note())
        self._write_witness_store(f, self._witness_records("merged"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)

    def test_ancestry_is_not_evidence_of_merge(self):
        f = self._witness_fixture()
        f.add_task("core-1", self._accepted_note())
        self._write_witness_store(f, self._witness_records("base-descends"))
        f.finish()
        self.assertCheckFails(f, "witness does not prove a merge")

    def _published_review(self, *, bind_head=True, status="review"):
        f = self._witness_fixture()
        note = self._pending_review_note().replace("kanban_status: review", f"kanban_status: {status}")
        if bind_head:
            note = note.replace('prs: ["mcpdev80/baseharbor#930"]',
                                'prs: ["mcpdev80/baseharbor#930"]\n'
                                f'merge_heads: ["mcpdev80/baseharbor#930@{"a" * 40}"]')
        f.add_task("core-1", note)
        f.finish()
        subprocess.run(["git", "init", "-q", str(f.dir)], check=True)
        subprocess.run(["git", "-C", str(f.dir), "add", "tasks"], check=True)
        subprocess.run(["git", "-C", str(f.dir), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "base"], check=True)
        return f

    def test_direct_closed_transition_requires_matching_merged_head(self):
        f = self._published_review()
        (f.dir / "tasks/core-1-x.md").write_text(self._historical_accepted_note())
        records = self._witness_records("merged")
        records["mcpdev80/baseharbor#930"]["head_sha"] = "c" * 40
        self._write_witness_store(f, records)
        self.assertCheckFails(f, "witness does not match the merged head")
        self._write_witness_store(f, self._witness_records("merged"))
        code, out = f.checked()
        self.assertEqual(code, 0, out)

    def test_acceptance_cannot_remove_the_linked_pr(self):
        f = self._published_review()
        (f.dir / "tasks/core-1-x.md").write_text(
            self._historical_accepted_note().replace('prs: ["mcpdev80/baseharbor#930"]', "prs: []"))
        self.assertCheckFails(f, "cannot add or remove linked PRs")

    def test_acceptance_can_record_merged_head_without_prior_review_state(self):
        f = self._published_review(bind_head=False, status="active")
        (f.dir / "tasks/core-1-x.md").write_text(self._historical_accepted_note())
        self._write_witness_store(f, self._witness_records("merged"))
        code, out = f.checked()
        self.assertEqual(code, 0, out)

    def test_acceptance_without_prior_review_still_rejects_unmerged_pr(self):
        f = self._published_review(bind_head=False, status="active")
        (f.dir / "tasks/core-1-x.md").write_text(self._historical_accepted_note())
        self._write_witness_store(f, self._witness_records("unmerged-closed"))
        self.assertCheckFails(f, "witness does not prove a merge")

    def test_acceptance_cannot_substitute_another_merged_pr(self):
        f = self._published_review(bind_head=False, status="active")
        (f.dir / "tasks/core-1-x.md").write_text(self._historical_accepted_note(number=931))
        self._write_witness_store(f, self._witness_records("merged", number=931))
        self.assertCheckFails(f, "cannot add or remove linked PRs")

    def test_acceptance_cannot_move_a_scoped_card_out_of_the_release(self):
        f = self._published_review()
        old = f.dir / "tasks/core-1-x.md"
        old.unlink()
        new = f.dir / "tasks/core-1-renamed.md"
        new.write_text(self._historical_accepted_note().replace("release: v0.4.28", "release: v1.0")
                       .replace("#release/v0-4-28", "#release/v1-0"))
        subprocess.run(["git", "-C", str(f.dir), "add", "-A", "tasks"], check=True)
        self.assertCheckFails(f, "cannot change the release while accepting")

    def test_open_pr_report_paginates_and_compares_base_sha(self):
        repo = "mcpdev80/baseharbor"
        default, topic, head = "a" * 40, "b" * 40, "c" * 40
        def pull(number, ref):
            return {"number": number, "head": {"sha": head},
                    "base": {"sha": topic, "ref": ref, "repo": {"full_name": repo}}}

        def api(endpoint, **kwargs):
            if "branches/develop" in endpoint:
                return {"commit": {"sha": default}}
            if "branches/current" in endpoint:
                return {"commit": {"sha": topic}}
            if "branches/deleted" in endpoint:
                return None
            if "/pulls?" in endpoint:
                self.assertTrue(kwargs["paginate"])
                return [[pull(1, "current")], [pull(2, "deleted")]]
            self.assertIn(f"/compare/{default}...{topic}", endpoint)
            return {"status": "diverged"}

        with patch.object(witness, "api", side_effect=api):
            result = witness.report_open(repo)
        self.assertEqual([row["verdict"] for row in result], ["stale-base", "deleted-base"])
        self.assertEqual([row["number"] for row in result], [1, 2])

    def test_witness_uses_rest_merge_fields(self):
        repo = "mcpdev80/baseharbor"
        data = {"state": "closed", "merged": True, "merged_at": "2026-12-02T10:00:00Z",
                "merge_commit_sha": "a" * 40, "head": {"sha": "b" * 40}, "base": {"ref": "develop"}}
        self.assertEqual(witness.merge_record(repo, 930, data)["verdict"], "merged")
        self.assertEqual(witness.merge_record(repo, 930, {**data, "merged": False})["verdict"], "unmerged-closed")

    def test_fresh_accepted_transition_without_witness_fails_closed(self):
        # Luna-3076 proof (1): a checked card still in review (the fresh
        # acceptance/closure transition THIS publication writes) with no
        # witness must reject with a witness error and a non-zero exit.
        f = self._witness_fixture()
        f.add_task("core-1", self._accepted_note())
        self._write_witness_store(f, {})
        f.finish()
        self.assertCheckFails(f, "PR mcpdev80/baseharbor#930 has no merge witness")

    def test_historical_accepted_card_without_witness_stays_valid(self):
        # Luna-3076 proof (2): an already-closed accepted card (historical,
        # gated at its own transition) must remain valid without a witness in
        # the current store — the ongoing check never re-opens it.
        f = self._witness_fixture()
        f.add_task("core-1", self._historical_accepted_note())
        self._write_witness_store(f, {})
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        # And no witness error is emitted for the historical card at all.
        self.assertNotIn("witness", out.lower())

    def test_review_pending_task_without_witness_is_not_an_acceptance_failure(self):
        # Per the 0428-221 disposition: a pending `review` task with an open
        # PR is pending work, not an acceptance failure, even without a witness.
        f = self._witness_fixture()
        f.add_task("core-1", self._pending_review_note())
        self._write_witness_store(f, {})  # no witness at all
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)

    def test_stale_base_reported_without_rejecting_pending_review(self):
        # Acceptance criterion 2: an open PR whose base head does not descend
        # from the living base lane is reported by the report step (not as a
        # rejection of a pending review task).
        f = self._witness_fixture()
        f.add_task("core-1", self._pending_review_note())
        self._write_witness_store(f, self._witness_records("stale"))
        f.finish()
        # pending review does not fail the check despite a stale witness
        code, out = f.checked()
        self.assertEqual(code, 0, out)

    def test_task_in_unstarted_release_is_queued_unless_early(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: later", release="v2.0"))
        f.add_task("core-2", task_note("core-2", "B: pulled ahead", release="v2.0").replace("blocker:", "early: true\nblocker:"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        _, queued = f.run("list", "--status", "queued")
        _, ready = f.run("list", "--ready")
        self.assertIn("core-1", queued)
        self.assertIn("core-2", ready)
        self.assertNotIn("core-1", ready)

    def test_release_view_lists_only_open_epics_but_preserves_history(self):
        f = self.fixture()
        for eid, status in (("core-10", "open"), ("core-11", "closed")):
            (f.dir / "epics" / f"{eid}.md").write_text(
                f"---\nid: {eid}\ntitle: {eid} title\nstatus: {status}\n"
                "release: v1.0\nparent: \"\"\nsources: []\n---\n")
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        release_view = (f.dir / "views/releases/v1.0.md").read_text()
        self.assertIn("core-10", release_view)
        self.assertNotIn("core-11", release_view)
        self.assertIn("core-11", (f.dir / "views/epics.md").read_text())

    def test_render_is_stable(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "Area: first"))
        f.finish()
        f.run("render")
        before = {p: p.read_text() for p in f.dir.rglob("*.md")}
        _, out = f.run("render")
        self.assertEqual(out.strip(), "")
        self.assertEqual(before, {p: p.read_text() for p in f.dir.rglob("*.md")})

    def test_kanban_property_drives_card_status(self):
        f = self.fixture()
        text = task_note("core-1", "Native status", extra="worker").replace(
            "blocker:", 'kanban_status: active\nkanban_title: "Native status"\nblocker:')
        f.add_task("core-1", text)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        self.assertIn("#status/active", (f.dir / "tasks/core-1-x.md").read_text())

    def test_kanban_close_requires_proof(self):
        f = self.fixture()
        text = task_note("core-1", "Native close").replace("blocker:", "kanban_status: closed\nblocker:")
        f.add_task("core-1", text)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 1, out)
        self.assertIn("requires evidence", out)

    def test_native_ready_lane_is_derived_and_draggable_to_active(self):
        f = self.fixture()
        task = task_note("core-1", "Test: lifecycle", extra="worker").replace(
            "blocker:", 'kanban_status: planned\nkanban_lane: ready\nkanban_summary: ""\nblocker:')
        f.add_task("core-1", task)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        content = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("kanban_lane: ready", content)
        content = content.replace("kanban_lane: ready", "kanban_lane: active")
        (f.dir / "tasks/core-1-x.md").write_text(content)
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        content = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("kanban_status: active", content)
        self.assertIn("#status/active", content)


    def test_unstarted_dependency_remains_planned_not_wait(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: prerequisite"))
        card = task_note("core-2", "B: dependent", deps="[core-1]").replace(
            "blocker:", 'kanban_status: planned\nkanban_lane: waiting\nblocker:')
        f.add_task("core-2", card)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        consumer = f.dir / "tasks/core-2-x.md"
        self.assertIn("kanban_lane: planned", consumer.read_text())
        self.assertIn("#status/planned #view/waiting", consumer.read_text())
        self.assertNotIn("kanban_status: wait", consumer.read_text())
        self.assertEqual(f.run("check")[0], 0)

    def blocked_note(self, tid, byl="[]", reason="Repair required.", deps="[]", fields=""):
        return task_note(tid, "Release blocker", status="blocked", release="v0.4.28",
                         extra="former-worker", deps=deps).replace(
            'blocker: ""', f'kanban_status: blocked\nkanban_lane: blocked\nblocked_by: {byl}\n{fields}blocker: "{reason}"')

    def followup_note(self, tid, resolution=None, deps="[]"):
        if not resolution:
            return task_note(tid, "Blocker follow-up", release="v0.4.28", deps=deps)
        return task_note(tid, "Blocker follow-up", status="closed", release="v0.4.28", done=True).replace(
            'resolution: ""\nevidence: []', f'resolution: {resolution}\nevidence: [https://example.com/follow-up]')

    def test_r28_blocked_requires_link(self):
        f = self._witness_fixture()
        f.add_task("core-1", self.blocked_note("core-1"))
        f.finish()
        self.assertCheckFails(f, "v0.4.28 Blocked requires an existing linked task in blocked_by")

    def test_accepted_followup_only_moves_to_ready_when_real_dependencies_are_accepted(self):
        f = self._witness_fixture()
        f.add_task("core-1", self.blocked_note("core-1", "[core-2]", deps="[core-3]",
                                             fields='kanban_followup_needed: "Triage pending"\n'))
        f.add_task("core-2", self.followup_note("core-2", "accepted"))
        f.add_task("core-3", self.followup_note("core-3"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        original = f.dir / "tasks/core-1-x.md"
        self.assertIn("kanban_lane: blocked", original.read_text())
        self.assertIn('kanban_followup_needed: ""', original.read_text())
        (f.dir / "tasks/core-3-x.md").write_text(self.followup_note("core-3", "accepted"))
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        text = original.read_text()
        self.assertIn("kanban_lane: ready", text)
        self.assertIn("blocked_by: [core-2]", text)
        self.assertIn('blocker: ""', text)
        self.assertIn('owner: ""', text)
        self.assertEqual(f.run("render"), (0, ""))

    def test_owner_holds_and_dropped_followups_do_not_unblock(self):
        f = self._witness_fixture()
        f.add_task("core-1", self.blocked_note("core-1", "[core-2]", fields="kanban_owner_hold: true\n"))
        f.add_task("core-2", self.followup_note("core-2", "accepted"))
        f.add_task("core-3", self.blocked_note("core-3", "[core-2]", reason="Owner-only decision required."))
        f.add_task("core-4", self.blocked_note("core-4", "[core-5]"))
        f.add_task("core-5", self.followup_note("core-5", "dropped"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        for number in (1, 3, 4):
            self.assertIn("kanban_lane: blocked", (f.dir / f"tasks/core-{number}-x.md").read_text())
            self.assertEqual(f.run("claim", f"core-{number}", "--owner", "worker", "--force")[0], 2)

    def test_pending_followup_stays_in_planning_even_on_an_active_release(self):
        f = self._witness_fixture()
        f.add_task("core-1", self.followup_note("core-1").replace(
            "blocker:", 'kanban_status: planned\nkanban_lane: ready\nkanban_followup_needed: "Find the cause"\nblocker:'))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        self.assertIn("kanban_lane: planned", (f.dir / "tasks/core-1-x.md").read_text())
        self.assertNotIn("core-1", f.run("list", "--ready")[1])
        self.assertEqual(f.run("claim", "core-1", "--owner", "worker")[0], 2)

    def test_bad_followup_references_do_not_qualify(self):
        f = self._witness_fixture()
        f.add_task("core-1", self.blocked_note("core-1", "[core-1, core-2, core-2, core-9, 0428-005]"))
        f.add_task("core-2", self.followup_note("core-2", deps="[core-1]"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 1, out)
        self.assertIn("canonical task IDs", out)
        self.assertIn("cannot be its own blocked_by follow-up", out)
        self.assertIn("unknown blocked_by follow-up 'core-9'", out)
        self.assertIn("dependency cycle", out)
        task = f.dir / "tasks/core-1-x.md"
        task.write_text(task.read_text().replace(", 0428-005", ""))
        self.assertCheckFails(f, "blocked_by must not repeat a follow-up")

    def test_wait_for_runner_capacity_returns_to_planned_and_clears_owner(self):
        f = self.fixture()
        card = task_note("core-1", "A: waiting for runner", status="wait", extra="worker").replace(
            "blocker:", 'kanban_status: wait\nkanban_lane: wait\nwait_reason: "runner capacity occupied"\nblocker:')
        f.add_task("core-1", card)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        content = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("kanban_status: planned", content)
        self.assertIn('owner: ""', content)
        self.assertNotIn("#status/wait", content)

    def test_wait_without_reason_or_dependency_returns_to_planned_and_clears_owner(self):
        f = self.fixture()
        card = task_note("core-1", "A: unexplained", status="wait", extra="worker").replace(
            "blocker:", "kanban_status: wait\nkanban_lane: wait\nblocker:")
        f.add_task("core-1", card)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        content = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("kanban_status: planned", content)
        self.assertIn('owner: ""', content)

    def test_drag_from_active_into_wait_clears_owner(self):
        f = self.fixture()
        f.add_task("core-0", task_note("core-0", "A: prerequisite"))
        card = task_note("core-1", "A: worker", status="active", extra="worker", deps="[core-0]").replace(
            "blocker:", 'kanban_status: active\nkanban_lane: active\nwait_reason: "depends on core-0"\nblocker:')
        f.add_task("core-1", card)
        f.finish()
        path = f.dir / "tasks/core-1-x.md"
        path.write_text(path.read_text().replace("kanban_lane: active", "kanban_lane: wait"))
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        content = path.read_text()
        self.assertIn("kanban_status: wait", content)
        self.assertIn('owner: ""', content)
        self.assertIn("#status/wait", content)

    def test_dashboard_describes_public_milestones_and_filter_counters(self):
        f = self._witness_fixture()
        f.add_task("core-1", task_note("core-1", "Dashboard fixture", release="v0.4.28"))
        f.finish()
        code, out = f.run("render")
        self.assertEqual(code, 0, out)
        content = (f.dir / "views/kanban-dashboard.md").read_text()
        self.assertIn("Das Dashboard zeigt die Zähler Backlog, Planned und Closed sowie separate Filter-Zähler für "
                      "Ready, Active, Wait, Review und Blocked.", content)
        self.assertIn("Die eingebettete Obsidian-Base für v0.4.28 gruppiert die Karten nach den fünf öffentlichen "
                      "Milestones Planned, In Progress, Review, Blocked und Done.", content)
        self.assertNotIn("interaktive Kanban-Ansicht enthält Ready, Active, Wait, Review und Blocked", content)

    def test_v0428_native_base_groups_the_five_public_milestones(self):
        content = (REPO / "BaseHarbor.base").read_text()
        release = content.split("    name: v0.4.28\n", 1)[1].split("  - type: kanban", 1)[0]
        self.assertIn("property: formula.public_milestone", release)
        groups = release.split("    groupOrder:\n", 1)[1].split("    order:", 1)[0]
        self.assertEqual([line.removeprefix("      - ") for line in groups.splitlines()],
                         ["Planned", "In Progress", "Review", "Blocked", "Done"])
        self.assertIn('note.resolution == "accepted" && note.progress_source == "symphony"', content)

    def test_v0428_wait_renders_ready_and_preserves_dependency(self):
        f = self._witness_fixture()
        f.add_task("core-0", task_note("core-0", "Prerequisite", release="v0.4.28"))
        note = task_note("core-1", "Ready preparation", status="wait",
                         release="v0.4.28", deps="[core-0]").replace(
            "blocker:", 'kanban_status: wait\nkanban_lane: wait\nwait_reason: "depends on core-0"\nblocker:')
        f.add_task("core-1", note)
        f.finish()
        code, result = f.checked()
        self.assertEqual(code, 0, result)
        content = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("kanban_lane: ready", content)
        self.assertIn("depends_on: [core-0]", content)
        self.assertNotIn("#status/wait", content)

    def test_native_lane_close_keeps_evidence_guard(self):
        f = self.fixture()
        text = task_note("core-1", "Native close").replace(
            "blocker:", 'kanban_status: planned\nkanban_lane: closed\nblocker:')
        f.add_task("core-1", text)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 1, out)
        self.assertIn("requires evidence", out)

    def test_duplicate_id_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "Area: first"))
        (f.dir / "tasks" / "core-1-y.md").write_text(task_note("core-1", "Area: copy"))
        f.finish()
        self.assertCheckFails(f, "duplicate id core-1")

    def test_cycle_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", deps="[core-2]"))
        f.add_task("core-2", task_note("core-2", "B: b", deps="[core-1]"))
        f.finish()
        self.assertCheckFails(f, "dependency cycle")

    def test_unknown_dependency_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", deps="[core-9]"))
        f.finish()
        self.assertCheckFails(f, "unknown dependency 'core-9'")

    def test_checked_card_needs_evidence_and_no_status_tag(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", done=True, tags=" #status/review"))
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 1)
        self.assertIn("conflicting lifecycle markers", out)
        self.assertIn("requires evidence", out)

    def test_checked_card_with_resolution_and_evidence_passes(self):
        f = self.fixture()
        text = task_note("core-1", "A: a", done=True, tags=" #status/closed").replace('resolution: ""', "resolution: accepted").replace(
            "evidence: []", 'evidence: ["https://example.org/run/1"]')
        text = text.replace("#status/closed\n", "#status/closed @completed(2026-10-15T10:00:00)\n")
        f.add_task("core-1", text)
        f.add_task("core-2", task_note("core-2", "B: b", deps="[core-1]"))
        self._write_witness_store(f, {"mcpdev80/baseharbor#1": {"repo": "mcpdev80/baseharbor", "number": 1,
                    "state": "closed", "verdict": "merged", "base_ref": "develop", "head_sha": "abc"}})
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        _, listing = f.run("list", "--ready")
        self.assertIn("core-2", listing)

    def test_closed_tag_on_unchecked_card_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", status="closed"))
        f.finish()
        self.assertCheckFails(f, "#status/closed on an unchecked card")

    def test_two_status_tags_are_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", tags=" #status/planned #status/active"))
        f.finish()
        self.assertCheckFails(f, "exactly one #status tag")

    def test_active_requires_owner(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", status="active"))
        f.finish()
        self.assertCheckFails(f, "status active requires an owner")

    def test_extra_checkbox_in_task_note_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a") + "\n## Acceptance\n\n- [ ] accidental card\n")
        f.finish()
        self.assertCheckFails(f, "exactly one checkbox")

    def test_checkbox_outside_tasks_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        (f.dir / "HOME.md").write_text("# Home\n\n- [ ] stray card\n")
        self.assertCheckFails(f, "would become a CardBoard card")

    def test_release_tag_must_match_release(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a").replace("#release/v1-0", "#release/v2-0"))
        f.finish()
        self.assertCheckFails(f, "does not match release")

    def test_unmapped_inventory_issue_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish(extra_sources=["mcpdev80/baseharbor#99"])
        self.assertCheckFails(f, "mcpdev80/baseharbor#99 is not accounted for")

    def test_duplicate_alias_maps_source(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a").replace("blocker:", 'aliases: ["mcpdev80/baseharbor#7"]\nblocker:'))
        f.finish(extra_sources=["mcpdev80/baseharbor#7"])
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        manifest = json.loads((f.dir / "migration" / "manifest.json").read_text())
        entry = next(e for e in manifest["issues"] if e["source"] == "mcpdev80/baseharbor#7")
        self.assertEqual(entry["disposition"], "duplicate")

    def test_tampered_snapshot_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        (f.dir / "migration/source-snapshot/baseharbor/1.json").write_text("{}")
        self.assertCheckFails(f, "does not match its inventory digest")

    def test_stale_generated_view_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        f.run("render")
        (f.dir / "views" / "overview.md").write_text("edited by hand\n")
        code, out = f.run("check")
        self.assertEqual(code, 1)
        self.assertIn("generated file is stale", out)

    def test_broken_link_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a") + "\nSee [missing](nope.md).\n")
        f.finish()
        self.assertCheckFails(f, "broken link 'nope.md'")

    def test_unsupported_cardboard_config_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        path = f.dir / ".obsidian/plugins/card-board/data.json"
        cfg = json.loads(path.read_text())
        cfg["data"]["boardConfigs"][0]["columns"][0]["data"]["tag"] = "status/doing"
        cfg["data"]["globalSettings"]["filters"] = []
        path.write_text(json.dumps(cfg))
        code, out = f.checked()
        self.assertEqual(code, 1)
        self.assertIn("not a known status or release tag", out)
        self.assertIn("must ignore templates/", out)

    def test_automatic_git_sync_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        path = f.dir / ".obsidian/plugins/obsidian-git/data.json"
        cfg = json.loads(path.read_text())
        cfg["autoPushInterval"] = 10
        path.write_text(json.dumps(cfg))
        self.assertCheckFails(f, "autoPushInterval must be 0")

    def test_public_planner_has_no_internal_claim_command(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        f.run("render")
        text = (f.dir / "tasks" / "core-1-x.md").read_text()
        code, out = f.run("claim", "core-1", "--owner", "private-worker")
        self.assertEqual(code, 2)
        self.assertIn("invalid choice", out)
        self.assertEqual((f.dir / "tasks" / "core-1-x.md").read_text(), text)

    def test_new_creates_valid_task(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        code, out = f.run("new", "--repo", "core", "--slug", "try-it", "--title", "Area: try", "--release", "v1.0")
        self.assertEqual(code, 0, out)
        code, out = f.checked()
        self.assertEqual(code, 0, out)


    def test_topic_badges_follow_frontmatter_and_preserve_state(self):
        f = self.fixture()
        note = task_note("core-1", "CI: readable").replace("type: task", "type: bug\nareas: [ci, security]")
        f.add_task("core-1", note)
        f.finish()
        self.assertEqual(f.checked()[0], 0)
        path = f.dir / "tasks/core-1-x.md"
        self.assertIn("#area/ci #area/security #kind/bug", path.read_text())
        path.write_text(path.read_text().replace("#area/ci", "#area/wrong"))
        self.assertEqual(f.run("check")[0], 1)
        f.run("render")
        self.assertNotIn("#area/wrong", path.read_text())
        self.assertIn("#status/planned", path.read_text())

    def test_invalid_or_duplicate_topic_slugs_are_rejected(self):
        for areas in ("[CI]", "[ci, ci]", "[ci/other]"):
            f = self.fixture()
            f.add_task("core-1", task_note("core-1", "CI: bad").replace("type: task", "type: task\nareas: " + areas))
            f.finish()
            self.assertCheckFails(f, "areas must contain unique lowercase tag slugs")

    def test_roadmap_counts_acceptance_not_review_and_keeps_release_status(self):
        f = self.fixture()
        note = task_note("core-1", "A: review", status="review", extra="tester").replace("prs: []", 'prs: ["mcpdev80/baseharbor#1"]')
        f.add_task("core-1", note)
        self._write_witness_store(f, {"mcpdev80/baseharbor#1": {"repo": "mcpdev80/baseharbor", "number": 1,
                    "state": "closed", "verdict": "merged", "base_ref": "develop", "head_sha": "abc"}})
        f.finish()
        f.run("render")
        roadmap = f.dir / "roadmap/cards.md"
        self.assertIn("**Accepted tasks:** 0/1", roadmap.read_text())
        path = f.dir / "tasks/core-1-x.md"
        path.write_text(path.read_text().replace("- [ ]", "- [x]").replace("#status/review", "#status/closed")
                        .replace('resolution: ""', 'resolution: accepted').replace("evidence: []", '[REPLACE]'))
        path.write_text(path.read_text().replace('[REPLACE]', 'evidence: ["https://example.org/proof"]'))
        f.run("render")
        self.assertIn("**Accepted tasks:** 1/1", roadmap.read_text())
        self.assertIn("**Release:** active", roadmap.read_text())
        self.assertIn("#roadmap-state/next", roadmap.read_text())
        self.assertIn("no executable tasks cut yet", roadmap.read_text())
        self.assertEqual(f.run("check")[0], 0)

    def test_roadmap_ui_edits_are_rejected_not_task_acceptance(self):
        f = self.fixture().finish()
        f.run("render")
        path = f.dir / "roadmap/cards.md"
        path.write_text(path.read_text().replace("- [ ]", "- [x]", 1))
        code, out = f.run("check")
        self.assertEqual(code, 1)
        self.assertIn("generated file is stale", out)
        self.assertEqual(len(plan.Vault(f.dir).load().tasks), 0)

    def test_topic_css_hides_routing_not_topic_badges(self):
        css = (REPO / "scripts/tests/fixtures/legacy-cardboard.css").read_text()
        self.assertIn('[href^="#area/"]', css)
        self.assertIn('[href^="#kind/"]', css)
        cfg = json.loads((REPO / "scripts/tests/fixtures/legacy-cardboard-settings.json").read_text())
        roadmap = next(b for b in cfg['data']['boardConfigs'] if b['name'] == 'Roadmap')
        self.assertEqual(roadmap['filters'], [{'tag': 'tagFilter', 'data': 'roadmap'}])
        self.assertEqual(plan.validate_cardboard(cfg, {plan.release_tag(x.stem) for x in (REPO / 'releases').glob('*.md')}), [])

    def test_current_board_shows_every_planned_task_without_duplicates(self):
        cfg = json.loads((REPO / "scripts/tests/fixtures/legacy-cardboard-settings.json").read_text())
        board = next(b for b in cfg["data"]["boardConfigs"] if b["name"] == "Current · v0.4.26")
        tags = [col["data"].get("tag") for col in board["columns"]]
        self.assertEqual(board["columns"][0]["data"]["name"], "Planned")
        self.assertNotIn("status/planned", tags)
        self.assertEqual(tags.count("board/planned"), 1)
        self.assertEqual(tags.count("view/ready"), 1)
        self.assertEqual(board["columns"][1]["data"]["name"], "Ready")
        self.assertFalse(board["columns"][1]["data"]["collapsed"])
        self.assertNotIn("view/queued", tags)
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: ready"))
        f.add_task("core-2", task_note("core-2", "B: waiting", deps="[core-1]"))
        f.finish()
        f.run("render")
        ready = (f.dir / "tasks/core-1-x.md").read_text()
        waiting = (f.dir / "tasks/core-2-x.md").read_text()
        self.assertIn("**Ready to assign**", ready)
        self.assertIn("**Waiting for prerequisites**", waiting)
        self.assertIn("**Needs:** [core-1]", waiting)
        for text in (ready, waiting):
            self.assertIn("#status/planned", text)
            card = next(line for line in text.splitlines() if line.startswith("- [ ]"))
            routing_tags = [tag[1:] for tag in card.split() if tag.startswith(("#view/", "#board/"))]
            self.assertEqual(sum(tag in tags for tag in routing_tags), 1)
        self.assertIn("#view/ready", ready)
        self.assertIn("#view/waiting", waiting)
        self.assertEqual(f.run("check")[0], 0)

    def test_closed_cards_match_current_board_completed_routing(self):
        f = self.fixture()
        closed = task_note("core-1", "A: accepted")
        closed = closed.replace("- [ ]", "- [x]").replace("#status/planned", "#status/closed")
        closed = closed.replace('resolution: ""', 'resolution: accepted')
        closed = closed.replace("evidence: []", 'evidence: ["https://example.org/proof"]')
        f.add_task("core-1", closed)
        f.add_task("core-2", task_note("core-2", "B: ready"))
        self._write_witness_store(f, {})
        f.finish()
        f.run("render")
        text = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("#status/closed #view/closed #board/planned", text)
        self.assertNotIn("#status/planned", text)
        cfg = json.loads((REPO / "scripts/tests/fixtures/legacy-cardboard-settings.json").read_text())
        board = next(b for b in cfg["data"]["boardConfigs"] if b["name"] == "Current · v0.4.26")
        tags = [c["data"]["tag"] for c in board["columns"] if c["tag"] == "namedTag"]
        # Upstream Completed.addTaskItem rejects cards with no matching named
        # column, even if their checkbox is checked.
        self.assertTrue(any("#" + tag in text.split() for tag in tags))
        self.assertNotIn("#board/planned", (f.dir / "tasks/core-2-x.md").read_text())
        completed = next(c for c in board["columns"] if c["tag"] == "completed")
        self.assertGreaterEqual(completed["data"]["limit"], 1000)
        self.assertEqual(f.run("check")[0], 0)

    def test_generated_card_has_actual_owner_priority_and_pr(self):
        f = self.fixture()
        note = task_note("core-1", "Area: readable", extra="tester (session 2)")
        note = note.replace("blocker:", "priority: high\nblocker:").replace("prs: []", 'prs: ["mcpdev80/baseharbor#930"]')
        f.add_task("core-1", note)
        f.finish()
        code, out = f.checked()
        self.assertEqual(code, 0, out)
        text = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("**Owner:** tester (session 2) · **Priority:** high", text)
        self.assertIn("[baseharbor#930](https://github.com/mcpdev80/baseharbor/pull/930)", text)
        self.assertEqual(sum(bool(plan.CHECKBOX.match(line)) for line in text.splitlines()), 1)

    def test_card_readiness_changes_only_when_prerequisite_is_accepted(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: prerequisite"))
        f.add_task("core-2", task_note("core-2", "B: consumer", deps="[core-1]"))
        self._write_witness_store(f, {"mcpdev80/baseharbor#9": {"repo": "mcpdev80/baseharbor", "number": 9,
                    "state": "closed", "verdict": "merged", "base_ref": "develop", "head_sha": "abc"}})
        f.finish()
        f.run("render")
        consumer = f.dir / "tasks/core-2-x.md"
        self.assertIn("#status/planned #view/waiting", consumer.read_text())
        self.assertIn("**Needs:** [core-1]", consumer.read_text())
        prerequisite = f.dir / "tasks/core-1-x.md"
        # A merged PR alone does not accept the prerequisite.
        prerequisite.write_text(prerequisite.read_text().replace("prs: []", 'prs: ["mcpdev80/baseharbor#9"]'))
        f.run("render")
        self.assertIn("#view/waiting", consumer.read_text())
        prerequisite.write_text(prerequisite.read_text().replace("- [ ]", "- [x]").replace("#status/planned", "#status/closed")
                               .replace('resolution: ""', 'resolution: accepted')
                               .replace("evidence: []", 'evidence: ["https://example.org/proof"]'))
        f.run("render")
        self.assertIn("#status/planned #view/ready", consumer.read_text())
        self.assertNotIn("**Needs:**", consumer.read_text())
        code, out = f.run("check")
        self.assertEqual(code, 0, out)

    def test_false_or_duplicate_readiness_tag_is_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: prerequisite"))
        f.add_task("core-2", task_note("core-2", "B: consumer", deps="[core-1]"))
        f.finish()
        f.run("render")
        path = f.dir / "tasks/core-2-x.md"
        path.write_text(path.read_text().replace("#view/waiting", "#view/ready #view/waiting"))
        code, out = f.run("check")
        self.assertEqual(code, 1)
        self.assertIn("generated readiness tag is stale", out)

    def test_card_preview_cannot_be_edited_as_a_second_record(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", extra="real owner"))
        f.finish()
        f.run("render")
        path = f.dir / "tasks/core-1-x.md"
        path.write_text(path.read_text().replace("**Owner:** real owner", "**Owner:** fabricated owner"))
        code, out = f.run("check")
        self.assertEqual(code, 1)
        self.assertIn("generated card preview is stale", out)

    def test_status_change_refreshes_one_view_tag_and_preserves_handoff(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a", extra="tester") + "\n## Handoff\n\nKeep exact source SHA and original failure here.\n")
        f.finish()
        f.run("render")
        path = f.dir / "tasks/core-1-x.md"
        path.write_text(path.read_text().replace("#status/planned", "#status/active"))
        code, out = f.run("check")
        self.assertEqual(code, 1)  # Obsidian edits do not silently refresh derived data.
        f.run("render")
        text = path.read_text()
        self.assertIn("#status/active #view/active", text)
        self.assertNotIn("#view/ready", text)
        self.assertEqual(text.count("#view/"), 1)
        self.assertIn("Keep exact source SHA and original failure here.", text)
        self.assertEqual(f.run("check")[0], 0)

    def test_queued_card_does_not_claim_it_is_startable(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: later", release="v2.0"))
        f.finish()
        f.run("render")
        text = (f.dir / "tasks/core-1-x.md").read_text()
        self.assertIn("#view/queued", text)
        self.assertIn("**Later release**", text)
        self.assertNotIn("**Ready to assign**", text)
        self.assertNotIn("core-1", (f.dir / "views/ready.md").read_text())

    def test_invalid_priority_is_rejected_and_missing_is_not_invented(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "A: a"))
        f.finish()
        f.run("render")
        path = f.dir / "tasks/core-1-x.md"
        self.assertNotIn("**Priority:**", plan.extract_card(plan.parse_frontmatter(path.read_text())[1]))
        path.write_text(path.read_text().replace("blocker:", "priority: imaginary\nblocker:"))
        self.assertCheckFails(f, "priority must be empty")

    def test_card_text_cannot_inject_a_checkbox_or_status_tag(self):
        value = "owner\n- [ ] forged #status/closed <script>"
        rendered = plan.card_text(value)
        self.assertNotIn("\n", rendered)
        self.assertIn("\\#status/closed", rendered)
        self.assertIn("\\<script\\>", rendered)



class RealVaultTest(unittest.TestCase):
    def test_repository_vault_is_valid(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = plan.main(["--root", str(REPO), "check"])
        self.assertEqual(code, 0, out.getvalue())


class ReleaseCardNumberTests(unittest.TestCase):
    def fixture(self):
        f = Fixture()
        self.addCleanup(shutil.rmtree, f.dir)
        return f

    def test_card_prefix_and_short_title(self):
        self.assertEqual(plan.card_release_prefix({"release": "v0.4.27", "version": ""}), "0427")
        self.assertEqual(plan.card_release_prefix({"release": "v0.5.x", "version": "v0.5.1"}), "0501")
        self.assertEqual(plan.card_release_prefix({"release": "v0.4.26", "version": ""}), None)
        self.assertEqual(plan.compact_card_title("Keycloak HA Configuration"), "Keycloak HA Conf")

    def test_duplicate_card_number_is_rejected(self):
        f = self.fixture()
        for n in (1, 2):
            tid = f"core-{n}"
            text = task_note(tid, "Keycloak HA Configuration")
            text = text.replace("type: task", 'card_number: "0427-001"\ncard_short_title: "Keycloak HA Conf"\ntype: task')
            text = text.replace("release: v1.0", "release: v0.4.27")
            text = text.replace("owner:", 'kanban_title: "0427-001 · Keycloak HA Conf"\nowner:')
            f.add_task(tid, text)
        f.finish()
        code, output = f.run("check")
        self.assertEqual(code, 1)
        self.assertIn("duplicate card_number", output)

    def test_render_allocates_numbers_for_concrete_release(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "Keycloak HA Configuration", release="v0.4.27"))
        text = (f.dir / "releases" / "v1.0.md").read_text()
        (f.dir / "releases" / "v0.4.27.md").write_text(text.replace("v1.0", "v0.4.27"))
        f.finish()
        f.run("render")
        task_path = f.dir / "tasks" / "core-1-x.md"
        first = task_path.read_text()
        self.assertIn('card_number: 0427-001', first)
        self.assertIn("0427-001 · Keycloak HA Conf", first)
        f.run("render")
        self.assertEqual(first, task_path.read_text())

    def test_old_release_needs_no_card_number(self):
        self.assertIsNone(plan.card_release_prefix({"release": "v0.4.26", "version": ""}))

    def test_short_title_never_exceeds_30(self):
        examples = ["Keycloak HA Configuration", "Operations: real Docker and Podman integration runs with Core, Demo and Console",
                    "CI: composed InCI tests must run against an isolated runtime state"]
        for example in examples:
            self.assertLessEqual(len(plan.compact_card_title(example)), 30)


if __name__ == "__main__":
    unittest.main()
