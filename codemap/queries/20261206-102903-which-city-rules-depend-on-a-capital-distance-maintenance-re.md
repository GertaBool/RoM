# Query: which city rules depend on a capital: distance maintenance, resources counted through the capital, connection to the capital

From CvCity::calculateDistanceMaintenanceTimes100() const, CvPlayer::getNumAvailableBonuses(BonusTypes) const, CvCity::isConnectedToCapital(PlayerTypes) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 28 functions.

Not expanded (calls below depth 1): CvPlayer::firstCity(int*, bool) const [7322] (8 below); CvPlayer::nextCity(int*, bool) const [7323] (6 below); plotDistance(int, int, int, int) [2792] (9 below); CvGlobals::getDefineINT(char const*) const [3395] (3 below); CvMap::getWorldSize() [6582] (3 below); CvCity::getHandicapType() const [655] (8 below); CvMap::maxPlotDistance() [6653] (10 below); CvCity::isGovernmentCenter() const [789] (1 below); CvCity::plot() const [739] (7 below); CvPlayer::getCapitalCity() const [7118] (28 below); CvPlot::getOwnerPlotGroup() const [8418] (31 below); CvPlot::isConnectedToCapital(PlayerTypes) const [8177] (44 below)

## CvCity::calculateDistanceMaintenanceTimes100() const [797] CvCity.cpp:6518-6558 (depth 0)
    6528: for (pLoopCity = GET_PLAYER(getOwnerINLINE()).firstCity(&iLoop); pLoopCity != NULL; pLoopCity = GET_PLAYER(getOwnerINLINE()).nextCity(&iLoop))
    6548: if (pLoopCity->isGovernmentCenter())
    6557: return iTempMaintenance;
    calls: CvCity::getOwnerINLINE() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotDistance(int, int, int, int); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvCity::getPopulation() const; CvPlayer::getDistanceMaintenanceModifier() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getDistanceMaintenancePercent() const; CvMap::getWorldSize(); CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getDistanceMaintenancePercent() const; CvMap::maxPlotDistance(); CvCity::isGovernmentCenter() const

## CvPlayer::getNumAvailableBonuses(BonusTypes) const [7616] CvPlayer.cpp:5823-5834 (depth 0)
    5826: pPlotGroup = ((getCapitalCity() != NULL) ? getCapitalCity()->plot()->getOwnerPlotGroup() : NULL);
    5828: if (pPlotGroup != NULL)
    5830: return pPlotGroup->getNumBonuses(eBonus);
    5833: return 0;
    calls: CvCity::plot() const; CvPlayer::getCapitalCity() const; CvPlot::getOwnerPlotGroup() const; CvPlotGroup::getNumBonuses(BonusTypes) const

## CvCity::isConnectedToCapital(PlayerTypes) const [742] CvCity.cpp:5882-5884 (depth 0)
    5883: return plot()->isConnectedToCapital(ePlayer);
    calls: CvCity::plot() const; CvPlot::isConnectedToCapital(PlayerTypes) const

## CvPlot::getOwnerPlotGroup() const [8418] CvPlot.cpp:6982-6989 (depth 1, from CvPlayer::getNumAvailableBonuses(BonusTypes) const)
    6983: if (getOwnerINLINE() == NO_PLAYER)
    6985: return NULL;
    6988: return getPlotGroup(getOwnerINLINE());
    calls: CvPlot::getOwnerINLINE() const; CvPlot::getPlotGroup(PlayerTypes) const

## CvPlot::isConnectedToCapital(PlayerTypes) const [8177] CvPlot.cpp:1202-1221 (depth 1, from CvCity::isConnectedToCapital(PlayerTypes) const)
    1205: if (ePlayer == NO_PLAYER)
    1210: if (ePlayer != NO_PLAYER)
    1214: if (pCapitalCity != NULL)
    1216: return isConnectedTo(pCapitalCity);
    1220: return false;
    calls: CvPlot::getOwnerINLINE() const; CvPlayer::getCapitalCity() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::isConnectedTo(CvCity const*) const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvCity::getOwnerINLINE() const [1122] CvCity.h:705-707 (depth 1)
    CvPlayer::firstCity(int*, bool) const [7322] CvPlayer.cpp:14813-14815 (depth 1)
    CvPlayer::nextCity(int*, bool) const [7323] CvPlayer.cpp:14819-14821 (depth 1)
    CvPlayerAI::getPlayer(PlayerTypes) [8150] CvPlayerAI.h:129-133 (depth 1)
    CvCity::getX_INLINE() const [1120] CvCity.h:323-325 (depth 1)
    CvCity::getY_INLINE() const [1121] CvCity.h:330-332 (depth 1)
    plotDistance(int, int, int, int) [2792] CvGameCoreUtils.h:145-153 (depth 1)
    CvGlobals::getDefineINT(char const*) const [3395] CvGlobals.cpp:3110-3114 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)
    CvCity::getPopulation() const [755] CvCity.cpp:6035-6037 (depth 1)
    CvPlayer::getDistanceMaintenanceModifier() const [7052] CvPlayer.cpp:10836-10838 (depth 1)
    CvGlobals::getWorldInfo(WorldSizeTypes) [3798] CvGlobals.cpp:846-850 (depth 1)
    CvGlobals::getMapINLINE() [3826] CvGlobals.h:176-176 (depth 1)
    CvWorldInfo::getDistanceMaintenancePercent() const [4761] CvInfos.cpp:19984-19986 (depth 1)
    CvMap::getWorldSize() [6582] CvMap.cpp:1058-1060 (depth 1)
    CvCity::getHandicapType() const [655] CvCity.cpp:4677-4679 (depth 1)
    CvGlobals::getHandicapInfo(HandicapTypes) [3258] CvGlobals.cpp:2109-2113 (depth 1)
    CvHandicapInfo::getDistanceMaintenancePercent() const [4202] CvInfos.cpp:13879-13881 (depth 1)
    CvMap::maxPlotDistance() [6653] CvMap.cpp:968-970 (depth 1)
    CvCity::isGovernmentCenter() const [789] CvCity.cpp:6415-6417 (depth 1)
    CvCity::plot() const [739] CvCity.cpp:5864-5866 (depth 1)
    CvPlayer::getCapitalCity() const [7118] CvPlayer.cpp:11436-11438 (depth 1)
    CvPlotGroup::getNumBonuses(BonusTypes) const [8524] CvPlotGroup.cpp:204-208 (depth 1)