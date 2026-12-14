from pathlib import Path
import json,sys,collections,csv
root=Path(sys.argv[1])
h,*frames=map(json.loads,(root/'turns.jsonl').read_bytes().splitlines())
assert [f['t'] for f in frames]==list(range(201))
players={p['id']:p['civ'][13:].replace('_',' ').title() for p in h['players']}
gov='Steward Agriculturalist Harbormaster Merchant Industrialist Scholar Curator Castellan Colonial None'.split()
ag=['Survive','Recover','Expand Land','Expand Maritime','Consolidate','Power Spike','Conquest','Science','Culture']
totals=[]
by=collections.defaultdict(list)
for f in frames:
 p=f['p']
 assert len(p)==len({r['id'] for r in p})
 total=dict(turn=f['t'],year=f['y'],players=len(p),**{k:sum(r[k] for r in p) for k in ('cities','pop','rr','prod','trouble')})
 for i,g in enumerate(gov):total[g]=sum(r['gov'][i] for r in p)
 for i,a in enumerate(ag):total[a]=sum(r['agenda']==i for r in p)
 totals.append(total)
 for r in p:
  assert sum(r['gov'])==r['cities']
  by[r['id']].append(dict(turn=f['t'],name=players[r['id']],**{k:v for k,v in r.items() if isinstance(v,int)},**dict(zip(gov,r['gov']))))
def save(f,rows):
 with (root/f).open('w') as stream:
  w=csv.DictWriter(stream,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
save('empire.csv',[r for rows in by.values() for r in rows])
save('totals.csv',totals)
summary=[]
for i,p in by.items():
 active=[r for r in p if r['turn']>0]
 r=active[-1]
 first=lambda n:next((z['turn'] for z in active if z['cities']>=n),None)
 summary.append(dict(id=i,civ=players[i],last=r['turn'],cities=r['cities'],peak=max(z['cities'] for z in p),second=first(2),third=first(3),pop=r['pop'],research=r['rr'],land=sum(z['agenda']==2 for z in active),sea=sum(z['agenda']==3 for z in active),changes=sum(l['agenda']!=u['agenda'] for l,u in zip(active,active[1:])),singleCityRoleChanges=sum(l['cities']==u['cities']==1 and any(l[g]!=u[g] for g in gov) for l,u in zip(active,active[1:]))))
save('summary.csv',summary)
print('players',len(by),'rows',sum(map(len,by.values())),'second',sorted(r['second'] for r in summary if r['second']),'third',sorted(r['third'] for r in summary if r['third']))
for k in (1,30,50,100,150,200):
 r=totals[k]
 print(k,r['year'],r['cities'],r['pop'],r['rr'],r['prod'],[r[g] for g in gov],[r[a] for a in ag])
print('single city changes',sum(r['singleCityRoleChanges'] for r in summary),'agenda changes',sum(r['changes'] for r in summary))
print('P12',summary[12])
print('agenda counts',[(a,sum(r[a] for r in totals[1:])) for a in ag])
