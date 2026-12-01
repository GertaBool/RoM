#!/usr/bin/env python3
"""Is a scenario (wbs2scn.py's .scn) playable with the mod as it is? Every type the scenario names must exist in the mod's
records (records.json) or, for the few kinds only the base game defines (calendar, climate, sea level), in the base XML.

usage: check_scenario.py <scenario.scn> <records.json> [base XML folder]
Prints each unknown type with the lines that use it and exits 1 if there is any: a scenario made for another version of the
mod (other civics, game options or techs) starts with those dropped or replaced, which changes the game.
"""
import json, os, re, sys

BASE_ONLY = ('CALENDAR_', 'CLIMATE_', 'SEALEVEL_')


def known_types(records):
    R = json.load(open(records))
    out = set()
    for kind, X in R.items():
        for r in (X.values() if isinstance(X, dict) else X):
            if isinstance(r, dict) and r.get('Type'): out.add(r['Type'])
    return out


def main():
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    scn, rec = sys.argv[1], sys.argv[2]
    base = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.environ.get('HARNESS_WORK', '/root/harness-work'), 'btsxml')
    types = known_types(rec)
    basetext = ''
    for d, _, fs in os.walk(base):
        for f in fs:
            if f.endswith('.xml') and ('GameInfo' in d or 'BasicInfos' in d):
                basetext += open(os.path.join(d, f), encoding='latin-1').read()
    uses = {}
    for i, line in enumerate(open(scn, encoding='latin-1'), 1):
        for t in re.findall(r'\b[A-Z][A-Z0-9]*_[A-Z0-9_]+\b', line):
            uses.setdefault(t, []).append(i)
    bad = []
    for t, lines in sorted(uses.items()):
        if t in types: continue
        if t.startswith(BASE_ONLY) and f'<Type>{t}</Type>' in basetext: continue
        bad.append((t, lines))
    for t, lines in bad:
        print(f"unknown {t}: line{'s' if len(lines) > 1 else ''} {', '.join(map(str, lines[:5]))}{' ...' if len(lines) > 5 else ''}")
    print(f"{scn}: {len(uses)} types named, {len(bad)} unknown to the mod" + ('' if bad else ': compatible'))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
