#!/usr/bin/env python3
"""The records the game loads: the mod's XML over the base-game XML, read by xmlread.py.

The game resolves an XML file the mod does not ship from the base game's Assets/XML (CvXMLLoadUtility looks in the mod,
then in Beyond the Sword, then in the original game). The harness's base layer is <harness work>/btsxml, which
mkroot.sh links as BTS/Assets/XML: the game's own files where toolchain/harness/overlay_game_xml.py had copies, files
from toolchain/harness/gen_bts_xml.py otherwise. This script lays the mod's Assets/XML over that layer, file by file
(a file the mod ships replaces the base file of the same path, as in the game), links the rest of the mod's Assets (Modules, res) beside it, and
runs research/ai-warfare/tools/xmlread.py on the result.

usage: records.py <mod Assets dir> <base XML dir> <work dir> <out dir>
After xmlread.py, fields it does not read or merge as the DLL does are read again (see below) and written over its values
in records.json, each listed in <out>/rereads.tsv.

writes <out>/records.json, <out>/files.json (xmlread's), <out>/rereads.tsv, and <out>/layers.tsv: every XML file, the layer it comes from
(mod, base, left out) and, for a base file, how it compares with gen_bts_xml.py's output kept in <base XML dir>-generated:
equal (generated), differs (laid over by overlay_game_xml.py from a copy of the game's files, or edited), or no copy
there.
"""
import csv, filecmp, json, os, shutil, subprocess, sys
import xml.etree.ElementTree as ET

MOD, BASE, WORK, OUT = sys.argv[1:5]
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if os.path.exists(WORK): shutil.rmtree(WORK)
X = os.path.join(WORK, 'Assets', 'XML')
# left out, with the reason: a file xmlread.py cannot key, holding no rule
LEFT_OUT = {'Misc/Civ4TutorialInfos.xml': 'tutorial text, no rule; its schema makes Type a list, which xmlread.py cannot key'}
layers = {}
for src, layer in ((BASE, 'base'), (os.path.join(MOD, 'XML'), 'mod')):
    for dp, _, fs in os.walk(src):
        for f in fs:
            rel = os.path.relpath(os.path.join(dp, f), src)
            if rel in LEFT_OUT: layers[rel] = 'left out'; continue
            dst = os.path.join(X, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.lexists(dst): os.remove(dst)
            os.symlink(os.path.abspath(os.path.join(dp, f)), dst)
            layers[rel] = layer
# the rest of the mod's Assets (Modules, res, ...), file by file (xmlread.py walks directories without following links)
for d in sorted(x for x in os.listdir(MOD) if x != 'XML' and os.path.isdir(os.path.join(MOD, x))):
    for dp, _, fs in os.walk(os.path.join(MOD, d)):
        for f in fs:
            dst = os.path.join(WORK, 'Assets', os.path.relpath(os.path.join(dp, f), MOD))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            os.symlink(os.path.abspath(os.path.join(dp, f)), dst)
os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(ROOT, 'research', 'ai-warfare', 'tools', 'xmlread.py'), os.path.join(WORK, 'Assets'), OUT], check=True)
GEN = BASE.rstrip('/') + '-generated'
with open(os.path.join(OUT, 'layers.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['file', 'layer', 'base_origin_or_reason'])
    for rel in sorted(layers):
        if not rel.lower().endswith('.xml'): continue
        o = LEFT_OUT.get(rel, '')
        if layers[rel] == 'base':
            g = os.path.join(GEN, rel)
            o = ('no gen_bts_xml.py copy' if not os.path.exists(g) else
                 'equal to gen_bts_xml.py output' if filecmp.cmp(g, os.path.join(BASE, rel), shallow=False) else
                 'differs from gen_bts_xml.py output')
        w.writerow([rel, layers[rel], o])


# ---------- fields read again as the DLL reads them ----------
# xmlread.py reads an element's children by the schema: a child the schema allows once is kept once, the last one
# winning. The DLL's list readers (CvXMLLoadUtility::SetVariableListTagPair, CvXMLLoadUtilitySet.cpp:2925-3340) do not
# look at tags: for each child of the field's tag they read its first element (a type name) and the element after it
# (the value), and skip the rest of that child. Where an element holds a child tag more times than its schema allows,
# the two readings differ, and the field is read again here the DLL's way: one entry per child of the field, its first
# element and the one after it, typed by the schema. The value's type is the schema's, not the reader's: the DLL reads
# it as the type of its list (bool for UnitCombats), which rereads.tsv notes.
def local(t): return t.rsplit('}', 1)[-1]
def schema_types(path):
    types = {}
    for e in ET.parse(path).getroot():
        if local(e.tag) != 'ElementType': continue
        types[e.get('name')] = {'dt': e.get('{urn:schemas-microsoft-com:datatypes}type', 'string'),
                                'rep': {c.get('type') for c in e if local(c.tag) == 'element' and c.get('maxOccurs') == '*'}}
    return types
def typed(text, dt):
    t = (text or '').strip()
    try:
        return int(t) if dt in ('int', 'i4') else float(t) if dt == 'float' else (t == '1') if dt == 'boolean' else t
    except ValueError: return t
REC = json.load(open(os.path.join(OUT, 'records.json')))
FILES = json.load(open(os.path.join(OUT, 'files.json')))['files']
rereads = []
for rel, info in sorted(FILES.items()):
    if not info.get('loaded') or not info.get('schema') or not info.get('record_type'): continue
    types = schema_types(os.path.join(WORK, 'Assets', info['schema']))
    root = ET.parse(os.path.join(WORK, 'Assets', rel)).getroot()
    for rec in root.iter():
        if local(rec.tag) != info['record_type']: continue
        key = next((k.text for k in rec if local(k.tag) in ('Type', 'DefineName', 'Tag')), None)
        stored = REC.get(info['record_type'], {}).get(key)
        if stored is None or rel not in stored.get('_sources', []): continue
        for field in rec:
            bad = []
            for e in field.iter():
                names = [local(k.tag) for k in e]
                rep = types.get(local(e.tag), {}).get('rep', set())
                if len(set(names)) == 1 and (names[0] in rep or len(names) > 1): continue
                bad += sorted({n for n in names if names.count(n) > 1 and n not in rep})
            if not bad: continue
            new = []
            for c in field:
                kids = list(c)
                if not kids: continue
                ent = {local(kids[0].tag): typed(kids[0].text, types.get(local(kids[0].tag), {}).get('dt', 'string'))}
                if len(kids) > 1: ent[local(kids[1].tag)] = typed(kids[1].text, types.get(local(kids[1].tag), {}).get('dt', 'string'))
                new.append(ent)
            old = stored.get(local(field.tag))
            stored[local(field.tag)] = new
            rereads.append([rel, info['record_type'], key, local(field.tag), 'repeated tags: ' + ' '.join(bad),
                            json.dumps(old, sort_keys=True), json.dumps(new, sort_keys=True)])

# A record a later file loads again (a module) is merged into the earlier one by its class's copyNonDefaults: for an
# array field, each position the later record leaves at its default takes the earlier value (CvBonusInfo::copyNonDefaults
# m_piYieldChange, CvCivicInfo::copyNonDefaults m_piYieldModifier and m_piCommerceModifier, CvCivilizationInfo::
# copyNonDefaults InitialCivics). xmlread.py merges every list by its items' first value, which for a list of numbers
# or names keeps one item per distinct value ([0, 0, 1] and [0, 0, 1] give [0, 1]). Lists of numbers or type names in
# records with more than one source are merged again here position by position from each source's own value. Lists of
# text keys (city and unit names) are left as xmlread.py has them: the DLL keeps every name there.
_roots, _schemas = {}, {}
def source_value(rel, rtype, key, field):
    if rel not in _roots:
        _roots[rel] = ET.parse(os.path.join(WORK, 'Assets', rel)).getroot()
    if rel not in _schemas:
        _schemas[rel] = schema_types(os.path.join(WORK, 'Assets', FILES[rel]['schema'])) if FILES.get(rel, {}).get('schema') else {}
    for rec in _roots[rel].iter():
        if local(rec.tag) != rtype: continue
        if next((k.text for k in rec if local(k.tag) in ('Type', 'DefineName', 'Tag')), None) != key: continue
        for fe in rec:
            if local(fe.tag) == field:
                return [typed(c.text, _schemas[rel].get(local(c.tag), {}).get('dt', 'string')) for c in fe if not list(c)]
        return None
    return None
def nondefault(v): return v not in (None, '', 0, 0.0, False, 'NONE')
for rtype, table in REC.items():
    if rtype == 'Define' or not isinstance(table, dict): continue
    for key, stored in table.items():
        srcs = stored.get('_sources', [])
        if len(srcs) < 2: continue
        for field, v in list(stored.items()):
            if field.startswith('_') or not isinstance(v, list) or not v: continue
            if not all(isinstance(x, (int, float, str)) for x in v): continue
            if any(isinstance(x, str) and x.startswith('TXT_KEY') for x in v): continue
            merged = None
            for rel in srcs:
                sv = source_value(rel, rtype, key, field)
                if sv is None: continue
                if merged is None: merged = list(sv); continue
                n = max(len(merged), len(sv))
                merged = [(sv[i] if i < len(sv) and nondefault(sv[i]) else (merged[i] if i < len(merged) else sv[i])) for i in range(n)]
            if merged is not None and merged != v:
                stored[field] = merged
                rereads.append([' '.join(srcs), rtype, key, field, 'merged position by position',
                                json.dumps(v, sort_keys=True), json.dumps(merged, sort_keys=True)])
json.dump(REC, open(os.path.join(OUT, 'records.json'), 'w'), indent=1, sort_keys=True)
with open(os.path.join(OUT, 'rereads.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['file', 'record_type', 'record', 'field', 'why', 'xmlread_value', 'dll_reading'])
    w.writerows(rereads)
print(f'{len(rereads)} fields read again or merged again as the DLL does (rereads.tsv)')
