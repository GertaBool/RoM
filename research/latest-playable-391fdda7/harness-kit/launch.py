"""Runs from work/harness-kit, using a distinct game directory per experiment."""
import argparse, csv, hashlib, json, os, re, shutil, subprocess
from pathlib import Path
kit=Path(__file__).resolve().parent
w=kit.parent
h=kit/'snapshot/toolchain/harness'
def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
 if not ok: raise RuntimeError(msg)
def check(root,mode,n,details):
 text=(root/'run.log').read_text('latin1')
 require('XML loaded (ok)' in text and 'continuing despite XML errors' not in text,'XML load')
 for line in text.splitlines():
  if any(k in line for k in ['XML missing:', 'XML parse error', 'XML Load Error','MessageBox']) and 'GameFont_GlobalDefines.xml' not in line and 'XML Caching Error' not in line:raise RuntimeError(line)
 require('RESULT scenario turn %d state 0'%n in text,'Missing normal completion')
 require(('running the mod' in text)==(mode=='live'),'Wrong Python mode')
 if mode=='live':
  log=(root/'python.log').read_text('latin1')
  require('preGameStart ran' in text and 'boot ok' in (root/'python.log.boot').read_text('latin1'),'Python did not start')
  for name in ['CvEventInterface','CvGameInterface','CvScreensInterface','CvRandomEventInterface']:
   require('imported '+name in log,name)
  require(not re.search(r'Traceback \(|python error in | ERROR:|^\w+Error:',log,re.M),'Python exceptions')
  vals=dict(csv.reader((root/'xml-bridge.tsv').read_text().splitlines(),delimiter='\t'))
  require(vals=={'FOOD_CONSUMPTION_PER_POPULATION':'3','COMMERCE_RESEARCH.AIWeightPercent':'125','COMMERCE_GOLD.AIWeightPercent':'100','COMMERCE_CULTURE.AIWeightPercent':'25','COMMERCE_ESPIONAGE.AIWeightPercent':'25'},'Unexpected baseline XML')
  require(re.search(r'event\s+BeginGameTurn\s+%d\s'%n,text) and re.search(r'event\s+EndGameTurn\s+%d\s'%n,text),'turn event mismatch')
 hdr,*frames=map(json.loads,(root/'turns.jsonl').read_bytes().splitlines())
 require(hdr['speed']=='GAMESPEED_MARATHON' and hdr['handicap']=='HANDICAP_NOBLE' and len(hdr['players'])==18,'scenario')
 require([r['t'] for r in frames]==list(range(n+1)),'Missing frame')
 for f in frames:
  require(len(set(p['id'] for p in f['p']))==len(f['p']),'Duplicate player')
  for p in f['p']:
   require(sum(p['gov'])==p['cities'],'Governor count')
   require(('cityAudit' in p)==details,'Unexpected city telemetry mode')
   if details:
    cities=p['cityAudit']
    require(len(cities)==len(set(c['city'] for c in cities))==p['cities'],'City count')
    require([sum((c['governor'] if 0<=c['governor']<9 else 9)==g for c in cities) for g in range(10)]==p['gov'],'City governor types')
    require(all(0<=c['terms']<=5 and c['queuedSettlers']>=0 and c['disrupted']>=0 for c in cities),'Invalid counts')
    require(len(p['settlerAudit'])==len(set(u['unit'] for u in p['settlerAudit'])),'Duplicate settler')
 print('validated',root,mode,n,'turns',len(frames),'frames')
def setup(root,mode):
 require(not root.exists(),'Use a new game folder')
 root.mkdir()
 mod=root/'Mods/Rise of Mankind'
 (mod/'Assets').mkdir(parents=True)
 for name in ['XML','Modules','res','Config']:
  (mod/'Assets'/name).symlink_to(w/'playable/Assets'/name)
 (root/'BTS/Assets').mkdir(parents=True)
 (root/'BTS/Assets/XML').symlink_to(w/'base-xml')
 (root/'logs').mkdir()
 for p in [kit/'native/obj/harness.exe',kit/'native/dll/release/CvGameCoreDLL.dll',w/'long/earth18.scn',w/'long/msvcp71.dll',w/'long/msvcr71.dll']:
  shutil.copyfile(p,root/p.name)
 for name in ['boost_python-vc71-mt-1_32.dll','python24.dll']:
  shutil.copyfile((w/'build/prerequisites/loader' if mode=='live' else kit/'native/stubs')/name,root/name)
 if mode=='live':
  (root/'Saves/single').mkdir(parents=True)
  (root/'CivilizationIV.ini').write_text('[CONFIG]\n')
  shutil.copyfile(h/'harness_boot.py',root/'harness_boot.py')
  shutil.copyfile(w/'playable/Rise of Mankind.ini',mod/'Rise of Mankind.ini')
  for src,dst in [('playable/Assets/Python','Mods/Rise of Mankind/Assets/Python'),('playable/UserSettings','Mods/Rise of Mankind/UserSettings'),('inputs/BtS/Python','BTS/Assets/Python'),('inputs/Civ4/Python','Civ4/Assets/Python')]:
   shutil.copytree(w/src,root/dst,ignore=shutil.ignore_patterns('*.pyc','*.pyo'))
  lib=root/'Lib'
  lib.mkdir()
  for p in (w/'python24-src/Python-2.4.6/Lib').iterdir():
   if p.suffix=='.py':shutil.copyfile(p,lib/p.name)
   elif p.name in ('compiler','encodings','lib-tk','logging','xml'):shutil.copytree(p,lib/p.name,ignore=shutil.ignore_patterns('*.pyc','*.pyo'))
  (root/'PythonLib').symlink_to('Lib')
  (lib/'CvAltRoot.py').write_text('import os\nrootDir = os.getcwd()\n')
  shutil.copyfile(w/'base/Python (1)/System/_socket.pyd',lib/'_socket.pyd')
  p=lib/'random.py'
  s=p.read_bytes()
  require(s.count(b'_inst = Random()')==1,'Unknown Python stdlib')
  p.write_bytes(s.replace(b'_inst = Random()',b'_inst = Random(1)  # local Earth18 simulation, seed 1'))
 mods=[p for p in root.iterdir() if p.suffix in ('.exe','.dll','.scn','.py')]
 (root/'manifest.json').write_text(json.dumps({p.name:digest(p) for p in mods},indent=2))
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('folder',type=Path)
 parser.add_argument('mode',choices=['live','inert'])
 parser.add_argument('turns',type=int)
 parser.add_argument('--check',action='store_true')
 parser.add_argument('--audit',action='store_true')
 a=parser.parse_args()
 root=a.folder.resolve()
 if not a.check:
  subprocess.run(['python3','seal.py'],cwd=kit,check=True)
  setup(root,a.mode)
  env={k:v for k,v in os.environ.items() if not k.startswith(('HARNESS_','ROM_','PYTHON'))}
  if a.mode=='live':env.update(HARNESS_PYTHON='1',HARNESS_PY_COUNTS='1')
  if a.audit:env.update(HARNESS_CITY_AUDIT='1')
  env.update(HARNESS_INPUTS='1',HARNESS_COMPACT_LOGS='1')
  env.update(HARNESS_RAND_LOG='0',HARNESS_RAND_STOP='3')
  with (root/'run.log').open('wb') as log:
   subprocess.run(['bash','-ec','source prerequisites/environment; cd "$1"; exec wine harness.exe scenario earth18.scn GAMESPEED_MARATHON HANDICAP_NOBLE 1 "$2" turns.jsonl 1','run',str(root),str(a.turns)],cwd=w/'build',env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
 check(root,a.mode,a.turns,a.audit)
