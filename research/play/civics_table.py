import json, sys
R=json.load(open('/root/play/records.json'))
def recs(k): X=R[k]; return list(X.values()) if isinstance(X,dict) else X
T={r['Type']:r for r in recs('TechInfo')}
known=set(sys.argv[1].split(','))
disabled={d['TechType'] for c in recs('CivilizationInfo') if c['Type']=='CIVILIZATION_PERSIA' for d in (c.get('DisableTechs') or []) if d.get('bDisableTech')}
memo={}
def path(t):
    """cheapest set of unknown techs needed for t (AND prereqs all, OR prereqs cheapest one), or None if impossible"""
    if t in known: return frozenset()
    if t in disabled or t not in T: return None
    if t in memo: return memo[t]
    memo[t]=None
    r=T[t]; need={t}
    for a in (r.get('AndPreReqs') or []):
        if a in (None,'NONE'): continue
        p=path(a)
        if p is None: return None
        need|=p
    ors=[o for o in (r.get('OrPreReqs') or []) if o not in (None,'NONE')]
    if ors:
        best=None
        for o in ors:
            p=path(o)
            if p is not None and (best is None or sum(T[x]['iCost'] for x in p)<sum(T[x]['iCost'] for x in best)): best=p
        if best is None: return None
        need|=best
    memo[t]=frozenset(need); return memo[t]
def empty(v):
    if v in (None,0,False,'','NONE','0',0.0): return True
    if isinstance(v,list): return all(empty(x) for x in v)
    if isinstance(v,dict): return all(empty(x) for x in v.values())
    return False
def compact(v):
    if isinstance(v,list):
        if v and all(not isinstance(x,(list,dict)) for x in v): return '['+', '.join(str(x) for x in v)+']'
        return '; '.join(compact(x) for x in v if not empty(x))
    if isinstance(v,dict): return '{'+', '.join(f'{k}: {compact(x)}' for k,x in v.items() if not empty(x))+'}'
    return str(v)
held=dict(x.split('=') for x in sys.argv[2].split(','))
SKIP=('Type','Description','Civilopedia','Strategy','Button','Help','_index','_sources','CivicOptionType','TechPrereq','iAnarchyLength','Upkeep')
opts=[o['Type'] for o in recs('CivicOptionInfo')]
for o in opts:
    print(f'\n## {o[12:]}  (held: {held.get(o,"?")})\n')
    for c in sorted([c for c in recs('CivicInfo') if c.get('CivicOptionType')==o], key=lambda c:(T.get(c.get('TechPrereq'),{}).get('iCost',0), c['Type'])):
        t=c.get('TechPrereq') or 'NONE'
        if c['Type']==held.get(o): st='HELD'
        elif t in ('NONE',None) or t in known: st='ADOPTABLE NOW'
        else:
            p=path(t)
            st='IMPOSSIBLE (tech disabled for Persia)' if p is None else f'needs {t[5:]}: {len(p)} techs, base cost {sum(T[x]["iCost"] for x in p)} ({", ".join(sorted(x[5:] for x in p))})'
        eff=[]; rev=[]
        for k,v in c.items():
            if k in SKIP or empty(v): continue
            (rev if k.startswith(('iRev','fRev')) else eff).append(f'{k}={compact(v)}')
        print(f'- **{c["Type"][6:]}** [{st}] upkeep {c.get("Upkeep") or "NONE"}, anarchy {c.get("iAnarchyLength")}')
        print(f'  - effects: {"; ".join(eff) if eff else "none"}')
        if rev: print(f'  - revolution: {"; ".join(rev)}')
