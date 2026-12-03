"""Public progress publication uses the existing planning renderer and witness."""
import json
import subprocess
import unittest

import test_plan
import apply_public_progress
from test_plan import plan, task_note


class PublicProgressTests(unittest.TestCase):
    def fixture(self):
        return test_plan.PlanTests.fixture(self)

    def commit(self, f):
        subprocess.run(["git", "-C", f.dir, "init", "-b", "main"], check=True, capture_output=True)
        subprocess.run(["git", "-C", f.dir, "add", "-A"], check=True, capture_output=True)
        subprocess.run(["git", "-C", f.dir, "-c", "user.name=Acceptance",
                        "-c", "user.email=acceptance@example.invalid",
                        "commit", "-m", "Published Planning"], check=True, capture_output=True)
        return plan.Vault(f.dir).git("rev-parse", "HEAD").strip()

    def test_published_active_state_needs_no_runtime_owner(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "Public product change"))
        f.finish()
        self.assertEqual(f.checked()[0], 0)
        base = self.commit(f)
        self.assertEqual(apply_public_progress.apply(f.dir, [{"id":"core-1","status":"In Progress"}], base), 1)
        card = plan.Vault(f.dir).load().tasks["core-1"]
        self.assertEqual((card["status"], card["owner"]), ("active", ""))
        self.assertNotIn("**Owner:**", card["path"].read_text())

    def test_private_fields_and_missing_merge_are_rejected(self):
        f = self.fixture()
        f.add_task("core-1", task_note("core-1", "Public product change"))
        f.finish()
        self.assertEqual(f.checked()[0], 0)
        base = self.commit(f)
        path = f.dir / "tasks/core-1-x.md"
        before = path.read_bytes()
        with self.assertRaisesRegex(ValueError, "Only public ID and status"):
            apply_public_progress.apply(f.dir, [{"id":"core-1","status":"In Progress","worker":"private"}], base)
        with self.assertRaisesRegex(ValueError, "public Review"):
            apply_public_progress.apply(f.dir, [{"id":"core-1","status":"Done"}], base)
        self.assertEqual(path.read_bytes(), before)

    def test_published_blocker_comes_from_the_canonical_product_followup(self):
        f = self.fixture()
        legacy = f.dir / "releases/v1.0.md"
        r28 = f.dir / "releases/v0.4.28.md"
        r28.write_text(legacy.read_text().replace("v1.0", "v0.4.28").replace("order: 1", "order: 3"))
        note = task_note("core-1", "Public product change", release="v0.4.28")
        note = note.replace('blocker: ""', 'blocker: ""\nblocked_by: ["core-2"]')
        f.add_task("core-1", note)
        f.add_task("core-2", task_note("core-2", "Public prerequisite"))
        f.finish()
        self.assertEqual(f.checked()[0], 0)
        base = self.commit(f)
        with self.assertRaisesRegex(ValueError, "open product follow-up"):
            apply_public_progress.apply(f.dir, [{"id": "core-2", "status": "Blocked"}], base)
        self.assertEqual(apply_public_progress.apply(f.dir, [{"id": "core-1", "status": "Blocked"}], base), 1)
        card = plan.Vault(f.dir).load().tasks["core-1"]
        self.assertEqual(card["blocker"], "Open product follow-up: core-2")
        with self.assertRaisesRegex(ValueError, "public blocker still applies"):
            apply_public_progress.apply(f.dir, [{"id": "core-1", "status": "Planned"}], base)

    def test_exact_merge_witness_is_required_for_done(self):
        f = self.fixture()
        legacy = f.dir / "releases/v1.0.md"
        r28 = f.dir / "releases/v0.4.28.md"
        r28.write_text(legacy.read_text().replace("v1.0", "v0.4.28").replace("order: 1", "order: 3"))
        head = "b" * 40
        note = task_note("core-1", "Public product change", status="review", release="v0.4.28", extra="human")
        note = note.replace("prs: []", f'prs: ["mcpdev80/baseharbor#42"]\nmerge_heads: ["mcpdev80/baseharbor#42@{head}"]')
        f.add_task("core-1", note)
        f.finish()
        self.assertEqual(f.checked()[0], 0)
        base = self.commit(f)
        witness = f.dir / "migration/witness/records.json"
        witness.parent.mkdir()
        record = {"repo":"mcpdev80/baseharbor","number":42,"state":"closed","verdict":"merged",
                  "merge_commit":"a"*40,"merged_at":"2026-12-03T11:00:00Z","head_sha":"c"*40}
        witness.write_text(json.dumps({"records":{"mcpdev80/baseharbor#42":record}}))
        with self.assertRaisesRegex(ValueError, "no matching merge witness"):
            apply_public_progress.apply(f.dir, [{"id":"core-1","status":"Done"}], base)
        record["head_sha"] = head
        witness.write_text(json.dumps({"records":{"mcpdev80/baseharbor#42":record}}))
        self.assertEqual(apply_public_progress.apply(f.dir, [{"id":"core-1","status":"Done"}], base), 1)
        card = plan.Vault(f.dir).load().tasks["core-1"]
        self.assertEqual((card["status"],card["resolution"]), ("closed","accepted"))
        self.assertEqual(card["evidence"], ["https://github.com/mcpdev80/baseharbor/pull/42"])
