# Query: how list readers fill flags when a tag is absent, unit experience and promotion readiness, city attack from promotions, settler cost, free units, city doTurn lines

From CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool), CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, char const*, int, int), CvUnit::setExperience(int, int), CvUnit::doTurn(), CvUnit::testPromotionReady(), CvUnit::cityAttackModifier() const, CvUnit::setHasPromotion(PromotionTypes, bool), CvPlayer::getNewCityProductionValue() const, CvPlayer::initFreeUnits(), CvCity::doTurn(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 10 functions.

Not expanded (calls below depth 0): CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool) [10914] (30 below); CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, char const*, int, int) [10912] (30 below); CvUnit::setExperience(int, int) [9803] (9 below); CvUnit::doTurn() [10207] (5015 below); CvUnit::testPromotionReady() [9910] (809 below); CvUnit::cityAttackModifier() const [9741] (2 below); CvUnit::setHasPromotion(PromotionTypes, bool) [9966] (5006 below); CvPlayer::getNewCityProductionValue() const [7505] (60 below); CvPlayer::initFreeUnits() [7422] (5030 below); CvCity::doTurn() [475] (5086 below)

## CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool) [10914] CvXMLLoadUtilitySet.cpp:3082-3138 (depth 0)
    3089: if(!(0 < iInfoBaseLength))
    3096: if (gDLL->getXMLIFace()->SetToChildByTagName(m_pFXml,szRootTagName))
    3098: if (SkipToNextVal())
    3102: if (0 < iNumSibs)
    3104: if(!(iNumSibs <= iInfoBaseLength))
    3110: if (gDLL->getXMLIFace()->SetToChild(m_pFXml))
    3112: for (i=0;i<iNumSibs;i++)
    3114: if (GetChildXmlVal(szTextVal))
    3117: if (iIndexVal != -1)
    3125: if (!gDLL->getXMLIFace()->NextSibling(m_pFXml))
    3127: break;
    calls: CvGlobals::getCurrentXMLFile(); CvGlobals::getInstance(); CvString::GetCString() const; CvDLLUtilityIFaceBase::MessageBoxA(…); CvGlobals::getDLLIFace(); CvXMLLoadUtility::InitList<bool>(bool**, int, bool); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvXMLLoadUtility::SkipToNextVal(); CvDLLXmlIFaceBase::GetNumChildren(…); CvDLLXmlIFaceBase::SetToChild(…); CvXMLLoadUtility::GetChildXmlVal(char*, char*); CvXMLLoadUtility::FindInInfoClass(char const*, bool); CvXMLLoadUtility::GetNextXmlVal(bool*, bool); CvDLLXmlIFaceBase::SetToParent(…); CvDLLXmlIFaceBase::NextSibling(…)

## CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, char const*, int, int) [10912] CvXMLLoadUtilitySet.cpp:2995-3067 (depth 0)
    3004: if (0 > iInfoBaseLength)
    3013: if (gDLL->getXMLIFace()->SetToChildByTagName(m_pFXml,szRootTagName))
    3015: if (SkipToNextVal())
    3018: if (0 < iNumSibs)
    3020: if(!(iNumSibs <= iInfoBaseLength))
    3026: if (gDLL->getXMLIFace()->SetToChild(m_pFXml))
    3028: for (i=0;i<iNumSibs;i++)
    3030: if (GetChildXmlVal(szTextPosition))
    3034: if (iIndexVal != -1)
    3039: if( (iValue < -1) || (iValue >= iValueInfoBaseLength) )
    3044: } else
    3048: } else
    3054: if (!gDLL->getXMLIFace()->NextSibling(m_pFXml))
    3056: break;
    calls: CvGlobals::getCurrentXMLFile(); CvGlobals::getInstance(); CvString::GetCString() const; CvDLLUtilityIFaceBase::MessageBoxA(…); CvGlobals::getDLLIFace(); CvXMLLoadUtility::InitList<int>(int**, int, int); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvXMLLoadUtility::SkipToNextVal(); CvDLLXmlIFaceBase::GetNumChildren(…); CvDLLXmlIFaceBase::SetToChild(…); CvXMLLoadUtility::GetChildXmlVal(char*, char*); CvXMLLoadUtility::FindInInfoClass(char const*, bool); CvDLLXmlIFaceBase::SetToParent(…); CvXMLLoadUtility::GetChildXmlValByName(char*, char const*, char*); CvDLLXmlIFaceBase::NextSibling(…)

## CvUnit::setExperience(int, int) [9803] CvUnit.cpp:11336-11347 (depth 0)
    11337: if ((getExperience() != iNewValue) && (getExperience() < ((iMax == -1) ? MAX_INT : iMax)))
    11339: m_iExperience = std::min(((iMax == -1) ? MAX_INT : iMax), iNewValue);
    11342: if (IsSelected())
    calls: CvUnit::getExperience() const; CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace()

## CvUnit::doTurn() [10207] CvUnit.cpp:818-887 (depth 0)
    826: if (isBlockading())
    831: if (isSpy() && isIntruding() && !isCargo())
    834: if (NO_TEAM != eTeam)
    836: if (GET_TEAM(getTeam()).isOpenBorders(eTeam))
    840: else
    847: if (baseCombatStr() > 0)
    850: if (NO_FEATURE != eFeature)
    852: if (0 != GC.getFeatureInfo(eFeature).getTurnDamage())
    859: if (hasMoved())
    861: if (isAlwaysHeal())
    866: else
    868: if (isHurt())
    873: if (!isCargo())
    calls: CvUnit::testPromotionReady(); CvUnit::isBlockading() const; CvUnit::collectBlockadeGold(); CvUnit::isCargo() const; CvUnit::isIntruding() const; CvUnit::isSpy() const; CvPlot::getTeam() const; CvUnit::plot() const; CvTeam::isOpenBorders(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlot::getOwnerINLINE() const; CvUnit::testSpyIntercepted(PlayerTypes, int); CvUnit::baseCombatStr() const; CvPlot::getFeatureType() const; CvGlobals::getFeatureInfo(FeatureTypes); CvFeatureInfo::getTurnDamage() const; CvUnit::changeDamage(int, PlayerTypes); CvUnit::hasMoved() const; CvUnit::isAlwaysHeal() const; CvUnit::doHeal(); CvUnit::isHurt() const; CvUnit::changeFortifyTurns(int); CvUnit::changeImmobileTimer(int); CvUnit::setMadeAttack(bool); CvUnit::setMadeInterception(bool); CvUnit::setReconPlot(CvPlot*); CvUnit::setMoves(int)

## CvUnit::testPromotionReady() [9910] CvUnit.cpp:12124-12126 (depth 0)
    calls: CvUnit::getExperience() const; CvUnit::setPromotionReady(bool); CvUnit::canAcquirePromotionAny() const; CvUnit::experienceNeeded() const

## CvUnit::cityAttackModifier() const [9741] CvUnit.cpp:10174-10176 (depth 0)
    10175: return (m_pUnitInfo->getCityAttackModifier() + getExtraCityAttackPercent());
    calls: CvUnitInfo::getCityAttackModifier() const; CvUnit::getExtraCityAttackPercent() const

## CvUnit::setHasPromotion(PromotionTypes, bool) [9966] CvUnit.cpp:12824-12924 (depth 0)
    12836: if (isSpy() && !GC.getDefineINT("SS_ENABLED") && !GC.getPromotionInfo(eIndex).isEnemyRoute())
    12841: if (isHasPromotion(eIndex) != bNewValue && canPromote)
    12849: iChange = ((isHasPromotion(eIndex)) ? 1 : -1);
    12851: changeBlitzCount((GC.getPromotionInfo(eIndex).isBlitz()) ? iChange : 0);
    12852: changeAmphibCount((GC.getPromotionInfo(eIndex).isAmphib()) ? iChange : 0);
    12853: changeRiverCount((GC.getPromotionInfo(eIndex).isRiver()) ? iChange : 0);
    12854: changeEnemyRouteCount((GC.getPromotionInfo(eIndex).isEnemyRoute()) ? iChange : 0);
    12855: changeAlwaysHealCount((GC.getPromotionInfo(eIndex).isAlwaysHeal()) ? iChange : 0);
    12856: changeHillsDoubleMoveCount((GC.getPromotionInfo(eIndex).isHillsDoubleMove()) ? iChange : 0);
    12857: changeImmuneToFirstStrikesCount((GC.getPromotionInfo(eIndex).isImmuneToFirstStrikes()) ? iChange : 0);
    12888: for (iI = 0; iI < GC.getNumTerrainInfos(); iI++)
    12892: changeTerrainDoubleMoveCount(((TerrainTypes)iI), ((GC.getPromotionInfo(eIndex).getTerrainDoubleMove(iI)) ? iChange : 0));
    12895: for (iI = 0; iI < GC.getNumFeatureInfos(); iI++)
    12899: changeFeatureDoubleMoveCount(((FeatureTypes)iI), ((GC.getPromotionInfo(eIndex).getFeatureDoubleMove(iI)) ? iChange : 0));
    12902: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12907: for (iI = 0; iI < NUM_DOMAIN_TYPES; iI++)
    12912: if (IsSelected())
    12919: if (!isGraphicsPagedOut())
    calls: CvGlobals::getPromotionInfo(PromotionTypes); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPromotionInfo::isEnemyRoute() const; CvUnit::isSpy() const; CvUnit::isHasPromotion(PromotionTypes) const; CvPromotionInfo::isBlitz() const; CvUnit::changeBlitzCount(int); CvPromotionInfo::isAmphib() const; CvUnit::changeAmphibCount(int); CvPromotionInfo::isRiver() const; CvUnit::changeRiverCount(int); CvUnit::changeEnemyRouteCount(int); CvPromotionInfo::isAlwaysHeal() const; CvUnit::changeAlwaysHealCount(int); CvPromotionInfo::isHillsDoubleMove() const; CvUnit::changeHillsDoubleMoveCount(int); CvPromotionInfo::isImmuneToFirstStrikes() const; CvUnit::changeImmuneToFirstStrikesCount(int); CvPromotionInfo::getVisibilityChange() const; CvUnit::changeExtraVisibilityRange(int); CvPromotionInfo::getMovesChange() const; CvUnit::changeExtraMoves(int); CvPromotionInfo::getMoveDiscountChange() const; CvUnit::changeExtraMoveDiscount(int); CvPromotionInfo::getAirRangeChange() const; CvUnit::changeExtraAirRange(int); CvPromotionInfo::getInterceptChange() const; CvUnit::changeExtraIntercept(int); CvPromotionInfo::getEvasionChange() const; CvUnit::changeExtraEvasion(int); CvPromotionInfo::getFirstStrikesChange() const; CvUnit::changeExtraFirstStrikes(int); CvPromotionInfo::getChanceFirstStrikesChange() const; CvUnit::changeExtraChanceFirstStrikes(int); CvPromotionInfo::getWithdrawalChange() const; CvUnit::changeExtraWithdrawal(int); CvPromotionInfo::getCollateralDamageChange() const; CvUnit::changeExtraCollateralDamage(int); CvPromotionInfo::getBombardRateChange() const; CvUnit::changeExtraBombardRate(int); CvPromotionInfo::getEnemyHealChange() const; CvUnit::changeExtraEnemyHeal(int); CvPromotionInfo::getNeutralHealChange() const; CvUnit::changeExtraNeutralHeal(int); CvPromotionInfo::getFriendlyHealChange() const; CvUnit::changeExtraFriendlyHeal(int); CvPromotionInfo::getSameTileHealChange() const; CvUnit::changeSameTileHeal(int); CvPromotionInfo::getAdjacentTileHealChange() const; CvUnit::changeAdjacentTileHeal(int); CvPromotionInfo::getCombatPercent() const; CvUnit::changeExtraCombatPercent(int); CvPromotionInfo::getCityAttackPercent() const; CvUnit::changeExtraCityAttackPercent(int); CvPromotionInfo::getCityDefensePercent() const; CvUnit::changeExtraCityDefensePercent(int); CvPromotionInfo::getHillsAttackPercent() const; CvUnit::changeExtraHillsAttackPercent(int); CvPromotionInfo::getHillsDefensePercent() const; CvUnit::changeExtraHillsDefensePercent(int); CvPromotionInfo::getRevoltProtection() const; CvUnit::changeRevoltProtection(int); CvPromotionInfo::getCollateralDamageProtection() const; CvUnit::changeCollateralDamageProtection(int); CvPromotionInfo::getPillageChange() const; CvUnit::changePillageChange(int); CvPromotionInfo::getUpgradeDiscount() const; CvUnit::changeUpgradeDiscount(int); CvPromotionInfo::getExperiencePercent() const; CvUnit::changeExperiencePercent(int); CvPromotionInfo::getKamikazePercent() const; CvUnit::changeKamikazePercent(int); CvPromotionInfo::getCargoChange() const; CvUnit::changeCargoSpace(int); CvGlobals::getNumTerrainInfos(); CvPromotionInfo::getTerrainAttackPercent(int) const; CvUnit::changeExtraTerrainAttackPercent(TerrainTypes, int); CvPromotionInfo::getTerrainDefensePercent(int) const; CvUnit::changeExtraTerrainDefensePercent(TerrainTypes, int); CvPromotionInfo::getTerrainDoubleMove(int) const; CvUnit::changeTerrainDoubleMoveCount(TerrainTypes, int); CvGlobals::getNumFeatureInfos(); CvPromotionInfo::getFeatureAttackPercent(int) const; CvUnit::changeExtraFeatureAttackPercent(FeatureTypes, int); CvPromotionInfo::getFeatureDefensePercent(int) const; CvUnit::changeExtraFeatureDefensePercent(FeatureTypes, int); CvPromotionInfo::getFeatureDoubleMove(int) const; CvUnit::changeFeatureDoubleMoveCount(FeatureTypes, int); CvGlobals::getNumUnitCombatInfos(); CvPromotionInfo::getUnitCombatModifierPercent(int) const; CvUnit::changeExtraUnitCombatModifier(UnitCombatTypes, int); CvPromotionInfo::getDomainModifierPercent(int) const; CvUnit::changeExtraDomainModifier(DomainTypes, int); CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvDLLEntity::isGraphicsPagedOut() const; CvDLLEntity::getUnitEntity(); CvDLLEntityIFaceBase::updatePromotionLayers(…); CvDLLUtilityIFaceBase::getEntityIFace(…)

## CvPlayer::getNewCityProductionValue() const [7505] CvPlayer.cpp:23675-23705 (depth 0)
    23677: for (int iJ = 0; iJ < GC.getNumBuildingClassInfos(); iJ++)
    23681: if (NO_BUILDING != eBuilding)
    23683: if (GC.getBuildingInfo(eBuilding).getFreeStartEra() != NO_ERA)
    23685: if (GC.getGameINLINE().getStartEra() >= GC.getBuildingInfo(eBuilding).getFreeStartEra())
    23699: for (int i = 1; i <= iPopulation; ++i)
    23704: return iValue;
    calls: CvGlobals::getNumBuildingClassInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvPlayer::getCivilizationType() const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getFreeStartEra() const; CvGame::getStartEra() const; CvGlobals::getGameINLINE(); CvPlayer::getProductionNeeded(BuildingTypes) const; CvPlayer::getProductionModifier(BuildingTypes) const; CvGlobals::getDefineINT(char const*) const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getGrowthPercent() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getFreePopulation() const; CvPlayer::getGrowthThreshold(int) const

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

## CvCity::doTurn() [475] CvCity.cpp:1230-1422 (depth 0)
    1236: if (!isBombarded())
    1270: if (!isDisorder())
    1272: for (iI = 0; iI < NUM_CITY_PLOTS; iI++)
    1276: if (pLoopPlot != NULL)
    1278: if (pLoopPlot->getWorkingCity() == this)
    1280: if (pLoopPlot->isBeingWorked())
    1289: if (getCultureUpdateTimer() > 0)
    1294: if (getOccupationTimer() > 0)
    1299: if (getHurryAngerTimer() > 0)
    1309: if( getRevRequestAngerTimer() > 0 )
    1314: if (getRevSuccessTimer() > 0)
    1322: if (getConscriptAngerTimer() > 0)
    1327: if (getDefyResolutionAngerTimer() > 0)
    1332: if (getHappinessTimer() > 0)
    1337: if (getEspionageHealthCounter() > 0)
    1342: if (getEspionageHappinessCounter() > 0)
    1347: if (isOccupation() || (angryPopulation() > 0) || (healthRate() < 0))
    1351: else if ((getPopulation() >= GC.getDefineINT("WE_LOVE_THE_KING_POPULATION_MIN_POPULATION")) && (GC.getGameINLINE().getSorenRandNum(GC.getDefineINT("WE_LOVE_THE_KING_RAND"), "Do We Love The King?") < getPopulation()))
    1355: else
    1370: for (iI = 0; iI < NUM_YIELD_TYPES; iI++)
    1377: for (iJ = 0; iJ < NUM_CITY_PLOTS; iJ++)
    1379: if (isWorkingPlot(iJ))
    1383: if (pPlot != NULL)
    1390: for (iJ = 0; iJ < GC.getNumSpecialistInfos(); iJ++)
    1395: for (iJ = 0; iJ < GC.getNumBuildingInfos(); iJ++)
    1406: for (iI = 0; iI < NUM_COMMERCE_TYPES; iI++)
    1415: for (iI = 0; iI < GC.getNumBonusInfos(); iI++)
    1417: FAssert(isNoBonus((BonusTypes)iI) || getNumBonuses((BonusTypes)iI) >= ((isConnectedToCapital()) ? (GET_PLAYER(getOwnerINLINE()).getBonusImport((BonusTypes)iI) - GET_PLAYER(getOwnerINLINE()).getBonusExport((BonusTypes)iI)) : 0));
    calls: CvCity::isBombarded() const; CvCity::changeDefenseDamage(int); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvCity::getDefenseDamage() const; CvCity::setLastDefenseDamage(int); CvCity::setBombarded(bool); CvCity::setPlundered(bool); CvCity::setDrafted(bool); CvCity::setAirliftTargeted(bool); CvCity::setCurrAirlift(int); CvCity::AI_doTurn(…); CvCity::doCheckProduction(); CvCity::doGrowth(); CvCity::doCulture(); CvCity::doPlotCulture(bool, PlayerTypes, int); CvCity::getCommerceRate(CommerceTypes) const; CvCity::getOwnerINLINE() const; CvCity::doProduction(bool); CvCity::doDecay(); CvCity::doReligion(); CvCity::doGreatPeople(); CvCity::doMeltdown(); CvCity::updateEspionageVisibility(bool); CvCity::isDisorder() const; CvCity::getCityIndexPlot(int) const; CvPlot::getWorkingCity() const; CvPlot::isBeingWorked() const; CvPlot::doImprovement(); CvCity::getCultureUpdateTimer() const; CvCity::changeCultureUpdateTimer(int); CvCity::getOccupationTimer() const; CvCity::changeOccupationTimer(int); CvCity::getHurryAngerTimer() const; CvCity::changeHurryAngerTimer(int); CvCity::getRevRequestAngerTimer() const; CvCity::changeRevRequestAngerTimer(int); CvCity::getRevSuccessTimer() const; CvCity::changeRevSuccessTimer(int); CvCity::getConscriptAngerTimer() const; CvCity::changeConscriptAngerTimer(int); CvCity::getDefyResolutionAngerTimer() const; CvCity::changeDefyResolutionAngerTimer(int); CvCity::getHappinessTimer() const; CvCity::changeHappinessTimer(int); CvCity::getEspionageHealthCounter() const; CvCity::changeEspionageHealthCounter(int); CvCity::getEspionageHappinessCounter() const; CvCity::changeEspionageHappinessCounter(int); CvCity::angryPopulation(int) const; CvCity::healthRate(bool, int) const; CvCity::isOccupation() const; CvCity::setWeLoveTheKingDay(bool); CvCity::getPopulation() const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvEventReporter::getInstance(); CvEventReporter::cityDoTurn(CvCity*, PlayerTypes); CvCityAI::AI_doTurn()
