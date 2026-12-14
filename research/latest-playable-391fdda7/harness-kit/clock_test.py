from pathlib import Path
import tempfile,subprocess
p=Path('native/dll')
def part(name,start,end):
 s=(p/name).read_text('latin1')
 i=s.index(start)
 return s[i:s.index(end,i)]
src=r'''
#include <algorithm>
#include <cstdio>
#include <cassert>
typedef int ImprovementTypes;
typedef int PlayerTypes;
const int NO_PLAYER=-1;
struct State {
 int type,progress,time,rate;
 int getImprovementUpgradeRate() const {return rate;}
 int getUpgradeProgress() const {return progress;}
 int getImprovementType() const {return type;}
 int getImprovementUpgradeTime(int) const {return time;}
 const State& getGameINLINE() const {return *this;}
#define GET_PLAYER(i) (*this)
#define GC (*this)
'''+part('CvPlot.cpp','int CvPlot::getUpgradeTimeLeft(', 'void CvPlot::setUpgradeProgress').replace('CvPlot::','')+r'''
 int measured(int guard,int iProgress,int eImp) const {
 const State& k = *this;
'''+part('HarnessPlay.cpp','const int progress = guard == 0 ? iProgress','s.n("turnsToNext", turns);')+r'''
 return turns;
 }
};
int main(){
 int n=0;
 for(int time=1;time<=120;time++)
 for(int progress=0;progress<=time;progress++)
 for(int rate=0;rate<=5;rate++) {
  State a={1,progress,time,rate},fresh={2,0,time,rate};
  assert(a.getUpgradeTimeLeft(1,0)==a.measured(0,progress,1));
  assert(fresh.getUpgradeTimeLeft(1,0)==a.measured(0,0,1));
  assert(a.getUpgradeTimeLeft(2,0)==a.measured(1,progress,2));
  n+=3;
 }
 printf("%d comparisons matched\n",n);
}
'''
with tempfile.TemporaryDirectory() as t:
 Path(t,'test.cpp').write_text(src)
 subprocess.run(['g++','-std=c++03','test.cpp','-o','test'],cwd=t,check=True)
 subprocess.run(['./test'],cwd=t,check=True)
