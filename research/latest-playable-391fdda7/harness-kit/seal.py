"""Refuse mixed artifacts. A build may be reused only when inputs and outputs still match."""
from pathlib import Path
import hashlib,sys,json
root=Path(__file__).resolve().parent
h=Path('snapshot/toolchain/harness')
d=Path('native/dll')
f=Path('native/verified.json')
def hashes():
 files=[Path('record.py'),Path('native/engine_stubs.h'),Path('native/obj/harness.exe'),d/'release/CvGameCoreDLL.dll',d/'release/CvGameCoreDLL.lib',d/'.settings',d/'.sources']
 files += [p for p in h.iterdir() if p.suffix in ('.h','.cpp','.sh','.py') and p.name!='prepare.sh']
 files += [p for p in d.iterdir() if p.suffix in ('.h','.cpp','.inl') or p.name in ('GNUmakefile','gensourcelist')]
 files += [p for p in Path('../playable/Assets/Python').rglob('*.py')]
 return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
if __name__=='__main__':
 data=hashes()
 if '--save' in sys.argv:
  assert not f.exists()
  f.write_text(json.dumps(data,indent=2))
 old=json.loads(f.read_text())
 changed=[name for name in set(old)|set(data) if old.get(name)!=data.get(name)]
 if changed:sys.exit('Changed build inputs or artifacts. Use a fresh snapshot and native directory. '+str(changed))
 print('Validated',len(data),'build inputs and outputs')
