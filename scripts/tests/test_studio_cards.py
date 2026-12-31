"""Mixed Open v1 / historic BaseHarbor planning migration regressions."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import apply_public_progress
import plan
import release_cycles
import studio_cards


def note(dependencies=()):
    fields = {
        'schema_version':'1.0','id':'core-2','card_number':'0428-002','project':'baseharbor',
        'card_short_title':'Keep original dependency', 'type':'task','areas':[], 'iteration':None,
        'card_kind':'product','release':'v0.4.28','owner':None,'kanban_status':'planned',
        'kanban_lane':'waiting','priority':'normal','depends_on':list(dependencies),
        'repos':[{'provider':'git','instance_id':'github.com','repository_id':'mcpdev80/baseharbor'}],
        'prs':[], 'sources':[{'id':'SRC-001','kind':'forge','ref':'mcpdev80/baseharbor#2'},
                             {'id':'SRC-002','kind':'document','ref':'https://example.invalid/evidence'}],
        'blocker':None,'wait_reason':'Waiting for actual prerequisite evidence.', 'resolution':None,
        'evidence':[{'id':'E-001','kind':'observation','source_id':'SRC-002','observed_at':None,
                     'outcome':'unknown','verification':'reported','criterion_ids':[],
                     'detail':'Historical reference only.'}], 'merge_heads':[],
        'acceptance_results':{'AC-001':{'status':'pending','evidence_ids':[],'mandatory':True}},
        'verification':{'ci_status':'pending','review_status':'pending','test_status':'pending'},
        'created_at':None,'updated_at':None,
        'extensions':{'legacy.baseharbor':{'id':'core-2','type':'task','kanban_status':'planned','release':'v0.4.28'}}}
    body = '# 0428-002 — Keep original dependency\n\n**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.28 · **Iteration:** Unassigned\n\n## Goal\n\nA genuine goal.\n\n## Requirements and scope\n\n**Original title:** Original full title\n\n## Dependencies\n\nExisting dependency.\n\n## Acceptance criteria\n\n- [ ] AC-001 — Actual criterion.\n\n## Tests and verification\n\nNo test yet.\n\n## Implementation and evidence\n\nHistorical reference.\n\n## Human decisions and notes\n\nNone recorded.\n\n## AI observations and handoff\n\nNone recorded.\n\n## System events\n\nNone recorded.\n'
    return body+studio_cards.MARKER+'\n'.join(k+': '+json.dumps(v,ensure_ascii=False) for k,v in fields.items())+'\n-->\n'


class StudioCardsTests(unittest.TestCase):
    def test_mixed_reader_preserves_historical_acceptance_and_v1_prerequisites(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'tasks').mkdir()
            historical=root/'tasks/core-1-x.md'
            historical.write_text('---\nid: core-1\ntype: task\nrelease: v0.4.28\nparent: ""\nowner: ""\nkanban_status: closed\nkanban_lane: closed\ndepends_on: []\nrepos: [mcpdev80/baseharbor]\nprs: []\nsources: ["mcpdev80/baseharbor#1"]\nblocker: ""\nresolution: accepted\nevidence: [https://example.invalid/historical-proof]\n---\n\n- [x] core-1 · Historical #task #release/v0-4-28 #status/closed\n\n## Goal\n\nAlready accepted.\n')
            v1=root/'tasks/core-2-x.md'; v1.write_text(note(('core-1',)))
            before=historical.read_bytes(),v1.read_bytes()
            v=plan.Vault(root).load()
            self.assertFalse(v.errors); self.assertTrue(v.accepted('core-1')); self.assertFalse(v.accepted('core-2'))
            self.assertEqual(v.tasks['core-2']['depends_on'],['core-1'])
            self.assertEqual(v.tasks['core-2']['title'],'Original full title')
            self.assertEqual(v.tasks['core-2']['evidence'],['https://example.invalid/evidence'])
            self.assertEqual(v.tasks['core-2']['studio']['evidence'][0]['verification'],'reported')
            self.assertEqual(before,(historical.read_bytes(),v1.read_bytes()))

    def test_legacy_writers_never_modify_v1(self):
        raw=note(('core-1',))
        with self.assertRaisesRegex(ValueError,'Studio v1'):
            apply_public_progress.update_note(raw,{'kanban_status':'closed'})
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'card.md';p.write_text(raw)
            release_cycles.set_dependencies(p,['core-1'])
            self.assertEqual(p.read_text(),raw)
            with self.assertRaisesRegex(ValueError,'Studio v1'):
                release_cycles.set_dependencies(p,['core-99'])
            self.assertEqual(p.read_text(),raw)

    def test_malformed_v1_fails_closed(self):
        full=note()
        for malformed in (full.replace('schema_version: "1.0"','schema_version: "2.0"'),
                          full.replace('kanban_lane: "waiting"','kanban_lane: "active"'),
                          full.replace('resolution: null','resolution: "completed"'),
                          full.replace('iteration: null','iteration: NaN'),
                          full.replace('project: "baseharbor"','project: "baseharbor"\nproject: "baseharbor"')):
            with self.assertRaises(ValueError):
                studio_cards.parse(malformed)

if __name__=='__main__': unittest.main()
