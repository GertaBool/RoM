"""Insert read-only observations only into the harness's private, prepared source."""
from pathlib import Path
import sys,re
d=Path(sys.argv[1])
orig=Path(__file__).resolve().parent.parent/'playable/Assets/CvGameCoreDLL'
assert (d/'HarnessScenario.cpp').is_file() and d.resolve()!=orig.resolve()
def write(f,s):f.write_bytes(s.replace('\n','\r\n').encode('latin1'))
def once(s,anchor,new):
 assert s.count(anchor)==1,(anchor,s.count(anchor))
 return s.replace(anchor,new)
decl="""
#include <cstdlib>
void HH_auditLine(const char*, ...);
int HH_weight(int sourceLine,int player,int city,int commerce,int result);
"""
for name,lines in [('CvCityAI.cpp',[5577,6044,10640]),('CvPlayerAI.cpp',[5905,13917,13984])]:
 f=d/name
 s=f.read_text('latin1')
 if 'HH_auditLine' in s: continue
 s=once(s,'#include "CvGameCoreDLL.h"','#include "CvGameCoreDLL.h"'+decl)
 for n in lines:
  line=(orig/name).read_text('latin1').splitlines()[n-1]
  assert 'AI_commerceWeight(' in line
  lhs,expr=line.split('= ')
  assert expr.endswith(';')
  who='getOwnerINLINE(),getID()' if name=='CvCityAI.cpp' else 'getID(),-1'
  kind=re.search(r'\(CommerceTypes\)(\w+)',expr)[1]
  new=lhs+'= HH_weight(%s,%s,%s,%s);'%(n,who,kind,expr[:-1])
  s=once(s,'\n'+line+'\n','\n'+new+'\n')
 if name=='CvCityAI.cpp':
  def event(anchor,tag,fields):
   global s
   fields=['getOwnerINLINE()','getID()']+fields.split()
   line='\tif (getenv("HARNESS_CITY_AUDIT")) HH_auditLine("'+tag+' '+' '.join(['%d']*len(fields))+'", '+', '.join(fields)+');\n'
   s=once(s,anchor,line+anchor)
  event('    bool bChooseWorker = false;', 'capacity','getArea() iNumAreaCitySites iNumWaterAreaCitySites iAreaBestFoundValue iWaterAreaBestFoundValue iNumSettlers iMaxSettlers bDanger bFinancialTrouble')
  event('\tif (!bDanger && !bWarBlocksExpansion && bExpansionAffordable &&','opening','bDanger bWarBlocksExpansion bExpansionAffordable bExpansionProducer kPlayer.getNumCities() getPopulation() iOpeningPopulation iPlotSettlerCount iNumSettlers iMaxSettlers iAreaBestFoundValue iExistingWorkers')
  event('\tconst int iProsperity = prosperity(context);','context','m_iGovernorType context.population context.foodPotential context.productionPotential context.commercePotential context.goodFoodPlots context.waterPlots context.seafood context.tradeRoutes context.foreignTradePotential context.culturePressure context.danger context.healthHeadroom context.happinessHeadroom context.distanceMaintenance context.connected getTradeYield(YIELD_COMMERCE)')
  event('\tif (!bInvalid)\n\t{\n\t\tm_iGovernorReputation','review','m_iGovernorType m_iGovernorCompletedTerms m_iGovernorReputation m_iGovernorBaselineProsperity iProsperity iTermTurns m_iGovernorDisruptionTurns iPerformance bInvalid')
 else:
  a=s.index('int CvPlayerAI::AI_getMinFoundValue() const')
  b=s.index('\treturn iValue;',a)
  s=s[:b]+'\tif (getenv("HARNESS_CITY_AUDIT")) HH_auditLine("minimum %d %d %d %d %d", getID(), iNetCommerce, iNetExpenses, iSolvencyPercent, iValue);\n'+s[b:]
 write(f,s)
