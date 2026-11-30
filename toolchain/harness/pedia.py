#!/usr/bin/env python3
"""The play seat's encyclopedia: every rule record of the mod as the DLL loads it, and everything that
refers to it. Built on research/ai-warfare/tools/xmlread.py's records.json (Assets/XML and the modules
the MLF files load, merged as copyNonDefaults does), not on the game's text.

usage: pedia.py <records.json> <TYPE> [TYPE...]   the record's set fields, then every record field that names it
                                                  (for a unit or building also its class), grouped by field
       pedia.py <records.json> find <regex>       record types matching (case ignored), with their kind
       pedia.py <records.json> unlocks <TECH>     what the tech enables, one line per record: kind, type, field
A TYPE may be given without its prefix if that is unique (PHALANX -> UNIT_GREEK_PHALANX).

Fields that only place art or text (buttons, art defines, sounds, Civilopedia and help keys) are left out;
every other field with a value is shown. An empty value (null, 0, false, '', NONE, a list of zeros) is
the schema default and is not shown.
"""
import json, os, pickle, re, sys

SKIP = re.compile(r'(Button|Art|Sound|Civilopedia|Help|Strategy|Pedia|Movie|Audio|Hotkey|Icon|Quote|'
                  r'^Description$|^Adjective$|ShortDescription|TextKey|Text$|^_sources$|^_index$|NIF|KFM|Shader|'
                  r'Effect$|Animation|Model|Texture|Scale$|^bGraphicalOnly|Flag)', re.I)
KEYS = ('Type', 'DefineName', 'Tag')


def empty(v):
    if v in (None, 0, False, '', 'NONE', '0', 0.0): return True
    if isinstance(v, list): return all(empty(x) for x in v)
    if isinstance(v, dict): return all(empty(x) for k, x in v.items())
    return False


def compact(v):
    if isinstance(v, list):
        if v and all(not isinstance(x, (list, dict)) for x in v): return '[' + ', '.join(str(x) for x in v) + ']'
        return '; '.join(compact(x) for x in v if not empty(x))
    if isinstance(v, dict):
        return '{' + ', '.join(f'{k}: {compact(x)}' for k, x in v.items() if not empty(x)) + '}'
    return str(v)


def load(path):
    cache = path + '.pedia.pickle'
    if os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(path):
        return pickle.load(open(cache, 'rb'))
    R = json.load(open(path))
    recs = {}      # TYPE -> (kind, record)
    for kind, X in R.items():
        for r in (X.values() if isinstance(X, dict) else X):
            t = next((r[k] for k in KEYS if isinstance(r, dict) and r.get(k)), None)
            if t and t not in recs: recs[t] = (kind, r)
    refs = {}      # TYPE -> [(kind, type, field path)]

    def walk(v, path, kind, t):
        if isinstance(v, str):
            if v in recs and v != t: refs.setdefault(v, []).append((kind, t, path))
        elif isinstance(v, list):
            for x in v: walk(x, path, kind, t)
        elif isinstance(v, dict):
            for k, x in v.items():
                if k in KEYS and path == '': continue
                walk(x, f'{path}.{k}' if path else k, kind, t)
    for t, (kind, r) in recs.items():
        walk(r, '', kind, t)
    data = (recs, refs)
    pickle.dump(data, open(cache, 'wb'))
    return data


def resolve(recs, q):
    q = q.upper()
    if q in recs: return q
    hits = [t for t in recs if t.split('_', 1)[-1] == q or t.endswith('_' + q)]
    if len(hits) == 1: return hits[0]
    hits = hits or [t for t in recs if q in t]
    if len(hits) == 1: return hits[0]
    sys.exit(f'{q}: {len(hits)} matches: ' + ' '.join(sorted(hits)[:40]))


def show(recs, refs, t):
    kind, r = recs[t]
    print(f'== {t} ({kind})')
    for k, v in r.items():
        if k in KEYS or SKIP.search(k) or empty(v): continue
        print(f'  {k}: {compact(v)}')
    names = [t]
    for k in ('UnitClass', 'BuildingClass'):
        if r.get(k) and r[k] in recs: names.append(r[k])
    for n in names:
        rs = [x for x in refs.get(n, []) if not SKIP.search(x[2]) and not x[0].endswith('ArtInfo')]
        if not rs: continue
        print(f'  -- named by ({n}):')
        by = {}
        for kind2, t2, path in rs: by.setdefault(f'{kind2}.{path}', []).append(t2)
        for f, ts in sorted(by.items()):
            print(f'     {f}: ' + ' '.join(sorted(set(ts))))


def main():
    path, args = sys.argv[1], sys.argv[2:]
    recs, refs = load(path)
    if args[0] == 'find':
        rx = re.compile(args[1], re.I)
        for t in sorted(recs):
            if rx.search(t): print(f'{t}\t{recs[t][0]}')
    elif args[0] == 'unlocks':
        t = resolve(recs, args[1])
        for kind, t2, f in sorted(refs.get(t, [])):
            if not SKIP.search(f) and not kind.endswith('ArtInfo'): print(f'{kind}\t{t2}\t{f}')
    else:
        for q in args: show(recs, refs, resolve(recs, q))


if __name__ == '__main__':
    main()
