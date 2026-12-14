from pathlib import Path
import hashlib,subprocess
def g(*a):return subprocess.check_output(a,text=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for p in [Path('native/obj/harness.exe'),Path('native/dll/release/CvGameCoreDLL.dll'),Path('native/dll/release/CvGameCoreDLL.lib'),Path('../long/earth18.scn'),Path('harness.patch'),Path('record.py')]:
 print(digest(p),p)
x=g('objdump','-p','native/dll/release/CvGameCoreDLL.dll')
symbols=sorted(l.split()[-1] for l in x.splitlines() if ' HH_' in l)
print('exported',len(symbols))
print('missing vs frozen',sorted(set(Path('exports.txt').read_text().split())-set(symbols)))
for s in ('HH_loadScenario','HH_pyInit','HH_playInit','HH_telemetry','HH_saveState'):assert s in symbols
assert 'HARNESS_CITY_AUDIT' in g('strings','native/dll/release/CvGameCoreDLL.dll')
print('GitLab',g('git','-C','../playable','rev-parse','HEAD').strip())
print('GitHub',g('git','-C','../archive','rev-parse','HEAD').strip())
