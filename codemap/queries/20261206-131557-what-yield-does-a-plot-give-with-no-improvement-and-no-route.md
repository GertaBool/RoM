# Query: What yield does a plot give with no improvement and no route (terrain, plot type, feature, river, lake, resource), as the start-site measure needs?

From CvPlot::calculateNatureYield(YieldTypes, TeamTypes, bool) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 24 functions.

Not expanded (calls below depth 1): CvPlot::isImpassable() const [8289] (9 below); CvPlot::isHills() const [8354] (1 below); CvPlot::isPeak() const [8355] (1 below); CvPlot::isLake() const [8190] (36 below); CvPlot::getBonusType(TeamTypes) const [8368] (6 below); CvPlot::isRiver() const [8198] (1 below)

## CvPlot::calculateNatureYield(YieldTypes, TeamTypes, bool) const [8395] CvPlot.cpp:6293-6350 (depth 0)
    6297: if (isImpassable())
    6299: return 0;
    6306: if (isHills())
    6311: if (isPeak())
    6316: if (isLake())
    6321: if (eTeam != NO_TEAM)
    6325: if (eBonus != NO_BONUS)
    6331: if (isRiver())
    6333: iYield += ((bIgnoreFeature || (getFeatureType() == NO_FEATURE)) ? GC.getTerrainInfo(getTerrainType()).getRiverYieldChange(eYield) : GC.getFeatureInfo(getFeatureType()).getRiverYieldChange(eYield));
    6336: if (isHills())
    6338: iYield += ((bIgnoreFeature || (getFeatureType() == NO_FEATURE)) ? GC.getTerrainInfo(getTerrainType()).getHillsYieldChange(eYield) : GC.getFeatureInfo(getFeatureType()).getHillsYieldChange(eYield));
    6341: if (!bIgnoreFeature)
    6343: if (getFeatureType() != NO_FEATURE)
    6349: return std::max(0, iYield);
    calls: CvPlot::isImpassable() const; CvPlot::getTerrainType() const; CvGlobals::getTerrainInfo(TerrainTypes); CvGlobals::getInstance(); CvTerrainInfo::getYield(int) const; CvPlot::isHills() const; CvGlobals::getYieldInfo(YieldTypes); CvYieldInfo::getHillsChange() const; CvPlot::isPeak() const; CvYieldInfo::getPeakChange() const; CvPlot::isLake() const; CvYieldInfo::getLakeChange() const; CvPlot::getBonusType(TeamTypes) const; CvGlobals::getBonusInfo(BonusTypes); CvBonusInfo::getYieldChange(int) const; CvPlot::isRiver() const; CvGlobals::getFeatureInfo(FeatureTypes); CvFeatureInfo::getRiverYieldChange(int) const; CvTerrainInfo::getRiverYieldChange(int) const; CvPlot::getFeatureType() const; CvFeatureInfo::getHillsYieldChange(int) const; CvTerrainInfo::getHillsYieldChange(int) const; CvFeatureInfo::getYieldChange(int) const

## CvPlot::isImpassable() const [8289] CvPlot.cpp:4206-4218 (depth 1, from CvPlot::calculateNatureYield(YieldTypes, TeamTypes, bool) const)
    4207: if (isPeak())
    4209: return true;
    4212: if (getTerrainType() == NO_TERRAIN)
    4214: return false;
    4217: return ((getFeatureType() == NO_FEATURE) ? GC.getTerrainInfo(getTerrainType()).isImpassable() : GC.getFeatureInfo(getFeatureType()).isImpassable());
    calls: CvPlot::isPeak() const; CvPlot::getTerrainType() const; CvGlobals::getTerrainInfo(TerrainTypes); CvGlobals::getFeatureInfo(FeatureTypes); CvGlobals::getInstance(); CvFeatureInfo::isImpassable() const; CvTerrainInfo::isImpassable() const; CvPlot::getFeatureType() const

## CvPlot::isLake() const [8190] CvPlot.cpp:1494-1502 (depth 1, from CvPlot::calculateNatureYield(YieldTypes, TeamTypes, bool) const)
    1496: if (pArea != NULL)
    1498: return pArea->isLake();
    1501: return false;
    calls: CvPlot::area() const; CvArea::isLake() const

## CvPlot::getBonusType(TeamTypes) const [8368] CvPlot.cpp:5740-5753 (depth 1, from CvPlot::calculateNatureYield(YieldTypes, TeamTypes, bool) const)
    5741: if (eTeam != NO_TEAM)
    5743: if (m_eBonusType != NO_BONUS)
    5745: if (!GET_TEAM(eTeam).isHasTech((TechTypes)(GC.getBonusInfo((BonusTypes)m_eBonusType).getTechReveal())) && !GET_TEAM(eTeam).isForceRevealedBonus((BonusTypes)m_eBonusType))
    5747: return NO_BONUS;
    5752: return (BonusTypes)m_eBonusType;
    calls: CvGlobals::getBonusInfo(BonusTypes); CvGlobals::getInstance(); CvBonusInfo::getTechReveal() const; CvTeam::isHasTech(TechTypes) const; CvTeam::isForceRevealedBonus(BonusTypes) const; CvTeamAI::getTeam(TeamTypes)

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvPlot::getTerrainType() const [8358] CvPlot.cpp:5543-5545 (depth 1)
    CvGlobals::getTerrainInfo(TerrainTypes) [3138] CvGlobals.cpp:1404-1408 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)
    CvTerrainInfo::getYield(int) const [4612] CvInfos.cpp:18166-18170 (depth 1)
    CvPlot::isHills() const [8354] CvPlot.cpp:5287-5289 (depth 1)
    CvGlobals::getYieldInfo(YieldTypes) [3241] CvGlobals.cpp:2011-2015 (depth 1)
    CvYieldInfo::getHillsChange() const [4581] CvInfos.cpp:17869-17871 (depth 1)
    CvPlot::isPeak() const [8355] CvPlot.cpp:5293-5295 (depth 1)
    CvYieldInfo::getPeakChange() const [4582] CvInfos.cpp:17874-17876 (depth 1)
    CvYieldInfo::getLakeChange() const [4583] CvInfos.cpp:17879-17881 (depth 1)
    CvGlobals::getBonusInfo(BonusTypes) [3144] CvGlobals.cpp:1439-1443 (depth 1)
    CvBonusInfo::getYieldChange(int) const [4509] CvInfos.cpp:16921-16925 (depth 1)
    CvPlot::isRiver() const [8198] CvPlot.cpp:1712-1714 (depth 1)
    CvGlobals::getFeatureInfo(FeatureTypes) [3147] CvGlobals.cpp:1456-1460 (depth 1)
    CvFeatureInfo::getRiverYieldChange(int) const [4558] CvInfos.cpp:17474-17478 (depth 1)
    CvTerrainInfo::getRiverYieldChange(int) const [4613] CvInfos.cpp:18173-18177 (depth 1)
    CvPlot::getFeatureType() const [8360] CvPlot.cpp:5598-5600 (depth 1)
    CvFeatureInfo::getHillsYieldChange(int) const [4559] CvInfos.cpp:17481-17485 (depth 1)
    CvTerrainInfo::getHillsYieldChange(int) const [4614] CvInfos.cpp:18180-18184 (depth 1)
    CvFeatureInfo::getYieldChange(int) const [4557] CvInfos.cpp:17467-17471 (depth 1)