#!/usr/bin/env python3
"""Step 2 of the rule map (DESIGN.md section 12): nodes and edges from the classified fields.

usage: extract.py <records.json> <map dir> [<mod Python dir>]

Reads <map dir>/fields.tsv (fields.py) and records.json (records.py). Record types whose fields are all excluded (art,
sound, interface, text) give no nodes.
- A node per record: its name, record type, the files it comes from, and its attributes: every field classed
  attribute, python or unset with a value other than the schema's default (null, 0, false, empty), as JSON.
- What names no record in the map (numbers, names of art records, names of records that do not exist) is kept with the
  attributes, whatever the field's class.
- An edge per record name found in the value of a field classed edge, python or unset: source record, field (the edge
  type is the field, read by the member and readers fields.tsv gives for it), target record, the target's record type,
  and the rest of the value entry (the numbers or flags beside the name, as JSON; a second name in the same entry, such
  as a tech override, is kept there).
- With the mod's Python dir: an edge per requirement set in zCivics.py's constructor (addBuildingPre, addUnitPre,
  addCivicPre, addLockCivic), field 'python:zCivics.<call>', read by zCivics.cannotConstructBuilding, cannotTrainUnit and
  cannotDoCivic (RoMGameUtils.py calls them).
An entry whose side values are all changes or modifiers of zero names a record but changes nothing: it is kept with
the node's attributes, not as an edge. Fields classed AI only give edges and attributes like the others (fields.tsv
says which they are).
Fields classed excluded, display only, identity, not read by the DLL, not a member or unread give no edges and no
attributes: they have no effect on play, or none the code shows.
writes <map dir>/nodes.tsv and <map dir>/edges.tsv
"""
import collections, csv, json, os, re, sys

csv.field_size_limit(10 ** 9)
REC, MAP = sys.argv[1:3]
PYDIR = sys.argv[3] if len(sys.argv) > 3 else None
R = json.load(open(REC))
FIELDS = {}
for r in csv.DictReader(open(os.path.join(MAP, 'fields.tsv')), delimiter='\t'):
    FIELDS[(r['record_type'], r['field'])] = r
APPLIED = ('edge', 'attribute', 'python', 'unset', 'AI only')

def records(kind):
    X = R[kind]
    return list(X.values()) if isinstance(X, dict) else X

NAME = {}
for kind in R:
    if all(FIELDS.get((kind, f), {}).get('class') in ('excluded', None) for f in (records(kind)[0] if records(kind) else {}) if not f.startswith('_')):
        continue
    for r in records(kind):
        for k in ('Type', 'DefineName', 'Tag'):
            if isinstance(r, dict) and isinstance(r.get(k), str): NAME.setdefault(r[k], kind)


def default(v):
    return v in (None, '', [], {}, 0, False, '0', 'NONE', 0.0, '0.0') or (isinstance(v, list) and all(default(x) for x in v)) \
        or (isinstance(v, dict) and all(default(x) for x in v.values()))


CHANGE_KEY = re.compile(r'Change|Modifier|Mod$|Mod[A-Z]|Yield|Commerce|Happiness|Health')


def no_effect(rest):
    """An entry whose values are all changes or modifiers of zero (ReligionChanges {iReligionChange: 0}): it names a
    record but changes nothing. A zero that is a value in its own right (a threshold of 0) is kept."""
    if not isinstance(rest, dict) or not rest: return False
    for k, x in rest.items():
        if not CHANGE_KEY.search(k): return False
        if not (x in (0, 0.0) and not isinstance(x, bool) or isinstance(x, list) and all(y == 0 for y in x)): return False
    return True


def entries(v):
    """The entries of a field value: a list's items, or the value itself. Two wrappings are opened, as the DLL's list
    readers walk every child of the field's tag whatever its own tag is (CvXMLLoadUtility::SetVariableListTagPair):
    a list holding lists of entries (ImprovementInfo BonusTypeStructs, HandicapInfo FreeTechs and AIFreeTechs), and a
    dict whose values are lists of entries, one per child tag (PROMOTION_ANTIBIOLOGICAL UnitCombats holds UnitCombat
    and UnitCombatMod children; the DLL reads both kinds into UnitCombats)."""
    if isinstance(v, dict) and v and all(isinstance(x, list) and all(isinstance(y, dict) for y in x) for x in v.values()):
        v = [y for x in v.values() for y in x]
    if isinstance(v, list):
        out = []
        for x in v:
            if isinstance(x, list) and x and all(isinstance(y, dict) for y in x): out += [y for y in x if not default(y)]
            elif not default(x): out.append(x)
        return out
    return [] if default(v) else [v]


def names_in(e):
    """Record names in one entry, in order, and the rest of the entry."""
    if isinstance(e, str): return ([e] if e in NAME else []), None
    if isinstance(e, list):
        ns = [x for x in e if isinstance(x, str) and x in NAME]
        rest = [x for x in e if not (isinstance(x, str) and x in NAME)]
        return ns, (rest or None)
    if isinstance(e, dict):
        ns, rest = [], {}
        for k, x in e.items():
            if isinstance(x, str) and x in NAME: ns.append(x)
            elif isinstance(k, str) and k in NAME and not default(x): ns.append(k); rest[k] = x
            elif not default(x) or isinstance(x, (int, float)) and not isinstance(x, bool): rest[k] = x
            # nested names (a list of names inside the entry) become further targets
            if isinstance(x, list):
                for y in x:
                    if isinstance(y, str) and y in NAME and y not in ns: ns.append(y)
        return ns, (rest or None)
    return [], None


nodes, edges = [], []
for kind in sorted(R):
    for r in records(kind):
        if not isinstance(r, dict): continue
        me = next((r[k] for k in ('Type', 'DefineName', 'Tag') if isinstance(r.get(k), str)), None)
        if me is None or NAME.get(me) != kind: continue
        attrs = {}
        for f, v in r.items():
            if f.startswith('_'): continue
            row = FIELDS.get((kind, f))
            if row is None or row['class'] not in APPLIED: continue
            es, unnamed = entries(v), []
            for e in es:
                ns, rest = names_in(e)
                if not ns: unnamed.append(e); continue
                tgt, others = ns[0], ns[1:]
                val = rest if not others else {'value': rest, 'also': others}
                if no_effect(rest) and not others:
                    attrs.setdefault(f, []).append(e); continue
                edges.append([me, kind, f, tgt, NAME[tgt], json.dumps(val, sort_keys=True, separators=(',', ':')) if val is not None else ''])
            # what names no record in the map is kept as an attribute, so nothing applied is lost: a whole value that
            # names none (numbers, or names of records outside the map such as art or a missing building), or the
            # entries of a list that name none
            if es and len(unnamed) == len(es): attrs[f] = v
            elif unnamed: attrs.setdefault(f, []).extend(unnamed)
        # the record's index among its type as the game loaded them (the type's enum value: eras are compared by it)
        if isinstance(r.get('_index'), int): attrs['_index'] = r['_index']
        nodes.append([me, kind, ' '.join(r.get('_sources', [])), json.dumps(attrs, sort_keys=True, separators=(',', ':'))])

if PYDIR:
    import re
    src = open(os.path.join(PYDIR, 'zCivics.py'), encoding='latin-1').read()
    body = src[src.index('def __init__'):src.index('Change Nothing Below Here')]
    for m in re.finditer(r'^\s*self\.(addBuildingPre|addUnitPre|addCivicPre|addLockCivic)\(\s*"(\w+)"\s*,\s*("?\w+"?)\s*\)', body, re.M):
        a, b = m.group(2), m.group(3).strip('"')
        if m.group(1) == 'addLockCivic':
            edges.append([a, NAME.get(a, ''), 'python:zCivics.addLockCivic', a, NAME.get(a, ''), json.dumps(b)])
        else:
            edges.append([a, NAME.get(a, ''), f'python:zCivics.{m.group(1)}', b, NAME.get(b, ''), ''])

with open(os.path.join(MAP, 'nodes.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['node', 'record_type', 'sources', 'attributes'])
    w.writerows(nodes)
with open(os.path.join(MAP, 'edges.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['source', 'source_type', 'field', 'target', 'target_type', 'value'])
    w.writerows(edges)
print(f'{len(nodes)} nodes of {len(set(n[1] for n in nodes))} record types; {len(edges)} edges of {len(set((e[1], e[2]) for e in edges))} fields')
