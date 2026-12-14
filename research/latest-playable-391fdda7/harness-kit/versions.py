from pathlib import Path
import subprocess as sp,csv,collections
repo=Path('../toolkit')
def git(*args):return sp.check_output(['git','-C',repo,*args],text=True).strip()
def tree(h):return git('rev-parse',h+':toolchain/harness')
branches=collections.Counter()
with open('branches.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['branch','head','harness_tree','files','live_python','mapscale','zoom','graphics','governor_histogram','safe_build_guards','generator'])
 for line in Path('../remote-heads').read_text().splitlines():
  h,b=line.split()
  t=tree(h);branches[t]+=1
  files=git('ls-tree','-r','--name-only',t).splitlines()
  def has(file,s):return int(s in git('show',t+':'+file))
  w.writerow([b[11:],h,t,len(files),int('HarnessPython.cpp' in files),has('HarnessScenario.cpp','MAPSCALE'),has('HarnessHooks.cpp','HARNESS_CAMERA_ZOOM'),has('main.cpp','HARNESS_GRAPHICS'),has('HarnessScenario.cpp','aiGov'),has('build_dll.sh','HARNESS_BALANCE'),git('rev-parse',t+':bpstub/gen_bpstub.py')])
print(branches)
