from pathlib import Path
import csv,sys,json,collections,hashlib
def read(p):return list(map(json.loads,Path(p).read_bytes().splitlines()))
def verify(left,right,archive=False):
 a,*x=read(left)
 b,*y=read(right)
 assert a==b
 assert len(x)>=len(y) and len(y)>1 and (archive or len(x)==len(y) or len(y)==4)
 extra=0
 for i,(l,r) in enumerate(zip(x,y)):
  assert l['t']==r['t']==i
  del l['ms'],r['ms']
  assert len(l['p'])==len(r['p'])
  for p,q in zip(l['p'],r['p']):
   if archive and 'attc' in p and 'attc' not in q:
    extra+=1
    del p['attc']
   if not archive:
    for key in ['cityAudit','settlerAudit','naval','logistics','budget','horizon','shortlist','candidateCount']:
     del p[key]
   assert p==q,(i,p['id'],[k for k in set(p)|set(q) if p.get(k)!=q.get(k)])
  assert l==r,(i,[k for k in set(l)|set(r) if l.get(k)!=r.get(k)])
 print('Matched',len(y),'frames. Additional attitude breakdowns in longer recording:',extra)
 if not archive:
  def random_digest(p):
   log=Path(p).parent/'logs/rand.log'
   assert log.stat().st_size>0
   return hashlib.sha256(log.read_bytes()).hexdigest()
  assert random_digest(left)==random_digest(right)
  print('Identical random draw logs',random_digest(left))
if __name__=='__main__':verify(sys.argv[1],sys.argv[2],'--archive' in sys.argv)
