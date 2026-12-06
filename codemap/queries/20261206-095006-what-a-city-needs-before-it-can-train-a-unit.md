# Query: what a city needs before it can train a unit

From CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 23 functions.

Not expanded (calls below depth 1): operator new(unsigned int) [2593] (3 below); CyArgsList::add(void*) [10997] (1 below); CyArgsList::add(int) [10995] (1 below); CyArgsList::makeFunctionArgs() [11004] (4 below); operator delete(void*) [2594] (3 below); CvPlayer::canTrain(UnitTypes, bool, bool, bool) const [7635] (69 below); CvCity::allUpgradesAvailable(UnitTypes, int) const [574] (216 below); CvCity::plot() const [739] (7 below); CvPlot::canTrain(UnitTypes, bool, bool) const [8154] (109 below); CvCity::isForceObsoleteUnitClassAvailable(UnitTypes) const [573] (216 below); CvCity::isPlotTrainable(UnitTypes, bool, bool) const [572] (36 below)

## CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const [579] CvCity.cpp:2224-2307 (depth 0)
    2227: if (eUnit == NO_UNIT)
    2229: return false;
    2232: if(GC.getUSE_CAN_TRAIN_CALLBACK())
    2245: if (lResult == 1)
    2247: return true;
    2251: if (!(GET_PLAYER(getOwnerINLINE()).canTrain(eUnit, bContinue, bTestVisible, bIgnoreCost)))
    2253: return false;
    2256: if (!bIgnoreUpgrades)
    2258: if (allUpgradesAvailable(eUnit) != NO_UNIT)
    2260: return false;
    2264: if (!plot()->canTrain(eUnit, bContinue, bTestVisible))
    2266: return false;
    2274: if (isForceObsoleteUnitClassAvailable(eUnit))
    2276: return false;
    2279: if (!(isPlotTrainable(eUnit, bContinue, bTestVisible)))
    2281: return false;
    2287: if(GC.getUSE_CANNOT_TRAIN_CALLBACK())
    2300: if (lResult == 1)
    2302: return false;
    2306: return true;
    calls: CvGlobals::getUSE_CAN_TRAIN_CALLBACK(); CvGlobals::getInstance(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::getOwnerINLINE() const; CvPlayer::canTrain(UnitTypes, bool, bool, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::allUpgradesAvailable(UnitTypes, int) const; CvCity::plot() const; CvPlot::canTrain(UnitTypes, bool, bool) const; CvCity::isForceObsoleteUnitClassAvailable(UnitTypes) const; CvCity::isPlotTrainable(UnitTypes, bool, bool) const; CvGlobals::getUSE_CANNOT_TRAIN_CALLBACK()

## CvGlobals::getUSE_CAN_TRAIN_CALLBACK() [3466] CvGlobals.cpp:3474-3476 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    3475: return m_iUSE_CAN_TRAIN_CALLBACK;

## CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    1572: return gGlobals;

## operator new(unsigned int) [2593] CvGameCoreDLL.cpp:15-21 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    16: if (gDLL)
    18: return gDLL->newMem(size, __FILE__, __LINE__);
    20: return malloc(size);
    calls: CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvDLLUtilityIFaceBase::newMem(…)

## CyCity::CyCity(CvCity*) [11193] CyCity.cpp:19-21 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)

## CyArgsList::CyArgsList() [11006] CyArgsList.h:16-16 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)

## CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*) [1550] CvDLLPythonIFaceBase.h:50-59 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    51: if (!pObj)
    52: return Py_None;
    58: return pyobj;

## CvDLLUtilityIFaceBase::getPythonIFace(…) [1678] not defined in the DLL (exe, SDK or declared only) (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)

## CvGlobals::getDLLIFace() [3828] CvGlobals.h:937-937 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)

## CyArgsList::add(void*) [10997] CyArgsList.cpp:22-24 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    calls: CyArgsList::push_back(void*)

## CyArgsList::add(int) [10995] CyArgsList.cpp:11-13 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    calls: CyArgsList::push_back(void*)

## CvDLLPythonIFaceBase::callFunction(…) [1545] not defined in the DLL (exe, SDK or declared only) (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)

## CyArgsList::makeFunctionArgs() [11004] CyArgsList.cpp:93-95 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    94: return gDLL->getPythonIFace()->MakeFunctionArgs(m_aList, m_iCnt);
    calls: CvDLLPythonIFaceBase::MakeFunctionArgs(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace()

## operator delete(void*) [2594] CvGameCoreDLL.cpp:24-33 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    25: if (gDLL)
    29: else
    calls: CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvDLLUtilityIFaceBase::delMem(…)

## CvCity::getOwnerINLINE() const [1122] CvCity.h:705-707 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    706: return m_eOwner;

## CvPlayer::canTrain(UnitTypes, bool, bool, bool) const [7635] CvPlayer.cpp:6844-7063 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    6857: if (GC.getCivilizationInfo(getCivilizationType()).getCivilizationUnits(eUnitClass) != eUnit)
    6859: return false;
    6862: if (!bIgnoreCost)
    6864: if (kUnit.getProductionCost() == -1)
    6866: return false;
    6870: if (GC.getGameINLINE().isOption(GAMEOPTION_ONE_CITY_CHALLENGE) && isHuman())
    6872: if (kUnit.isFound())
    6874: return false;
    6878: if (GC.getGameINLINE().isOption(GAMEOPTION_NO_ESPIONAGE))
    6880: if (kUnit.isSpy() || kUnit.getEspionagePoints() > 0)
    6882: return false;
    6886: if (!(GET_TEAM(getTeam()).isHasTech((TechTypes)(kUnit.getPrereqAndTech()))))
    6888: return false;
    6896: if (kUnit.getMaxStartEra() != NO_ERA)
    6898: if (GC.getGameINLINE().getStartEra() > kUnit.getMaxStartEra())
    6900: return false;
    6904: if (kUnit.getForceObsoleteTech() != NO_TECH)
    6906: if (GET_TEAM(getTeam()).isHasTech((TechTypes)(kUnit.getForceObsoleteTech())))
    6908: return false;
    6912: if (kUnit.getPrereqGameOption() != NO_GAMEOPTION)
    6914: if (!(GC.getGameINLINE().isOption((GameOptionTypes)kUnit.getPrereqGameOption())))
    6916: return false;
    6920: if (kUnit.getNotGameOption() != NO_GAMEOPTION)
    6922: if (GC.getGameINLINE().isOption((GameOptionTypes)kUnit.getNotGameOption()))
    6924: return false;
    6930: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    6932: if (kUnit.isPrereqOrCivics(iI))
    6935: if (GET_TEAM(getTeam()).isHasTech((TechTypes)(GC.getCivicInfo(CivicTypes(iI))).getTechPrereq()))
    6941: if (!bNoReqCivic && !bHasReqTech)
    6943: return false;
    6949: for (iI = 0; iI < GC.getNUM_UNIT_AND_TECH_PREREQS(); iI++)
    6951: if (kUnit.getPrereqAndTechs(iI) != NO_TECH)
    6953: if (!(GET_TEAM(getTeam()).isHasTech((TechTypes)(kUnit.getPrereqAndTechs(iI)))))
    6955: return false;
    6960: if (kUnit.getStateReligion() != NO_RELIGION)
    6962: if (getStateReligion() != kUnit.getStateReligion())
    6964: return false;
    6968: if (GC.getGameINLINE().isUnitClassMaxedOut(eUnitClass))
    6970: return false;
    6973: if (GET_TEAM(getTeam()).isUnitClassMaxedOut(eUnitClass))
    6975: return false;
    6978: if (isUnitClassMaxedOut(eUnitClass))
    6980: return false;
    6983: if (!bTestVisible)
    6985: if (GC.getGameINLINE().isUnitClassMaxedOut(eUnitClass, (GET_TEAM(getTeam()).getUnitClassMaking(eUnitClass) + ((bContinue) ? -1 : 0))))
    6987: return false;
    6990: if (GET_TEAM(getTeam()).isUnitClassMaxedOut(eUnitClass, (GET_TEAM(getTeam()).getUnitClassMaking(eUnitClass) + ((bContinue) ? -1 : 0))))
    6992: return false;
    6995: if (isUnitClassMaxedOut(eUnitClass, (getUnitClassMaking(eUnitClass) + ((bContinue) ? -1 : 0))))
    6997: return false;
    7000: if (GC.getGameINLINE().isNoNukes() || !GC.getGameINLINE().isNukesValid())
    7002: if (kUnit.getNukeRange() != -1)
    7004: return false;
    7008: if (kUnit.getSpecialUnitType() != NO_SPECIALUNIT)
    7010: if (!(GC.getGameINLINE().isSpecialUnitValid((SpecialUnitTypes)(kUnit.getSpecialUnitType()))))
    7012: return false;
    7023: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    7025: if (kUnit.isPrereqOrCivics(iI))
    7028: if (isCivic(CivicTypes(iI)))
    7034: if (!bNoReqCivic && !bValid)
    7036: return false;
    7039: if (kUnit.isStateReligion())
    7041: if (getStateReligion() == NO_RELIGION)
    7043: return false;
    7047: if(kUnit.isInquisitor())
    7049: if(!(isInquisitionConditions()))
    7051: return false;
    7062: return true;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getUnitClassType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvUnitInfo::getProductionCost() const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getGameINLINE(); CvPlayer::isHuman() const; CvUnitInfo::isFound() const; CvUnitInfo::getEspionagePoints() const; CvUnitInfo::isSpy() const; CvUnitInfo::getPrereqAndTech() const; CvPlayer::getTeam() const; CvTeam::isHasTech(TechTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnitInfo::getMaxStartEra() const; CvGame::getStartEra() const; CvUnitInfo::getForceObsoleteTech() const; CvUnitInfo::getPrereqGameOption() const; CvUnitInfo::getNotGameOption() const; CvGlobals::getNumCivicInfos(); CvUnitInfo::isPrereqOrCivics(int) const; CvGlobals::getCivicInfo(CivicTypes); CvCivicInfo::getTechPrereq() const; CvGlobals::getNUM_UNIT_AND_TECH_PREREQS(); CvUnitInfo::getPrereqAndTechs(int) const; CvUnitInfo::getStateReligion() const; CvPlayer::getStateReligion() const; CvGame::isUnitClassMaxedOut(UnitClassTypes, int); CvTeam::isUnitClassMaxedOut(UnitClassTypes, int) const; CvPlayer::isUnitClassMaxedOut(UnitClassTypes, int) const; CvTeam::getUnitClassMaking(UnitClassTypes) const; CvPlayer::getUnitClassMaking(UnitClassTypes) const; CvGame::isNoNukes() const; CvGame::isNukesValid() const; CvUnitInfo::getNukeRange() const; CvUnitInfo::getSpecialUnitType() const; CvGame::isSpecialUnitValid(SpecialUnitTypes); CvPlayer::isCivic(CivicTypes) const; CvUnitInfo::isStateReligion() const; CvUnitInfo::isInquisitor() const; CvPlayer::isInquisitionConditions() const

## CvPlayerAI::getPlayer(PlayerTypes) [8150] CvPlayerAI.h:129-133 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    132: return m_aPlayers[ePlayer];

## CvCity::allUpgradesAvailable(UnitTypes, int) const [574] CvCity.cpp:2060-2139 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    2078: if (iUpgradeCount > GC.getNumUnitClassInfos())
    2080: return NO_UNIT;
    2089: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    2091: if (kUnit.getUpgradeUnitClass(iI))
    2098: if (eLoopUnit != NO_UNIT)
    2104: if (eTempUnit != NO_UNIT)
    2109: else
    2117: if (iUpgradeCount > 0)
    2119: if (bUpgradeFound && bUpgradeAvailable)
    2122: return eUpgradeUnit;
    2125: if (canTrain(eUnit, false, false, false, true))
    2127: return eUnit;
    2130: else
    2132: if (bUpgradeFound && !bUpgradeUnavailable)
    2134: return eUpgradeUnit;
    2138: return NO_UNIT;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvGlobals::getNumUnitClassInfos(); CvUnitInfo::getUpgradeUnitClass(int) const; CvCivilizationInfo::getCivilizationUnits(int) const; CvCity::allUpgradesAvailable(UnitTypes, int) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const

## CvCity::plot() const [739] CvCity.cpp:5864-5866 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    5865: return GC.getMapINLINE().plotSorenINLINE(getX_INLINE(), getY_INLINE());
    calls: CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::plotSorenINLINE(int, int) const

## CvPlot::canTrain(UnitTypes, bool, bool) const [8154] CvPlot.cpp:10293-10475 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    10303: if (kUnit.isPrereqReligion())
    10305: if (NULL == pCity || pCity->getReligionCount() > 0)
    10307: return false;
    10311: if (kUnit.getPrereqReligion() != NO_RELIGION)
    10313: if (NULL == pCity || !pCity->isHasReligion((ReligionTypes)(kUnit.getPrereqReligion())))
    10315: return false;
    10319: if (kUnit.getPrereqCorporation() != NO_CORPORATION)
    10321: if (NULL == pCity || !pCity->isActiveCorporation((CorporationTypes)(kUnit.getPrereqCorporation())))
    10323: return false;
    10327: if (kUnit.isPrereqBonuses())
    10329: if (kUnit.getDomainType() == DOMAIN_SEA)
    10333: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    10337: if (pLoopPlot != NULL)
    10339: if (pLoopPlot->isWater())
    10341: if (pLoopPlot->area()->getNumTotalBonuses() > 0)
    10344: break;
    10350: if (!bValid)
    10352: return false;
    10355: else
    10357: if (area()->getNumTotalBonuses() > 0)
    10359: return false;
    10364: if (isCity())
    10366: if (kUnit.getDomainType() == DOMAIN_SEA)
    10368: if (!isWater() && !isCoastalLand(kUnit.getMinAreaSize()))
    10370: return false;
    10373: else
    10375: if (area()->getNumTiles() < kUnit.getMinAreaSize())
    10377: return false;
    10381: else
    10383: if (area()->getNumTiles() < kUnit.getMinAreaSize())
    10385: return false;
    10388: if (kUnit.getDomainType() == DOMAIN_SEA)
    10390: if (!isWater())
    10392: return false;
    10395: else if (kUnit.getDomainType() == DOMAIN_LAND)
    10397: if (isWater())
    10399: return false;
    10402: else
    10404: return false;
    10408: if (!bTestVisible)
    10410: if (kUnit.getHolyCity() != NO_RELIGION)
    10412: if (NULL == pCity || !pCity->isHolyCity(((ReligionTypes)(kUnit.getHolyCity()))))
    10414: return false;
    10418: if (kUnit.getPrereqAndBonus() != NO_BONUS)
    10420: if (NULL == pCity)
    10422: if (!isPlotGroupConnectedBonus(getOwnerINLINE(), (BonusTypes)kUnit.getPrereqAndBonus()))
    10424: return false;
    10427: else
    10429: if (!pCity->hasBonus((BonusTypes)kUnit.getPrereqAndBonus()))
    10431: return false;
    10439: for (iI = 0; iI < GC.getNUM_UNIT_PREREQ_OR_BONUSES(); ++iI)
    10441: if (kUnit.getPrereqOrBonuses(iI) != NO_BONUS)
    10445: if (NULL == pCity)
    10447: if (isPlotGroupConnectedBonus(getOwnerINLINE(), (BonusTypes)kUnit.getPrereqOrBonuses(iI)))
    10450: break;
    10453: else
    10455: if (pCity->hasBonus((BonusTypes)kUnit.getPrereqOrBonuses(iI)))
    10461: break;
    10467: if (bRequiresBonus && bNeedsBonus)
    10469: return false;
    10474: return true;
    calls: CvPlot::getPlotCity() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::isPrereqReligion() const; CvCity::getReligionCount() const; CvUnitInfo::getPrereqReligion() const; CvCity::isHasReligion(ReligionTypes) const; CvUnitInfo::getPrereqCorporation() const; CvCity::isActiveCorporation(CorporationTypes) const; CvUnitInfo::isPrereqBonuses() const; CvUnitInfo::getDomainType() const; plotDirection(int, int, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::isWater() const; CvArea::getNumTotalBonuses() const; CvPlot::area() const; CvPlot::isCity(bool, TeamTypes) const; CvUnitInfo::getMinAreaSize() const; CvPlot::isCoastalLand(int) const; CvArea::getNumTiles() const; CvUnitInfo::getHolyCity() const; CvCity::isHolyCity(ReligionTypes) const; CvUnitInfo::getPrereqAndBonus() const; CvPlot::isPlotGroupConnectedBonus(PlayerTypes, BonusTypes) const; CvPlot::getOwnerINLINE() const; CvCity::hasBonus(BonusTypes) const; CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES(); CvUnitInfo::getPrereqOrBonuses(int) const

## CvCity::isForceObsoleteUnitClassAvailable(UnitTypes) const [573] CvCity.cpp:2008-2052 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    2016: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    2018: if (kUnit.getForceObsoleteUnitClass(iI))
    2023: if (eLoopUnit != NO_UNIT)
    2025: if (canTrain(eLoopUnit, false, false, false, true))
    2027: return true;
    2032: for (iJ = 0; iJ < GC.getNumUnitClassInfos(); iJ++)
    2034: if (kLoopUnit.getUpgradeUnitClass(iJ))
    2038: if (eLoopUnit != NO_UNIT)
    2040: if (canTrain(eLoopUnit, false, false, false, true))
    2042: return true;
    2051: return false;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvGlobals::getNumUnitClassInfos(); CvUnitInfo::getForceObsoleteUnitClass(int) const; CvCivilizationInfo::getCivilizationUnits(int) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvUnitInfo::getUpgradeUnitClass(int) const

## CvCity::isPlotTrainable(UnitTypes, bool, bool) const [572] CvCity.cpp:1955-2004 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    1960: if (!bTestVisible)
    1962: if (kUnit.isStateReligion())
    1964: if (pPlayer.getStateReligion() != NO_RELIGION)
    1966: if(!(isHasReligion(pPlayer.getStateReligion())))
    1968: return false;
    1973: for (iI = 0; iI < GC.getNumBuildingClassInfos(); iI++)
    1975: if (kUnit.isPrereqBuildingClass(iI))
    1977: if(pPlayer.isBuildingClassRequiredToTrain(BuildingClassTypes(iI), eUnit))
    1979: if (!(getNumBuilding((BuildingTypes)GC.getCivilizationInfo(getCivilizationType()).getCivilizationBuildings(iI))))
    1981: return false;
    1987: if (kUnit.getPrereqBuilding() != NO_BUILDING)
    1990: if(!(getNumBuilding((BuildingTypes)(kUnit.getPrereqBuilding()))))
    1994: if ((eSpecialBuilding == NO_SPECIALBUILDING) || !(pPlayer.isSpecialBuildingNotRequired(eSpecialBuilding)))
    1996: return false;
    2003: return true;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvCity::getOwnerINLINE() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnitInfo::isStateReligion() const; CvPlayer::getStateReligion() const; CvCity::isHasReligion(ReligionTypes) const; CvGlobals::getNumBuildingClassInfos(); CvUnitInfo::isPrereqBuildingClass(int) const; CvPlayer::isBuildingClassRequiredToTrain(BuildingClassTypes, UnitTypes) const; CvCity::getCivilizationType() const; CvCity::getNumBuilding(BuildingTypes) const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvUnitInfo::getPrereqBuilding() const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getSpecialBuildingType() const; CvPlayer::isSpecialBuildingNotRequired(SpecialBuildingTypes) const

## CvGlobals::getUSE_CANNOT_TRAIN_CALLBACK() [3465] CvGlobals.cpp:3469-3471 (depth 1, from CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const)
    3470: return m_iUSE_CANNOT_TRAIN_CALLBACK;
