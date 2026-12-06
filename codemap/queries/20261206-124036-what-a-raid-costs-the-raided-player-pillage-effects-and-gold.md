# Query: what a raid costs the raided player: pillage effects and gold, worker rebuild time, improvement yields and growth, captured units, happiness, deal cancellation

From CvUnit::pillage(), CvUnit::workRate(bool) const, CvPlot::getBuildTime(BuildTypes) const, CvPlot::calculateImprovementYieldChange(ImprovementTypes, YieldTypes, PlayerTypes, bool, bool) const, CvDeal::isCancelable(PlayerTypes, CvWString*), CvDeal::turnsToCancel(PlayerTypes), CvCity::angryPopulation(int) const, CvCity::unhappyLevel(int) const, CvCity::happyLevel() const, CvPlot::doImprovementUpgrade(), CvUnit::kill(bool, PlayerTypes), CvPlot::getUpgradeTimeLeft(ImprovementTypes, PlayerTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 12 functions.

Not expanded (calls below depth 0): CvUnit::pillage() [10137] (5006 below); CvUnit::workRate(bool) const [10239] (33 below); CvPlot::getBuildTime(BuildTypes) const [8215] (18 below); CvPlot::calculateImprovementYieldChange(ImprovementTypes, YieldTypes, PlayerTypes, bool, bool) const [8398] (217 below); CvDeal::isCancelable(PlayerTypes, CvWString*) [1915] (59 below); CvDeal::turnsToCancel(PlayerTypes) [1916] (9 below); CvCity::angryPopulation(int) const [690] (156 below); CvCity::unhappyLevel(int) const [688] (144 below); CvCity::happyLevel() const [689] (103 below); CvPlot::doImprovementUpgrade() [8422] (5009 below); CvUnit::kill(bool, PlayerTypes) [10149] (5006 below); CvPlot::getUpgradeTimeLeft(ImprovementTypes, PlayerTypes) const [8314] (21 below)

## CvUnit::pillage() [10137] CvUnit.cpp:5420-5590 (depth 0)
    5429: if (!canPillage(pPlot))
    5431: return false;
    5434: if (pPlot->isOwned())
    5437: if (!isEnemy(pPlot->getTeam(), pPlot))
    5439: if ((pPlot->getImprovementType() == NO_IMPROVEMENT) || (pPlot->getOwnerINLINE() != getOwnerINLINE()))
    5441: return false;
    5446: if (pPlot->isWater())
    5454: if (NULL != pInterceptor)
    5463: return false;
    5467: if (pPlot->getImprovementType() != NO_IMPROVEMENT)
    5471: if (pPlot->getTeam() != getTeam())
    5490: if (iPillageGold > 0)
    5499: if (GC.getDefineINT("IDW_ENABLED") && GC.getDefineINT("IDW_PILLAGE_INFLUENCE_ENABLED"))
    5501: if (atWar(pPlot->getTeam(), getTeam()))
    5522: if (fInfluenceRatio > 0.0f)
    5536: if (pPlot->isOwned())
    5545: if (fInfluenceRatio > 0.0f)
    5564: else if (pPlot->isRoute())
    5572: if (pPlot->isActiveVisible(false))
    5584: if (eTempImprovement != NO_IMPROVEMENT || eTempRoute != NO_ROUTE)
    5589: return true;
    calls: CvWString::CvWString(); CvUnit::plot() const; CvUnit::canPillage(CvPlot const*) const; CvWString::~CvWString(); CvPlot::isOwned() const; CvPlot::getTeam() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvPlot::getImprovementType() const; CvPlot::getOwnerINLINE() const; CvUnit::getOwnerINLINE() const; CvPlot::isWater() const; CvUnit::bestSeaPillageInterceptor(CvUnit*, int) const; CvGlobals::getCOMBAT_DIE_SIDES(); CvGlobals::getInstance(); CvUnit::setMadeAttack(bool); CvUnit::withdrawalProbability() const; CvUnit::changeExtraWithdrawal(int); CvUnit::attack(CvPlot*, bool); CvUnit::getTeam() const; operator new(unsigned int); CyPlot::CyPlot(CvPlot*); CyUnit::CyUnit(CvUnit*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyPlot>(CyPlot*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::makePythonObject<class CyUnit>(CyUnit*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvGlobals::getDefineINT(char const*) const; atWar(TeamTypes, TeamTypes); CvUnit::doPillageInfluence(); CvPlayer::changeGold(int); CvPlayerAI::getPlayer(PlayerTypes); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getImprovementInfo(ImprovementTypes); CvInfoBase::getTextKeyWide() const; CvWString::CvWString(char const*); CvWString::operator=(CvWString const&); CvWString::Format(unsigned short const*, ...); CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvWString::CvWString(CvWString const&); CvUnit::getButton() const; CvUnit::getNameKey() const; CvUnit::getVisualCivAdjective(TeamTypes) const; CvImprovementInfo::getImprovementPillage() const; CvPlot::setImprovementType(ImprovementTypes); CvPlot::isRoute() const; CvPlot::getRouteType() const; CvPlot::setRouteType(RouteTypes, bool); CvGlobals::getMOVE_DENOMINATOR(); CvUnit::changeMoves(int); CvPlot::isActiveVisible(bool) const; CvMissionDefinition::CvMissionDefinition(); CvDLLUtilityIFaceBase::getSecsPerTurn(…); CvGlobals::getMissionInfo(MissionTypes); CvMissionInfo::getTime() const; CvMissionDefinition::setMissionTime(float); CvMissionDefinition::setMissionType(MissionTypes); CvMissionDefinition::setPlot(CvPlot const*); CvMissionDefinition::setUnit(BattleUnitTypes, CvUnit*); addEntityMission(CvMissionDefinition const*); CvEventReporter::getInstance(); CvEventReporter::unitPillage(CvUnit*, ImprovementTypes, RouteTypes, PlayerTypes)

## CvUnit::workRate(bool) const [10239] CvUnit.cpp:8789-8805 (depth 0)
    8792: if (!bMax)
    8794: if (!canMove())
    8796: return 0;
    8803: const int iAIMod = bApplyAI ? GC.getHandicapInfo(GC.getGameINLINE().getHandicapType()).getAIWorkRateModifier() : 0;
    8804: return AICivicPolicy::scaledWorkRate(iRate, GET_PLAYER(getOwnerINLINE()).getWorkerSpeedModifier(), iAIMod, bApplyAI);
    calls: CvUnit::canMove() const; CvUnitInfo::getWorkRate() const; CvUnit::isBarbarian() const; CvUnit::isHuman() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvHandicapInfo::getAIWorkRateModifier() const; AICivicPolicy::scaledWorkRate(int, int, int, bool); CvPlayer::getWorkerSpeedModifier() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const

## CvPlot::getBuildTime(BuildTypes) const [8215] CvPlot.cpp:2598-2620 (depth 0)
    2605: if (getFeatureType() != NO_FEATURE)
    2619: return iTime;
    calls: CvGlobals::getBuildInfo(BuildTypes); CvGlobals::getInstance(); CvBuildInfo::getTime() const; CvPlot::getFeatureType() const; CvBuildInfo::getFeatureTime(int) const; CvGlobals::getTerrainInfo(TerrainTypes); CvTerrainInfo::getBuildModifier() const; CvPlot::getTerrainType() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getBuildPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getBuildPercent() const

## CvPlot::calculateImprovementYieldChange(ImprovementTypes, YieldTypes, PlayerTypes, bool, bool) const [8398] CvPlot.cpp:6370-6450 (depth 0)
    6380: if (isRiverSide())
    6385: if (isHills())
    6390: if ((bOptimal) ? true : isIrrigationAvailable())
    6395: if (bOptimal)
    6399: for (iI = 0; iI < GC.getNumRouteInfos(); ++iI)
    6406: else
    6410: if( bBestRoute && ePlayer != NO_PLAYER )
    6415: if (eRoute != NO_ROUTE)
    6421: if (bOptimal || ePlayer == NO_PLAYER)
    6423: for (iI = 0; iI < GC.getNumTechInfos(); ++iI)
    6428: for (iI = 0; iI < GC.getNumCivicInfos(); ++iI)
    6433: else
    6439: if (ePlayer != NO_PLAYER)
    6443: if (eBonus != NO_BONUS)
    6449: return iYield;
    calls: CvGlobals::getImprovementInfo(ImprovementTypes); CvGlobals::getInstance(); CvImprovementInfo::getYieldChange(int) const; CvPlot::isRiverSide() const; CvImprovementInfo::getRiverSideYieldChange(int) const; CvPlot::isHills() const; CvImprovementInfo::getHillsYieldChange(int) const; CvPlot::isIrrigationAvailable(bool) const; CvImprovementInfo::getIrrigatedYieldChange(int) const; CvGlobals::getNumRouteInfos(); CvImprovementInfo::getRouteYieldChanges(int, int) const; CvPlot::getRouteType() const; CvGlobals::getMapINLINE(); CvMap::plotSorenINLINE(int, int) const; CvPlayer::getBestRoute(CvPlot*) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvGlobals::getNumTechInfos(); CvImprovementInfo::getTechYieldChanges(int, int) const; CvGlobals::getNumCivicInfos(); CvGlobals::getCivicInfo(CivicTypes); CvCivicInfo::getImprovementYieldChanges(int, int) const; CvPlayer::getImprovementYieldChange(ImprovementTypes, YieldTypes) const; CvPlayer::getTeam() const; CvTeam::getImprovementYieldChange(ImprovementTypes, YieldTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlot::getBonusType(TeamTypes) const; CvImprovementInfo::getImprovementBonusYield(int, int) const

## CvDeal::isCancelable(PlayerTypes, CvWString*) [1915] CvDeal.cpp:1280-1296 (depth 0)
    1281: if (isUncancelableVassalDeal(eByPlayer, pszReason))
    1283: return false;
    1287: if (pszReason)
    1289: if (iTurns > 0)
    1295: return (iTurns <= 0);
    calls: CvDeal::isUncancelableVassalDeal(PlayerTypes, CvWString*) const; CvDeal::turnsToCancel(PlayerTypes); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvWString::CvWString(char const*); CvWString::~CvWString(); CvWString::operator=(CvWString const&)

## CvDeal::turnsToCancel(PlayerTypes) [1916] CvDeal.cpp:1299-1301 (depth 0)
    1300: return (getInitialGameTurn() + GC.getDefineINT("PEACE_TREATY_LENGTH") - GC.getGameINLINE().getGameTurn());
    calls: CvDeal::getInitialGameTurn() const; CvGame::getGameTurn(); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE()

## CvCity::angryPopulation(int) const [690] CvCity.cpp:5190-5194 (depth 0)
    5193: return range((unhappyLevel(iExtra) - happyLevel()), 0, (getPopulation() + iExtra));
    calls: CvCity::unhappyLevel(int) const; CvCity::happyLevel() const; CvCity::getPopulation() const; range(int, int, int)

## CvCity::unhappyLevel(int) const [688] CvCity.cpp:5091-5146 (depth 0)
    5098: if (!isNoUnhappiness())
    5121: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    5145: return std::max(0, iUnhappiness);
    calls: CvCity::isNoUnhappiness() const; CvCity::getOvercrowdingPercentAnger(int) const; CvCity::getNoMilitaryPercentAnger() const; CvCity::getCulturePercentAnger() const; CvCity::getReligionPercentAnger() const; CvCity::getHurryPercentAnger(int) const; CvCity::getConscriptPercentAnger(int) const; CvCity::getDefyResolutionPercentAnger(int) const; CvCity::getWarWearinessPercentAnger() const; CvCity::getRevRequestPercentAnger(int) const; CvCity::getRevIndexPercentAnger(int) const; CvGlobals::getNumCivicInfos(); CvGlobals::getInstance(); CvCity::getOwnerINLINE() const; CvPlayer::getCivicPercentAnger(CivicTypes, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getPopulation() const; CvGlobals::getPERCENT_ANGER_DIVISOR(); CvCity::getLargestCityHappiness() const; CvCity::getMilitaryHappiness() const; CvCity::getCurrentStateReligionHappiness() const; CvCity::getBuildingBadHappiness() const; CvCity::getExtraBuildingBadHappiness() const; CvCity::getFeatureBadHappiness() const; CvCity::getBonusBadHappiness() const; CvCity::getReligionBadHappiness() const; CvCity::getCommerceHappiness() const; CvArea::getBuildingHappiness(PlayerTypes) const; CvCity::area() const; CvPlayer::getBuildingHappiness() const; CvCity::getExtraHappiness() const; CvPlayer::getExtraHappiness() const; CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getHappyBonus() const; CvCity::getVassalUnhappiness() const; CvCity::getEspionageHappinessCounter() const

## CvCity::happyLevel() const [689] CvCity.cpp:5150-5186 (depth 0)
    5179: if (getHappinessTimer() > 0)
    5185: return std::max(0, iHappiness);
    calls: CvCity::getRevSuccessHappiness() const; CvCity::getLargestCityHappiness() const; CvCity::getMilitaryHappiness() const; CvCity::getCurrentStateReligionHappiness() const; CvCity::getBuildingGoodHappiness() const; CvCity::getExtraBuildingGoodHappiness() const; CvCity::getFeatureGoodHappiness() const; CvCity::getBonusGoodHappiness() const; CvCity::getReligionGoodHappiness() const; CvCity::getCommerceHappiness() const; CvArea::getBuildingHappiness(PlayerTypes) const; CvCity::area() const; CvCity::getOwnerINLINE() const; CvPlayer::getBuildingHappiness() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getExtraHappiness() const; CvPlayer::getExtraHappiness() const; CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvHandicapInfo::getHappyBonus() const; CvCity::getVassalHappiness() const; CvCity::getHappinessTimer() const; CvGlobals::getDefineINT(char const*) const

## CvPlot::doImprovementUpgrade() [8422] CvPlot.cpp:710-730 (depth 0)
    711: if (getImprovementType() != NO_IMPROVEMENT)
    714: if (eImprovementUpdrade != NO_IMPROVEMENT)
    716: if (isOwned() && (isBeingWorked() || GC.getImprovementInfo(eImprovementUpdrade).isOutsideBorders()))
    723: if (getUpgradeProgress() >= GC.getGameINLINE().getImprovementUpgradeTime(getImprovementType()))
    calls: CvPlot::getImprovementType() const; CvGlobals::getImprovementInfo(ImprovementTypes); CvGlobals::getInstance(); CvImprovementInfo::getImprovementUpgrade() const; CvImprovementInfo::isOutsideBorders() const; CvPlot::isOwned() const; CvPlot::isBeingWorked() const; AICivicPolicy::improvementUpgradeStep(int, int, int); CvPlot::changeUpgradeProgress(int); CvPlot::getUpgradeProgress() const; CvGame::getGameTurn(); CvGlobals::getGameINLINE(); CvPlayer::getImprovementUpgradeRateModifier() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::getOwnerINLINE() const; CvGame::getImprovementUpgradeTime(ImprovementTypes) const; CvPlot::setImprovementType(ImprovementTypes)

## CvUnit::kill(bool, PlayerTypes) [10149] CvUnit.cpp:602-803 (depth 0)
    621: while (pUnitNode != NULL)
    627: for (uint i = 0; i < oldUnits.size(); i++)
    631: if (pLoopUnit != NULL)
    633: if (pLoopUnit->getTransportUnit() == this)
    638: if (pPlot->isValidDomainForLocation(*pLoopUnit))
    650: if (ePlayer != NO_PLAYER)
    654: if ( (NO_UNIT != getLeaderUnitType()) || (GC.getUnitClassInfo(getUnitClassType()).getMaxGlobalInstances() == 1) )
    657: for (int iI = 0; iI < MAX_PLAYERS; iI++)
    659: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    668: if (bDelay)
    671: return;
    674: if (isMadeAttack() && nukeRange() != -1)
    677: if (pTarget)
    686: if (IsSelected())
    688: if (gDLL->getInterfaceIFace()->getLengthSelectionList() == 1)
    690: if (!(gDLL->getInterfaceIFace()->isFocused()) && !(gDLL->getInterfaceIFace()->isCitySelection()) && !(gDLL->getInterfaceIFace()->isDiploOrPopupWaiting()))
    695: if (IsSelected())
    699: else
    715: if (pTransportUnit != NULL)
    731: if (m_pUnitInfo->getNukeRange() != -1)
    736: if (m_pUnitInfo->isMilitarySupport())
    749: eCaptureUnitType = ((eCapturingPlayer != NO_PLAYER) ? getCaptureUnitType(GET_PLAYER(eCapturingPlayer).getCivilizationType()) : NO_UNIT);
    763: if ((eCapturingPlayer != NO_PLAYER) && (eCaptureUnitType != NO_UNIT) && !(GET_PLAYER(eCapturingPlayer).isBarbarian()))
    765: if (GET_PLAYER(eCapturingPlayer).isHuman() || GET_PLAYER(eCapturingPlayer).AI_captureUnit(eCaptureUnitType, pPlot) || 0 == GC.getDefineINT("AI_CAN_DISBAND_UNITS"))
    769: if (pkCapturedUnit != NULL)
    789: if (!GET_PLAYER(eCapturingPlayer).isHuman())
    792: if (pPlot && !pPlot->isCity(false))
    794: if (GET_PLAYER(eCapturingPlayer).AI_getPlotDanger(pPlot) && GC.getDefineINT("AI_CAN_DISBAND_UNITS"))
    calls: CvWString::CvWString(); CvUnit::plot() const; CvPlot::headUnitNode() const; CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; getUnit(IDInfo); CvUnit::getTransportUnit() const; CvPlot::isValidDomainForLocation(CvUnit const&) const; CvUnit::setCapturingPlayer(PlayerTypes); CvUnit::kill(bool, PlayerTypes); CvEventReporter::getInstance(); CvEventReporter::unitKilled(CvUnit*, PlayerTypes); CvUnit::getLeaderUnitType() const; CvGlobals::getUnitClassInfo(UnitClassTypes); CvGlobals::getInstance(); CvUnitClassInfo::getMaxGlobalInstances() const; CvUnit::getUnitClassType() const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getDLLIFace(); CvWString::CvWString(char const*); CvWString::~CvWString(); CvWString::operator=(CvWString const&); CvUnit::getNameKey() const; CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGame::getCurrentEra() const; CvGlobals::getEraInfo(EraTypes); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getGameINLINE(); CvEraInfo::getAudioUnitDefeatScript() const; CvWString::CvWString(CvWString const&); CvUnit::startDelayedDeath(); CvUnit::isMadeAttack() const; CvUnit::nukeRange() const; CvUnit::getAttackPlot() const; CvPlot::nukeExplosion(int, CvUnit*); CvUnit::setAttackPlot(CvPlot const*, bool); CvUnit::finishMoves(); CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::getLengthSelectionList(…); CvDLLInterfaceIFaceBase::isFocused(…); CvDLLInterfaceIFaceBase::isDiploOrPopupWaiting(…); CvDLLInterfaceIFaceBase::isCitySelection(…); CvGame::updateSelectionList(); CvDLLInterfaceIFaceBase::setCycleSelectionCounter(…); CvDLLInterfaceIFaceBase::setDirty(…); CvDLLInterfaceIFaceBase::removeFromSelectionList(…); CvDLLEntityIFaceBase::RemoveUnitFromBattle(…); CvDLLUtilityIFaceBase::getEntityIFace(…); CvUnit::setTransportUnit(CvUnit*); CvUnit::setReconPlot(CvPlot*); CvUnit::setBlockading(bool); CvUnitInfo::getUnitClassType() const; CvTeam::changeUnitClassCount(UnitClassTypes, int); CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvPlayer::changeUnitClassCount(UnitClassTypes, int); CvUnit::getOwnerINLINE() const; CvUnitInfo::getExtraCost() const; CvPlayer::changeExtraUnitCost(int); CvUnitInfo::getNukeRange() const; CvPlayer::changeNumNukeUnits(int); CvUnitInfo::isMilitarySupport() const; CvPlayer::changeNumMilitaryUnits(int); CvUnitInfo::getAssetValue() const; CvPlayer::changeAssets(int); CvUnitInfo::getPowerValue() const; CvPlayer::changePower(int); CvPlayerAI::AI_changeNumAIUnits(UnitAITypes, int); CvUnit::AI_getUnitAIType(…); CvUnit::getCapturingPlayer() const; CvPlayer::getCivilizationType() const; CvUnit::getCaptureUnitType(CivilizationTypes) const; CvUnit::getOwner() const; CvUnit::getUnitType() const; CvUnit::setXY(int, int, bool, bool, bool, bool); CvUnit::joinGroup(CvSelectionGroup*, bool, bool); CvEventReporter::unitLost(CvUnit*); CvPlayer::deleteUnit(int); CvUnit::getID() const; CvPlayer::isBarbarian() const; CvGlobals::getDefineINT(char const*) const; CvPlayer::isHuman() const; CvPlayerAI::AI_captureUnit(UnitTypes, CvPlot*) const; CvPlayer::initUnit(UnitTypes, int, int, UnitAITypes, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvEventReporter::unitCaptured(PlayerTypes, UnitTypes, CvUnit*); CvGlobals::getUnitInfo(UnitTypes); CvInfoBase::getTextKeyWide() const; CvGlobals::getInfoTypeForString(char const*, bool) const; CvUnit::getButton() const; CvMissionDefinition::CvMissionDefinition(); CvDLLUtilityIFaceBase::getSecsPerTurn(…); CvGlobals::getMissionInfo(MissionTypes); CvMissionInfo::getTime() const; CvMissionDefinition::setMissionTime(float); CvMissionDefinition::setUnit(BattleUnitTypes, CvUnit*); CvMissionDefinition::setPlot(CvPlot const*); CvMissionDefinition::setMissionType(MissionTypes); addEntityMission(CvMissionDefinition const*); CvPlot::isCity(bool, TeamTypes) const; CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const; CvUnitAI::AI_getUnitAIType() const

## CvPlot::getUpgradeTimeLeft(ImprovementTypes, PlayerTypes) const [8314] CvPlot.cpp:4523-4537 (depth 0)
    4525: const int iProgress = (getImprovementType() == eImprovement) ? getUpgradeProgress() : 0;
    4527: if (ePlayer == NO_PLAYER)
    4529: return (iUpgradeTime - iProgress);
    4532: return AICivicPolicy::improvementUpgradeTurnsLeft( iProgress, iUpgradeTime, GC.getGameINLINE().getGameTurn(), GET_PLAYER(ePlayer).getImprovementUpgradeRateModifier());
    calls: CvGame::getImprovementUpgradeTime(ImprovementTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlot::getUpgradeProgress() const; CvPlot::getImprovementType() const; AICivicPolicy::improvementUpgradeTurnsLeft(int, int, int, int); CvGame::getGameTurn(); CvPlayer::getImprovementUpgradeRateModifier() const; CvPlayerAI::getPlayer(PlayerTypes)
