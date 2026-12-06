# Query: whether advanced start and the upgrade city search require that the unit can be trained or upgraded to

From CvPlayer::getAdvancedStartUnitCost(UnitTypes, bool, CvPlot*) const, CvUnit::getUpgradeCity(UnitTypes, bool, int*) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvPlayer::getAdvancedStartUnitCost(UnitTypes, bool, CvPlot*) const [7398] (293 below); CvUnit::getUpgradeCity(UnitTypes, bool, int*) const [10213] (305 below)

## CvPlayer::getAdvancedStartUnitCost(UnitTypes, bool, CvPlot*) const [7398] CvPlayer.cpp:17278-17444 (depth 0)
    17282: if (0 == getNumCities())
    17284: return -1;
    17288: if (iCost < 0)
    17290: return -1;
    17293: if (NULL == pPlot)
    17295: if (bAdd)
    17299: for (CvCity* pLoopCity = firstCity(&iLoop); NULL != pLoopCity; pLoopCity = nextCity(&iLoop))
    17301: if (pLoopCity->canTrain(eUnit))
    17304: break;
    17308: if (!bValid)
    17310: return -1;
    17314: else
    17318: if (0 == GC.getDefineINT("ADVANCED_START_ALLOW_UNITS_OUTSIDE_CITIES"))
    17322: if (NULL == pCity || pCity->getOwnerINLINE() != getID())
    17324: return -1;
    17330: else
    17332: if (pPlot->getOwnerINLINE() != getID())
    17334: return -1;
    17342: if (bAdd)
    17345: if (iMaxUnitsPerCity >= 0)
    17347: if (GC.getUnitInfo(eUnit).isMilitarySupport() && getNumMilitaryUnits() >= iMaxUnitsPerCity * getNumCities())
    17349: return -1;
    17353: if (NULL != pCity)
    17355: if (!pCity->canTrain(eUnit))
    17357: return -1;
    17360: else
    17362: if (!pPlot->canTrain(eUnit, false, false))
    17364: return -1;
    17367: if (pPlot->isImpassable() && !GC.getUnitInfo(eUnit).isCanMoveImpassable())
    17369: return -1;
    17372: if (pPlot->getFeatureType() != NO_FEATURE)
    17374: if (GC.getUnitInfo(eUnit).getFeatureImpassable(pPlot->getFeatureType()))
    17377: if (NO_TECH == eTech || !GET_TEAM(getTeam()).isHasTech(eTech))
    17379: return -1;
    17383: else
    17385: if (GC.getUnitInfo(eUnit).getTerrainImpassable(pPlot->getTerrainType()))
    17388: if (NO_TECH == eTech || !GET_TEAM(getTeam()).isHasTech(eTech))
    17390: return -1;
    17397: else
    17402: while (pUnitNode != NULL)
    17407: if (pLoopUnit->getUnitType() == eUnit)
    17413: if (!bUnitFound)
    17415: return -1;
    17421: if (0 != GC.getUnitInfo(eUnit).getAdvancedStartCostIncrease())
    17423: for (CvUnit* pLoopUnit = firstUnit(&iLoop); pLoopUnit != NULL; pLoopUnit = nextUnit(&iLoop))
    17425: if (pLoopUnit->getUnitType() == eUnit)
    17431: if (!bAdd)
    17436: if (iNumUnitType > 0)
    17443: return iCost;
    calls: CvPlayer::getNumCities() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getAdvancedStartCost() const; CvPlayer::getProductionNeeded(UnitTypes) const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvGlobals::getDefineINT(char const*) const; CvPlot::getPlotCity() const; CvCity::getOwnerINLINE() const; CvPlayer::getID() const; CvCity::getProductionModifier(UnitTypes) const; CvPlot::getOwnerINLINE() const; CvPlayer::getProductionModifier(UnitTypes) const; CvUnitInfo::isMilitarySupport() const; CvPlayer::getNumMilitaryUnits() const; CvPlot::canTrain(UnitTypes, bool, bool) const; CvUnitInfo::isCanMoveImpassable() const; CvPlot::isImpassable() const; CvPlot::getFeatureType() const; CvUnitInfo::getFeatureImpassable(int) const; CvUnitInfo::getFeaturePassableTech(int) const; CvPlayer::getTeam() const; CvTeam::isHasTech(TechTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnitInfo::getTerrainImpassable(int) const; CvPlot::getTerrainType() const; CvUnitInfo::getTerrainPassableTech(int) const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getUnitType() const; CvUnitInfo::getAdvancedStartCostIncrease() const; CvPlayer::firstUnit(int*, bool) const; CvPlayer::nextUnit(int*, bool) const

## CvUnit::getUpgradeCity(UnitTypes, bool, int*) const [10213] CvUnit.cpp:8318-8463 (depth 0)
    8319: if (eUnit == NO_UNIT)
    8321: return false;
    8327: if (GC.getCivilizationInfo(kPlayer.getCivilizationType()).getCivilizationUnits(kUnitInfo.getUnitClassType()) != eUnit)
    8329: return false;
    8332: if (!upgradeAvailable(getUnitType(), ((UnitClassTypes)(kUnitInfo.getUnitClassType()))))
    8334: return false;
    8337: if (kUnitInfo.getCargoSpace() < getCargo())
    8339: return false;
    8343: while (pUnitNode != NULL)
    8348: if (pLoopUnit->getTransportUnit() == this)
    8350: if (kUnitInfo.getSpecialCargo() != NO_SPECIALUNIT)
    8352: if (kUnitInfo.getSpecialCargo() != pLoopUnit->getSpecialUnitType())
    8354: return false;
    8358: if (kUnitInfo.getDomainCargo() != NO_DOMAIN)
    8360: if (kUnitInfo.getDomainCargo() != pLoopUnit->getDomainType())
    8362: return false;
    8376: if (bSearch)
    8386: for (int iI = 0; iI < MAX_PLAYERS; iI++)
    8390: if (kLoopPlayer.isAlive() && kLoopPlayer.getTeam() == eTeam)
    8393: for (CvCity* pLoopCity = kLoopPlayer.firstCity(&iLoop); pLoopCity != NULL; pLoopCity = kLoopPlayer.nextCity(&iLoop))
    8397: if (!bCoastalOnly || ((pWaterArea = pLoopCity->waterArea()) != NULL && !pWaterArea->isLake()))
    8400: if (pLoopCity->canTrain(eUnit, false, false, true))
    8403: if (bIgnoreDistance)
    8406: if (iSearchValue != NULL)
    8411: return pLoopCity;
    8417: if (iArea != pLoopCity->getArea() && (!bCoastalOnly || iArea != pWaterArea->getID()))
    8423: if (!generatePath(pLoopCity->plot(), 0, true))
    8428: if (iValue < iBestValue)
    8439: else
    8443: if (pClosestCity != NULL)
    8446: if (pClosestCity->canTrain(eUnit, false, false, true))
    8457: if (iSearchValue != NULL)
    8462: return pBestCity;
    calls: CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvUnitInfo::getUnitClassType() const; CvPlayer::getCivilizationType() const; CvUnit::getUnitType() const; CvUnit::upgradeAvailable(UnitTypes, UnitClassTypes, int) const; CvUnitInfo::getCargoSpace() const; CvUnit::getCargo() const; CvPlot::headUnitNode() const; CvUnit::plot() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getTransportUnit() const; CvUnitInfo::getSpecialCargo() const; CvUnit::getSpecialUnitType() const; CvUnitInfo::getDomainCargo() const; CvUnit::getDomainType() const; CvUnit::getTeam() const; CvUnit::getArea() const; CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvPlayer::isAlive() const; CvPlayer::getTeam() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvArea::isLake() const; CvCity::waterArea(bool) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotDistance(int, int, int, int); CvArea::getID() const; CvCity::getArea() const; CvCity::plot() const; CvUnit::generatePath(CvPlot const*, int, bool, int*) const; CvGlobals::getMapINLINE(); CvMap::findCity(int, int, PlayerTypes, TeamTypes, bool, bool, TeamTypes, DirectionTypes, CvCity*)
