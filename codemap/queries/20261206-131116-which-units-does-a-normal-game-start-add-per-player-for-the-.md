# Query: Which units does a normal game start add per player for the start era (defence, worker, explore), and how is the defence unit type chosen?

From CvPlayer::initFreeUnits(), CvPlayer::addFreeUnitAI(UnitAITypes, int); callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 50 functions.

Not expanded (calls below depth 1): CvGame::isOption(GameOptionTypes) const [2457] (4 below); CvPlayer::isBarbarian() const [7540] (1 below); CvGame::getNumAdvancedStartPoints() const [2338] (3 below); CvPlayer::getHandicapType() const [7168] (5 below); CvPlayer::setAdvancedStartPoints(int) [7731] (10 below); CvPlayer::getStartingPlot() const [7716] (5 below); CvMap::numPlots() const [6643] (3 below); CvMap::plotByIndex(int) const [6592] (3 below); plotDistance(int, int, int, int) [2792] (9 below); CvGlobals::getDefineINT(char const*) const [3395] (3 below); CvPlot::setRevealed(TeamTypes, bool, bool, TeamTypes, bool) [8439] (675 below); CvPlayer::getCivilizationType() const [7169] (5 below); CvGame::getStartEra() const [2443] (3 below); CvPlayer::addFreeUnit(UnitTypes, UnitAITypes) [7440] (5009 below); CvPlayer::canTrain(UnitTypes, bool, bool, bool) const [7635] (69 below); CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const [7830] (707 below)

## CvPlayer::initFreeUnits() [7422] CvPlayer.cpp:1846-1939 (depth 0)
    1851: if (GC.getGameINLINE().isOption(GAMEOPTION_ADVANCED_START) && !isBarbarian())
    1858: if (!isHuman())
    1868: if (NULL != pStartingPlot)
    1870: for (int iPlotLoop = 0; iPlotLoop < GC.getMapINLINE().numPlots(); ++iPlotLoop)
    1874: if (plotDistance(pPlot->getX_INLINE(), pPlot->getY_INLINE(), pStartingPlot->getX_INLINE(), pStartingPlot->getY_INLINE()) <= GC.getDefineINT("ADVANCED_START_SIGHT_RANGE"))
    1881: else
    1883: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    1887: if (eLoopUnit != NO_UNIT)
    1891: iFreeCount *= (GC.getEraInfo(GC.getGameINLINE().getStartEra()).getStartingUnitMultiplier() + ((!isHuman()) ? GC.getHandicapInfo(GC.getGameINLINE().getHandicapType()).getAIStartingUnitMultiplier() : 0));
    1893: for (iJ = 0; iJ < iFreeCount; iJ++)
    1903: if (!isHuman())
    1908: if (iFreeCount > 0)
    1916: if (!isHuman())
    1921: if (iFreeCount > 0)
    1929: if (!isHuman())
    1934: if (iFreeCount > 0)
    calls: CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::isBarbarian() const; CvGame::getNumAdvancedStartPoints() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAdvancedStartPointsMod() const; CvPlayer::getHandicapType() const; CvPlayer::isHuman() const; CvHandicapInfo::getAIAdvancedStartPercent() const; CvPlayer::setAdvancedStartPoints(int); CvPlayer::getStartingPlot() const; CvGlobals::getMapINLINE(); CvMap::numPlots() const; CvMap::plotByIndex(int) const; plotDistance(int, int, int, int); CvGlobals::getDefineINT(char const*) const; CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlayer::getTeam() const; CvPlot::setRevealed(TeamTypes, bool, bool, TeamTypes, bool); CvGlobals::getNumUnitClassInfos(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvCivilizationInfo::getCivilizationFreeUnitsClass(int) const; CvGame::getHandicapType() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvHandicapInfo::getAIStartingUnitMultiplier() const; CvEraInfo::getStartingUnitMultiplier() const; CvPlayer::addFreeUnit(UnitTypes, UnitAITypes); CvEraInfo::getStartingDefenseUnits() const; CvHandicapInfo::getStartingDefenseUnits() const; CvHandicapInfo::getAIStartingDefenseUnits() const; CvPlayer::addFreeUnitAI(UnitAITypes, int); CvEraInfo::getStartingWorkerUnits() const; CvHandicapInfo::getStartingWorkerUnits() const; CvHandicapInfo::getAIStartingWorkerUnits() const; CvEraInfo::getStartingExploreUnits() const; CvHandicapInfo::getStartingExploreUnits() const; CvHandicapInfo::getAIStartingExploreUnits() const

## CvPlayer::addFreeUnitAI(UnitAITypes, int) [7428] CvPlayer.cpp:1943-1998 (depth 0)
    1954: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    1958: if (eLoopUnit != NO_UNIT)
    1960: if (canTrain(eLoopUnit))
    1964: if (GC.getUnitInfo(eLoopUnit).getPrereqAndBonus() != NO_BONUS)
    1969: for (iJ = 0; iJ < GC.getNUM_UNIT_PREREQ_OR_BONUSES(); iJ++)
    1971: if (GC.getUnitInfo(eLoopUnit).getPrereqOrBonuses(iJ) != NO_BONUS)
    1977: if (bValid)
    1981: if (iValue > iBestValue)
    1991: if (eBestUnit != NO_UNIT)
    1993: for (iI = 0; iI < iCount; iI++)
    calls: CvGlobals::getNumUnitClassInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvPlayer::canTrain(UnitTypes, bool, bool, bool) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getPrereqAndBonus() const; CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES(); CvUnitInfo::getPrereqOrBonuses(int) const; CvPlayer::AI_unitValue(…); CvPlayer::addFreeUnit(UnitTypes, UnitAITypes); CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const

## CvPlayer::setAdvancedStartPoints(int) [7731] CvPlayer.cpp:9860-9872 (depth 1, from CvPlayer::initFreeUnits())
    9861: if (getAdvancedStartPoints() != iNewValue)
    9865: if (getID() == GC.getGameINLINE().getActivePlayer())
    calls: CvPlayer::getAdvancedStartPoints() const; CvGame::getActivePlayer() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace()

## CvPlot::setRevealed(TeamTypes, bool, bool, TeamTypes, bool) [8439] CvPlot.cpp:7708-7829 (depth 1, from CvPlayer::initFreeUnits())
    7717: if (isRevealed(eTeam, false) != bNewValue)
    7719: if (NULL == m_abRevealed)
    7722: for (int iI = 0; iI < MAX_TEAMS; ++iI)
    7730: if (area())
    7732: area()->changeNumRevealedTiles(eTeam, ((isRevealed(eTeam, false)) ? 1 : -1));
    7735: if (bUpdatePlotGroup)
    7737: for (iI = 0; iI < MAX_PLAYERS; ++iI)
    7739: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    7741: if (GET_PLAYER((PlayerTypes)iI).getTeam() == eTeam)
    7749: if (eTeam == GC.getGameINLINE().getActiveTeam())
    7752: if (!bDeferred)
    7760: if (!bDeferred)
    7769: if (isRevealed(eTeam, false))
    7776: if (!bTerrainOnly)
    7778: if (isRevealed(eTeam, false))
    7780: if (eFromTeam == NO_TEAM)
    7786: if (pCity != NULL)
    7791: else
    7793: if (getRevealedOwner(eFromTeam, false) == getOwnerINLINE())
    7798: if (getRevealedImprovementType(eFromTeam, false) == getImprovementType())
    7803: if (getRevealedRouteType(eFromTeam, false) == getRouteType())
    7808: if (pCity != NULL)
    7810: if (pCity->isRevealed(eFromTeam, false))
    7817: else
    7823: if (pCity != NULL)
    calls: CvPlot::getPlotCity() const; CvPlot::isRevealed(TeamTypes, bool) const; operator new[](unsigned int); CvPlot::area() const; CvArea::changeNumRevealedTiles(TeamTypes, int); CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvPlot::updatePlotGroup(PlayerTypes, bool); CvGame::getActiveTeam() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlot::deferRevealedGraphics(TeamTypes); CvPlot::updateSymbols(); CvPlot::updateFog(); CvPlot::updateVisibility(); CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvEventReporter::getInstance(); CvEventReporter::plotRevealed(CvPlot*, TeamTypes); CvPlot::setRevealedOwner(TeamTypes, PlayerTypes); CvPlot::getOwnerINLINE() const; CvPlot::getImprovementType() const; CvPlot::setRevealedImprovementType(TeamTypes, ImprovementTypes); CvPlot::getRouteType() const; CvPlot::setRevealedRouteType(TeamTypes, RouteTypes); CvCity::setRevealed(TeamTypes, bool); CvPlot::getRevealedOwner(TeamTypes, bool) const; CvPlot::getRevealedImprovementType(TeamTypes, bool) const; CvPlot::getRevealedRouteType(TeamTypes, bool) const; CvCity::isRevealed(TeamTypes, bool) const

## CvPlayer::addFreeUnit(UnitTypes, UnitAITypes) [7440] CvPlayer.cpp:2002-2069 (depth 1, from CvPlayer::initFreeUnits())
    2009: if (GC.getGameINLINE().isOption(GAMEOPTION_ONE_CITY_CHALLENGE) && isHuman())
    2011: if ((eUnitAI == UNITAI_SETTLE) || (GC.getUnitInfo(eUnit).getDefaultUnitAIType() == UNITAI_SETTLE))
    2013: if (AI_getNumAIUnits(UNITAI_SETTLE) >= 1)
    2015: return;
    2022: if (pStartingPlot != NULL)
    2026: if (isHuman())
    2030: if (lResult == 0)
    2032: if (!(GC.getUnitInfo(eUnit).isFound()))
    2036: for (iI = 0; iI < NUM_CITY_PLOTS; iI++)
    2040: if (pLoopPlot != NULL)
    2042: if (pLoopPlot->getArea() == pStartingPlot->getArea())
    2044: if (!(pLoopPlot->isImpassable()))
    2046: if (!(pLoopPlot->isUnit()))
    2048: if (!(pLoopPlot->isGoody()))
    2051: break;
    2062: if (pBestPlot == NULL)
    calls: CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::isHuman() const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getDefaultUnitAIType() const; CvPlayer::AI_getNumAIUnits(…); CvPlayer::getStartingPlot() const; CvDLLPythonIFaceBase::getMapScriptModule(…); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CvUnitInfo::isFound() const; CvGame::getSorenRandNum(int, char const*); plotCity(int, int, int); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::getArea() const; CvPlot::isImpassable() const; CvPlot::isUnit() const; CvPlot::isGoody(TeamTypes) const; CvPlayer::initUnit(UnitTypes, int, int, UnitAITypes, DirectionTypes); CvPlayerAI::AI_getNumAIUnits(UnitAITypes) const

## CvPlayer::canTrain(UnitTypes, bool, bool, bool) const [7635] CvPlayer.cpp:6844-7063 (depth 1, from CvPlayer::addFreeUnitAI(UnitAITypes, int))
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

## CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const [7830] CvPlayerAI.cpp:11419-12524 (depth 1, from CvPlayer::addFreeUnitAI(UnitAITypes, int))
    11432: if (GC.getUnitInfo(eUnit).getDomainType() != AI_unitAIDomainType(eUnitAI))
    11434: if (eUnitAI != UNITAI_ICBM)
    11436: return 0;
    11440: if (GC.getUnitInfo(eUnit).getNotUnitAIType(eUnitAI))
    11442: return 0;
    11447: if (!bValid)
    11449: switch (eUnitAI)
    11451: case UNITAI_UNKNOWN:
    11452: break;
    11454: case UNITAI_ANIMAL:
    11455: if (GC.getUnitInfo(eUnit).isAnimal())
    11459: break;
    11461: case UNITAI_SETTLE:
    11462: if (GC.getUnitInfo(eUnit).isFound())
    11466: break;
    11468: case UNITAI_WORKER:
    11469: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    11471: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    11474: break;
    11477: break;
    11479: case UNITAI_ATTACK:
    11480: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11482: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11487: break;
    11489: case UNITAI_ATTACK_CITY:
    11490: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11492: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11494: if (!(GC.getUnitInfo(eUnit).isNoCapture()))
    11500: break;
    11502: case UNITAI_COLLATERAL:
    11503: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11505: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11507: if (GC.getUnitInfo(eUnit).getCollateralDamage() > 0)
    11513: break;
    11515: case UNITAI_PILLAGE:
    11516: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11518: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11523: break;
    11525: case UNITAI_RESERVE:
    11526: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11528: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11533: break;
    11535: case UNITAI_COUNTER:
    11536: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11538: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11540: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11545: if (!bValid)
    11547: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    11549: if (GC.getUnitInfo(eUnit).getUnitClassAttackModifier(iI) > 0)
    11552: break;
    11555: if (GC.getUnitInfo(eUnit).getTargetUnitClass(iI))
    11558: break;
    11563: if (!bValid)
    11565: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    11567: if (GC.getUnitInfo(eUnit).getUnitCombatModifier(iI) > 0)
    11570: break;
    11573: if (GC.getUnitInfo(eUnit).getTargetUnitCombat(iI))
    11576: break;
    11581: if (!bValid)
    11584: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    11587: if (NO_UNITCLASS != iUnitClass && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitClass(iUnitClass))
    11590: break;
    11594: if (NO_UNITCOMBAT != iUnitCombat && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitCombat(iUnitCombat))
    11597: break;
    11603: break;
    11605: case UNITAI_CITY_DEFENSE:
    11606: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11608: if (!(GC.getUnitInfo(eUnit).isNoDefensiveBonus()))
    11610: if (GC.getUnitInfo(eUnit).getCityDefenseModifier() > 0)
    11616: break;
    11618: case UNITAI_CITY_COUNTER:
    11619: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11621: if (!(GC.getUnitInfo(eUnit).isNoDefensiveBonus()))
    11623: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11628: if (!bValid)
    11630: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    11632: if (GC.getUnitInfo(eUnit).getUnitClassDefenseModifier(iI) > 0)
    11635: break;
    11640: if (!bValid)
    11642: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    11644: if (GC.getUnitInfo(eUnit).getUnitCombatModifier(iI) > 0)
    11647: break;
    11653: break;
    11655: case UNITAI_CITY_SPECIAL:
    11656: break;
    11658: case UNITAI_PARADROP:
    11659: if (GC.getUnitInfo(eUnit).getDropRange() > 0)
    11663: break;
    11665: case UNITAI_EXPLORE:
    11671: if (GC.getUnitInfo(eUnit).getCombat() > 0 && !(GC.getUnitInfo(eUnit).isNoRevealMap()))
    11673: if (0 == AI_unitImpassableCount(eUnit))
    11681: break;
    11683: case UNITAI_MISSIONARY:
    11684: if (pArea != NULL)
    11686: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    11688: if (GC.getUnitInfo(eUnit).getReligionSpreads((ReligionTypes)iI) > 0)
    11692: if (iNeededMissionaries > 0)
    11694: if (iNeededMissionaries > countReligionSpreadUnits(pArea, ((ReligionTypes)iI)))
    11697: break;
    11703: for (iI = 0; iI < GC.getNumCorporationInfos(); iI++)
    11705: if (GC.getUnitInfo(eUnit).getCorporationSpreads((CorporationTypes)iI) > 0)
    11709: if (iNeededMissionaries > 0)
    11711: if (iNeededMissionaries > countCorporationSpreadUnits(pArea, ((CorporationTypes)iI)))
    11714: break;
    11720: break;
    11722: case UNITAI_PROPHET:
    11723: case UNITAI_ARTIST:
    11724: case UNITAI_SCIENTIST:
    11725: case UNITAI_GENERAL:
    11726: case UNITAI_MERCHANT:
    11727: case UNITAI_ENGINEER:
    11728: case UNITAI_SPY:
    11729: break;
    11731: case UNITAI_ICBM:
    11732: if (GC.getUnitInfo(eUnit).getNukeRange() != -1)
    11736: break;
    11738: case UNITAI_WORKER_SEA:
    11739: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    11741: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    11744: break;
    11747: break;
    11749: case UNITAI_ATTACK_SEA:
    11750: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11752: if (GC.getUnitInfo(eUnit).getCargoSpace() == 0)
    11754: if (!(GC.getUnitInfo(eUnit).isInvisible()) && (GC.getUnitInfo(eUnit).getInvisibleType() == NO_INVISIBLE))
    11760: break;
    11762: case UNITAI_RESERVE_SEA:
    11763: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11765: if (GC.getUnitInfo(eUnit).getCargoSpace() == 0)
    11770: break;
    11772: case UNITAI_ESCORT_SEA:
    11773: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11775: if (GC.getUnitInfo(eUnit).getCargoSpace() == 0)
    11777: if (0 == AI_unitImpassableCount(eUnit))
    11783: break;
    11785: case UNITAI_EXPLORE_SEA:
    11791: if (GC.getUnitInfo(eUnit).getCargoSpace() <= 1 && !(GC.getUnitInfo(eUnit).isNoRevealMap()))
    11798: break;
    11800: case UNITAI_ASSAULT_SEA:
    11801: case UNITAI_SETTLER_SEA:
    11802: if (GC.getUnitInfo(eUnit).getCargoSpace() > 0)
    11804: if (GC.getUnitInfo(eUnit).getSpecialCargo() == NO_SPECIALUNIT)
    11809: break;
    11811: case UNITAI_MISSIONARY_SEA:
    11812: case UNITAI_SPY_SEA:
    11813: case UNITAI_CARRIER_SEA:
    11814: case UNITAI_MISSILE_CARRIER_SEA:
    11815: if (GC.getUnitInfo(eUnit).getCargoSpace() > 0)
    11817: if (GC.getUnitInfo(eUnit).getSpecialCargo() != NO_SPECIALUNIT)
    11819: for (int i = 0; i < NUM_UNITAI_TYPES; ++i)
    11821: if (GC.getSpecialUnitInfo((SpecialUnitTypes)GC.getUnitInfo(eUnit).getSpecialCargo()).isCarrierUnitAIType(eUnitAI))
    11824: break;
    11829: break;
    11831: case UNITAI_PIRATE_SEA:
    11832: if (GC.getUnitInfo(eUnit).isAlwaysHostile() && GC.getUnitInfo(eUnit).isHiddenNationality())
    11836: break;
    11838: case UNITAI_ATTACK_AIR:
    11839: if (GC.getUnitInfo(eUnit).getAirCombat() > 0)
    11841: if (!GC.getUnitInfo(eUnit).isSuicide())
    11846: break;
    11848: case UNITAI_DEFENSE_AIR:
    11849: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11853: break;
    11855: case UNITAI_CARRIER_AIR:
    11856: if (GC.getUnitInfo(eUnit).getAirCombat() > 0)
    11858: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11863: break;
    11865: case UNITAI_MISSILE_AIR:
    11866: if (GC.getUnitInfo(eUnit).getAirCombat() > 0)
    11868: if (GC.getUnitInfo(eUnit).isSuicide())
    11873: break;
    11875: case UNITAI_ATTACK_CITY_LEMMING:
    11877: break;
    11879: default:
    11881: break;
    11885: if (!bValid)
    11887: return 0;
    11898: switch (eUnitAI)
    11900: case UNITAI_UNKNOWN:
    11901: case UNITAI_ANIMAL:
    11902: break;
    11904: case UNITAI_SETTLE:
    11906: if (GC.getDefineINT("ROM_MULTIPLAYER_FIX") <= 0)
    11909: if (iUnitClass == GC.getInfoTypeForString("UNITCLASS_PIONEER"))
    11914: else if (iUnitClass == GC.getInfoTypeForString("UNITCLASS_COLONIST") || iUnitClass == GC.getInfoTypeForString("UNITCLASS_ROMAN_COLONIST"))
    11921: break;
    11923: case UNITAI_WORKER:
    11924: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    11926: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    11932: break;
    11934: case UNITAI_ATTACK:
    11940: iFastMoverMultiplier = AI_isDoStrategy(AI_STRATEGY_FASTMOVERS) ? 3 : 1;
    11948: if (GC.getUnitInfo(eUnit).getCombatLimit() < 100)
    11953: break;
    11955: case UNITAI_ATTACK_CITY:
    11962: iFastMoverMultiplier = AI_isDoStrategy(AI_STRATEGY_FASTMOVERS) ? 4 : 1;
    11966: if (GC.getUnitInfo(eUnit).isNoDefensiveBonus())
    11970: if (GC.getUnitInfo(eUnit).getDropRange() > 0)
    11974: if (GC.getUnitInfo(eUnit).isFirstStrikeImmune())
    11988: if (GC.getUnitInfo(eUnit).getBombardRate() > 0 || (GC.getUnitInfo(eUnit).getCollateralDamageMaxUnits() > 0 && GC.getUnitInfo(eUnit).getCollateralDamage() > 0))
    12001: for (iII = 0; iII < GC.getNumUnitClassInfos(); iII++)
    12004: if (eLoopUnit != NO_UNIT)
    12006: if (GC.getUnitInfo(eLoopUnit).getDomainType() == DOMAIN_LAND)
    12011: if (iBombardRate > 0)
    12013: iTotalBombard += ((iBombardRate * iClassCount * ((GC.getUnitInfo(eLoopUnit).isIgnoreBuildingDefense()) ? 3 : 2)) / 2);
    12017: if (iBombRate > 0)
    12023: if (iCollateralDamageMaxUnits > 0 && GC.getUnitInfo(eLoopUnit).getCollateralDamage() > 0)
    12028: else if (GC.getUnitInfo(eLoopUnit).getUnitCombatCollateralImmune((UnitCombatTypes)GC.getUnitInfo(eUnit).getUnitCombatType()))
    12036: if (iThisBombard == 0)
    12040: else if ((100*iTotalBombard)/(std::max(1, (iThisBombard*AI_totalUnitAIs(UNITAI_ATTACK_CITY)))) >= GC.getDefineINT("BBAI_BOMBARD_ATTACK_CITY_MAX_STACK_FRACTION"))
    12067: if (!bNoBombardValue && !AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ))
    12072: int iBombardValue = GC.getUnitInfo(eUnit).getBombardRate() * ((GC.getUnitInfo(eUnit).isIgnoreBuildingDefense()) ? 3 : 2);
    12081: if (iTotalBombard < iGoalTotalBombard)
    12087: else
    12093: if (iActualBombardFraction < iAIDesiredBombardFraction)
    12099: else
    12105: if (iTempBombardValue > iBombardValue)
    12119: break;
    12121: case UNITAI_COLLATERAL:
    12127: break;
    12129: case UNITAI_PILLAGE:
    12132: break;
    12134: case UNITAI_RESERVE:
    12137: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12145: break;
    12147: case UNITAI_COUNTER:
    12149: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    12152: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getTargetUnitClass(iI) ? 50 : 0)) / 100);
    12154: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12160: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getTargetUnitCombat(iI) ? 50 : 0)) / 100);
    12162: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    12165: if (NO_UNITCLASS != eUnitClass && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitClass(eUnitClass))
    12171: if (NO_UNITCOMBAT != eUnitCombat && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitCombat(eUnitCombat))
    12185: if( GC.getUnitInfo(eUnit).getInterceptionProbability() > 0 )
    12197: break;
    12199: case UNITAI_CITY_DEFENSE:
    12202: break;
    12204: case UNITAI_CITY_COUNTER:
    12205: case UNITAI_CITY_SPECIAL:
    12206: case UNITAI_PARADROP:
    12209: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    12212: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getDefenderUnitClass(iI) ? 50 : 0)) / 100);
    12214: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12217: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getDefenderUnitCombat(iI) ? 50 : 0)) / 100);
    12225: if( GC.getUnitInfo(eUnit).getInterceptionProbability() > 0 )
    12237: break;
    12239: case UNITAI_EXPLORE:
    12242: if (GC.getUnitInfo(eUnit).isNoBadGoodies())
    12246: break;
    12248: case UNITAI_MISSIONARY:
    12250: if (getStateReligion() != NO_RELIGION)
    12252: if (GC.getUnitInfo(eUnit).getReligionSpreads(getStateReligion()) > 0)
    12257: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    12259: if (GC.getUnitInfo(eUnit).getReligionSpreads((ReligionTypes)iI) && hasHolyCity((ReligionTypes)iI))
    12262: break;
    12270: if (AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2))
    12276: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    12278: if (GC.getUnitInfo(eUnit).getReligionSpreads((ReligionTypes)iI))
    12285: for (iI = 0; iI < GC.getNumCorporationInfos(); ++iI)
    12287: if (hasHeadquarters((CorporationTypes)iI))
    12289: if (GC.getUnitInfo(eUnit).getCorporationSpreads(iI) > 0)
    12298: if( pArea != NULL )
    12308: break;
    12310: case UNITAI_PROPHET:
    12311: case UNITAI_ARTIST:
    12312: case UNITAI_SCIENTIST:
    12313: case UNITAI_GENERAL:
    12314: case UNITAI_MERCHANT:
    12315: case UNITAI_ENGINEER:
    12316: break;
    12318: case UNITAI_SPY:
    12320: if (GC.getUnitInfo(eUnit).isSabotage())
    12324: if (GC.getUnitInfo(eUnit).isDestroy())
    12328: if (GC.getUnitInfo(eUnit).isCounterSpy())
    12332: break;
    12334: case UNITAI_ICBM:
    12335: if (GC.getUnitInfo(eUnit).getNukeRange() != -1)
    12338: if (GC.getUnitInfo(eUnit).getAirRange() == 0)
    12342: else
    12348: break;
    12350: case UNITAI_WORKER_SEA:
    12351: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    12353: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    12359: break;
    12361: case UNITAI_ATTACK_SEA:
    12365: break;
    12367: case UNITAI_RESERVE_SEA:
    12370: break;
    12372: case UNITAI_ESCORT_SEA:
    12376: if (GC.getUnitInfo(eUnit).getNumSeeInvisibleTypes() > 0)
    12386: if (GC.getUnitInfo(eUnit).getInvisibleType() != NO_INVISIBLE)
    12393: break;
    12395: case UNITAI_EXPLORE_SEA:
    12398: if (pArea != NULL)
    12400: if (pArea->isWater())
    12402: if (pArea->getUnitsPerPlayer(BARBARIAN_PLAYER) > 0)
    12409: if (GC.getUnitInfo(eUnit).isAlwaysHostile())
    12415: break;
    12417: case UNITAI_ASSAULT_SEA:
    12418: case UNITAI_SETTLER_SEA:
    12419: case UNITAI_MISSIONARY_SEA:
    12420: case UNITAI_SPY_SEA:
    12439: break;
    12441: case UNITAI_CARRIER_SEA:
    12445: break;
    12447: case UNITAI_MISSILE_CARRIER_SEA:
    12450: break;
    12452: case UNITAI_PIRATE_SEA:
    12455: break;
    12457: case UNITAI_ATTACK_AIR:
    12462: break;
    12464: case UNITAI_DEFENSE_AIR:
    12468: break;
    12470: case UNITAI_CARRIER_AIR:
    12474: break;
    12476: case UNITAI_MISSILE_AIR:
    12480: break;
    12482: case UNITAI_ATTACK_CITY_LEMMING:
    12484: break;
    12486: default:
    12488: break;
    12491: if ((iCombatValue > 0) && ((eUnitAI == UNITAI_ATTACK) || (eUnitAI == UNITAI_ATTACK_CITY)))
    12493: if (pArea != NULL)
    12496: if (eAreaAI == AREAAI_ASSAULT || eAreaAI == AREAAI_ASSAULT_MASSING)
    12498: for (int iI = 0; iI < GC.getNumPromotionInfos(); iI++)
    12500: if (GC.getUnitInfo(eUnit).getFreePromotions(iI))
    12502: if (GC.getPromotionInfo((PromotionTypes)iI).isAmphib())
    12506: break;
    12518: if (iCombatValue > 0 && m_iAIAgenda != NO_AI_AGENDA)
    12523: return std::max(0, iValue);
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getDomainType() const; CvPlayerAI::AI_unitAIDomainType(UnitAITypes) const; CvUnitInfo::getNotUnitAIType(int) const; CvUnitInfo::getUnitAIType(int) const; CvUnitInfo::isAnimal() const; CvUnitInfo::isFound() const; CvGlobals::getNumBuildInfos(); CvUnitInfo::getBuilds(int) const; CvUnitInfo::getCombat() const; CvUnitInfo::isOnlyDefensive() const; CvUnitInfo::isNoCapture() const; CvUnitInfo::getCollateralDamage() const; CvUnitInfo::getInterceptionProbability() const; CvGlobals::getNumUnitClassInfos(); CvUnitInfo::getUnitClassAttackModifier(int) const; CvUnitInfo::getTargetUnitClass(int) const; CvGlobals::getNumUnitCombatInfos(); CvUnitInfo::getUnitCombatModifier(int) const; CvUnitInfo::getTargetUnitCombat(int) const; CvGlobals::getNumUnitInfos(); CvUnitInfo::getUnitClassType() const; CvUnitInfo::getDefenderUnitClass(int) const; CvUnitInfo::getUnitCombatType() const; CvUnitInfo::getDefenderUnitCombat(int) const; CvUnitInfo::isNoDefensiveBonus() const; CvUnitInfo::getCityDefenseModifier() const; CvUnitInfo::getUnitClassDefenseModifier(int) const; CvUnitInfo::getDropRange() const; CvUnitInfo::isNoRevealMap() const; CvPlayerAI::AI_unitImpassableCount(UnitTypes) const; CvGlobals::getNumReligionInfos(); CvUnitInfo::getReligionSpreads(int) const; CvPlayerAI::AI_neededMissionaries(CvArea*, ReligionTypes) const; CvPlayer::countReligionSpreadUnits(CvArea*, ReligionTypes, bool) const; CvGlobals::getNumCorporationInfos(); CvUnitInfo::getCorporationSpreads(int) const; CvPlayerAI::AI_neededExecutives(CvArea*, CorporationTypes) const; CvPlayer::countCorporationSpreadUnits(CvArea*, CorporationTypes, bool) const; CvUnitInfo::getNukeRange() const; CvUnitInfo::getCargoSpace() const; CvUnitInfo::getInvisibleType() const; CvUnitInfo::isInvisible() const; CvUnitInfo::getSpecialCargo() const; CvGlobals::getSpecialUnitInfo(SpecialUnitTypes); CvSpecialUnitInfo::isCarrierUnitAIType(int) const; CvUnitInfo::isHiddenNationality() const; CvUnitInfo::isAlwaysHostile() const; CvUnitInfo::getAirCombat() const; CvUnitInfo::isSuicide() const; CvGameAI::AI_combatValue(UnitTypes); CvGlobals::getGameINLINE(); CvUnitInfo::getAIWeight() const; CvUnitInfo::getMoves() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInfoTypeForString(char const*, bool) const; CvPlayerAI::AI_isDoStrategy(int) const; CvUnitInfo::getWithdrawalProbability() const; CvUnitInfo::getCombatLimit() const; CvUnitInfo::isFirstStrikeImmune() const; CvUnitInfo::getCityAttackModifier() const; CvUnitInfo::getCollateralDamageMaxUnits() const; CvUnitInfo::getBombardRate() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvPlayer::getUnitClassCount(UnitClassTypes) const; CvUnitInfo::isIgnoreBuildingDefense() const; CvUnitInfo::getBombRate() const; CvUnitInfo::getUnitCombatCollateralImmune(int) const; CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvUnitInfo::getCollateralDamageLimit() const; CvPlayerAI::AI_getUnitCombatWeight(UnitCombatTypes) const; CvPlayerAI::AI_getUnitClassWeight(UnitClassTypes) const; CvPlayer::getTeam() const; CvTeamAI::AI_getRivalAirPower() const; CvTeamAI::getTeam(TeamTypes); CvUnitInfo::isNoBadGoodies() const; CvPlayer::getStateReligion() const; CvPlayer::hasHolyCity(ReligionTypes) const; CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvPlayer::getHasReligionCount(ReligionTypes) const; CvPlayer::getNumCities() const; CvPlayer::hasHeadquarters(CorporationTypes) const; CvArea::countHasCorporation(CorporationTypes, PlayerTypes) const; CvPlayer::getID() const; CvUnitInfo::isSabotage() const; CvUnitInfo::isDestroy() const; CvUnitInfo::isCounterSpy() const; CvUnitInfo::getAirRange() const; CvUnitInfo::getEvasionProbability() const; CvUnitInfo::getNumSeeInvisibleTypes() const; CvArea::isWater() const; CvArea::getUnitsPerPlayer(PlayerTypes) const; CvArea::getAreaAIType(TeamTypes) const; CvGlobals::getNumPromotionInfos(); CvUnitInfo::getFreePromotions(int) const; CvGlobals::getPromotionInfo(PromotionTypes); CvPromotionInfo::isAmphib() const; CvPlayerAI::AI_getMilitaryRoleWeight(UnitAITypes) const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvGame::isOption(GameOptionTypes) const [2457] CvGame.cpp:6246-6248 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)
    CvGlobals::getGameINLINE() [3827] CvGlobals.h:177-177 (depth 1)
    CvPlayer::isBarbarian() const [7540] CvPlayer.cpp:3470-3472 (depth 1)
    CvGame::getNumAdvancedStartPoints() const [2338] CvGame.cpp:4670-4672 (depth 1)
    CvGlobals::getHandicapInfo(HandicapTypes) [3258] CvGlobals.cpp:2109-2113 (depth 1)
    CvHandicapInfo::getAdvancedStartPointsMod() const [4197] CvInfos.cpp:13854-13856 (depth 1)
    CvPlayer::getHandicapType() const [7168] CvPlayer.cpp:12609-12611 (depth 1)
    CvPlayer::isHuman() const [7538] CvPlayer.cpp:3435-3437 (depth 1)
    CvHandicapInfo::getAIAdvancedStartPercent() const [4250] CvInfos.cpp:14119-14121 (depth 1)
    CvPlayer::getStartingPlot() const [7716] CvPlayer.cpp:9691-9693 (depth 1)
    CvGlobals::getMapINLINE() [3826] CvGlobals.h:176-176 (depth 1)
    CvMap::numPlots() const [6643] CvMap.cpp:900-902 (depth 1)
    CvMap::plotByIndex(int) const [6592] CvMap.cpp:1123-1125 (depth 1)
    plotDistance(int, int, int, int) [2792] CvGameCoreUtils.h:145-153 (depth 1)
    CvGlobals::getDefineINT(char const*) const [3395] CvGlobals.cpp:3110-3114 (depth 1)
    CvPlot::getX_INLINE() const [8510] CvPlot.h:263-265 (depth 1)
    CvPlot::getY_INLINE() const [8511] CvPlot.h:270-272 (depth 1)
    CvPlayer::getTeam() const [7181] CvPlayer.cpp:12846-12848 (depth 1)
    CvGlobals::getNumUnitClassInfos() [3283] CvGlobals.cpp:2252-2254 (depth 1)
    CvGlobals::getCivilizationInfo(CivilizationTypes) [3152] CvGlobals.cpp:1483-1487 (depth 1)
    CvCivilizationInfo::getCivilizationUnits(int) const [4146] CvInfos.cpp:12876-12880 (depth 1)
    CvPlayer::getCivilizationType() const [7169] CvPlayer.cpp:12615-12617 (depth 1)
    CvCivilizationInfo::getCivilizationFreeUnitsClass(int) const [4147] CvInfos.cpp:12883-12887 (depth 1)
    CvGame::getHandicapType() const [2429] CvGame.cpp:5914-5916 (depth 1)
    CvGame::getStartEra() const [2443] CvGame.cpp:6095-6097 (depth 1)
    CvGlobals::getEraInfo(EraTypes) [3324] CvGlobals.cpp:2486-2490 (depth 1)
    CvHandicapInfo::getAIStartingUnitMultiplier() const [4229] CvInfos.cpp:14014-14016 (depth 1)
    CvEraInfo::getStartingUnitMultiplier() const [5221] CvInfos.cpp:25063-25065 (depth 1)
    CvEraInfo::getStartingDefenseUnits() const [5222] CvInfos.cpp:25068-25070 (depth 1)
    CvHandicapInfo::getStartingDefenseUnits() const [4226] CvInfos.cpp:13999-14001 (depth 1)
    CvHandicapInfo::getAIStartingDefenseUnits() const [4230] CvInfos.cpp:14019-14021 (depth 1)
    CvEraInfo::getStartingWorkerUnits() const [5223] CvInfos.cpp:25073-25075 (depth 1)
    CvHandicapInfo::getStartingWorkerUnits() const [4227] CvInfos.cpp:14004-14006 (depth 1)
    CvHandicapInfo::getAIStartingWorkerUnits() const [4231] CvInfos.cpp:14024-14026 (depth 1)
    CvEraInfo::getStartingExploreUnits() const [5224] CvInfos.cpp:25078-25080 (depth 1)
    CvHandicapInfo::getStartingExploreUnits() const [4228] CvInfos.cpp:14009-14011 (depth 1)
    CvHandicapInfo::getAIStartingExploreUnits() const [4232] CvInfos.cpp:14029-14031 (depth 1)
    CvGlobals::getUnitInfo(UnitTypes) [3185] CvGlobals.cpp:1673-1677 (depth 1)
    CvUnitInfo::getPrereqAndBonus() const [5852] CvInfos.cpp:4566-4568 (depth 1)
    CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES() [3402] CvGlobals.cpp:3154-3156 (depth 1)
    CvUnitInfo::getPrereqOrBonuses(int) const [5916] CvInfos.cpp:4918-4922 (depth 1)
    CvPlayer::AI_unitValue(…) [7781] not in the DLL (depth 1)