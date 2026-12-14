"""Reconcile each review with the previous appointment or review of that city."""
from pathlib import Path
import csv,collections
root=Path('campaign')
def read(name):
 with (root/name).open() as f:
  return [{k:int(v) if k!='shortlist' else v for k,v in row.items()} for row in csv.DictReader(f)]
ctx=read('context.csv')
reviews=read('review.csv')
def key(r):return r['turn'],r['player'],r['city']
at={key(r):r for r in ctx}
states={key(r):r for r in read('cityAudit.csv')}
def components(r):
 return dict(population=3*r['pop'],food=r['food'],production=r['prod'],commerce=r['comm'],routeCapacity=6*r['slots'],health=4*r['health'],happiness=4*r['happiness'],distance=-4*r['distance'],connection=20*r['connected'],danger=-20*r['danger'])
out=[]
for d in reviews:
 t,p,c=key(d)
 start=at.get((t-d['duration'],p,c))
 end=at[key(d)]
 if not start or sum(components(start).values())!=d['baselineQ']:continue
 before=components(start);after=components(end)
 delta={k:after[k]-before[k] for k in before}
 assert sum(delta.values())==d['currentQ']-d['baselineQ']
 s=next((states[u,p,c] for u in (t,t+1) if (u,p,c) in states and states[u,p,c]['start']==t and states[u,p,c]['baselineQ']==d['currentQ']),{})
 assert s,(t,p,c)
 out.append(dict(**d,**delta,**{'observedTurn':s['turn'],'potentialDelta':sum(delta[k] for k in ('food','production','commerce')),'newGovernor':s.get('governor'),'newTerms':s.get('terms'),'newReputation':s.get('reputation')}))
print('decomposed',len(out),'of',len(reviews))
if out:
 with (root/'decomposition.csv').open('w') as f:
  w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
for label,rows in [('maximum',[d for d in out if d['performance']==100]),('zero',[d for d in out if d['performance']==0]),('negative',[d for d in out if d['performance']<0])]:
 print(label,len(rows),'no pop change',sum(d['population']==0 for d in rows),'potential alone with unchanged other components',sum(d['potentialDelta']!=0 and all(d[k]==0 for k in ['population','routeCapacity','health','happiness','distance','connection','danger']) for d in rows))
print('danger at end only relative to start',sum(d['danger']==-20 for d in out))
print('too little evidence',[(d['turn'],d['player'],d['prior'],d['duration'],d['disruptions'],d['currentQ']-d['baselineQ'],d['terms'],d['newTerms']) for d in out if 2*d['disruptions']>d['duration']][:15])
print('capped terms',sum(d['terms']==5 for d in out))
