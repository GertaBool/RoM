"""Resolve harness-reported names using Windows case, and hash selected bytes."""
from pathlib import Path
import csv,sys,collections,hashlib
root=Path(sys.argv[1]).resolve()
w=Path(__file__).resolve().parent.parent
def resolve(path):
 name=path.replace('\\','/')
 if name.lower().startswith('z:'):name=name[2:]
 if name.lower().startswith(root.as_posix().lower()+'/'):name=name[len(str(root))+1:]
 p=root
 for part in Path(name).parts:
  if part in ('','.'):continue
  if (p/part).exists():p=p/part
  else:
   candidates=[f for f in p.iterdir() if f.name.lower()==part.lower()]
   if len(candidates)!=1:raise RuntimeError((path,p,part))
   p=candidates[0]
 if p.suffix.lower() in ('.pyc','.pyo') and p.with_suffix('.py').exists():p=p.with_suffix('.py')
 return p
stats=collections.Counter()
with (root/'sources.tsv').open('w') as f:
 out=csv.writer(f,delimiter='\t')
 out.writerow(['mechanism','request','path','origin','sha256','occurrences'])
 def row(kind,key,path,n):
  p=resolve(path)
  b=p.read_bytes()
  rel=p.relative_to(root).as_posix()
  if rel.startswith('BTS/Assets/XML/'):
   origin='UNKNOWN'
   for layer in ('BtS','Civ4'):
    q=w/'inputs'/layer/'XML'/p.relative_to(root/'BTS/Assets/XML')
    if q.is_file() and q.read_bytes()==b:origin=layer;break
   assert origin!='UNKNOWN',rel
  elif rel.startswith('Mods/Rise of Mankind/Assets/'):
   origin=rel.split('/')[3]
   assert b==(w/'playable'/p.relative_to(root/'Mods/Rise of Mankind')).read_bytes()
  else:origin=rel.split('/')[0]
  out.writerow([kind,key,rel,origin,hashlib.sha256(b).hexdigest(),n])
  stats[kind,origin]+=1
 paths=collections.Counter(tuple(l.split('\t')[1:]) for l in (root/'run.log').read_text('latin1').splitlines() if l.startswith('XML_SOURCE\t'))
 assert paths
 for (key,path),n in paths.items():row('XML',key,path,n)
 print('XML successful requests',sum(paths.values()),'unique reported filenames',len(set(p.lower() for k,p in paths)))
 if (root/'python-imports.tsv').exists():
  for key,path in csv.reader((root/'python-imports.tsv').open(encoding='latin1'),delimiter='\t'):row('Python boot',key,path,1)
print(stats)
