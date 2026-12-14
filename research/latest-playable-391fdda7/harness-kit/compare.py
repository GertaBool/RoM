import json,csv,sys
from pathlib import Path
from collections import Counter
def read(p):
 header,*rows=map(json.loads,Path(p).read_bytes().splitlines())
 return header,rows
frozen,old=read('../long/turns.jsonl')
live,new=read('campaign/turns.jsonl')
print('same scenario header',frozen==live)
diff=Counter()
first={}
for a,b in zip(old,new):
 assert a['t']==b['t']
 for k in a:
  if k not in ('ms','p') and a[k]!=b.get(k):diff[k]+=1
 left={r['id']:r for r in a['p']}
 right={r['id']:r for r in b['p']}
 diff['unpaired player rows']+=len(left.keys()^right.keys())
 for i in sorted(left.keys() & right.keys()):
  x,y=left[i],right[i]
  for k in x:
   if x[k]!=y.get(k):
    diff['player.'+k]+=1
    if isinstance(x[k],int) or k=='gov':
     first.setdefault(k,(a['t'],x['id'],x[k],y.get(k)))
print('different shared values',diff)
print('first scalar differences',first)
print('frames',len(new))
if Path('campaign/review.csv').exists():
 def tab(name):
  with open('campaign/'+name+'.csv') as stream:return [{k:int(v) if k!='shortlist' else v for k,v in r.items()} for r in csv.DictReader(stream)]
 cities=tab('cityAudit')
 parties=tab('settlerAudit')
 review=tab('review')
 context=tab('context')
 caps=tab('capacity')
 opening=tab('opening')
 city={(c['turn'],c['player'],c['city']):c for c in cities}
 print('reviews',len(review),'cities',len(set((c['player'],c['city']) for c in cities)),'queued rows',sum(c['queuedSettlers']>0 for c in cities),'party rows',len(parties),'target rows',sum(c['foundMission'] and c['targetX']>=0 for c in parties))
 print('terms',Counter(d['duration'] for d in review),'disrupted',Counter(d['disruptions'] for d in review))
 print('review scores',Counter(d['performance'] for d in review).most_common(10))
 print('negative',sum(d['performance']<0 for d in review),'invalid',sum(d['invalid'] for d in review))
 print('zero performance with term credit',sum(d['performance']==0 and (r:=city.get((d['turn']+1,d['player'],d['city']))) and r['terms']>d['terms'] for d in review if (d['turn']+1,d['player'],d['city']) in city))
 print('review examples',[(d['turn'],d['player'],d['city'],d['prior'],d['baselineQ'],d['currentQ'],d['performance'],d['invalid'],r['governor'],r['terms']) for d in review if (r:=city.get((d['turn']+1,d['player'],d['city']))) and (d['prior']!=r['governor'] or d['player']==12)][:22])
 print('water bonuses',sum(d['waterBonus']>0 for d in context),'route capacity',sum(d['slots']>0 for d in context),'positive trade',sum(d['tradeCommerce']>0 for d in context))
 multi=[(r['t'],p['id']) for r in new for p in r['p'] if len(set(d['area'] for d in p['cityAudit']))>=2]
 print('multi-area player-turns',len(multi),Counter(p for t,p in multi))
 print('cap binding counts',Counter((d['player'],d['area']) for d in caps if d['committed']>=d['cap']>0))
 print('opening reached',len(opening),'positive cap met',sum(d['committed']>=d['cap']>0 for d in opening))
 print('opening population short',sum(d['pop']<d['popMinimum'] for d in opening))
 for i in [1,3,12,14]:
  c=[d for d in caps if d['player']==i]
  op=[d for d in opening if d['player']==i]
  print(i,'caps',len(c),'site present',sum(d['land']+d['sea']>0 for d in c),'opening',len(op),'pop short',sum(d['pop']<d['popMinimum'] for d in op),'first queued',next((d['turn'] for d in cities if d['player']==i and d['queuedSettlers']),None),'first mission',next((d['turn'] for d in parties if d['player']==i and d['foundMission']),None))
