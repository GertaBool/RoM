import json,csv,sys
from pathlib import Path
src=Path('campaign')
def frames(p):
 header,*rows=map(json.loads,(p/'turns.jsonl').read_bytes().splitlines())
 assert len(rows)==201
 return [c['civ'][13:].replace('_',' ').title() for c in header['players']],[[{k:v for k,v in x.items() if k in ['id','pop','rr','prod','cities','agenda','naval','logistics','horizon','shortlist','candidateCount','cityAudit','settlerAudit','budget','trouble']} for x in r['p']] for r in rows]
def tab(k):
 with (src/(k+'.csv')).open() as f:return [{key:int(v) for key,v in row.items()} for row in csv.DictReader(f)]
names,new=frames(src)
_,old=frames(Path('../long'))
d=dict(names=names,latest=new,old=old,review=tab('decomposition'),capacity=tab('capacity'),context=tab('context'))
html=Path('view.html').read_text().replace('/*DATA*/',json.dumps(d,separators=(',',':')))
Path('../../output/Earth18.html').write_text(html)
