# Query: how the AI values a plot to pillage, and what carries a resource to a city (bonus network)

From CvUnitAI::AI_pillageValue(CvPlot*, int), CvPlot::isBonusNetwork(TeamTypes) const, CvPlot::isTradeNetwork(TeamTypes) const, CvPlot::updatePlotGroupBonus(bool); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvUnitAI::AI_pillageValue(CvPlot*, int) [10455] (472 below); CvPlot::isBonusNetwork(TeamTypes) const [8284] (19 below); CvPlot::isTradeNetwork(TeamTypes) const [8285] (35 below); CvPlot::updatePlotGroupBonus(bool) [8182] (332 below)

## CvUnitAI::AI_pillageValue(CvPlot*, int) [10455] CvUnitAI.cpp:23622-23752 (depth 0)
    23633: if (!(pPlot->isOwned()))
    23635: return 0;
    23640: if (eNonObsoleteBonus != NO_BONUS)
    23645: if (iBonusValueThreshold > 0)
    23647: if (eNonObsoleteBonus == NO_BONUS)
    23649: return 0;
    23651: else if (iBonusValue < iBonusValueThreshold)
    23653: return 0;
    23671: if (pPlot->isRoute())
    23674: if (eNonObsoleteBonus != NO_BONUS)
    23679: for (iI = 0; iI < NUM_DIRECTION_TYPES; iI++)
    23683: if (pAdjacentPlot != NULL && pAdjacentPlot->getTeam() == pPlot->getTeam())
    23685: if (pAdjacentPlot->isCity())
    23690: if (!(pAdjacentPlot->isRoute()))
    23692: if (!(pAdjacentPlot->isWater()) && !(pAdjacentPlot->isImpassable()))
    23702: if (pPlot->getImprovementDuration() > ((pPlot->isWater()) ? 20 : 5))
    23706: else
    23711: if (eImprovement != NO_IMPROVEMENT)
    23713: if (pPlot->getWorkingCity() != NULL)
    23735: if (eNonObsoleteBonus != NO_BONUS)
    23737: if (GC.getImprovementInfo(eImprovement).isImprovementBonusTrade(eNonObsoleteBonus))
    23741: if (pPlot->isConnectedToCapital() && (pPlot->getPlotGroupConnectedBonus(pPlot->getOwnerINLINE(), eNonObsoleteBonus) == 1))
    23751: return iValue;
    calls: CvPlot::isOwned() const; CvPlot::getNonObsoleteBonusType(TeamTypes) const; CvPlot::getTeam() const; CvPlayerAI::AI_bonusVal(BonusTypes, int) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::getOwnerINLINE() const; CvPlot::isRoute() const; plotDirection(int, int, DirectionTypes); CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvPlot::isCity(bool, TeamTypes) const; CvPlot::isImpassable() const; CvPlot::isWater() const; CvPlot::getImprovementDuration() const; CvPlot::getImprovementType() const; CvPlot::getRevealedImprovementType(TeamTypes, bool) const; CvUnit::getTeam() const; CvPlot::getWorkingCity() const; CvPlot::calculateImprovementYieldChange(ImprovementTypes, YieldTypes, PlayerTypes, bool, bool) const; CvGlobals::getImprovementInfo(ImprovementTypes); CvGlobals::getInstance(); CvImprovementInfo::getPillageGold() const; CvImprovementInfo::isImprovementBonusTrade(int) const; CvPlot::isConnectedToCapital(PlayerTypes) const; CvPlot::getPlotGroupConnectedBonus(PlayerTypes, BonusTypes) const

## CvPlot::isBonusNetwork(TeamTypes) const [8284] CvPlot.cpp:4035-4052 (depth 0)
    4036: if (isRoute())
    4038: return true;
    4041: if (isRiverNetwork(eTeam))
    4043: return true;
    4046: if (isNetworkTerrain(eTeam))
    4048: return true;
    4051: return false;
    calls: CvPlot::isRoute() const; CvPlot::isRiverNetwork(TeamTypes) const; CvPlot::isNetworkTerrain(TeamTypes) const

## CvPlot::isTradeNetwork(TeamTypes) const [8285] CvPlot.cpp:4056-4083 (depth 0)
    4059: if (atWar(eTeam, getTeam()))
    4061: return false;
    4064: if (getBlockadedCount(eTeam) > 0)
    4066: return false;
    4069: if (isTradeNetworkImpassable(eTeam))
    4071: return false;
    4074: if (!isOwned())
    4076: if (!isRevealed(eTeam, false))
    4078: return false;
    4082: return isBonusNetwork(eTeam);
    calls: atWar(TeamTypes, TeamTypes); CvPlot::getTeam() const; CvPlot::getBlockadedCount(TeamTypes) const; CvPlot::isTradeNetworkImpassable(TeamTypes) const; CvPlot::isOwned() const; CvPlot::isRevealed(TeamTypes, bool) const; CvPlot::isBonusNetwork(TeamTypes) const

## CvPlot::updatePlotGroupBonus(bool) [8182] CvPlot.cpp:1273-1329 (depth 0)
    1281: if (!isOwned())
    1283: return;
    1288: if (pPlotGroup != NULL)
    1292: if (pPlotCity != NULL)
    1294: for (iI = 0; iI < GC.getNumBonusInfos(); ++iI)
    1296: if (!GET_TEAM(getTeam()).isBonusObsolete((BonusTypes)iI))
    1298: pPlotGroup->changeNumBonuses(((BonusTypes)iI), (pPlotCity->getFreeBonus((BonusTypes)iI) * ((bAdd) ? 1 : -1)));
    1302: if (pPlotCity->isCapital())
    1304: for (iI = 0; iI < GC.getNumBonusInfos(); ++iI)
    1306: pPlotGroup->changeNumBonuses(((BonusTypes)iI), (GET_PLAYER(getOwnerINLINE()).getBonusExport((BonusTypes)iI) * ((bAdd) ? -1 : 1)));
    1307: pPlotGroup->changeNumBonuses(((BonusTypes)iI), (GET_PLAYER(getOwnerINLINE()).getBonusImport((BonusTypes)iI) * ((bAdd) ? 1 : -1)));
    1314: if (eNonObsoleteBonus != NO_BONUS)
    1316: if (GET_TEAM(getTeam()).isHasTech((TechTypes)(GC.getBonusInfo(eNonObsoleteBonus).getTechCityTrade())))
    1318: if (isCity(true, getTeam()) || ((getImprovementType() != NO_IMPROVEMENT) && GC.getImprovementInfo(getImprovementType()).isImprovementBonusTrade(eNonObsoleteBonus)))
    1321: if ((pPlotGroup != NULL) && isBonusNetwork(getTeam()))
    1323: pPlotGroup->changeNumBonuses(eNonObsoleteBonus, ((bAdd) ? 1 : -1));
    calls: CvPlot::isOwned() const; CvPlot::getPlotGroup(PlayerTypes) const; CvPlot::getOwnerINLINE() const; CvPlot::getPlotCity() const; CvGlobals::getNumBonusInfos(); CvGlobals::getInstance(); CvPlot::getTeam() const; CvTeam::isBonusObsolete(BonusTypes) const; CvTeamAI::getTeam(TeamTypes); CvCity::getFreeBonus(BonusTypes) const; CvPlotGroup::changeNumBonuses(BonusTypes, int); CvCity::isCapital() const; CvPlayer::getBonusExport(BonusTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getBonusImport(BonusTypes) const; CvPlot::getNonObsoleteBonusType(TeamTypes) const; CvGlobals::getBonusInfo(BonusTypes); CvBonusInfo::getTechCityTrade() const; CvTeam::isHasTech(TechTypes) const; CvPlot::isCity(bool, TeamTypes) const; CvGlobals::getImprovementInfo(ImprovementTypes); CvImprovementInfo::isImprovementBonusTrade(int) const; CvPlot::getImprovementType() const; CvPlot::isBonusNetwork(TeamTypes) const
