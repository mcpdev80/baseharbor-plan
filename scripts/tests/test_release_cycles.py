"""Recurring release operations cannot disappear from the planning graph."""
import pathlib
import shutil
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import plan
import release_cycles as cycles
from test_plan import Fixture, REPO, task_note as original_task_note


def task_note(*args, **kwargs):
    return original_task_note(*args, **kwargs).replace("v1.0", "v1.0.0").replace("v1-0", "v1-0-0")


class ReleaseCycleTests(unittest.TestCase):
    def test_ci_bootstrap_exception_is_limited_to_authorized_tasks(self):
        allowed = {'id': 't-20261029-r27-ci-approval-pin', 'release': 'v0.4.27'}
        self.assertTrue(cycles.ci_bootstrap_exception(allowed))
        self.assertFalse(cycles.ci_bootstrap_exception({**allowed, 'release': 'v0.4.28'}))
        self.assertFalse(cycles.ci_bootstrap_exception({**allowed, 'id': 't-20261018-r27-profile-contract'}))
        hotfix = {'id': 't-20261216-hotfix-ci-integration-efficiency', 'release': 'v0.4.28.1'}
        self.assertTrue(cycles.ci_bootstrap_exception(hotfix))
        self.assertFalse(cycles.ci_bootstrap_exception({**hotfix, 'release': 'v0.4.29'}))
        self.assertFalse(cycles.ci_bootstrap_exception({**hotfix, 'id': 't-20261215-bughunt-0428-fresh-host-auth-deadend'}))

    def test_parallel_intake_is_limited_to_authorized_releases(self):
        for version in ('v0.4.28', 'v0.4.29', 'v0.4.30', 'v0.4.31'):
            with self.subTest(version=version):
                self.assertEqual(cycles.parallel_intake({'release': version}, version),
                                 version in ('v0.4.28', 'v0.4.29', 'v0.4.30'))

    def test_r29_sync_preserves_explicit_edges_and_prepare_still_waits(self):
        f = self.fixture()
        previous = f.dir / 'releases/v1.0.0.md'
        previous.rename(f.dir / 'releases/v0.4.29.md')
        release = f.dir / 'releases/v0.4.29.md'
        release.write_text(release.read_text().replace('v1.0.0', 'v0.4.29'))
        updates = cycles.stage_id('v0.4.29', 'updates')
        f.add_task('core-1', task_note('core-1', 'A: independent', release='v0.4.29'))
        f.add_task('core-2', task_note('core-2', 'B: technical prerequisite',
                                      release='v0.4.29').replace('depends_on: []', f'depends_on: [{updates}]'))
        f.finish()
        for _ in range(2):
            cycles.sync(f.dir)
            vault = plan.Vault(f.dir).load()
            self.assertEqual([], cycles.problems(vault))
            self.assertNotIn(updates, vault.tasks['core-1']['depends_on'])
            self.assertIn(updates, vault.tasks['core-2']['depends_on'])
            self.assertIn(updates, vault.tasks[cycles.stage_id('v0.4.29', 'prepare')]['depends_on'])

    def test_r30_sync_preserves_explicit_edges_and_prepare_still_waits(self):
        f = self.fixture()
        previous = f.dir / 'releases/v1.0.0.md'
        previous.rename(f.dir / 'releases/v0.4.30.md')
        release = f.dir / 'releases/v0.4.30.md'
        release.write_text(release.read_text().replace('v1.0.0', 'v0.4.30'))
        updates = cycles.stage_id('v0.4.30', 'updates')
        f.add_task('core-1', task_note('core-1', 'A: independent', release='v0.4.30'))
        f.add_task('core-2', task_note('core-2', 'B: technical prerequisite',
                                      release='v0.4.30').replace('depends_on: []', f'depends_on: [{updates}]'))
        f.finish()
        for _ in range(2):
            cycles.sync(f.dir)
            vault = plan.Vault(f.dir).load()
            self.assertEqual([], cycles.problems(vault))
            self.assertNotIn(updates, vault.tasks['core-1']['depends_on'])
            self.assertIn(updates, vault.tasks['core-2']['depends_on'])
            self.assertIn(updates, vault.tasks[cycles.stage_id('v0.4.30', 'prepare')]['depends_on'])

    def fixture(self):
        fixture = Fixture()
        self.addCleanup(shutil.rmtree, fixture.dir)
        for short, full in [('v1.0', 'v1.0.0'), ('v2.0', 'v2.0.0')]:
            old = fixture.dir / 'releases' / (short + '.md')
            new = fixture.dir / 'releases' / (full + '.md')
            new.write_text(old.read_text().replace(short, full))
            old.unlink()
        shutil.copy(REPO / 'RELEASE_WORKFLOW.md', fixture.dir / 'RELEASE_WORKFLOW.md')
        shutil.copytree(REPO / 'templates/release-cycle', fixture.dir / 'templates/release-cycle')
        return fixture

    def test_missing_release_stages_are_rejected_and_sync_fills_them(self):
        f = self.fixture().finish()
        vault = plan.Vault(f.dir).load()
        self.assertEqual(len(cycles.problems(vault)), 12)
        self.assertEqual(cycles.sync(f.dir), 2)
        code, output = f.checked()
        self.assertEqual(code, 0, output)
        self.assertEqual(len(plan.Vault(f.dir).load().tasks), 12)

    def test_scope_and_startup_dependencies_are_complete_and_acyclic(self):
        f = self.fixture()
        f.add_task('core-1', task_note('core-1', 'A: implementation'))
        f.finish()
        cycles.sync(f.dir)
        vault = plan.Vault(f.dir).load()
        self.assertIn(cycles.stage_id('v1.0.0', 'updates'), vault.tasks['core-1']['depends_on'])
        prepare = vault.tasks[cycles.stage_id('v1.0.0', 'prepare')]
        self.assertNotIn('core-1', prepare['depends_on'])
        self.assertIn(cycles.stage_id('v1.0.0', 'updates'), prepare['depends_on'])
        self.assertEqual(f.checked()[0], 0)
        f.add_task('core-2', task_note('core-2', 'B: added scope'))
        errors = cycles.problems(plan.Vault(f.dir).load())
        self.assertTrue(any('intake prerequisite missing' in msg for _, msg in errors))
        cycles.sync(f.dir)
        self.assertEqual(cycles.problems(plan.Vault(f.dir).load()), [])

    def test_superseded_work_is_removed_from_prepare_without_losing_history(self):
        f = self.fixture()
        f.add_task('core-1', task_note('core-1', 'Retired implementation'))
        f.add_task('core-2', task_note('core-2', 'Current replacement'))
        f.finish()
        cycles.sync(f.dir)
        before = plan.Vault(f.dir).load()
        prepare_id = cycles.stage_id('v1.0.0', 'prepare')
        self.assertNotIn('core-1', before.tasks[prepare_id]['depends_on'])
        retired = before.tasks['core-1']['path']
        retired.write_text(retired.read_text().replace('- [ ]', '- [x]')
                           .replace('#status/planned', '#status/closed')
                           .replace('resolution: ""', 'resolution: superseded\nsuperseded_by: core-2')
                           .replace('evidence: []', 'evidence: ["https://example.org/history"]'))
        history = retired.read_text()
        cycles.sync(f.dir)
        current = plan.Vault(f.dir).load()
        self.assertNotIn('core-1', current.tasks[prepare_id]['depends_on'])
        self.assertNotIn('core-2', current.tasks[prepare_id]['depends_on'])
        self.assertEqual(history, retired.read_text())
        self.assertEqual(cycles.problems(current), [])
        cycles.sync(f.dir)
        self.assertNotIn('core-1', plan.Vault(f.dir).load().tasks[prepare_id]['depends_on'])

    def test_dropped_work_is_excluded_from_release_scope_without_losing_history(self):
        f = self.fixture()
        f.add_task('core-1', task_note('core-1', 'Dropped external work'))
        f.add_task('core-2', task_note('core-2', 'Active work'))
        f.finish()
        cycles.sync(f.dir)
        vault = plan.Vault(f.dir).load()
        retired = vault.tasks['core-1']['path']
        retired.write_text(retired.read_text().replace('- [ ]', '- [x]')
                           .replace('#status/planned', '#status/closed')
                           .replace('resolution: ""', 'resolution: dropped')
                           .replace('evidence: []', 'evidence: ["https://example.org/decision"]'))
        vault = plan.Vault(f.dir).load()
        scope = {t['id'] for t in cycles.scope_tasks(vault, 'v1.0.0', 'v1.0.0')}
        self.assertNotIn('core-1', scope)
        self.assertIn('core-2', scope)
        self.assertTrue(retired.exists())
        self.assertEqual(vault.tasks['core-1']['resolution'], 'dropped')

    def test_explicit_prepare_scope_requires_every_current_task_and_preserves_default(self):
        f = self.fixture()
        release = f.dir / 'releases/v1.0.0.md'
        release.write_text(release.read_text().replace('kind: release', 'kind: release\nprepare_requires_scope: all'))
        f.add_task('core-1', task_note('core-1', 'A: implementation'))
        f.add_task('core-2', task_note('core-2', 'B: implementation'))
        f.finish()
        for _ in range(2):
            cycles.sync(f.dir)
            vault = plan.Vault(f.dir).load()
            pid = cycles.stage_id('v1.0.0', 'prepare')
            self.assertEqual(set(vault.tasks[pid]['depends_on']),
                             {cycles.stage_id('v1.0.0', 'updates'), 'core-1', 'core-2'})
            self.assertEqual(vault.tasks[cycles.stage_id('v2.0.0', 'prepare')]['depends_on'],
                             [cycles.stage_id('v2.0.0', 'updates')])
            self.assertEqual(cycles.problems(vault), [])
        path = vault.tasks[pid]['path']
        cycles.set_dependencies(path, [cycles.stage_id('v1.0.0', 'updates'), 'core-1'])
        self.assertTrue(any('missing declared scope prerequisites' in msg
                            for _, msg in cycles.problems(plan.Vault(f.dir).load())))
        cycles.sync(f.dir)
        self.assertEqual(f.checked()[0], 0)

    def test_prepare_is_not_a_duplicate_feature_board(self):
        f = self.fixture()
        f.add_task('core-1', task_note('core-1', 'A: implementation'))
        f.finish()
        cycles.sync(f.dir)
        pid = cycles.stage_id('v1.0.0', 'prepare')
        prepare = plan.Vault(f.dir).load().tasks[pid]
        self.assertEqual(prepare['depends_on'], [cycles.stage_id('v1.0.0', 'updates')])
        # A stale manually added dependency is rejected, and sync removes it.
        cycles.set_dependencies(prepare['path'], prepare['depends_on'] + ['core-1'])
        self.assertTrue(any('obsolete feature dependencies' in msg
                            for _, msg in cycles.problems(plan.Vault(f.dir).load())))
        cycles.sync(f.dir)
        self.assertEqual(plan.Vault(f.dir).load().tasks[pid]['depends_on'],
                         [cycles.stage_id('v1.0.0', 'updates')])
        self.assertEqual(f.checked()[0], 0)

    def test_accepted_qualification_must_include_entire_release_scope(self):
        f = self.fixture()
        f.add_task('core-1', task_note('core-1', 'A: implementation'))
        f.finish()
        cycles.sync(f.dir)
        qid = cycles.stage_id('v1.0.0', 'qualify')
        path = plan.Vault(f.dir).load().tasks[qid]['path']
        path.write_text(path.read_text().replace('- [ ]', '- [x]')
                        .replace('#status/planned', '#status/closed')
                        .replace('resolution: ""', 'resolution: accepted')
                        .replace('evidence: []', 'evidence: ["https://example.org/proof"]'))
        errors = cycles.problems(plan.Vault(f.dir).load())
        self.assertTrue(any('unfinished release tasks' in msg for _, msg in errors))

    def test_series_only_materializes_explicit_versions(self):
        f = self.fixture().finish()
        release = f.dir / 'releases/v1.0.0.md'
        series = f.dir / 'releases/v1.x.md'
        series.write_text(release.read_text().replace('v1.0.0', 'v1.x').replace('kind: release', 'kind: series\ncycle_versions: [v1.0.0]'))
        release.unlink()
        planned = cycles.targets(plan.Vault(f.dir).load())
        self.assertEqual(planned['v1.0.0'], 'v1.x')
        self.assertNotIn('v1.x', planned)
        cycles.sync(f.dir)
        self.assertEqual(f.checked()[0], 0)

    def test_sync_is_idempotent_and_preserves_claims_and_handoffs(self):
        f = self.fixture().finish()
        cycles.sync(f.dir)
        path = f.dir / 'tasks' / (cycles.stage_id('v1.0.0', 'cleanup') + '.md')
        path.write_text(path.read_text().replace('owner: ""', 'owner: tester')
                        .replace('#status/planned', '#status/active') + '\nPreserve this real handoff.\n')
        f.run('render')
        before = {str(p): p.read_text() for p in f.dir.rglob('*.md')}
        cycles.sync(f.dir)
        f.run('render')
        self.assertEqual(before, {str(p): p.read_text() for p in f.dir.rglob('*.md')})
        self.assertIn('owner: tester', path.read_text())
        self.assertIn('Preserve this real handoff.', path.read_text())

    def test_duplicate_stage_and_missing_stage_fail(self):
        f = self.fixture().finish()
        cycles.sync(f.dir)
        tid = cycles.stage_id('v1.0.0', 'cleanup')
        path = f.dir / 'tasks' / (tid + '.md')
        other = f.dir / 'tasks/t-20261017-other.md'
        other.write_text(path.read_text().replace(tid, 't-20261017-other'))
        self.assertTrue(any('exactly one cleanup' in msg for _, msg in cycles.problems(plan.Vault(f.dir).load())))
        other.unlink()
        path.unlink()
        self.assertTrue(any('exactly one cleanup' in msg for _, msg in cycles.problems(plan.Vault(f.dir).load())))

    def test_current_release_bootstrap_does_not_rewrite_active_work(self):
        f = self.fixture()
        p = f.dir / 'releases/v1.0.0.md'
        (f.dir / 'releases/v0.4.26.md').write_text(p.read_text().replace('v1.0.0', 'v0.4.26'))
        p.unlink()
        note = task_note('core-1', 'A: ongoing', status='active', release='v0.4.26', extra='existing owner')
        f.add_task('core-1', note)
        f.finish()
        cycles.sync(f.dir)
        self.assertEqual((f.dir / 'tasks/core-1-x.md').read_text(), note)
        vault = plan.Vault(f.dir).load()
        current = [t for t in vault.tasks.values() if t['version'] == 'v0.4.26' and t['meta'].get('release_stage')]
        self.assertEqual({t['meta']['release_stage'] for t in current}, {'prepare', 'qualify', 'publish', 'verify'})
        self.assertEqual(vault.tasks[cycles.stage_id('v0.4.26', 'prepare')]['depends_on'], ['core-1'])
        cycles.sync(f.dir)
        self.assertFalse((f.dir / 'tasks' / (cycles.stage_id('v0.4.26', 'cleanup') + '.md')).exists())
        self.assertFalse((f.dir / 'tasks' / (cycles.stage_id('v0.4.26', 'updates') + '.md')).exists())
        prepare = f.dir / 'tasks' / (cycles.stage_id('v0.4.26', 'prepare') + '.md')
        cycles.set_dependencies(prepare, ['core-1', cycles.stage_id('v0.4.26', 'updates')])
        cycles.sync(f.dir)
        current = plan.Vault(f.dir).load()
        self.assertEqual(current.tasks[cycles.stage_id('v0.4.26', 'prepare')]['depends_on'], ['core-1'])
        self.assertEqual(f.checked()[0], 0)

    def test_accepted_release_stage_cannot_hide_unaccepted_scope(self):
        f = self.fixture().finish()
        cycles.sync(f.dir)
        tid = cycles.stage_id('v1.0.0', 'prepare')
        path = f.dir / 'tasks' / (tid + '.md')
        path.write_text(path.read_text().replace('- [ ]', '- [x]').replace('#status/planned', '#status/closed')
                        .replace('resolution: ""', 'resolution: accepted')
                        .replace('evidence: []', 'evidence: ["https://example.org/proof"]'))
        errors = cycles.problems(plan.Vault(f.dir).load())
        self.assertTrue(any('reopen and requalify' in msg for _, msg in errors))

    def test_required_policy_and_templates_exist(self):
        self.assertTrue((REPO / 'RELEASE_WORKFLOW.md').exists())
        for stage, _ in cycles.STAGES:
            self.assertTrue((REPO / 'templates/release-cycle' / (stage + '.md')).exists())


if __name__ == '__main__':
    unittest.main()
