"""Read/validate the Human-First v1 cards beside unchanged BaseHarbor history.

This adapts v1's published data to the existing Plan model, not to the old
frontmatter file format. It never writes historical metadata, never infers
acceptance, and does not execute content in a card. Studio is the v1 writer.
"""
import json
import re

MARKER = '\n---\n\n<!-- kanban-metadata\n'
ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$')
PAIRS = {'planned': {'backlog','queued','waiting','ready'}, 'active': {'active'},
         'review': {'review'}, 'blocked': {'blocked'}, 'closed': {'closed'}}


def is_studio(text):
    return text.startswith('# ') and MARKER in text


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate Studio metadata key {key!r}')
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError(f"non-JSON constant {value!r}")


def parse(text):
    if len(text.encode('utf-8')) > 1024*1024 or text.count(MARKER) != 1 or not text.endswith('\n-->\n'):
        raise ValueError('invalid Studio v1 footer boundary')
    body, raw = text.split(MARKER)
    values = {}
    for line in raw[:-5].splitlines():
        if not line:
            continue
        key, sep, value = line.partition(': ')
        if not sep or not re.fullmatch(r'[a-z][a-z0-9_]*', key) or key in values:
            raise ValueError('invalid or duplicate Studio metadata key')
        values[key] = json.loads(value, object_pairs_hook=_unique, parse_constant=_invalid_constant)
    if values.get('schema_version') != '1.0' or values.get('project') != 'baseharbor':
        raise ValueError('unsupported Studio card version or project')
    for key in ('id','card_number'):
        if not isinstance(values.get(key),str) or not ID.fullmatch(values[key]):
            raise ValueError(f'invalid Studio {key}')
    title = values.get('card_short_title')
    if not isinstance(title,str) or not 1<=len(title)<=30 or title.strip()!=title or body.splitlines()[0]!=f"# {values['card_number']} — {title}":
        raise ValueError('invalid Studio heading or short title')
    status,lane=values.get('kanban_status'),values.get('kanban_lane')
    if lane not in PAIRS.get(status,set()):
        raise ValueError('invalid Studio status/lane pair')
    deps=values.get('depends_on')
    if not isinstance(deps,list) or any(not isinstance(d,str) or not ID.fullmatch(d) for d in deps) or len(set(deps))!=len(deps):
        raise ValueError('invalid Studio dependencies')
    if (values.get('release') is None)!=(lane=='backlog'):
        raise ValueError('invalid Studio release/lane')
    res=values.get('resolution')
    if (status=='closed' and res not in ('completed','cancelled','superseded')) or (status!='closed' and res is not None):
        raise ValueError('invalid Studio resolution')
    if lane in ('waiting','queued') and not values.get('wait_reason'):
        raise ValueError('Studio waiting/queued needs a reason')
    if status=='blocked' and not values.get('blocker'):
        raise ValueError('Studio blocked card needs a reason')
    return values, body


def legacy_projection(values, body):
    """Use v1 canonical fields for progress; retain unmapped published fields.

    This is a read projection only. Reported evidence remains a link, never a
    trusted test or merge proof. The legacy migration data is not a second
    source of lifecycle state.
    """
    old = values.get('extensions',{}).get('legacy.baseharbor',{})
    if not isinstance(old,dict):
        raise ValueError('invalid BaseHarbor migration metadata')
    meta=dict(old)
    status,lane=values['kanban_status'],values['kanban_lane']
    if lane=='backlog': state='backlog'
    elif status=='planned': state='wait' if old.get('kanban_status')=='wait' and lane=='waiting' else 'planned'
    else: state=status
    legacy_release=values.get('release') or (old.get('release') if old.get('release') in ('backlog','triage') else 'backlog')
    resolution={'completed':'accepted','cancelled':'dropped','superseded':'superseded'}.get(values.get('resolution'),'')
    priority=values.get('priority')
    # Normal is the explicit neutral v1 default; old views preserve unset as
    # unset until a real change chooses a priority other than that default.
    if not old.get('priority') and priority=='normal': priority=''
    legacy_type=old.get('type') or {'gate':'acceptance','release':'maintenance','test':'review'}.get(values.get('type'),values.get('type')) or 'task'
    repos=[r['repository_id'] for r in values.get('repos',[])]
    prs=[p['repository']['repository_id']+'#'+p['id'] for p in values.get('prs',[])]
    sources=[r['ref'] for r in values.get('sources',[]) if re.fullmatch(r'mcpdev80/[a-z0-9-]+#\d+',r['ref'])]
    all_sources={r['id']:r for r in values.get('sources',[])}
    evidence=[]
    for e in values.get('evidence',[]):
        source=all_sources.get(e['source_id'],{})
        ref=source.get('uri') or source.get('ref','')
        if ref.startswith('https://') and ref not in evidence: evidence.append(ref)
    meta.update(id=values['id'],card_number=values['card_number'],card_short_title=values['card_short_title'],
                type=legacy_type,release=legacy_release,version=values.get('version') or '',parent=values.get('parent') or '',
                owner=values.get('owner') or '',priority=priority,kanban_status=state,
                kanban_lane='wait' if state=='wait' else ('planned' if lane=='waiting' else lane),
                depends_on=values['depends_on'],repos=repos,prs=prs,sources=sources,areas=values.get('areas',[]),
                blocker=values.get('blocker') or '',wait_reason=(values.get('wait_reason') or '') if state=='wait' else '',
                resolution=resolution,evidence=evidence,early='true' if values.get('early') else 'false',
                superseded_by=values.get('superseded_by') or '',kanban_title=values['card_number']+' · '+values['card_short_title'])
    # Legacy historical merge witnesses are not promoted into completed v1
    # facts. The old acceptance verifier continues to require matching proof.
    if values.get('merge_heads'):
        meta['merge_heads'] = [p['repository']['repository_id']+'#'+p['id']+'@'+p['head_revision']
                                for p in values.get('prs',[]) if p.get('head_revision') and any(
                                    h['repository']['repository_id']==p['repository']['repository_id'] and h.get('revision')==p.get('merge_revision')
                                    for h in values['merge_heads'])]
    m=re.search(r'^\*\*Original title:\*\* (.+)$',body,re.M)
    full_title=m[1] if m else values['card_short_title']
    return meta,full_title
