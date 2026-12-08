# Query: How does a team sum power per area?

From CvTeam::countPowerByArea(CvArea*) const, CvPlot::processArea(CvArea*, int); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvTeam::countPowerByArea(CvArea*) const [9343] (5 below); CvPlot::processArea(CvArea*, int) [8492] (5018 below)

## CvTeam::countPowerByArea(CvArea*) const [9343] CvTeam.cpp:3069-3087 (depth 0)
    3075: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3077: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3079: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3086: return iCount;
    calls: CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::getID() const; CvArea::getPower(PlayerTypes) const

## CvPlot::processArea(CvArea*, int) [8492] CvPlot.cpp:9068-9177 (depth 0)
    9076: if (isOwned())
    9081: if (isNOfRiver())
    9085: if (isWOfRiver())
    9090: if (getBonusType() != NO_BONUS)
    9095: if (getImprovementType() != NO_IMPROVEMENT)
    9100: for (iI = 0; iI < MAX_PLAYERS; ++iI)
    9102: if (GET_PLAYER((PlayerTypes)iI).getStartingPlot() == this)
    9112: for (iJ = 0; iJ < NUM_UNITAI_TYPES; iJ++)
    9118: for (iI = 0; iI < MAX_TEAMS; ++iI)
    9120: if (isRevealed(((TeamTypes)iI), false))
    9128: if (pCity != NULL)
    9136: for (iI = 0; iI < GC.getNumBuildingInfos(); ++iI)
    9138: if (pCity->getNumActiveBuilding((BuildingTypes)iI) > 0)
    9142: if (GC.getBuildingInfo((BuildingTypes) iI).getAreaHealth() > 0)
    9146: else
    9153: pArea->changeCleanPowerCount(pCity->getTeam(), ((GC.getBuildingInfo((BuildingTypes)iI).isAreaCleanPower()) ? iChange * pCity->getNumActiveBuilding((BuildingTypes)iI) : 0));
    9155: pArea->changeBorderObstacleCount(pCity->getTeam(), ((GC.getBuildingInfo((BuildingTypes)iI).isAreaBorderObstacle()) ? iChange * pCity->getNumActiveBuilding((BuildingTypes)iI) : 0));
    9157: for (iJ = 0; iJ < NUM_YIELD_TYPES; iJ++)
    9164: for (iI = 0; iI < NUM_UNITAI_TYPES; ++iI)
    9169: for (iI = 0; iI < MAX_PLAYERS; ++iI)
    9171: if (pArea->getTargetCity((PlayerTypes)iI) == pCity)
    calls: CvArea::changeNumTiles(int); CvPlot::isOwned() const; CvArea::changeNumOwnedTiles(int); CvPlot::isNOfRiver() const; CvArea::changeNumRiverEdges(int); CvPlot::isWOfRiver() const; CvPlot::getBonusType(TeamTypes) const; CvArea::changeNumBonuses(BonusTypes, int); CvPlot::getImprovementType() const; CvArea::changeNumImprovements(ImprovementTypes, int); CvPlayer::getStartingPlot() const; CvPlayerAI::getPlayer(PlayerTypes); CvArea::changeNumStartingPlots(int); CvArea::changePower(PlayerTypes, int); CvPlot::getUnitPower(PlayerTypes) const; CvArea::changeUnitsPerPlayer(PlayerTypes, int); PUF_isPlayer(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvArea::changeAnimalsPerPlayer(PlayerTypes, int); PUF_isAnimal(CvUnit const*, int, int); CvArea::changeNumAIUnits(PlayerTypes, UnitAITypes, int); PUF_isUnitAIType(CvUnit const*, int, int); CvPlot::isRevealed(TeamTypes, bool) const; CvArea::changeNumRevealedTiles(TeamTypes, int); CvPlot::getPlotCity() const; CvCity::getPopulation() const; CvCity::getOwnerINLINE() const; getPopulationPower(int); CvArea::changeCitiesPerPlayer(PlayerTypes, int); CvArea::changePopulationPerPlayer(PlayerTypes, int); CvGlobals::getNumBuildingInfos(); CvGlobals::getInstance(); CvCity::getNumActiveBuilding(BuildingTypes) const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getPowerValue() const; CvBuildingInfo::getAreaHealth() const; CvArea::changeBuildingGoodHealth(PlayerTypes, int); CvArea::changeBuildingBadHealth(PlayerTypes, int); CvArea::changeBuildingHappiness(PlayerTypes, int); CvBuildingInfo::getAreaHappiness() const; CvArea::changeFreeSpecialist(PlayerTypes, int); CvBuildingInfo::getAreaFreeSpecialist() const; CvArea::changeCleanPowerCount(TeamTypes, int); CvCity::getTeam() const; CvBuildingInfo::isAreaCleanPower() const; CvArea::changeBorderObstacleCount(TeamTypes, int); CvBuildingInfo::isAreaBorderObstacle() const; CvArea::changeYieldRateModifier(PlayerTypes, YieldTypes, int); CvBuildingInfo::getAreaYieldModifier(int) const; CvArea::changeNumTrainAIUnits(PlayerTypes, UnitAITypes, int); CvCity::getNumTrainUnitAI(UnitAITypes) const; CvArea::getTargetCity(PlayerTypes) const; CvArea::setTargetCity(PlayerTypes, CvCity*)
