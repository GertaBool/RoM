"""Audit decision and state schemas. Run with a completed launch.py --audit directory."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,sys,json
root=Path(sys.argv[1])
hdr,*frames=map(json.loads,(root/'turns.jsonl').open())
defs={'capacity':'player city area land sea bestLand bestSea committed cap danger finance',
'opening':'player city danger warBlock affordable producer cities pop popMinimum onPlot committed cap bestLand workers',
'context':'player city prior pop food prod comm goodFood water waterBonus slots foreign pressure danger health happiness distance connected tradeCommerce',
'review':'player city prior terms reputation baselineQ currentQ duration disruptions performance invalid',
'minimum':'player netCommerce expenses solvency minimum',
'weight':'player city source commerce result'}
def trunc(a,b):return (1 if a>=0 else -1)*(abs(a)//b)
counts=Counter()
data=defaultdict(list)
contexts={}
calls=Counter()
per=Counter()
for line in (root/'decisions.txt').open():
 a,k,*v=line.split()
 keys=defs[k].split()
 assert len(keys)==len(v),line
 t=int(a)
 d=dict(zip(keys,map(int,v)))
 p=d['player']
 counts[k]+=1
 if k=='weight':
  assert d['source'] in (5577,6044,10640,5905,13917,13984)
  calls[d['source'],d['commerce']]+=1
  per[t,p,d['source'],d['commerce'],d['result']]+=1
 else:
  data[k].append(dict(turn=t,**d))
 if k=='context':
  q=3*d['pop']+d['food']+d['prod']+d['comm']+6*d['slots']+4*(d['health']+d['happiness'])+20*d['connected']-4*d['distance']-20*d['danger']
  contexts[t,p,d['city']]=q
 if k=='review':
  assert contexts[t,p,d['city']]==d['currentQ']
  duration=d['duration']
  active=max(0,duration-d['disruptions'])
  raw=trunc(100*(d['currentQ']-d['baselineQ']),duration)
  perf=max(-100,min(100,trunc(raw*active,duration))) if active*2>=duration else 0
  assert perf==d['performance'],line
 if k=='minimum':
  c,e=d['netCommerce'],d['expenses']
  assert d['solvency']==min(250,max(100,100*c//max(1,c//4,c-e)))
print('events',counts)
print('direct commerce calls by line and type',sorted(calls.items()))
assert counts['weight']>0 and counts['context']>0
print('player 12 research',[(k,v) for k,v in sorted(per.items()) if k[1]==12 and k[3]==1 and 4<=k[0]<12][:30])
print('Review signs and ineligibility',Counter(((v['performance']>0)-(v['performance']<0),v['invalid']) for v in data['review']))
print('Insufficient observation',sum(2*d['disruptions']>d['duration'] for d in data['review']))
print('Cap already met with sites and positive cap',sum(d['cap']>0 and d['committed']>=d['cap'] and d['land']+d['sea']>0 for d in data['capacity']))
print('Empty/non-paying capacity at review or appointment',sum(d['slots']>0 and d['tradeCommerce']==0 for d in data['context']))
print('National minimum range',min((d['minimum'] for d in data['minimum']),default=None),max((d['minimum'] for d in data['minimum']),default=None))
with (root/'weights.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['turn','player','line','commerce','weight','count'])
 for k,v in sorted(per.items()):w.writerow([*k,v])
for k,rows in data.items():
 if rows:
  with (root/(k+'.csv')).open('w') as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for field in ('cityAudit','settlerAudit'):
 with (root/(field+'.csv')).open('w') as f:
  w=None
  for frame in frames:
   for p in frame['p']:
    for d in p[field]:
     row=dict(turn=frame['t'],player=p['id'],agenda=p['agenda'],expansion=p['budget'][3],naval=p['naval'],logistics=p['logistics'],horizon=p['horizon'],shortlist=' '.join(map(str,p['shortlist'])),candidates=p['candidateCount'],**d)
     if not w:w=csv.DictWriter(f,fieldnames=list(row));w.writeheader()
     w.writerow(row)
