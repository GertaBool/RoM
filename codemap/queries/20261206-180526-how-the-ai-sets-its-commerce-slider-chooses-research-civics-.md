# Query: How the AI sets its commerce slider, chooses research, civics and production, hurries, and sets its strategic agenda; and the game's victory test, score, espionage points, votes and corporation headquarters

From CvPlayerAI::AI_doCommerce(), CvPlayerAI::AI_chooseResearch(), CvPlayerAI::AI_bestTech(int, bool, bool, TechTypes, AdvisorTypes) const, CvPlayerAI::AI_doCivics(), CvCityAI::AI_chooseProduction(), CvCityAI::AI_doHurry(bool), CvPlayerAI::AI_updateAgenda(bool), CvPlayerAI::AI_doMilitary(), CvGame::testVictory(VictoryTypes, TeamTypes, bool*) const, CvGame::testVictory(), CvPlayer::calculateScore(bool, bool), CvPlayer::doEspionagePoints(), CvGame::doDiploVote(), CvGame::doHeadquarters(), CvPlayerAI::AI_isFinancialTrouble() const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 15 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_doCommerce() [7939] (1452 below); CvPlayerAI::AI_chooseResearch() [8099] (1575 below); CvPlayerAI::AI_bestTech(int, bool, bool, TechTypes, AdvisorTypes) const [8091] (1537 below); CvPlayerAI::AI_doCivics() [7941] (5010 below); CvCityAI::AI_chooseProduction() [1225] (5006 below); CvCityAI::AI_doHurry(bool) [1237] (2211 below); CvPlayerAI::AI_updateAgenda(bool) [8085] (1031 below); CvPlayerAI::AI_doMilitary() [7937] (5036 below); CvGame::testVictory(VictoryTypes, TeamTypes, bool*) const [2535] (121 below); CvGame::testVictory() [2538] (5028 below); CvPlayer::calculateScore(bool, bool) [7593] (14 below); CvPlayer::doEspionagePoints() [7385] (5008 below); CvGame::doDiploVote() [2524] (5069 below); CvGame::doHeadquarters() [2523] (5009 below); CvPlayerAI::AI_isFinancialTrouble() const [8067] (361 below)

## CvPlayerAI::AI_doCommerce() [7939] CvPlayerAI.cpp:17182-17665 (depth 0)
    17195: if( isBarbarian() )
    17197: return;
    17207: if (AI_getAgenda() == AI_AGENDA_RECOVER)
    17211: else if (AI_getAgenda() == AI_AGENDA_SCIENCE)
    17215: else if (AI_getAgenda() == AI_AGENDA_SURVIVE || AI_getAgenda() == AI_AGENDA_CONQUEST)
    17226: if (getCurrentEra() == 0 && !AI_isFinancialTrouble() && !isNoResearchAvailable())
    17231: iGoldTarget = bAtWar ? std::min(iGoldTarget, std::max(20, calculateInflatedCosts())) : 0;
    17235: if (isCommerceFlexible(COMMERCE_RESEARCH) && !AI_avoidScience())
    17242: if (iGoldRate < 0)
    17245: if (eCurrentResearch != NO_TECH)
    17252: if ((__int64)getGold() >= iResearchRunwayCost)
    17262: if (isCommerceFlexible(COMMERCE_CULTURE))
    17264: if (getCommercePercent(COMMERCE_CULTURE) > 0)
    17272: if (isCommerceFlexible(COMMERCE_ESPIONAGE))
    17294: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; ++iTeam)
    17299: if (getCommercePercent(COMMERCE_ESPIONAGE) > 0)
    17310: if (bReset)
    17316: if (isCommerceFlexible(COMMERCE_CULTURE))
    17318: if (getNumCities() > 0)
    17322: for (pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop))
    17324: if (pLoopCity->getCommerceHappinessPer(COMMERCE_CULTURE) > 0)
    17341: if (AI_isDoVictoryStrategy(AI_VICTORY_CULTURE4))
    17353: if (isCommerceFlexible(COMMERCE_RESEARCH))
    17360: if ((isNoResearchAvailable() || AI_isDoVictoryStrategy(AI_VICTORY_CULTURE4)) && !bFirstTech)
    17367: else
    17369: while (calculateGoldRate() > 0 && getCommercePercent(COMMERCE_GOLD) > 0)
    17373: if (getCommercePercent(COMMERCE_RESEARCH) == 100 || getCommercePercent(COMMERCE_GOLD) == 0)
    17375: break;
    17379: if (getGold() + iTargetTurns * calculateGoldRate() < iGoldTarget)
    17381: while (getGold() + iTargetTurns * calculateGoldRate() <= iGoldTarget)
    17385: if ((getCommercePercent(COMMERCE_RESEARCH) == 0))
    17387: break;
    17391: else
    17393: if (AI_avoidScience())
    17399: if (getCurrentEra() > 0 && ((GET_TEAM(getTeam()).getChosenWarCount(true) > 0) || (GET_TEAM(getTeam()).getWarPlanCount(WARPLAN_ATTACKED_RECENT, true) > 0)))
    17404: if ((getCommercePercent(COMMERCE_RESEARCH) == 0) && (calculateGoldRate() > 0) && (getCommercePercent(COMMERCE_GOLD) > 0))
    17407: if (getGold() + calculateGoldRate() < 0)
    17415: if (isCommerceFlexible(COMMERCE_ESPIONAGE) && !bFirstTech)
    17453: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; ++iTeam)
    17459: if (kLoopTeam.isAlive() && iTeam != getTeam() && !kLoopTeam.isVassal(getTeam()) && !GET_TEAM(getTeam()).isVassal((TeamTypes)iTeam))
    17461: if( GET_TEAM(getTeam()).isHasMet((TeamTypes)iTeam) )
    17471: if( GET_TEAM(getTeam()).AI_getWarPlan((TeamTypes)iTeam) != NO_WARPLAN )
    17476: for (int iMission = 0; iMission < GC.getNumEspionageMissionInfos(); ++iMission)
    17480: if( kMissionInfo.isPassive() )
    17482: if( kMissionInfo.isSeeDemographics() || kMissionInfo.isSeeResearch() )
    17485: if( iDesiredMissionPoints < iMissionCost )
    17496: if( GET_TEAM(getTeam()).AI_hasCitiesInPrimaryArea((TeamTypes)iTeam) )
    17502: else
    17508: if( iAttitude <= -3 )
    17510: for (int iMission = 0; iMission < GC.getNumEspionageMissionInfos(); ++iMission)
    17514: if( kMissionInfo.isPassive() )
    17516: if( kMissionInfo.isSeeDemographics() || kMissionInfo.isSeeResearch() )
    17519: if( iDesiredMissionPoints < iMissionCost )
    17527: else if( iAttitude < 3 )
    17529: for (int iMission = 0; iMission < GC.getNumEspionageMissionInfos(); ++iMission)
    17533: if( kMissionInfo.isPassive() )
    17535: if( kMissionInfo.isSeeDemographics() )
    17538: if( iDesiredMissionPoints < iMissionCost )
    17555: if( aiTarget[iTeam] > 0 )
    17563: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; ++iTeam)
    17565: if( aiTarget[iTeam] > 0 )
    17569: else if( aiTarget[iTeam] < 0 )
    17586: if (AI_isFinancialTrouble() || AI_isDoVictoryStrategy(AI_VICTORY_CULTURE3))
    17594: else
    17604: while (getCommerceRate(COMMERCE_ESPIONAGE) < iEspionageTargetRate && getCommercePercent(COMMERCE_ESPIONAGE) < 20)
    17609: if (getGold() + iTargetTurns * calculateGoldRate() < iGoldTarget)
    17611: break;
    17614: if (!AI_avoidScience() && !isNoResearchAvailable())
    17620: if (getCommercePercent(COMMERCE_RESEARCH) * 2 <= (getCommercePercent(COMMERCE_ESPIONAGE) + GC.getDefineINT("COMMERCE_PERCENT_CHANGE_INCREMENTS")) * 3)
    17622: break;
    17629: if (!bFirstTech && (getGold() < iGoldTarget) && (getCommercePercent(COMMERCE_RESEARCH) > 40))
    17632: for (int iHurry = 0; iHurry < GC.getNumHurryInfos(); iHurry++)
    17634: if ((GC.getHurryInfo((HurryTypes)iHurry).getGoldPerProduction() > 0) && canHurry((HurryTypes)iHurry))
    17637: break;
    17640: if (bHurryGold)
    17642: if (getCommercePercent(COMMERCE_ESPIONAGE) > 0)
    17646: else
    17657: if (getCurrentEra() == 0 && !AI_isFinancialTrouble() && !isNoResearchAvailable())
    17659: int iResearchFloor = (GET_TEAM(getTeam()).getAtWarCount(true) > 0) ? 70 : 90;
    calls: CvPlayer::isBarbarian() const; CvPlayerAI::AI_goldTarget() const; CvPlayerAI::AI_getAgenda() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getResearchPercent() const; CvPlayer::getCurrentEra() const; CvPlayer::isNoResearchAvailable() const; CvPlayerAI::AI_isFinancialTrouble() const; CvPlayer::getTeam() const; CvTeam::getAtWarCount(bool, bool) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::calculateInflatedCosts() const; CvPlayer::isCommerceFlexible(CommerceTypes) const; CvPlayerAI::AI_avoidScience() const; CvPlayer::setCommercePercent(CommerceTypes, int); CvPlayer::calculateGoldRate() const; CvPlayer::getCurrentResearch() const; CvPlayer::getResearchTurnsLeft(TechTypes, bool) const; CvPlayer::getGold() const; CvPlayer::getCommercePercent(CommerceTypes) const; CvPlayer::setEspionageSpendingWeightAgainstTeam(TeamTypes, int); CvPlayerAI::AI_assignWorkingPlots(); CvPlayerAI::AI_isFirstTech(TechTypes) const; CvPlayer::getNumCities() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::getCommerceHappinessPer(CommerceTypes) const; CvCity::angryPopulation(int) const; CvGlobals::getDefineINT(char const*) const; CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvPlayer::changeCommercePercent(CommerceTypes, int); CvTeam::getWarPlanCount(WarPlanTypes, bool) const; CvTeam::getChosenWarCount(bool) const; CvTeam::isAlive() const; CvTeam::isVassal(TeamTypes) const; CvTeam::isHasMet(TeamTypes) const; CvTeam::getEspionagePointsAgainstTeam(TeamTypes) const; CvTeamAI::AI_getWarPlan(TeamTypes) const; CvGlobals::getNumEspionageMissionInfos(); CvGlobals::getEspionageMissionInfo(EspionageMissionTypes); CvEspionageMissionInfo::isPassive() const; CvEspionageMissionInfo::isSeeDemographics() const; CvEspionageMissionInfo::isSeeResearch() const; CvPlayer::getEspionageMissionCost(EspionageMissionTypes, PlayerTypes, CvPlot const*, int, CvUnit const*) const; CvTeam::getLeaderID() const; CvTeamAI::AI_hasCitiesInPrimaryArea(TeamTypes) const; range(int, int, int); CvTeamAI::AI_getAttitudeVal(TeamTypes, bool) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getEspionageWeight() const; CvPlayer::getPersonalityType() const; CvPlayer::getCommerceRate(CommerceTypes) const; CvGlobals::getNumHurryInfos(); CvGlobals::getHurryInfo(HurryTypes); CvHurryInfo::getGoldPerProduction() const; CvPlayer::canHurry(HurryTypes) const; CvPlayer::verifyGoldCommercePercent()

## CvPlayerAI::AI_chooseResearch() [8099] CvPlayerAI.cpp:7256-7321 (depth 0)
    7262: if (getCurrentResearch() == NO_TECH)
    7264: for (iI = 0; iI < MAX_PLAYERS; iI++)
    7266: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    7268: if ((iI != getID()) && (GET_PLAYER((PlayerTypes)iI).getTeam() == getTeam()))
    7270: if (GET_PLAYER((PlayerTypes)iI).getCurrentResearch() != NO_TECH)
    7272: if (canResearch(GET_PLAYER((PlayerTypes)iI).getCurrentResearch()))
    7278: break;
    7286: if (getCurrentResearch() == NO_TECH)
    7296: if (eBestTech == NO_TECH)
    7307: iAIResearchDepth = AI_isDoVictoryStrategy(AI_VICTORY_CULTURE3) ? 1 :
    7308: (isAIEconomy(AI_ECONOMY_TECH_AND_CORP) ? (getCurrentEra() <= 1 ? 6 : 5) : (getCurrentEra() == 0 ? 6 : 3));
    7313: eBestTech = AI_bestTech((isHuman()) ? 1 : iAIResearchDepth);
    7316: if (eBestTech != NO_TECH)
    calls: CvPlayer::clearResearchQueue(); CvPlayer::getCurrentResearch() const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getID() const; CvPlayer::getTeam() const; CvPlayer::canResearch(TechTypes, bool) const; CvPlayer::pushResearch(TechTypes, bool); CyArgsList::CyArgsList(); CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CvPlayerAI::AI_isDoVictoryStrategy(int) const; isAIEconomy(int); CvPlayer::getCurrentEra() const; CvPlayer::isHuman() const; CvPlayerAI::AI_bestTech(int, bool, bool, TechTypes, AdvisorTypes) const

## CvPlayerAI::AI_bestTech(int, bool, bool, TechTypes, AdvisorTypes) const [8091] CvPlayerAI.cpp:5206-5343 (depth 0)
    5229: for (int iI = 0; iI < GC.getNumBonusClassInfos(); iI++)
    5236: for (int iI = 0; iI < GC.getNumBonusInfos(); iI++)
    5240: if (eRevealTech != NO_TECH)
    5242: if ((kTeam.isHasTech(eRevealTech)))
    5246: else
    5251: if (getNumAvailableBonuses((BonusTypes)iI) > 0)
    5255: else if (countOwnedBonuses((BonusTypes)iI) > 0)
    5267: for (int iI = 0; iI < GC.getNumTechInfos(); iI++)
    5269: if ((eIgnoreTech == NO_TECH) || (iI != eIgnoreTech))
    5271: if ((eIgnoreAdvisor == NO_ADVISOR) || (GC.getTechInfo((TechTypes)iI).getAdvisorType() != eIgnoreAdvisor))
    5273: if (canEverResearch((TechTypes)iI))
    5275: if (!(kTeam.isHasTech((TechTypes)iI)))
    5277: if (GC.getTechInfo((TechTypes)iI).getEra() <= (getCurrentEra() + 1))
    5281: if (iPathLength <= iMaxPathLength)
    5287: if (!bIgnoreCost && iPathLength > 1)
    5313: if( gPlayerLogLevel >= 3 )
    5320: if (iValue > iBestValue)
    5333: if( gPlayerLogLevel >= 1 && eBestTech != NO_TECH )
    5342: return eBestTech;
    calls: CvPlayer::getTeam() const; CvTeamAI::getTeam(TeamTypes); CvResearchGraph::CvResearchGraph(CvPlayer const&); ResearchPathPlan::Planner<CvResearchGraph>::Planner<class CvResearchGraph>(CvResearchGraph const&, int); operator new[](unsigned int); CvGlobals::getNumBonusClassInfos(); CvGlobals::getInstance(); CvGlobals::getNumBonusInfos(); CvGlobals::getBonusInfo(BonusTypes); CvBonusInfo::getTechReveal() const; CvBonusInfo::getBonusClassType() const; CvTeam::isHasTech(TechTypes) const; CvPlayer::getNumAvailableBonuses(BonusTypes) const; CvPlayer::countOwnedBonuses(BonusTypes) const; CvGlobals::getNumTechInfos(); CvGlobals::getTechInfo(TechTypes); CvTechInfo::getAdvisorType() const; CvPlayer::canEverResearch(TechTypes) const; CvTechInfo::getEra() const; CvPlayer::getCurrentEra() const; ResearchPathPlan::Planner<CvResearchGraph>::steps(int); CvPlayerAI::AI_techValue(TechTypes, int, bool, bool, int*, int*, int*) const; CvTeam::getResearchLeft(TechTypes) const; ResearchPathPlan::Planner<CvResearchGraph>::cost(int); CvTeam::getResearchCost(TechTypes) const; CvGlobals::getDefineINT(char const*) const; CvPlayer::getResearchTurnsLeftTimes100(TechTypes, bool) const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getResearchPercent() const; AIResearchPolicy::saturatingAdd(int, int); AIResearchPolicy::completionScore(int, int, int, int); logBBAI(char*, ...); CvInfoBase::getDescription(unsigned int) const; CvPlayer::getID() const; CvPlayer::getCivilizationDescription(unsigned int) const; operator delete[](void*); ResearchPathPlan::Planner<CvResearchGraph>::~Planner<class CvResearchGraph>()

## CvPlayerAI::AI_doCivics() [7941] CvPlayerAI.cpp:17673-17759 (depth 0)
    17676: if (isBarbarian())
    17678: return;
    17680: if (AI_getCivicTimer() > 0)
    17683: return;
    17685: if (!canRevolution(NULL))
    17687: return;
    17700: for (int iCivic = 0; iCivic < GC.getNumCivicInfos(); ++iCivic)
    17703: if (!canDoCivics(eCivic))
    17705: continue;
    17710: if (iValue > aiBestValues[iOption])
    17720: for (int iOption = 0; iOption < iOptionCount; ++iOption)
    17723: int iCurrentValue = (eCurrent != NO_CIVIC) ? aiCivicValues[eCurrent] : 1;
    17724: if (iCurrentValue == MIN_INT)
    17729: if (aeBestCivics[iOption] == NO_CIVIC)
    17739: if (!bChangesCivic)
    17741: return;
    17745: ? AIBuildingLinePolicy::scaledCivicHorizon( GC.getDefineINT("AI_CIVIC_CHANGE_DELAY"), GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getAnarchyPercent())
    17752: if (AICivicPolicy::shouldSwitch(iCurrentPackageValue, iBestPackageValue, iAnarchyTurns, iHorizonTurns, iThreshold) && canRevolution(&aeBestCivics[0]))
    17756: AI_setCivicTimer((getMaxAnarchyTurns() == 0) ? (GC.getDefineINT("MIN_REVOLUTION_TURNS") * 2) : std::max(GC.getDefineINT("MIN_REVOLUTION_TURNS"), GC.getDefineINT("AI_CIVIC_CHANGE_DELAY")));
    calls: CvPlayer::isBarbarian() const; CvPlayerAI::AI_getCivicTimer() const; CvPlayerAI::AI_changeCivicTimer(int); CvPlayer::canRevolution(CivicTypes*) const; CvGlobals::getNumCivicOptionInfos(); CvGlobals::getInstance(); CvGlobals::getNumCivicInfos(); CvPlayer::canDoCivics(CivicTypes) const; CvGlobals::getCivicInfo(CivicTypes); CvCivicInfo::getCivicOptionType() const; CvPlayerAI::AI_civicValue(CivicTypes) const; CvPlayer::getCivics(CivicOptionTypes) const; CvPlayer::getCivicAnarchyLength(CivicTypes*) const; isAIEconomy(int); AIBuildingLinePolicy::scaledCivicHorizon(int, int); CvGlobals::getDefineINT(char const*) const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getAnarchyPercent() const; range(int, int, int); AICivicPolicy::shouldSwitch(__int64, __int64, int, int, int); CvPlayer::revolution(CivicTypes*, bool); CvPlayer::getMaxAnarchyTurns() const; CvPlayerAI::AI_setCivicTimer(int)

## CvCityAI::AI_chooseProduction() [1225] CvCityAI.cpp:726-3493 (depth 0)
    759: if (kPlayer.isAnarchy())
    765: return;
    768: if (isProduction())
    770: if (getProduction() > 0)
    773: if ((getProductionUnitAI() == UNITAI_SETTLE) && kPlayer.AI_isFinancialTrouble())
    778: else if (!bDanger && isFoodProduction())
    780: if ((area()->getAreaAIType(getTeam()) != AREAAI_DEFENSIVE))
    782: return;
    786: else if (getProductionTurnsLeft() <= 3)
    788: return;
    794: if (eProductionUnit != NO_UNIT)
    796: if (plot()->getNumDefenders(getOwnerINLINE()) == 0)
    798: if (GC.getUnitInfo(eProductionUnit).getCombat() > 0)
    800: return;
    807: if (!bDanger && eProductionBuilding != NO_BUILDING && isLimitedWonderClass((BuildingClassTypes) GC.getBuildingInfo(eProductionBuilding).getBuildingClassType()))
    810: return;
    832: if (lResult == 1 && isProduction())
    834: return;
    837: if (isHuman() && isProductionAutomated())
    840: if (isProduction())
    842: return;
    844: if (!isProduction() && bRestorePreviousOrder)
    848: return;
    862: if (pWaterArea != NULL)
    865: if (!GET_TEAM(getTeam()).AI_isWaterAreaRelevant(pWaterArea))
    892: if( bLandWar && iWarSuccessRatio < 30 )
    897: if( !bLandWar && !bAssault && GET_TEAM(getTeam()).isAVassal() )
    901: if( !bLandWar )
    918: if (kPlayer.AI_getAgenda() != NO_AI_AGENDA)
    923: if (m_iGovernorType == AICityGovernorPolicy::GOVERNOR_CASTELLAN)
    927: else if (m_iGovernorType == AICityGovernorPolicy::GOVERNOR_AGRICULTURALIST || m_iGovernorType == AICityGovernorPolicy::GOVERNOR_SCHOLAR)
    935: if (bLandWar && !bDanger && iWarSuccessRatio >= 0 && iEnemyPowerPerc <= 110 && kPlayer.getNumCities() < 6)
    944: for (int iTerrain = 0; iTerrain < GC.getNumTerrainInfos(); ++iTerrain)
    946: if (GC.getTerrainInfo((TerrainTypes)iTerrain).isWater() && GET_TEAM(getTeam()).isTerrainTrade((TerrainTypes)iTerrain))
    950: break;
    953: if (!bDanger && GET_TEAM(getTeam()).getAtWarCount(true) == 0 && getOwnerINLINE() != BARBARIAN_PLAYER && kPlayer.getCurrentEra() == 0)
    956: if (kPlayer.countNumCoastalCities() > 0 && !bHasWaterTrade)
    960: else if (!GET_TEAM(getTeam()).isTechTrading())
    970: int iNeededSeaWorkers = (bMaybeWaterArea) ? AI_neededSeaWorkers() : 0;
    971: int iExistingSeaWorkers = (waterArea(true) != NULL) ? kPlayer.AI_totalWaterAreaUnitAIs(waterArea(true), UNITAI_WORKER_SEA) : 0;
    982: if( pWaterSettlerArea == NULL )
    986: if( GET_PLAYER(getOwnerINLINE()).AI_totalWaterAreaUnitAIs(pWaterSettlerArea, UNITAI_SETTLER_SEA) == 0 )
    991: int iNumWaterAreaCitySites = (pWaterSettlerArea == NULL) ? 0 : kPlayer.AI_getNumAdjacentAreaCitySites(pWaterSettlerArea->getID(), getArea(), iWaterAreaBestFoundValue, plot());
    997: if (kPlayer.getCapitalCity() != NULL)
    1000: if (getArea() == kPlayer.getCapitalCity()->getArea())
    1007: if (!bFinancialTrouble)
    1022: if ((bLandWar || bAssault) && (iWarSuccessRatio < 0 || iEnemyPowerPerc > 110))
    1026: if (kPlayer.getNumCities() < 4 && (iNumAreaCitySites + iNumWaterAreaCitySites) > 0)
    1038: if (bFinancialTrouble && kPlayer.getNumCities() < 4 && kPlayer.calculateGoldRate() >= 0 && (iNumAreaCitySites + iNumWaterAreaCitySites) > 0)
    1051: if (bSpecGov)
    1055: else
    1064: if (AI_isEmphasizeGreatPeople())
    1068: if (!GC.getGameINLINE().isOption(GAMEOPTION_NO_ESPIONAGE) && !bSpecGov)
    1072: switch (m_iGovernorType)
    1074: case AICityGovernorPolicy::GOVERNOR_AGRICULTURALIST:
    1076: break;
    1077: case AICityGovernorPolicy::GOVERNOR_HARBORMASTER:
    1079: break;
    1080: case AICityGovernorPolicy::GOVERNOR_MERCHANT:
    1081: case AICityGovernorPolicy::GOVERNOR_COLONIAL:
    1083: break;
    1084: case AICityGovernorPolicy::GOVERNOR_INDUSTRIALIST:
    1086: break;
    1087: case AICityGovernorPolicy::GOVERNOR_SCHOLAR:
    1089: break;
    1090: case AICityGovernorPolicy::GOVERNOR_CURATOR:
    1092: break;
    1093: case AICityGovernorPolicy::GOVERNOR_CASTELLAN:
    1095: break;
    1096: default:
    1097: break;
    1100: if (iNumCitiesInArea > 2)
    1102: if (kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2))
    1104: if (iCultureRateRank <= iCulturalVictoryNumCultureCities + 1)
    1109: if (iCultureRateRank > 1 || (kPlayer.getNumCities() > (iCulturalVictoryNumCultureCities + 1)))
    1111: if ((((iNumAreaCitySites + iNumWaterAreaCitySites) > 0) && (kPlayer.getNumCities() < 6)) && (GC.getGameINLINE().getSorenRandNum(2, "AI Less Culture More Expand") == 0))
    1115: else
    1131: if (bWasFoodProduction)
    1138: if( gCityLogLevel >= 3 ) logBBAI(" City %S pop %d considering new production: iProdRank %d, iBuildUnitProb %d", getName().GetCString(), getPopulation(), iProductionRank, iBuildUnitProb);
    1145: if (isBarbarian())
    1147: if (!AI_isDefended(plot()->plotCount(PUF_isUnitAIType, UNITAI_ATTACK, -1, getOwnerINLINE())))
    1149: if (AI_chooseDefender())
    1151: return;
    1154: if (AI_chooseUnit(UNITAI_ATTACK))
    1156: return;
    1160: if (!bDanger && (2*iExistingWorkers < iNeededWorkers) && (AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    1162: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    1164: if (AI_chooseUnit(UNITAI_WORKER))
    1166: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose worker 1", getName().GetCString());
    1167: return;
    1172: if (!bDanger && !bWaterDanger && (iNeededSeaWorkers > 0))
    1174: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    1176: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose worker sea 1", getName().GetCString());
    1177: return;
    1184: if( area()->getNumCities() > area()->getCitiesPerPlayer(BARBARIAN_PLAYER) + 2 )
    1186: if( area()->getCitiesPerPlayer(BARBARIAN_PLAYER) > area()->getNumCities()/3 )
    1195: if (!bDanger && GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") > iBuildUnitProb)
    1199: if( getPopulation() < 4 ) iBarbarianFlags |= BUILDINGFOCUS_FOOD;
    1202: if( getPopulation() > 3 ) iBarbarianFlags |= BUILDINGFOCUS_DEFENSE;
    1204: if (AI_chooseBuilding(iBarbarianFlags, 15))
    1206: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb AI_chooseBuilding with flags and iBuildUnitProb = %d", getName().GetCString(), iBuildUnitProb);
    1207: return;
    1210: if( GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") > iBuildUnitProb)
    1212: if (AI_chooseBuilding())
    1214: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb AI_chooseBuilding without flags and iBuildUnitProb = %d", getName().GetCString(), iBuildUnitProb);
    1215: return;
    1220: if (plot()->plotCount(PUF_isUnitAIType, UNITAI_ASSAULT_SEA, -1, getOwnerINLINE()) > 0)
    1222: if (AI_chooseUnit(UNITAI_ATTACK_CITY))
    1224: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose attack city for transports", getName().GetCString());
    1225: return;
    1229: if (!bDanger && (pWaterArea != NULL) && (iWaterPercent > 30))
    1231: if (GC.getGameINLINE().getSorenRandNum(3, "AI Coast Raiders!") == 0)
    1233: if (kPlayer.AI_totalUnitAIs(UNITAI_ASSAULT_SEA) <= (1 + kPlayer.getNumCities() / 2))
    1235: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    1237: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose transport", getName().GetCString());
    1238: return;
    1242: if (GC.getGameINLINE().getSorenRandNum(110, "AI arrrr!") < (iWaterPercent + 10))
    1244: if (kPlayer.AI_totalUnitAIs(UNITAI_PIRATE_SEA) <= kPlayer.getNumCities())
    1246: if (AI_chooseUnit(UNITAI_PIRATE_SEA))
    1248: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose pirate", getName().GetCString());
    1249: return;
    1253: if (kPlayer.AI_totalAreaUnitAIs(pWaterArea, UNITAI_ATTACK_SEA) < iNumCitiesInArea)
    1255: if (AI_chooseUnit(UNITAI_ATTACK_SEA))
    1257: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose attack sea", getName().GetCString());
    1258: return;
    1264: if (GC.getGameINLINE().getSorenRandNum(2, "Barb worker") == 0)
    1266: if (!bDanger && (iExistingWorkers < iNeededWorkers) && (AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    1268: if( getPopulation() > 1 )
    1270: if (AI_chooseUnit(UNITAI_WORKER))
    1272: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose worker 2", getName().GetCString());
    1273: return;
    1281: barbarianTypes.push_back(std::make_pair(UNITAI_ATTACK_CITY, (bRepelColonists ? 100 : 50)));
    1285: if (AI_chooseLeastRepresentedUnit(barbarianTypes))
    1287: return;
    1290: if (AI_chooseUnit())
    1292: return;
    1295: return;
    1299: if ((iTargetCulturePerTurn > 0) && (getCultureLevel() <= (CultureLevelTypes) 1))
    1301: if (AI_chooseProcess(COMMERCE_CULTURE))
    1303: return;
    1312: if( kPlayer.isRebel() )
    1325: if( isOccupation() )
    1329: if( bLandWar || bDanger )
    1331: if (AI_chooseLeastRepresentedUnit(rebelOffenseTypes))
    1333: return;
    1337: else
    1340: if (plot()->plotCount(PUF_isUnitAIType, UNITAI_CITY_DEFENSE, -1, getOwnerINLINE()) < (AI_minDefenders()))
    1342: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    1344: return;
    1347: if (AI_chooseDefender())
    1349: return;
    1357: if (iTotalFloatingDefenders < ((iNeededFloatingDefenders + 1) / (2)))
    1359: if (AI_chooseLeastRepresentedUnit(rebelDefenseTypes))
    1361: return;
    1366: if( bDanger || (GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") < iBuildUnitProb) )
    1368: if( !bDanger && (getYieldRate(YIELD_PRODUCTION) > 5) )
    1373: if( iBestDefenseValue > 0 )
    1385: if ((iAircraftHave * 2 < iAircraftNeed) && (GC.getGame().getSorenRandNum(2, "AI train escort sea") == 0))
    1387: if (AI_chooseLeastRepresentedUnit(airUnitTypes))
    1389: return;
    1395: if( bLandWar || bDanger )
    1397: if (AI_chooseLeastRepresentedUnit(rebelOffenseTypes))
    1399: return;
    1403: if( bAssault )
    1405: if( pWaterArea != NULL )
    1410: if (eBestAssaultUnit != NO_UNIT)
    1415: if( iBestSeaAssaultCapacity > 0 )
    1429: if ((iEscorts < ((1 + 2 * iTransports) / 3)) && (GC.getGame().getSorenRandNum(2, "AI train escort sea") == 0))
    1431: if (AI_chooseUnit(UNITAI_ESCORT_SEA))
    1434: return;
    1439: if (iUnitsToTransport > (iTransports * iBestSeaAssaultCapacity))
    1441: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    1444: return;
    1449: if( iUnitsToTransport < ((iLocalTransports + (bPrimaryArea ? iTransportsAtSea/2 : 0))*iBestSeaAssaultCapacity) )
    1451: if (AI_chooseLeastRepresentedUnit(rebelOffenseTypes))
    1453: return;
    1460: if (AI_chooseUnit())
    1462: return;
    1468: if ((getPopulation() > 3) && (getCommerceRate(COMMERCE_CULTURE) == 0))
    1470: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30))
    1472: return;
    1476: if( getPopulation() < 8 )
    1478: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD))
    1480: return;
    1492: if (AI_chooseBuilding(iRebelFlags))
    1494: return;
    1498: if (AI_chooseBuilding(iEconomyFlags, 10, 25))
    1500: return;
    1509: if (isOccupation())
    1512: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD))
    1514: return;
    1518: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION))
    1520: return;
    1524: if (AI_chooseBuilding())
    1526: return;
    1535: if (isAICunning(AI_CUNNING_STAGED_THREAT) && !isHuman())
    1540: for (int iDX = -2; iDX <= 2; ++iDX)
    1542: for (int iDY = -2; iDY <= 2; ++iDY)
    1544: if (iDX == 0 && iDY == 0) continue;
    1546: if (pLoopPlot == NULL || !pLoopPlot->isVisible(eMyTeam, false)) continue;
    1548: while (pUnitNode != NULL)
    1552: if (pUnit == NULL || pUnit->getTeam() == eMyTeam || pUnit->isBarbarian()) continue;
    1553: if (pUnit->isInvisible(eMyTeam, false)) continue;
    1555: if (kMyTeam.isAtWar(eOtherTeam) || kMyTeam.isVassal(eOtherTeam) || GET_TEAM(eOtherTeam).isVassal(eMyTeam)) continue;
    1556: if (kPlayer.AI_getAttitude(pUnit->getOwnerINLINE()) >= ATTITUDE_FRIENDLY) continue;
    1557: if (pUnit->getDomainType() == DOMAIN_LAND && pUnit->canAttack())
    1567: if (AIDecisionPolicy::developBeforeReinforcing(iImmediateAttack, iPresentDefense))
    1569: if (!bWaterDanger && iNeededSeaWorkers > iExistingSeaWorkers && AI_chooseUnit(UNITAI_WORKER_SEA))
    1572: if (gCityLogLevel >= 2) logBBAI(" City %S satisfies foundation work-boat contract", getName().GetCString());
    1573: return;
    1575: if (iExistingWorkers < iNeededWorkers && AI_totalBestBuildValue(area()) > 0 && !bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1578: if (gCityLogLevel >= 2) logBBAI(" City %S satisfies foundation worker contract", getName().GetCString());
    1579: return;
    1584: if (plot()->getNumDefenders(getOwnerINLINE()) == 0)
    1586: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses no defenders", getName().GetCString());
    1588: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    1590: return;
    1593: if (AI_chooseUnit(UNITAI_CITY_COUNTER))
    1595: return;
    1598: if (AI_chooseUnit(UNITAI_CITY_SPECIAL))
    1600: return;
    1603: if (AI_chooseUnit(UNITAI_ATTACK))
    1605: return;
    1609: if( kPlayer.isStrike() )
    1616: if(AI_chooseBuilding(iStrikeFlags))
    1618: return;
    1622: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION))
    1624: return;
    1628: if (AI_chooseBuilding())
    1630: return;
    1635: int iPlotSettlerCount = (iNumSettlers == 0) ? 0 : plot()->plotCount(PUF_isUnitAIType, UNITAI_SETTLE, -1, getOwnerINLINE());
    1645: if (iPlotCityDefenderCount < iPlotAnyDefenderCount && kPlayer.AI_bestCityUnitAIValue(UNITAI_CITY_DEFENSE, this) == 0)
    1653: if (iPlotAnyDefenderCount == 0 || (iPlotSettlerCount > 0 && iPlotCityDefenderCount <= iPlotSettlerCount))
    1656: if( gCityLogLevel >= 2 ) logBBAI(" City %S needs escort for existing settler", getName().GetCString());
    1657: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    1660: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses escort existing settler 1 defense", getName().GetCString());
    1661: return;
    1664: if (AI_chooseUnit(UNITAI_ATTACK))
    1666: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses escort existing settler 1 attack", getName().GetCString());
    1667: return;
    1673: if (iPlotSettlerCount > 0 && !bDanger && pWaterArea != NULL && kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) == 0 && kPlayer.AI_countSeaOnlySettlementSites(plot()) > 0)
    1677: if (AI_chooseUnit(UNITAI_SETTLER_SEA))
    1679: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses transport for waiting settler", getName().GetCString());
    1680: return;
    1688: if (!bDanger && !bFinancialTrouble && (iNeededWorkers == 0 || iExistingWorkers > 0))
    1691: if (getDomainFreeExperience(DOMAIN_LAND) == 0)
    1695: if (iFieldArmy < 2) iFieldArmy += kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_COUNTER);
    1696: if (iFieldArmy < 2) iFieldArmy += kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_COLLATERAL);
    1697: if (iFieldArmy >= 2 && AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, 15))
    1700: if (gCityLogLevel >= 2) logBBAI(" City %S builds training capacity before more troops", getName().GetCString());
    1701: return;
    1705: if (getYieldRate(YIELD_PRODUCTION) >= 4 && AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 20, 10, 18))
    1708: if (gCityLogLevel >= 2) logBBAI(" City %S invests in compounding production", getName().GetCString());
    1709: return;
    1713: if (((iTargetCulturePerTurn > 0) || (getPopulation() > 5)) && (getCommerceRate(COMMERCE_CULTURE) == 0))
    1715: if( !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    1717: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30))
    1719: return;
    1725: if( isCapital() && (GC.getGame().getElapsedGameTurns() < ((30 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent()) / 100)))
    1727: if( !bDanger && !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    1729: if (!bWaterDanger && (getPopulation() < 3) && (iNeededSeaWorkers > 0))
    1731: if (iExistingSeaWorkers == 0)
    1734: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    1736: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 1a", getName().GetCString());
    1737: return;
    1743: if( iExistingWorkers == 0 && AI_totalBestBuildValue(area()) > 0 )
    1745: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1747: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 1a", getName().GetCString());
    1748: return;
    1755: if( !(bDefenseWar && iWarSuccessRatio < -50) && !bDanger )
    1757: if ((iExistingWorkers == 0))
    1760: if ((iLandBonuses > 1) || (getPopulation() > 3 && iNeededWorkers > 0))
    1762: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1764: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 1", getName().GetCString());
    1765: return;
    1770: if (!bWaterDanger && (iNeededSeaWorkers > iExistingSeaWorkers) && (getPopulation() < 3))
    1772: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    1774: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 1", getName().GetCString());
    1775: return;
    1779: if (iLandBonuses >= 1 && getPopulation() > 1)
    1781: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1783: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 2", getName().GetCString());
    1784: return;
    1791: if ( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_DOMINATION3) )
    1793: if ((goodHealth() - badHealth(true, 0)) < 1)
    1795: if ( AI_chooseBuilding(BUILDINGFOCUS_HEALTHY, 20, 0, (kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_DOMINATION4) ? 50 : 20)) )
    1797: return;
    1802: if( GET_TEAM(getTeam()).isAVassal() && GET_TEAM(getTeam()).isCapitulated() )
    1804: if( !bLandWar )
    1806: if ((goodHealth() - badHealth(true, 0)) < 1)
    1808: if (AI_chooseBuilding(BUILDINGFOCUS_HEALTHY, 30, 0, 3*getPopulation()))
    1810: return;
    1814: if ((getPopulation() > 3) && (getCommerceRate(COMMERCE_CULTURE) < 5))
    1816: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30, 0 + 3*iWarTroubleThreshold, 3*getPopulation()))
    1818: return;
    1827: if (bDanger)
    1832: if( kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_ATTACK) < iAttackNeeded)
    1834: if (AI_chooseUnit(UNITAI_ATTACK))
    1836: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses danger minimal attack", getName().GetCString());
    1837: return;
    1842: if (bMaybeWaterArea)
    1848: if (pWaterArea != NULL && !bDanger)
    1860: if (iMobileLandUnits >= 3 && iExistingTransports < iDesiredTransports)
    1862: if (!bFinancialTrouble && AI_chooseUnit(UNITAI_ASSAULT_SEA, (iExistingTransports == 0) ? -1 : 60))
    1865: if( gCityLogLevel >= 2 ) logBBAI(" City %S fills naval logistics deficit %d/%d", getName().GetCString(), iExistingTransports, iDesiredTransports);
    1867: return;
    1871: if (iExistingTransports == 0 && AI_chooseBuilding(BUILDINGFOCUS_DOMAINSEA, 40))
    1873: return;
    1880: if (pWaterArea != NULL && !bDanger && !bFinancialTrouble && kPlayer.AI_getNavalPriority() >= 600)
    1887: if (iWarships < iDesiredWarships && AI_chooseUnit(UNITAI_ATTACK_SEA, 55))
    1889: if (gCityLogLevel >= 2) logBBAI(" City %S maintains naval contract %d/%d", getName().GetCString(), iWarships, iDesiredWarships);
    1891: return;
    1895: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger && !bFinancialTrouble )
    1897: if (kPlayer.AI_getNumTrainAIUnits(UNITAI_ATTACK_SEA) + kPlayer.AI_getNumTrainAIUnits(UNITAI_PIRATE_SEA) + kPlayer.AI_getNumTrainAIUnits(UNITAI_RESERVE_SEA) < std::min(3,kPlayer.getNumCities()))
    1899: if ((bMaybeWaterArea && bWaterDanger) || (pWaterArea != NULL && bPrimaryArea && kPlayer.AI_countNumAreaHostileUnits(pWaterArea, true, false, false, false) > 0))
    1902: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses minimal naval", getName().GetCString());
    1904: if (AI_chooseUnit(UNITAI_ATTACK_SEA))
    1906: return;
    1908: if (AI_chooseUnit(UNITAI_PIRATE_SEA))
    1910: return;
    1912: if (AI_chooseUnit(UNITAI_RESERVE_SEA))
    1914: return;
    1919: if (NULL != pWaterArea)
    1922: if (iAreaBestFoundValue == 0 || iWaterAreaBestFoundValue > iAreaBestFoundValue)
    1926: else if (iWaterPercent > 60)
    1931: if( iOdds >= 0 )
    1933: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_EXPLORE_SEA) == 0)
    1935: if (AI_chooseUnit(UNITAI_EXPLORE_SEA, iOdds))
    1937: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses early sea explore", getName().GetCString());
    1938: return;
    1944: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) == 0)
    1946: if (AI_chooseUnit(UNITAI_SETTLER_SEA, iOdds))
    1948: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses early settler sea", getName().GetCString());
    1949: return;
    1960: if (!bPrimaryArea && !bLandWar)
    1962: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD, 60, 10 + 2*iWarTroubleThreshold, 50))
    1964: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_FOOD 1", getName().GetCString());
    1965: return;
    1970: if (!bDanger && ((kPlayer.getCurrentEra() > (GC.getGame().getStartEra() + iProductionRank / 2)) || (kPlayer.getCurrentEra() > (GC.getNumEraInfos() / 2))))
    1972: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 20 - iWarTroubleThreshold, 15, ((bLandWar || bAssault) ? 25 : -1)))
    1974: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_PRODUCTION 1", getName().GetCString());
    1975: return;
    1978: if( !(bDefenseWar && iWarSuccessRatio < -30) )
    1980: if ((iExistingWorkers < ((iNeededWorkers + 1) / 2)))
    1982: if( getPopulation() > 3 || (iProductionRank < (kPlayer.getNumCities() + 1) / 2) )
    1984: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1986: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 3", getName().GetCString());
    1987: return;
    1996: int iNeededFloatingDefenders = (isBarbarian() || bCrushStrategy) ? 0 : kPlayer.AI_getTotalFloatingDefendersNeeded(pArea);
    1997: int iTotalFloatingDefenders = (isBarbarian() ? 0 : kPlayer.AI_getTotalFloatingDefenders(pArea));
    2006: if (iTotalFloatingDefenders < ((iNeededFloatingDefenders + 1) / (bGetBetterUnits ? 3 : 2)))
    2008: if (AI_chooseLeastRepresentedUnit(floatingDefenderTypes))
    2010: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose floating defender 1", getName().GetCString());
    2011: return;
    2016: if( bLandWar && (iWarSuccessRatio < -30 || iEnemyPowerPerc > 150) )
    2023: if ( bDanger || (iTotalFloatingDefenders < (5*iNeededFloatingDefenders)/(bGetBetterUnits ? 6 : 4)))
    2030: if( iWarSuccessRatio < -50 )
    2034: if( bDanger )
    2039: if (AI_chooseLeastRepresentedUnit(defensiveTypes, iOdds))
    2041: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose losing extra defense with odds %d", getName().GetCString(), iOdds);
    2042: return;
    2046: if( !(bDefenseWar && iWarSuccessRatio < -50) )
    2048: if (!(iExistingWorkers == 0))
    2050: if (!bDanger && (iExistingWorkers < ((iNeededWorkers + 1) / 2)))
    2052: if( getPopulation() > 3 || (iProductionRank < (kPlayer.getNumCities() + 1) / 2) )
    2054: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2056: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 4", getName().GetCString());
    2057: return;
    2072: const int iOpeningPopulation = bDelayedOpening ? 3 : 5;
    2077: if (gCityLogLevel >= 2 && bExpansionProducer && kPlayer.getNumCities() <= 4)
    2086: if (!bDanger && !bWarBlocksExpansion && bExpansionAffordable && bExpansionProducer && kPlayer.getNumCities() <= 4 && getPopulation() >= iOpeningPopulation && iPlotSettlerCount == 0 && iNumSettlers < iMaxSettlers && iAreaBestFoundValue >= kPlayer.AI_getMinFoundValue() && (iExistingWorkers > 0 || AI_totalBestBuildValue(area()) == 0))
    2092: if (AI_chooseUnit(UNITAI_SETTLE))
    2094: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses early expansion settler", getName().GetCString());
    2095: return;
    2101: if (bDanger && (iExistingWorkers == 0) && (isCapital() || (iNeededWorkers > 0) || (iNeededSeaWorkers > iExistingSeaWorkers)))
    2103: if( !(bDefenseWar && iWarSuccessRatio < -30) && !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    2105: if ((AI_countNumBonuses(NO_BONUS, true, true, -1, true, false) > 0) || (isCapital() && (getPopulation() > 3) && iNumCitiesInArea > 1))
    2108: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2110: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 5", getName().GetCString());
    2111: return;
    2116: if (iNeededSeaWorkers > iExistingSeaWorkers)
    2118: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    2120: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 2", getName().GetCString());
    2121: return;
    2127: if( !(bDefenseWar && iWarSuccessRatio < -30) )
    2129: if (!bWaterDanger && iNeededSeaWorkers > iExistingSeaWorkers)
    2131: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    2133: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 3", getName().GetCString());
    2134: return;
    2139: if (!bLandWar && !bAssault && (iTargetCulturePerTurn > getCommerceRate(COMMERCE_CULTURE)))
    2141: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, bAggressiveAI ? 10 : 20, 0, bAggressiveAI ? 33 : 50))
    2143: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses minimal culture rate", getName().GetCString());
    2144: return;
    2149: if (bDanger)
    2156: if (!bGetBetterUnits && (bIsCapitalArea) && (iAreaBestFoundValue < (iMinFoundValue * 2)))
    2160: if ((getDomainFreeExperience(DOMAIN_LAND) == 0) && (getYieldRate(YIELD_PRODUCTION) > 4))
    2162: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, (kPlayer.getCurrentEra() > 1) ? 0 : 7, 33))
    2164: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses special BUILDINGFOCUS_EXPERIENCE 1a", getName().GetCString());
    2165: return;
    2170: if (pArea->getCitiesPerPlayer(BARBARIAN_PLAYER) > 0)
    2174: if ((pArea->getNumCities() - iNumCitiesInArea) > 0)
    2179: if( iStartAttackStackRand > 0 )
    2184: if( (iAttackCount) == 0 )
    2186: if( !bFinancialTrouble )
    2188: if (AI_chooseUnit(UNITAI_ATTACK, iStartAttackStackRand))
    2190: return;
    2194: else
    2196: if( (iAttackCount > 1) && (iAttackCityCount == 0) )
    2198: if (AI_chooseUnit(UNITAI_ATTACK_CITY))
    2200: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose start city attack stack", getName().GetCString());
    2201: return;
    2204: else if (iAttackCount < (3 + iBuildUnitProb / 10))
    2206: if (AI_chooseUnit(UNITAI_ATTACK))
    2208: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose add to city attack stack", getName().GetCString());
    2209: return;
    2217: if (!bDanger && (!hasActiveWorldWonder()) && (kPlayer.getNumCities() <= 3))
    2220: if( !bLandWar || (iWarSuccessRatio > 30) )
    2225: if (AI_chooseBuilding(BUILDINGFOCUS_WORLDWONDER, iWonderTime))
    2227: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses oppurtunistic wonder build 1", getName().GetCString());
    2228: return;
    2233: if (!bDanger && !bIsCapitalArea && area()->getCitiesPerPlayer(getOwnerINLINE()) > iNumCapitalAreaCities)
    2237: if( !bLandWar || (iWarSuccessRatio > -30) )
    2239: if( kPlayer.getCapitalCity() == NULL || area()->getPopulationPerPlayer(getOwnerINLINE()) > kPlayer.getCapitalCity()->area()->getPopulationPerPlayer(getOwnerINLINE()) )
    2241: if (AI_chooseBuilding(BUILDINGFOCUS_CAPITAL, 15))
    2243: return;
    2249: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD, isCapital() ? 5 : 30, 30))
    2251: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_FOOD 2", getName().GetCString());
    2252: return;
    2257: if( bLandWar )
    2266: if( !bDanger && !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    2269: iSpreadUnitRoll += bLandWar ? 0 : 10;
    2271: if (AI_bestSpreadUnit(true, true, iSpreadUnitRoll, &eBestSpreadUnit, &iBestSpreadUnitValue))
    2273: if (iBestSpreadUnitValue > iSpreadUnitThreshold)
    2275: if (AI_chooseUnit(eBestSpreadUnit, UNITAI_MISSIONARY))
    2277: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose missionary 1", getName().GetCString());
    2278: return;
    2289: if (AI_trainInquisitor())
    2291: return;
    2297: if( !(bLandWar && iWarSuccessRatio < 30) )
    2299: if (!bDanger && (iProductionRank <= ((kPlayer.getNumCities() / 5) + 1)))
    2304: if (AI_chooseProject())
    2306: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose project 1", getName().GetCString());
    2307: return;
    2314: if (iPlotCityDefenderCount < (AI_minDefenders() + iPlotSettlerCount))
    2316: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    2318: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose min defender", getName().GetCString());
    2319: return;
    2322: if (AI_chooseUnit(UNITAI_ATTACK))
    2324: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose min defender (attack ai)", getName().GetCString());
    2325: return;
    2330: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger )
    2333: if (bFinancialTrouble && (iExistingWorkers < ((3*iNeededWorkers) + 2)/4))
    2335: if ((AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    2337: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    2339: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2341: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 6a", getName().GetCString());
    2342: return;
    2350: if( !(bDefenseWar && iWarSuccessRatio < -50) )
    2352: if ((iAreaBestFoundValue > iMinFoundValue) || (iWaterAreaBestFoundValue > iMinFoundValue))
    2355: if (pWaterArea != NULL)
    2359: if (kPlayer.getCapitalCity() != NULL)
    2364: while (iOverSeasColonies >= iLoop)
    2371: if (bAssault)
    2376: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) < iSettlerSeaNeeded)
    2378: if (AI_chooseUnit(UNITAI_SETTLER_SEA))
    2380: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses main settler sea", getName().GetCString());
    2381: return;
    2386: if (iPlotSettlerCount == 0)
    2388: if ((iNumSettlers < iMaxSettlers))
    2390: if (AI_chooseUnit(UNITAI_SETTLE, bLandWar ? 50 : -1))
    2392: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build settler 1", getName().GetCString());
    2394: if (kPlayer.getNumMilitaryUnits() <= kPlayer.getNumCities() + 1)
    2396: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    2398: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build settler 1 extra quick defense", getName().GetCString());
    2399: return;
    2403: return;
    2411: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger )
    2414: if ( (bFinancialTrouble && (iExistingWorkers < (((8*iNeededWorkers) + 5)/10))) || (iExistingWorkers < ((4*iNeededWorkers) + 3)/6) || ((iExistingWorkers < ((3*iNeededWorkers) + 2)/4) && (((happyLevel() - unhappyLevel() + getEspionageHappinessCounter()) == 0) && (foodDifference(false) > 0))))
    2418: if ((AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    2420: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    2422: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2424: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 6b", getName().GetCString());
    2425: return;
    2436: if (bImportantCity && (iCultureRateRank <= iCulturalVictoryNumCultureCities))
    2438: if (iCultureRateRank == iCulturalVictoryNumCultureCities)
    2440: if (AI_chooseBuilding(BUILDINGFOCUS_BIGCULTURE | BUILDINGFOCUS_CULTURE | BUILDINGFOCUS_WONDEROK, 40))
    2442: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses cultural victory 1", getName().GetCString());
    2443: return;
    2446: else if (GC.getGameINLINE().getSorenRandNum(((iCultureRateRank == 1) ? 4 : 1) + iCulturalVictoryNumCultureCities * 2 + (bLandWar ? 5 : 0), "AI Build up Culture") < iCultureRateRank)
    2448: if (AI_chooseBuilding(BUILDINGFOCUS_BIGCULTURE | BUILDINGFOCUS_CULTURE | BUILDINGFOCUS_WONDEROK, (bLandWar ? 20 : 40)))
    2450: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses cultural victory 2", getName().GetCString());
    2451: return;
    2457: if (!bImportantCity || bLandWar || bAssault)
    2459: if (bPrimaryArea)
    2461: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_ATTACK) == 0)
    2463: if (AI_chooseUnit(UNITAI_ATTACK))
    2465: return;
    2470: if (!bLandWar && !bDanger && !bFinancialTrouble)
    2473: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_EXPLORE) < kPlayer.AI_neededExplorers(pArea))
    2475: if (AI_chooseUnit(UNITAI_EXPLORE))
    2477: return;
    2482: if( bDefenseWar || (bLandWar && (iWarSuccessRatio < -30)) )
    2490: if (AI_chooseLeastRepresentedUnit(panicDefenderTypes, (bGetBetterUnits ? 40 : 60) - iWarSuccessRatio/3))
    2492: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose panic defender", getName().GetCString());
    2493: return;
    2498: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD, 60, 10, (bLandWar ? 30 : -1)))
    2500: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_FOOD 3", getName().GetCString());
    2501: return;
    2505: if (!bDanger && (!hasActiveWorldWonder() || (kPlayer.getNumCities() > 3)))
    2508: if( !bLandWar || (iWarSuccessRatio > -30) )
    2513: if (AI_chooseBuilding(BUILDINGFOCUS_WORLDWONDER, iWonderTime))
    2515: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses oppurtunistic wonder build 2", getName().GetCString());
    2516: return;
    2521: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger )
    2523: if (iExistingWorkers < iNeededWorkers )
    2525: if ((AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    2527: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    2529: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2531: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 6", getName().GetCString());
    2532: return;
    2541: if (AI_chooseBuilding(iEconomyFlags, 10, 25 + iWarTroubleThreshold, (bLandWar ? 50 : -1)))
    2543: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose iEconomyFlags 1", getName().GetCString());
    2544: return;
    2547: if( !bDanger )
    2549: if (iBestSpreadUnitValue > ((iSpreadUnitThreshold * (bLandWar ? 80 : 60)) / 100))
    2551: if (AI_chooseUnit(eBestSpreadUnit, UNITAI_MISSIONARY))
    2553: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose missionary 2", getName().GetCString());
    2554: return;
    2560: if ((getDomainFreeExperience(DOMAIN_LAND) == 0) && (getYieldRate(YIELD_PRODUCTION) > 4))
    2562: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, (kPlayer.getCurrentEra() > 1) ? 0 : 7, 33))
    2564: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses special BUILDINGFOCUS_EXPERIENCE 1", getName().GetCString());
    2565: return;
    2569: int iMaxUnitSpending = (bAggressiveAI ? 6 : 3) + iBuildUnitProb / 3;
    2571: if( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST4) )
    2575: else if( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST3) || kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_DOMINATION3) )
    2579: else if( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST1) )
    2584: if (bAlwaysPeace)
    2588: else if (kPlayer.AI_isDoStrategy(AI_STRATEGY_FINAL_WAR))
    2592: else
    2594: iMaxUnitSpending += bDefenseWar ? 4 : 0;
    2595: switch (pArea->getAreaAIType(getTeam()))
    2597: case AREAAI_OFFENSIVE:
    2599: break;
    2601: case AREAAI_DEFENSIVE:
    2603: break;
    2605: case AREAAI_MASSING:
    2607: break;
    2609: case AREAAI_ASSAULT:
    2611: break;
    2613: case AREAAI_ASSAULT_MASSING:
    2615: break;
    2617: case AREAAI_ASSAULT_ASSIST:
    2619: break;
    2621: case AREAAI_NEUTRAL:
    2622: break;
    2623: default:
    2631: if (iUnitCostPercentage < (iMaxUnitSpending + 10))
    2635: if (NULL != pWaterArea)
    2642: if( (pAssaultWaterArea != NULL) && !bBuildAssault )
    2644: if( (GET_TEAM(getTeam()).getAnyWarPlanCount(true) > 0) )
    2646: if( (pArea->getAreaAIType(getTeam()) != AREAAI_DEFENSIVE) )
    2649: if( !(plot()->isHasPathToEnemyCity(getTeam())) )
    2658: if( bBuildAssault )
    2660: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build assault", getName().GetCString());
    2663: if (NULL != pAssaultWaterArea)
    2667: else
    2673: if (eBestAssaultUnit != NO_UNIT)
    2686: if (NULL != pAssaultWaterArea)
    2690: else
    2701: int iTransports = iLocalTransports + (bPrimaryArea ? iTransportsAtSea : iTransportsAtSea/4);
    2704: if (NULL != pAssaultWaterArea)
    2712: if( iTransportViability > 95 )
    2718: if ((iEscorts < iDesiredEscorts))
    2720: if (AI_chooseUnit(UNITAI_ESCORT_SEA, (iEscorts < iDesiredEscorts/3) ? -1 : 50))
    2723: return;
    2729: if (eBestAttackSeaUnit != NO_UNIT)
    2732: if (GC.getUnitInfo(eBestAttackSeaUnit).getBombardRate() == 0)
    2740: if ((iAttackSea < ((1 + 2 * iTransports) / iDivisor)))
    2742: if (AI_chooseUnit(UNITAI_ATTACK_SEA, bFinancialTrouble ? 20 : 50))
    2745: return;
    2750: if (iUnitsToTransport > iTransportCapacity)
    2752: if ((iUnitCostPercentage < iMaxUnitSpending + 5) || (2*iUnitsToTransport > 3*iTransportCapacity))
    2754: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    2757: return;
    2763: if (iUnitCostPercentage < iMaxUnitSpending)
    2765: if (NULL != pAssaultWaterArea)
    2767: if (!bFinancialTrouble && iCarriers < (kPlayer.AI_totalUnitAIs(UNITAI_ASSAULT_SEA) / 4))
    2770: if (AI_chooseUnit(UNITAI_CARRIER_SEA, (iProductionRank <= ((kPlayer.getNumCities() / 3) + 1)) ? -1 : 30))
    2773: return;
    2782: iTrainInvaderChance += (bAggressiveAI ? 15 : 0);
    2783: iTrainInvaderChance /= (bAssaultAssist ? 2 : 1);
    2784: iTrainInvaderChance /= (bImportantCity ? 2 : 1);
    2785: iTrainInvaderChance /= (bGetBetterUnits ? 2 : 1);
    2790: if( (iUnitsToTransport > iTransportCapacity) && (iUnitsToTransport > (bAssaultAssist ? 2 : 4)*iBestSeaAssaultCapacity) )
    2795: else if( iUnitsToTransport < (iLocalTransports*iBestSeaAssaultCapacity) )
    2800: if( getPopulation() < 4 )
    2810: if( kPlayer.AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ) )
    2815: if (AI_chooseLeastRepresentedUnit(invaderTypes, iTrainInvaderChance))
    2817: if( !bImportantCity && (iUnitsToTransport >= (iLocalTransports*iBestSeaAssaultCapacity)) )
    2822: return;
    2825: if (iUnitCostPercentage < (iMaxUnitSpending))
    2829: if (!bFinancialTrouble && iMissileCarriers > 0 && !bImportantCity)
    2831: if( (iProductionRank <= ((kPlayer.getNumCities() / 2) + 1)) )
    2835: if (eBestMissileCarrierUnit != NO_UNIT)
    2841: if ((kPlayer.AI_totalUnitAIs(UNITAI_MISSILE_AIR) < iMissileCarrierAirNeeded) || (bPrimaryArea && (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_MISSILE_CARRIER_SEA) * GC.getUnitInfo(eBestMissileCarrierUnit).getCargoSpace() < kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_MISSILE_AIR))))
    2845: if (AI_chooseUnit(UNITAI_MISSILE_AIR, (kPlayer.AI_totalUnitAIs(UNITAI_MISSILE_AIR) < iMissileCarrierAirNeeded/2) ? 50 : 20))
    2847: return;
    2864: if (iUnitCostPercentage < (iMaxUnitSpending + 4) && (!bImportantCity || bDefenseWar) )
    2866: if( bLandWar || bAssault || (iFreeAirExperience > 0) || (GC.getGame().getSorenRandNum(3, "AI train air") == 0) )
    2870: if ((iBestAirValue + iBestMissileValue) > 0)
    2873: if (NO_UNIT != eBestAttackAircraft)
    2877: if ((iBestDefenseValue > 0) && (iBestAirValue > iBestDefenseValue))
    2883: if (iBestMissileValue > 0)
    2890: if (bAirBlitz)
    2895: else if (bLandBlitz)
    2901: airUnitTypes.push_back(std::make_pair(UNITAI_ATTACK_AIR, bAirBlitz ? 125 : 80));
    2902: airUnitTypes.push_back(std::make_pair(UNITAI_DEFENSE_AIR, bLandBlitz ? 100 : 100));
    2903: if (iBestMissileValue > 0)
    2905: airUnitTypes.push_back(std::make_pair(UNITAI_MISSILE_AIR, bAssault ? 60 : 40));
    2910: if (iAircraftHave * 2 < iAircraftNeed)
    2912: if (AI_chooseLeastRepresentedUnit(airUnitTypes))
    2914: return;
    2920: if( 3*iFightersHave < iAircraftNeed )
    2922: if (AI_chooseUnit(UNITAI_DEFENSE_AIR))
    2924: return;
    2932: if ( (bLandWar || bAssault) && iUnitCostPercentage < (iMaxUnitSpending))
    2934: if (iCarriers > 0 && !bImportantCity)
    2938: if (eBestCarrierUnit != NO_UNIT)
    2945: if (kPlayer.AI_totalUnitAIs(UNITAI_CARRIER_AIR) < iCarrierAirNeeded)
    2947: if (AI_chooseUnit(UNITAI_CARRIER_AIR, (iFreeAirExperience > 0) ? -1 : 35))
    2949: return;
    2956: if (!bAlwaysPeace && !(bLandWar || bAssault) && (kPlayer.AI_isDoStrategy(AI_STRATEGY_OWABWNW) || (GC.getGame().getSorenRandNum(12, "AI consider Nuke") == 0)))
    2958: if( !bFinancialTrouble )
    2962: if ((iTotalNukes < iNukesWanted) && (GC.getGame().getSorenRandNum(100, "AI train nuke MWAHAHAH") < (90 - (80 * iTotalNukes) / iNukesWanted)))
    2964: if ((pWaterArea != NULL))
    2966: if (AI_chooseUnit(UNITAI_MISSILE_CARRIER_SEA, 50))
    2968: return;
    2972: if (AI_chooseUnit(UNITAI_ICBM))
    2974: return;
    2981: if (!bAssault && (!bImportantCity || bDefenseWar) && (iUnitCostPercentage < iMaxUnitSpending))
    2983: if (!bFinancialTrouble && (bLandWar || (kPlayer.AI_isDoStrategy(AI_STRATEGY_DAGGER) && !bGetBetterUnits)))
    2987: if (bAggressiveAI)
    2992: if( bGetBetterUnits )
    2996: else if ((pArea->getAreaAIType(getTeam()) == AREAAI_MASSING) || (pArea->getAreaAIType(getTeam()) == AREAAI_ASSAULT_MASSING))
    2998: iTrainInvaderChance = (100 - ((100 - iTrainInvaderChance) / (bCrushStrategy ? 6 : 3)));
    3001: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, bDefenseWar ? 10 : 30))
    3003: return;
    3010: invaderTypes.push_back(std::make_pair(UNITAI_PARADROP, (kPlayer.AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ) ? 30 : 20) / (bAssault ? 2 : 1)));
    3011: if (isAICunning(16))
    3015: if (!bAssault)
    3017: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_PILLAGE) <= ((iNumCitiesInArea + 1) / 2))
    3023: if (AI_chooseLeastRepresentedUnit(invaderTypes, iTrainInvaderChance))
    3025: return;
    3030: if ((pWaterArea != NULL) && !bDefenseWar && !bAssault)
    3032: if( !bFinancialTrouble )
    3035: if( kPlayer.AI_totalUnitAIs(UNITAI_ASSAULT_SEA) < (kPlayer.getNumCities() - iNumCapitalAreaCities)/3 )
    3037: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    3039: return;
    3043: if (kPlayer.AI_calculateUnitAIViability(UNITAI_SETTLER_SEA, DOMAIN_SEA) < 61)
    3046: if( kPlayer.AI_totalUnitAIs(UNITAI_SETTLER_SEA) > kPlayer.AI_getNumAIUnits(UNITAI_RESERVE_SEA) )
    3048: if (AI_chooseUnit(UNITAI_RESERVE_SEA))
    3050: return;
    3058: if ((pWaterArea != NULL) && !bLandWar && !bAssault && !bFinancialTrouble)
    3065: if (kPlayer.isNoForeignTrade())
    3070: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_PIRATE_SEA) < iNeededPirates)
    3072: if (kPlayer.AI_calculateUnitAIViability(UNITAI_PIRATE_SEA, DOMAIN_SEA) > 49)
    3074: if (AI_chooseUnit(UNITAI_PIRATE_SEA, iWaterPercent / (1 + iPirateCount)))
    3076: return;
    3082: if (!bLandWar && !bFinancialTrouble)
    3084: if ((pWaterArea != NULL) && (iWaterPercent > 40))
    3086: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_SPY) > 0)
    3088: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SPY_SEA) == 0)
    3090: if (AI_chooseUnit(UNITAI_SPY_SEA))
    3092: return;
    3099: if (iBestSpreadUnitValue > ((iSpreadUnitThreshold * 40) / 100))
    3101: if (AI_chooseUnit(eBestSpreadUnit, UNITAI_MISSIONARY))
    3103: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose missionary 3", getName().GetCString());
    3104: return;
    3109: if (iTotalFloatingDefenders < iNeededFloatingDefenders && (!bFinancialTrouble || bLandWar))
    3111: if (AI_chooseLeastRepresentedUnit(floatingDefenderTypes, 50))
    3113: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose floating defender 2", getName().GetCString());
    3114: return;
    3120: iNeededSpies += isCapital() ? 1 : 0;
    3121: if (iNumSpies < iNeededSpies)
    3123: if (AI_chooseUnit(UNITAI_SPY, 5 + 50 / (1 + iNumSpies)))
    3125: return;
    3129: if (bLandWar && !bDanger)
    3131: if (iNumSettlers < iMaxSettlers)
    3133: if (!bFinancialTrouble)
    3135: if (iAreaBestFoundValue > iMinFoundValue)
    3137: if (AI_chooseUnit(UNITAI_SETTLE))
    3139: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build settler 2", getName().GetCString());
    3140: return;
    3147: if ((iProductionRank <= ((kPlayer.getNumCities() > 8) ? 3 : 2)) && (getPopulation() > 3))
    3153: if (GC.getGameINLINE().getElapsedGameTurns() < (100 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getConstructPercent() / 100) && iNumCitiesInArea > 1)
    3158: else if (iNumCitiesInArea >= 3)
    3163: else
    3169: if (bAggressiveAI)
    3177: if (iProductionRank == 1)
    3182: if (iWonderRoll < iWonderRand)
    3185: if (bLandWar)
    3190: if (AI_chooseBuilding(BUILDINGFOCUS_WORLDWONDER, iWonderMaxTurns))
    3192: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses oppurtunistic wonder build 3", getName().GetCString());
    3193: return;
    3198: if (iUnitCostPercentage < iMaxUnitSpending + 4 && !bFinancialTrouble)
    3200: if ((iAircraftHave * 2 >= iAircraftNeed) && (iAircraftHave < iAircraftNeed))
    3204: if( iFreeAirExperience > 0 || (iProductionRank <= (1 + kPlayer.getNumCities()/2)) )
    3209: if (AI_chooseLeastRepresentedUnit(airUnitTypes, iOdds))
    3211: return;
    3216: if (!bLandWar)
    3218: if ((iCulturePressure > 90) || kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2))
    3220: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 20))
    3222: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses cultural pressure/cultural victory 3", getName().GetCString());
    3223: return;
    3227: if (pWaterArea != NULL && bFinancialTrouble)
    3229: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_MISSIONARY) > 0)
    3231: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_MISSIONARY_SEA) == 0)
    3233: if (AI_chooseUnit(UNITAI_MISSIONARY_SEA))
    3235: return;
    3243: if (getCommerceRateTimes100(COMMERCE_CULTURE) == 0)
    3245: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30))
    3247: return;
    3251: if (!bAlwaysPeace )
    3253: if (!bDanger)
    3255: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, 3*getPopulation()))
    3257: return;
    3261: if (AI_chooseBuilding(BUILDINGFOCUS_DEFENSE, 20, 0, bDanger ? -1 : 3*getPopulation()))
    3263: return;
    3266: if (bDanger)
    3268: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, 2*getPopulation()))
    3270: return;
    3275: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 20, 4))
    3277: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_PRODUCTION 2", getName().GetCString());
    3278: return;
    3282: if (AI_chooseBuilding(iEconomyFlags, 15, 20))
    3284: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose iEconomyFlags 2", getName().GetCString());
    3285: return;
    3289: if (!bLandWar)
    3291: if (AI_chooseBuilding(iEconomyFlags, 40, 8))
    3293: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose iEconomyFlags 3", getName().GetCString());
    3294: return;
    3297: if (iCulturePressure > 50)
    3299: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 60))
    3301: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose cultural pressure 2", getName().GetCString());
    3302: return;
    3306: if (pWaterArea != NULL)
    3308: if (bPrimaryArea)
    3310: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_EXPLORE_SEA) < std::min(1, kPlayer.AI_neededExplorers(pWaterArea)))
    3312: if (AI_chooseUnit(UNITAI_EXPLORE_SEA))
    3314: return;
    3320: if (getBaseYieldRate(YIELD_PRODUCTION) >= 8)
    3322: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 80))
    3324: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_PRODUCTION 3", getName().GetCString());
    3325: return;
    3330: if (plot()->plotCheck(PUF_isUnitAIType, UNITAI_CITY_COUNTER, -1, getOwnerINLINE()) == NULL)
    3332: if (AI_chooseUnit(UNITAI_CITY_COUNTER))
    3334: return;
    3339: if (!bLandWar && bFinancialTrouble)
    3341: if (AI_chooseBuilding(BUILDINGFOCUS_GOLD))
    3343: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose financial trouble gold", getName().GetCString());
    3344: return;
    3349: if (iUnitCostPercentage < iMaxUnitSpending + 5)
    3351: if ((bLandWar) || ((kPlayer.getNumCities() <= 3) && (GC.getGameINLINE().getElapsedGameTurns() < 60)) || (GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") < iBuildUnitProb) || (isHuman() && (getGameTurnFounded() == GC.getGameINLINE().getGameTurn())))
    3356: if (AI_chooseUnit())
    3358: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose unit by probability", getName().GetCString());
    3359: return;
    3370: if ((iProductionRank <= ((kPlayer.getNumCities() > 8) ? 3 : 2)) && (getPopulation() > 3))
    3373: if (AI_chooseProject())
    3375: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose project 2", getName().GetCString());
    3376: return;
    3381: if (AI_chooseBuilding())
    3383: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose building by probability", getName().GetCString());
    3384: return;
    3387: if (!bChooseUnit && !bFinancialTrouble && kPlayer.AI_isDoStrategy(AI_STRATEGY_FINAL_WAR))
    3389: if (AI_chooseUnit())
    3391: return;
    3395: if (AI_chooseProcess())
    3397: return;
    3409: if (!bRestorePreviousOrder)
    3413: for (int iBuildingClass = 0; iBuildingClass < GC.getNumBuildingClassInfos(); ++iBuildingClass)
    3416: if (eBuilding == NO_BUILDING || !canConstruct(eBuilding) || isLimitedWonderClass((BuildingClassTypes)iBuildingClass))
    3419: continue;
    3425: if (iScore > iBestRescueScore)
    3431: if (eRescueBuilding != NO_BUILDING)
    3434: if (gCityLogLevel >= 1) logBBAI(" City %S rescues empty production with valued building %S", getName().GetCString(), GC.getBuildingInfo(eRescueBuilding).getDescription());
    3436: return;
    3442: for (int iUnitClass = 0; iUnitClass < GC.getNumUnitClassInfos(); ++iUnitClass)
    3445: if (eUnit == NO_UNIT || !canTrain(eUnit) || GC.getUnitInfo(eUnit).getCombat() <= 0)
    3447: continue;
    3450: if (eUnitAI == NO_UNITAI)
    3452: continue;
    3459: if (iScore > iBestRescueScore)
    3466: if (eRescueUnit != NO_UNIT)
    3469: if (gCityLogLevel >= 1) logBBAI(" City %S rescues empty production with valued combat unit %S", getName().GetCString(), GC.getUnitInfo(eRescueUnit).getDescription());
    3471: return;
    3480: if (bRestorePreviousOrder)
    3484: return;
    3492: if (gCityLogLevel >= 1) logBBAI(" City %S found no legal production; retry remains dirty", getName().GetCString());
    calls: CvCityAI::AI_isDanger(); CvCity::getOwnerINLINE() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isAnarchy() const; CvCityAI::AI_setChooseProductionDirty(bool); CvCity::isProduction() const; CvCity::getProduction() const; CvCity::getProductionUnitAI() const; CvPlayerAI::AI_isFinancialTrouble() const; CvCity::isFoodProduction() const; CvArea::getAreaAIType(TeamTypes) const; CvCity::area() const; CvCity::getTeam() const; CvCity::getProductionTurnsLeft() const; CvCity::getProductionUnit() const; CvCity::plot() const; CvPlot::getNumDefenders(PlayerTypes) const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getCombat() const; CvCity::getProductionBuilding() const; isLimitedWonderClass(BuildingClassTypes); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getBuildingClassType() const; CvCity::getOrderData(int) const; CvCity::canContinueProduction(OrderData); CvCity::clearOrderQueue(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::isHuman() const; CvCity::isProductionAutomated() const; CvCityAI::AI_buildGovernorChooseProduction(); CvCity::pushOrder(OrderTypes, int, int, bool, bool, bool, bool); CvCity::waterArea(bool) const; CvTeamAI::AI_isWaterAreaRelevant(CvArea*); CvTeamAI::getTeam(TeamTypes); CvPlayerAI::AI_getWaterDanger(CvPlot*, int, bool) const; CvTeam::hasMetHuman() const; CvPlayerAI::AI_isPrimaryArea(CvArea*) const; CvCityAI::AI_calculateCulturePressure(bool); CvArea::getCitiesPerPlayer(PlayerTypes) const; CvCity::findCommerceRateRank(CommerceTypes) const; CvGame::culturalVictoryNumCultureCities(); CvGlobals::getGameINLINE(); CvTeamAI::AI_getWarSuccessCapitulationRatio() const; CvTeamAI::AI_getEnemyPowerPercent(bool) const; CvTeam::isAVassal() const; CvTeam::isMasterPlanningLandWar(CvArea*); CvTeam::isMasterPlanningSeaWar(CvArea*); CvPlayerAI::AI_isDoStrategy(int) const; CvGame::isOption(GameOptionTypes) const; CvPlayer::calculateUnitCost() const; CvPlayer::calculatePreInflatedCosts() const; CvCityAI::AI_calculateWaterWorldPercent(); CvCityAI::AI_buildUnitProb(); CvPlayerAI::AI_getAgenda() const; CvPlayerAI::AI_getAgendaBudget(AIAgendaBudgetTypes) const; range(int, int, int); CvPlayer::getNumCities() const; CvGlobals::getNumTerrainInfos(); CvGlobals::getTerrainInfo(TerrainTypes); CvTerrainInfo::isWater() const; CvTeam::isTerrainTrade(TerrainTypes) const; CvTeam::getAtWarCount(bool, bool) const; CvPlayer::getCurrentEra() const; CvPlayer::countNumCoastalCities() const; CvTeam::isTechTrading() const; CvPlayerAI::AI_totalAreaUnitAIs(CvArea*, UnitAITypes) const; CvPlayerAI::AI_neededWorkers(CvArea*) const; CvCityAI::AI_neededSeaWorkers(); CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const; CvCityAI::AI_calculateTargetCulturePerTurn(); CvCity::getArea() const; CvPlayerAI::AI_getNumAreaCitySites(int, int&, CvPlot const*) const; CvGlobals::getMap(); CvMap::findBiggestArea(bool); CvArea::getID() const; CvPlayerAI::AI_getNumAdjacentAreaCitySites(int, int, int&, CvPlot const*) const; CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvPlayer::getCapitalCity() const; CvPlayer::calculateGoldRate() const; isAIEconomy(int); CvCityAI::AI_isEmphasizeGreatPeople(); CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvGame::getSorenRandNum(int, char const*); CvCity::getDomainFreeExperience(DomainTypes) const; CvCity::getSpecialistFreeExperience() const; CvCityAI::AI_assignWorkingPlots(); CvCity::findYieldRateRank(YieldTypes) const; logBBAI(char*, ...); CvCity::getName(unsigned int) const; CvCity::getPopulation() const; CvWString::~CvWString(); CvWString::GetCString() const; CvCity::isBarbarian() const; CvCityAI::AI_isDefended(int); PUF_isUnitAIType(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvCityAI::AI_chooseDefender(); CvCityAI::AI_chooseUnit(UnitAITypes, int); CvCityAI::AI_getWorkersHave(); CvCityAI::AI_getWorkersNeeded(); CvCity::getGameTurnAcquired() const; CvGame::getGameTurn(); CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getTrainPercent() const; CvArea::getNumCities() const; CvCityAI::AI_chooseBuilding(int, int, int, int); CvCityAI::AI_chooseLeastRepresentedUnit(std::vector<std::pair<UnitAITypes, int>, std::allocator<std::pair<UnitAITypes, int>>>&, int); CvCity::getCultureLevel() const; CvCityAI::AI_chooseProcess(CommerceTypes); CvPlayer::isRebel() const; CvCity::isOccupation() const; CvCityAI::AI_minDefenders(); CvPlayerAI::AI_getTotalFloatingDefendersNeeded(CvArea*) const; CvPlayerAI::AI_getTotalFloatingDefenders(CvArea*) const; CvCity::getYieldRate(YieldTypes) const; CvPlayerAI::AI_bestCityUnitAIValue(UnitAITypes, CvCity*, UnitTypes*) const; CvPlayerAI::AI_getNumAIUnits(UnitAITypes) const; CvGame::getBestLandUnitCombat() const; CvGlobals::getGame(); CvUnitInfo::getAirCombat() const; CvUnitInfo::getCargoSpace() const; CvCity::getCommerceRate(CommerceTypes) const; CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; isAICunning(int); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotXY(int, int, int, int); CvPlot::isVisible(TeamTypes, bool) const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getTeam() const; CvUnit::isBarbarian() const; CvUnit::isInvisible(TeamTypes, bool, bool) const; CvTeam::isAtWar(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; CvPlayerAI::AI_getAttitude(PlayerTypes, bool) const; CvUnit::getOwnerINLINE() const; CvUnit::getDomainType() const; CvUnit::canAttack() const; CvUnit::currCombatStr(CvPlot const*, CvUnit const*, CombatDetails*) const; CvPlayerAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool) const; AIDecisionPolicy::developBeforeReinforcing(int, int); CvCityAI::AI_totalBestBuildValue(CvArea*); CvPlayer::isStrike() const; PUF_canDefend(CvUnit const*, int, int); PUF_isDomainType(CvUnit const*, int, int); CvPlayerAI::AI_countSeaOnlySettlementSites(CvPlot const*) const; CvCity::isCapital() const; CvGame::getElapsedGameTurns() const; CvCityAI::AI_countNumImprovableBonuses(bool, TechTypes, bool, bool); CvPlayer::getCurrentResearch() const; CvCity::goodHealth() const; CvCity::badHealth(bool, int) const; CvTeam::isCapitulated() const; CvCityAI::AI_neededDefenders(); AIHierarchyPolicy::transportCapacityDivisor(int); CvPlayerAI::AI_getNavalPriority() const; CvPlayer::countNumCoastalCitiesByArea(CvArea*) const; CvPlayerAI::AI_getNumTrainAIUnits(UnitAITypes) const; CvPlayerAI::AI_countNumAreaHostileUnits(CvArea*, bool, bool, bool, bool) const; CvGame::getStartEra() const; CvGlobals::getNumEraInfos(); AIDecisionPolicy::scaledTurns(int, int); CvPlayerAI::AI_getMinFoundValue() const; CvCityAI::AI_countNumBonuses(BonusTypes, bool, bool, int, bool, bool); CvCity::hasActiveWorldWonder() const; CvCity::getPersonalityType() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getWonderConstructRand() const; CvArea::getPopulationPerPlayer(PlayerTypes) const; CvCityAI::AI_bestSpreadUnit(bool, bool, int, UnitTypes*, int*); CvCityAI::AI_chooseUnit(UnitTypes, UnitAITypes); CvCityAI::AI_trainInquisitor(); CvCityAI::AI_chooseProject(); CvPlayer::getNumMilitaryUnits() const; CvCity::unhappyLevel(int) const; CvCity::happyLevel() const; CvCity::foodDifference(bool) const; CvCity::getEspionageHappinessCounter() const; CvPlayerAI::AI_neededExplorers(CvArea*) const; CvTeam::getAnyWarPlanCount(bool) const; CvPlot::isHasPathToEnemyCity(TeamTypes, bool); CvPlayerAI::AI_calculateUnitAIViability(UnitAITypes, DomainTypes) const; CvUnitInfo::getBombardRate() const; CvGame::getNumCities() const; CvArea::getNumTiles() const; CvPlayer::isNoForeignTrade() const; CvGameSpeedInfo::getConstructPercent() const; CvCity::getCommerceRateTimes100(CommerceTypes) const; CvCity::getBaseYieldRate(YieldTypes) const; CvPlot::plotCheck(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvCity::getGameTurnFounded() const; CvGlobals::getNumBuildingClassInfos(); CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvCity::canConstruct(BuildingTypes, bool, bool, bool) const; CvCityAI::AI_buildingValueThreshold(BuildingTypes, int, int); CvCity::getProductionTurnsLeft(BuildingTypes, int) const; CvInfoBase::getDescription(unsigned int) const; CvGlobals::getNumUnitClassInfos(); CvCivilizationInfo::getCivilizationUnits(int) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvUnitInfo::getDefaultUnitAIType() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvCity::getProductionTurnsLeft(UnitTypes, int) const

## CvCityAI::AI_doHurry(bool) [1237] CvCityAI.cpp:8996-9695 (depth 0)
    9014: if (isBarbarian())
    9016: return;
    9019: if ((getProduction() == 0) && !bForce)
    9021: return;
    9032: for (iI = 0; iI < GC.getNumHurryInfos(); iI++)
    9034: if (canHurry((HurryTypes)iI))
    9036: if (bForce)
    9039: break;
    9048: if (isHuman())
    9061: int iSpendMultiple = (kOwner.getCommercePercent(COMMERCE_RESEARCH) == 100) ? 1 : 2;
    9062: if (iHurryGold > 0 && getProductionTurnsLeft() > 2 && ((__int64)iSpendMultiple * iHurryGold) <= iExcessGold)
    9065: if (gCityLogLevel >= 2)
    9071: return;
    9080: if (getProduction() > 0)
    9082: if (AI_getHappyFromHurry((HurryTypes)iI) > 0)
    9089: if( gCityLogLevel >= 2 )
    9097: break;
    9107: if ( (area()->getAreaAIType(getTeam()) == AREAAI_DEFENSIVE) && GET_TEAM(getTeam()).AI_getEnemyPowerPercent(true) > 150 )
    9109: if( eProductionUnit != NO_UNIT && GC.getGameINLINE().AI_combatValue(eProductionUnit) > 33 && getProduction() > 0 )
    9111: if( (iHurryPopulation > 0) && (iHurryAngerLength == 0 || getHurryAngerTimer() < 2) && AIDecisionPolicy::emergencyPopulation(iHurryPopulation, getPopulation()))
    9115: if( GET_PLAYER(getOwnerINLINE()).AI_isDoStrategy(AI_STRATEGY_TURTLE) )
    9119: else if( (3*(getPopulation() - iHurryPopulation)) < getHighestPopulation()*2 )
    9123: else if( GET_PLAYER(getOwnerINLINE()).AI_isFinancialTrouble() )
    9127: else
    9129: for( int iJ = 0; iJ < MAX_CIV_TEAMS; iJ++ )
    9131: if( GET_TEAM((TeamTypes)iJ).isAlive() && !GET_TEAM((TeamTypes)iJ).isMinorCiv() )
    9133: if( GET_TEAM(getTeam()).isAtWar((TeamTypes)iJ) && GET_TEAM(getTeam()).AI_getAtWarCounter((TeamTypes)iJ) < 10 )
    9136: break;
    9142: if( !bWait )
    9144: if( gCityLogLevel >= 2 )
    9149: break;
    9152: else
    9154: if( !(GET_PLAYER(getOwnerINLINE()).AI_isFinancialTrouble()) )
    9157: if( iHurryGold > 0 && iHurryAngerLength == 0 )
    9162: if( GET_PLAYER(getOwnerINLINE()).AI_isDoStrategy(AI_STRATEGY_TURTLE) )
    9164: if( (bDanger ? 5 : 8)*iHurryGold < GET_PLAYER(getOwnerINLINE()).getGold() )
    9169: else
    9171: if( (bDanger ? 8 : 12)*iHurryGold < GET_PLAYER(getOwnerINLINE()).getGold() )
    9177: if( !bWait )
    9179: if( gCityLogLevel >= 2 )
    9184: break;
    9195: if (!isHuman() && hurryGold((HurryTypes)iI) > 0 && iHurryPopulation == 0) continue;
    9197: if ((iHurryAngerLength == 0) && (iHurryPopulation == 0))
    9199: if (GET_PLAYER(getOwnerINLINE()).AI_avoidScience())
    9201: if (GET_PLAYER(getOwnerINLINE()).getGold() > GET_PLAYER(getOwnerINLINE()).AI_goldTarget())
    9207: if (eProductionBuilding != NO_BUILDING)
    9213: if (iValuePerTurn > 0)
    9224: if ( (iHurryGold > 0) && ((iHurryGold / iValuePerTurn) < getProductionTurnsLeft(eProductionBuilding, 1)) )
    9238: iGoldThreshold -= (GET_PLAYER(getOwnerINLINE()).AI_goldToUpgradeAllUnits() / ((GET_TEAM(getTeam()).getAnyWarPlanCount(true) > 0) ? 1 : 3));
    9240: if (iHurryGold < iGoldThreshold)
    9250: if( gCityLogLevel >= 2 )
    9258: return;
    9265: if (eProductionBuilding != NO_BUILDING)
    9267: if (isWorldWonderClass((BuildingClassTypes)(GC.getBuildingInfo(eProductionBuilding).getBuildingClassType())))
    9273: if (eProductionBuilding != NO_BUILDING)
    9275: if (GC.getBuildingInfo(eProductionBuilding).getDefenseModifier() > 0)
    9277: if (bDanger)
    9285: if (eProductionBuilding != NO_BUILDING)
    9287: if (GC.getBuildingInfo(eProductionBuilding).getBombardDefenseModifier() > 0)
    9289: if (bDanger)
    9297: if (eProductionBuilding != NO_BUILDING)
    9299: if (GC.getBuildingInfo(eProductionBuilding).getYieldModifier(YIELD_PRODUCTION) > 0)
    9301: if (getBaseYieldRate(YIELD_PRODUCTION) >= 6)
    9309: if (eProductionBuilding != NO_BUILDING)
    9311: if ((GC.getBuildingInfo(eProductionBuilding).getCommerceChange(COMMERCE_CULTURE) > 0) || (GC.getBuildingInfo(eProductionBuilding).getObsoleteSafeCommerceChange(COMMERCE_CULTURE) > 0))
    9314: if ((getCommerceRateTimes100(COMMERCE_CULTURE) == 0) || (plot()->calculateCulturePercent(getOwnerINLINE()) < 40))
    9317: if (getCommerceRateTimes100(COMMERCE_CULTURE) == 0)
    9321: if (AI_countNumBonuses(NO_BONUS, false, true, 2, true, true) > 0)
    9330: if (eProductionBuilding != NO_BUILDING)
    9332: if (GC.getBuildingInfo(eProductionBuilding).getHappiness() > 0)
    9334: if (angryPopulation() > 0)
    9341: if (eProductionBuilding != NO_BUILDING)
    9343: if (GC.getBuildingInfo(eProductionBuilding).getHealth() > 0)
    9345: if (healthRate() < 0)
    9352: if (eProductionBuilding != NO_BUILDING)
    9354: if (GC.getBuildingInfo(eProductionBuilding).getSeaPlotYieldChange(YIELD_FOOD) > 0 || GC.getBuildingInfo(eProductionBuilding).getRiverPlotYieldChange(YIELD_FOOD) > 0)
    9359: if (AI_buildingSpecialYieldChangeValue(eProductionBuilding, YIELD_FOOD) > (getPopulation() * 2))
    9367: if (eProductionBuilding != NO_BUILDING)
    9369: if (GC.getBuildingInfo(eProductionBuilding).getFreeExperience() > 0)
    9371: if (bDanger)
    9379: if (eProductionBuilding != NO_BUILDING)
    9381: if (GC.getBuildingInfo(eProductionBuilding).getMaintenanceModifier() < 0)
    9383: if (getMaintenance() >= 10)
    9391: if (eProductionBuilding != NO_BUILDING)
    9393: if (GC.getDefineINT("DEFAULT_SPECIALIST") != NO_SPECIALIST)
    9395: if (getSpecialistCount((SpecialistTypes)(GC.getDefineINT("DEFAULT_SPECIALIST"))) > 0)
    9397: for (iJ = 0; iJ < GC.getNumSpecialistInfos(); iJ++)
    9399: if (GC.getBuildingInfo(eProductionBuilding).getSpecialistCount(iJ) > 0)
    9402: break;
    9409: if (eProductionBuilding != NO_BUILDING)
    9411: if (GC.getBuildingInfo(eProductionBuilding).getCommerceModifier(COMMERCE_GOLD) > 0)
    9413: if (GET_PLAYER(getOwnerINLINE()).AI_isFinancialTrouble())
    9415: if (getBaseCommerceRate(COMMERCE_GOLD) >= 16)
    9423: if (eProductionBuilding != NO_BUILDING)
    9425: if (GC.getBuildingInfo(eProductionBuilding).getCommerceModifier(COMMERCE_RESEARCH) > 0)
    9427: if (!(GET_PLAYER(getOwnerINLINE()).AI_avoidScience()))
    9429: if (getBaseCommerceRate(COMMERCE_RESEARCH) >= 16)
    9437: if (eProductionBuilding != NO_BUILDING)
    9439: if (GC.getBuildingInfo(eProductionBuilding).getFoodKept() > 0)
    9447: if (eProductionUnit != NO_UNIT)
    9449: if (GC.getUnitInfo(eProductionUnit).getDomainType() == DOMAIN_LAND)
    9451: if (GC.getUnitInfo(eProductionUnit).getCombat() > 0)
    9453: if (bDanger)
    9462: if (eProductionUnitAI == UNITAI_CITY_DEFENSE)
    9464: if (plot()->plotCheck(PUF_isUnitAIType, UNITAI_SETTLE, -1, getOwnerINLINE()) != NULL)
    9466: if (!AI_isDefended(-2))
    9473: if (eProductionUnitAI == UNITAI_SETTLE)
    9475: if (area()->getNumAIUnits(getOwnerINLINE(), UNITAI_SETTLE) == 0)
    9477: if (!(GET_PLAYER(getOwnerINLINE()).AI_isFinancialTrouble()))
    9479: if (area()->getBestFoundValue(getOwnerINLINE()) > 0)
    9489: if (eProductionUnitAI == UNITAI_SETTLER_SEA)
    9491: if (pWaterArea != NULL)
    9493: if (pWaterArea->getNumAIUnits(getOwnerINLINE(), UNITAI_SETTLER_SEA) == 0)
    9495: if (area()->getNumAIUnits(getOwnerINLINE(), UNITAI_SETTLE) > 0)
    9503: if (eProductionUnitAI == UNITAI_WORKER)
    9505: if (GET_PLAYER(getOwnerINLINE()).AI_neededWorkers(area()) > (area()->getNumAIUnits(getOwnerINLINE(), UNITAI_WORKER) * 2))
    9513: if (eProductionUnitAI == UNITAI_WORKER_SEA)
    9515: if (AI_neededSeaWorkers() > 0)
    9524: if (NO_UNIT != getProductionUnit())
    9528: else if (NO_BUILDING != getProductionBuilding())
    9532: else if (NO_PROJECT != getProductionProject())
    9536: else
    9544: if (bGrowth)
    9547: if ((iHurryGold > 0) && ((iHurryGold * 16) < GET_PLAYER(getOwnerINLINE()).getGold()))
    9554: if( gCityLogLevel >= 2 )
    9562: break;
    9580: if( (iHurryPopulation > 0) && (getPopulation() > iHurryPopulation) )
    9583: if (AI_countGoodTiles((healthRate(0) == 0), false, 100) <= (getPopulation() - iHurryPopulation))
    9590: if( gCityLogLevel >= 2 )
    9598: break;
    9603: if ((iHurryPopulation > 0) && (AI_countGoodTiles((healthRate(0) == 0), false, 100) <= (getPopulation() - iHurryPopulation)))
    9608: if (getProductionTurnsLeft() > iMinTurns)
    9612: if ((iHurryPopulation * 3) > (getProductionTurnsLeft() * 2))
    9617: if (!bWait)
    9619: if (iHurryAngerLength > 0)
    9622: if (!bEssential && ((iHurryPopulation < (1 + GC.getDefineINT("HURRY_POP_ANGER"))) || ((getPopulation() - iHurryPopulation) <= std::max(3, (getHighestPopulation() / 2)))))
    9626: else
    9629: if (getHurryAngerTimer() > 1)
    9631: if (!bEssential)
    9635: else if (GC.getDefineINT("HURRY_POP_ANGER") == iHurryPopulation && angryPopulation() > 0)
    9645: if (!bWait && !bEssential)
    9650: for (iJ = 0; iJ < NUM_CITY_PLOTS; iJ++)
    9652: if (iJ != CITY_HOME_PLOT)
    9656: if (pLoopPlot != NULL)
    9658: if (pLoopPlot->getWorkingCity() == this)
    9666: if (iFoodSurplus < 3)
    9674: if (!bWait)
    9681: if( gCityLogLevel >= 2 )
    9689: break;
    calls: CvCity::isBarbarian() const; CvCity::getProduction() const; CvCity::waterArea(bool) const; CvCity::getProductionUnit() const; CvCity::getProductionUnitAI() const; CvCity::getProductionBuilding() const; CvCityAI::AI_isDanger(); CvGlobals::getNumHurryInfos(); CvGlobals::getInstance(); CvCity::canHurry(HurryTypes, bool) const; CvCity::hurry(HurryTypes); CvCity::hurryAngerLength(HurryTypes) const; CvCity::hurryPopulation(HurryTypes) const; CvCity::isHuman() const; CvCity::hurryGold(HurryTypes) const; CvCity::getOwnerINLINE() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getGold() const; CvPlayerAI::AI_goldTarget() const; CvPlayer::getCommercePercent(CommerceTypes) const; CvCity::getProductionTurnsLeft() const; logBBAI(char*, ...); CvCity::getName(unsigned int) const; CvWString::~CvWString(); CvWString::GetCString() const; CvCityAI::AI_getHappyFromHurry(HurryTypes); CvArea::getAreaAIType(TeamTypes) const; CvCity::area() const; CvCity::getTeam() const; CvTeamAI::AI_getEnemyPowerPercent(bool) const; CvTeamAI::getTeam(TeamTypes); CvGameAI::AI_combatValue(UnitTypes); CvGlobals::getGameINLINE(); AIDecisionPolicy::emergencyPopulation(int, int); CvCity::getPopulation() const; CvCity::getHurryAngerTimer() const; CvPlayerAI::AI_isDoStrategy(int) const; CvCity::getHighestPopulation() const; CvPlayerAI::AI_isFinancialTrouble() const; CvTeam::isMinorCiv() const; CvTeam::isAlive() const; CvTeam::isAtWar(TeamTypes) const; CvTeamAI::AI_getAtWarCounter(TeamTypes) const; CvPlayerAI::AI_avoidScience() const; CvCityAI::AI_buildingValueThreshold(BuildingTypes, int, int); CvCity::getProductionTurnsLeft(BuildingTypes, int) const; CvPlayerAI::AI_goldToUpgradeAllUnits(int) const; CvTeam::getAnyWarPlanCount(bool) const; isWorldWonderClass(BuildingClassTypes); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getBuildingClassType() const; CvBuildingInfo::getDefenseModifier() const; CvBuildingInfo::getBombardDefenseModifier() const; CvBuildingInfo::getYieldModifier(int) const; CvCity::getBaseYieldRate(YieldTypes) const; CvBuildingInfo::getCommerceChange(int) const; CvBuildingInfo::getObsoleteSafeCommerceChange(int) const; CvCity::plot() const; CvCity::getCommerceRateTimes100(CommerceTypes) const; CvPlot::calculateCulturePercent(PlayerTypes) const; CvCityAI::AI_countNumBonuses(BonusTypes, bool, bool, int, bool, bool); CvBuildingInfo::getHappiness() const; CvCity::angryPopulation(int) const; CvBuildingInfo::getHealth() const; CvCity::healthRate(bool, int) const; CvBuildingInfo::getSeaPlotYieldChange(int) const; CvBuildingInfo::getRiverPlotYieldChange(int) const; CvCityAI::AI_buildingSpecialYieldChangeValue(BuildingTypes, YieldTypes); CvBuildingInfo::getFreeExperience() const; CvBuildingInfo::getMaintenanceModifier() const; CvCity::getMaintenance() const; CvGlobals::getDefineINT(char const*) const; CvCity::getSpecialistCount(SpecialistTypes) const; CvGlobals::getNumSpecialistInfos(); CvBuildingInfo::getSpecialistCount(int) const; CvBuildingInfo::getCommerceModifier(int) const; CvCity::getBaseCommerceRate(CommerceTypes) const; CvBuildingInfo::getFoodKept() const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getDomainType() const; CvUnitInfo::getCombat() const; PUF_isUnitAIType(CvUnit const*, int, int); CvPlot::plotCheck(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvCityAI::AI_isDefended(int); CvArea::getNumAIUnits(PlayerTypes, UnitAITypes) const; CvArea::getBestFoundValue(PlayerTypes) const; CvPlayerAI::AI_neededWorkers(CvArea*) const; CvCityAI::AI_neededSeaWorkers(); CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getTrainPercent() const; CvGameSpeedInfo::getConstructPercent() const; CvCity::getProductionProject() const; CvGameSpeedInfo::getCreatePercent() const; CvCityAI::AI_countGoodTiles(bool, bool, int, bool); CvCity::getCityIndexPlot(int) const; CvPlot::getWorkingCity() const; CvGlobals::getFOOD_CONSUMPTION_PER_POPULATION(); CvPlot::getYield(YieldTypes) const

## CvPlayerAI::AI_updateAgenda(bool) [8085] CvPlayerAI.cpp:4623-4932 (depth 0)
    4626: if (isHuman() || isBarbarian() || isMinorCiv() || !isAlive())
    4628: return;
    4634: if (bForce)
    4650: if (!bForce && !bEmergency && !bBadStartChanged && !bWarStateChanged && m_iAIAgenda != NO_AI_AGENDA && iTurn - m_iAIAgendaUpdateTurn < iInterval)
    4653: return;
    4672: for (int iAgenda = 0; iAgenda < NUM_AI_AGENDA_TYPES; iAgenda++)
    4699: aiScore[AI_AGENDA_SURVIVE] = (bWarPlan ? 350 : 0) +
    4700: std::max(0, iEnemyPower - 100) * 8 + (isStrike() ? 1200 : 0);
    4701: aiScore[AI_AGENDA_RECOVER] = (bFinancialTrouble ? 900 : 0) +
    4702: std::max(0, 10 - iGoldRunway) * 70 + (isStrike() ? 600 : 0);
    4706: (iSettlers == 0 ? 180 : 0) + (iCities <= 3 ? 220 : 0) -
    4707: (bFinancialTrouble ? 700 : 0) - (bWarPlan ? 300 : 0);
    4709: iUsefulForeignTradeCities * 25 + (kContext.capitalAreaAlone ? 400 : 0) +
    4710: (iCitySites == 0 ? 180 : 0) - (bFinancialTrouble ? 400 : 0);
    4713: std::min(8, std::max(0, iCities - iWorkers)) * 90 + (bFinancialTrouble ? 120 : 0);
    4715: ((iStrategyHash & AI_STRATEGY_GET_BETTER_UNITS) ? 850 : 100) +
    4716: (bWarPlan ? 250 : 0);
    4717: aiScore[AI_AGENDA_CONQUEST] = (bWarPlan ? 850 : 0) +
    4718: ((iStrategyHash & AI_STRATEGY_DAGGER) ? 500 : 0) +
    4719: ((iStrategyHash & AI_STRATEGY_CRUSH) ? 450 : 0) +
    4720: std::max(0, 120 - iEnemyPower) * 3 - (bFinancialTrouble ? 300 : 0);
    4723: (bFinancialTrouble ? -500 : 150);
    4724: aiScore[AI_AGENDA_CULTURE] = (iVictoryStrategyHash & AI_VICTORY_CULTURE2) ? 1100 :
    4725: ((iVictoryStrategyHash & AI_VICTORY_CULTURE1) ? 500 : 0);
    4730: if (m_iBadStartScore > 0)
    4732: if (iCitySites > 0)
    4736: if (m_iBadStartMask & AI_BAD_START_MARITIME_ESCAPE)
    4740: if (m_iBadStartMask & AI_BAD_START_MILITARY_BREAKOUT)
    4742: if (bNeedsBreakoutTech)
    4746: else
    4751: if (m_iBadStartMask & (AI_BAD_START_POOR_FOOD | AI_BAD_START_HILL_LOCKED))
    4763: for (CvCity* pCity = firstCity(&iLoop); pCity != NULL; pCity = nextCity(&iLoop))
    4769: for (int iSignal = 0; iSignal < AIFeedbackPolicy::NUM_SIGNALS; ++iSignal)
    4775: if (iGovernorCount > 0)
    4777: for (int iSignal = 0; iSignal < AIFeedbackPolicy::NUM_SIGNALS; ++iSignal)
    4781: for (int iAgenda = 0; iAgenda < NUM_AI_AGENDA_TYPES; ++iAgenda)
    4796: for (size_t iCareer = 0; iCareer < m_aiGeneralCareers.size(); ++iCareer)
    4799: if (kCareer.iPersonality < 0 || kCareer.iPersonality >= NUM_AI_GENERAL_PERSONALITY_TYPES)
    4801: continue;
    4803: if (AI_isOperationalGeneral(kCareer.iUnitID)) continue;
    4810: for (int iPersonality = 0; iPersonality < NUM_AI_GENERAL_PERSONALITY_TYPES; ++iPersonality)
    4812: if (aiDoctrineWeight[iPersonality] > 0)
    4830: for (int iAgenda = 0; iAgenda < NUM_AI_AGENDA_TYPES; iAgenda++)
    4832: if (aiScore[iAgenda] > iBestScore)
    4843: if (isStrike())
    4848: else if (GET_TEAM(getTeam()).getAtWarCount(true) > 0 && iEnemyPower >= 140)
    4853: else if (bBadStartDirective)
    4855: if (iCitySites > 0)
    4859: else if (m_iBadStartMask & AI_BAD_START_MARITIME_ESCAPE)
    4863: else if (m_iBadStartMask & AI_BAD_START_MILITARY_BREAKOUT)
    4865: eBestAgenda = bNeedsBreakoutTech ? AI_AGENDA_POWER_SPIKE : AI_AGENDA_CONQUEST;
    4871: if (!bEmergency && !bBadStartDirective && eOldAgenda != NO_AI_AGENDA && eBestAgenda != eOldAgenda)
    4876: if (iBestScore <= iCurrentScore + iSwitchMargin)
    4887: if (gPlayerLogLevel >= 2 && m_iBadStartScore > 0)
    4896: for (int iBudget = 0; iBudget < NUM_AI_BUDGET_TYPES; iBudget++)
    4914: kIntentContext.atWar = bAtWar ? 1 : 0;
    4915: kIntentContext.financialTrouble = bFinancialTrouble ? 1 : 0;
    4916: kIntentContext.maritimeAgenda = eBestAgenda == AI_AGENDA_EXPAND_MARITIME ? 1 : 0;
    4918: kIntentContext.maritimeEscape = (m_iBadStartMask & AI_BAD_START_MARITIME_ESCAPE) ? 1 : 0;
    4925: m_iAIIntentAtWar = bAtWar ? 1 : 0;
    4927: if (gPlayerLogLevel >= 2 && eOldAgenda != eBestAgenda)
    calls: CvPlayer::isMinorCiv() const; CvPlayer::isAlive() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvPlayerAI::AI_updateBadStart(); AIStrategicContextPolicy::Snapshot::Snapshot(); CvPlayerAI::AI_getStrategicContext() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayer::isStrike() const; CvPlayer::getTeam() const; CvTeam::getBestKnownTechScorePercent() const; CvTeamAI::getTeam(TeamTypes); AIFeedbackPolicy::Signal::Signal(); CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; AIFeedbackPolicy::governorRecommendation(int, int, int); CvCityAI::AI_getGovernorType() const; CvCityAI::AI_getGovernorReputation() const; CvCityAI::AI_getGovernorCompletedTerms() const; AIFeedbackPolicy::agendaDelta(int const (&)[5], AIFeedbackPolicy::Signal const&); AIDecisionPolicy::scaledTurns(int, int); CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getTrainPercent() const; CvPlayerAI::AI_isOperationalGeneral(int) const; AIFeedbackPolicy::doctrineConfidence(int, int, int); range(int, int, int); CvTeam::getAtWarCount(bool, bool) const; logBBAI(char*, ...); CvPlayer::getID() const; CvPlayer::getCivilizationDescription(unsigned int) const; AIHierarchyPolicy::derive(AIHierarchyPolicy::Context const&)

## CvPlayerAI::AI_doMilitary() [7937] CvPlayerAI.cpp:17130-17166 (depth 0)
    17133: if (!isHuman())
    17137: if (GET_TEAM(getTeam()).getAnyWarPlanCount(true) == 0)
    17139: while (AI_isFinancialTrouble() && (calculateUnitCost() > 0))
    17141: if (!AI_disbandUnit(1, false))
    17143: break;
    17149: if (AI_getAgenda() == AI_AGENDA_SURVIVE)
    17153: else if (AI_getAgenda() == AI_AGENDA_POWER_SPIKE)
    17157: else if (AI_getAgenda() == AI_AGENDA_CONQUEST)
    calls: CvPlayer::isHuman() const; CvPlayerAI::AI_updateMilitaryOperations(); CvPlayer::getTeam() const; CvTeam::getAnyWarPlanCount(bool) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::calculateUnitCost() const; CvPlayerAI::AI_isFinancialTrouble() const; CvPlayerAI::AI_disbandUnit(int, bool); CvPlayerAI::AI_getAgenda() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getBaseAttackOddsChange() const; CvPlayer::getPersonalityType() const; CvPlayerAI::AI_setAttackOddsChange(int); CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvLeaderHeadInfo::getAttackOddsChangeRand() const; CvGlobals::getInstance()

## CvGame::testVictory(VictoryTypes, TeamTypes, bool*) const [2535] CvGame.cpp:8487-8809 (depth 0)
    8493: if (pbEndScore)
    8498: if (bValid)
    8500: if (GC.getVictoryInfo(eVictory).isEndScore())
    8502: if (pbEndScore)
    8507: if (getMaxTurns() == 0)
    8511: else if (getElapsedGameTurns() < getMaxTurns())
    8515: else
    8519: for (int iK = 0; iK < MAX_CIV_TEAMS; iK++)
    8521: if (GET_TEAM((TeamTypes)iK).isAlive())
    8523: if (iK != eTeam)
    8525: if (getTeamScore((TeamTypes)iK) >= getTeamScore(eTeam))
    8528: break;
    8534: if (bFound)
    8542: if (bValid)
    8544: if (GC.getVictoryInfo(eVictory).isTargetScore())
    8546: if (getTargetScore() == 0)
    8550: else if (getTeamScore(eTeam) < getTargetScore())
    8554: else
    8558: for (int iK = 0; iK < MAX_CIV_TEAMS; iK++)
    8560: if (GET_TEAM((TeamTypes)iK).isAlive())
    8562: if (iK != eTeam)
    8564: if (getTeamScore((TeamTypes)iK) >= getTeamScore(eTeam))
    8567: break;
    8573: if (bFound)
    8581: if (bValid)
    8583: if (GC.getVictoryInfo(eVictory).isConquest())
    8585: if (GET_TEAM(eTeam).getNumCities() == 0)
    8589: else
    8593: for (int iK = 0; iK < MAX_CIV_TEAMS; iK++)
    8595: if (GET_TEAM((TeamTypes)iK).isAlive())
    8597: if (iK != eTeam && !GET_TEAM((TeamTypes)iK).isVassal(eTeam))
    8599: if (GET_TEAM((TeamTypes)iK).getNumCities() > 0)
    8602: break;
    8608: if (bFound)
    8616: if (bValid)
    8618: if (GC.getVictoryInfo(eVictory).isDiploVote())
    8622: for (int iK = 0; iK < GC.getNumVoteInfos(); iK++)
    8624: if (GC.getVoteInfo((VoteTypes)iK).isVictory())
    8626: if (getVoteOutcome((VoteTypes)iK) == eTeam)
    8629: break;
    8634: if (!bFound)
    8641: if (bValid)
    8643: if (getAdjustedPopulationPercent(eVictory) > 0)
    8645: if (100LL * GET_TEAM(eTeam).getTotalPopulation() < (long long)getTotalPopulation() * getAdjustedPopulationPercent(eVictory))
    8653: if (bValid)
    8655: if (getAdjustedLandPercent(eVictory) > 0)
    8657: if (100LL * GET_TEAM(eTeam).getTotalLand() < (long long)GC.getMapINLINE().getLandPlots() * getAdjustedLandPercent(eVictory))
    8665: if (bValid)
    8667: if (GC.getVictoryInfo(eVictory).getReligionPercent() > 0)
    8671: if (getNumCivCities() > (countCivPlayersAlive() * 2))
    8673: for (int iK = 0; iK < GC.getNumReligionInfos(); iK++)
    8675: if (GET_TEAM(eTeam).hasHolyCity((ReligionTypes)iK))
    8677: if (calculateReligionPercent((ReligionTypes)iK) >= GC.getVictoryInfo(eVictory).getReligionPercent())
    8680: break;
    8684: if (bFound)
    8686: break;
    8691: if (!bFound)
    8698: if (bValid)
    8700: if ((GC.getVictoryInfo(eVictory).getCityCulture() != NO_CULTURELEVEL) && (GC.getVictoryInfo(eVictory).getNumCultureCities() > 0))
    8704: for (int iK = 0; iK < MAX_CIV_PLAYERS; iK++)
    8706: if (GET_PLAYER((PlayerTypes)iK).isAlive())
    8708: if (GET_PLAYER((PlayerTypes)iK).getTeam() == eTeam)
    8711: for (CvCity* pLoopCity = GET_PLAYER((PlayerTypes)iK).firstCity(&iLoop); pLoopCity != NULL; pLoopCity = GET_PLAYER((PlayerTypes)iK).nextCity(&iLoop))
    8713: if (pLoopCity->getCultureLevel() >= GC.getVictoryInfo(eVictory).getCityCulture())
    8722: if (iCount < GC.getVictoryInfo(eVictory).getNumCultureCities())
    8729: if (bValid)
    8731: if (GC.getVictoryInfo(eVictory).getTotalCultureRatio() > 0)
    8739: for (int iK = 0; iK < MAX_CIV_TEAMS; iK++)
    8741: if (GET_TEAM((TeamTypes)iK).isAlive())
    8743: if (iK != eTeam)
    8745: if (GET_TEAM((TeamTypes)iK).countTotalCulture() > iThreshold)
    8748: break;
    8754: if (bFound)
    8761: if (bValid)
    8763: for (int iK = 0; iK < GC.getNumBuildingClassInfos(); iK++)
    8765: if (GC.getBuildingClassInfo((BuildingClassTypes) iK).getVictoryThreshold(eVictory) > GET_TEAM(eTeam).getBuildingClassCount((BuildingClassTypes)iK))
    8768: break;
    8773: if (bValid)
    8775: for (int iK = 0; iK < GC.getNumProjectInfos(); iK++)
    8777: if (GC.getProjectInfo((ProjectTypes) iK).getVictoryMinThreshold(eVictory) > GET_TEAM(eTeam).getProjectCount((ProjectTypes)iK))
    8780: break;
    8785: if (bValid)
    8792: if(GC.getUSE_IS_VICTORY_CALLBACK())
    8798: if (0 == lResult)
    8808: return bValid;
    calls: CvGame::isVictoryValid(VictoryTypes) const; CvGlobals::getVictoryInfo(VictoryTypes); CvGlobals::getInstance(); CvVictoryInfo::isEndScore() const; CvGame::getMaxTurns() const; CvGame::getElapsedGameTurns() const; CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvGame::getTeamScore(TeamTypes) const; CvVictoryInfo::isTargetScore() const; CvGame::getTargetScore() const; CvVictoryInfo::isConquest() const; CvTeam::getNumCities() const; CvTeam::isVassal(TeamTypes) const; CvVictoryInfo::isDiploVote() const; CvGlobals::getNumVoteInfos(); CvGlobals::getVoteInfo(VoteTypes); CvVoteInfo::isVictory() const; CvGame::getVoteOutcome(VoteTypes) const; CvGame::getAdjustedPopulationPercent(VictoryTypes) const; CvGame::getTotalPopulation() const; CvTeam::getTotalPopulation(bool) const; CvGame::getAdjustedLandPercent(VictoryTypes) const; CvTeam::getTotalLand(bool) const; CvGlobals::getMapINLINE(); CvMap::getLandPlots(); CvVictoryInfo::getReligionPercent() const; CvGame::countCivPlayersAlive() const; CvGame::getNumCivCities() const; CvGlobals::getNumReligionInfos(); CvTeam::hasHolyCity(ReligionTypes) const; CvGame::calculateReligionPercent(ReligionTypes) const; CvVictoryInfo::getCityCulture() const; CvVictoryInfo::getNumCultureCities() const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::getCultureLevel() const; CvVictoryInfo::getTotalCultureRatio() const; CvTeam::countTotalCulture(); CvGlobals::getNumBuildingClassInfos(); CvGlobals::getBuildingClassInfo(BuildingClassTypes); CvBuildingClassInfo::getVictoryThreshold(int) const; CvTeam::getBuildingClassCount(BuildingClassTypes) const; CvGlobals::getNumProjectInfos(); CvGlobals::getProjectInfo(ProjectTypes); CvProjectInfo::getVictoryMinThreshold(int) const; CvTeam::getProjectCount(ProjectTypes) const; CvGlobals::getUSE_IS_VICTORY_CALLBACK(); CyArgsList::CyArgsList(); CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs()

## CvGame::testVictory() [2538] CvGame.cpp:8812-8916 (depth 0)
    8815: if (getVictory() != NO_VICTORY)
    8817: return;
    8820: if (getGameState() == GAMESTATE_EXTENDED)
    8822: return;
    8829: if (lResult == 0)
    8831: return;
    8836: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    8839: if (kLoopTeam.isAlive())
    8841: if (!(kLoopTeam.isMinorCiv()))
    8843: for (int iJ = 0; iJ < GC.getNumVictoryInfos(); iJ++)
    8845: if (testVictory((VictoryTypes)iJ, (TeamTypes)iI, &bEndScore))
    8847: if (kLoopTeam.getVictoryCountdown((VictoryTypes)iJ) < 0)
    8849: if (kLoopTeam.getVictoryDelay((VictoryTypes)iJ) == 0)
    8856: if (kLoopTeam.getVictoryCountdown((VictoryTypes)iJ) > 0)
    8861: if (kLoopTeam.getVictoryCountdown((VictoryTypes)iJ) == 0)
    8863: if (getSorenRandNum(100, "Victory Success") < kLoopTeam.getLaunchSuccessRate((VictoryTypes)iJ))
    8870: else
    8882: if (aaiWinners.size() > 0)
    8888: if (getVictory() == NO_VICTORY)
    8890: if (getMaxTurns() > 0)
    8892: if (getElapsedGameTurns() >= getMaxTurns())
    8894: if (!bEndScore)
    8901: if ((getAIAutoPlay(getActivePlayer()) > 0) || gDLL->GetAutorun())
    8908: else
    calls: CvGame::getVictory() const; CvGame::getGameState() const; CvGame::updateScore(bool); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvTeamAI::getTeam(TeamTypes); CvTeam::isAlive() const; CvTeam::isMinorCiv() const; CvGlobals::getNumVictoryInfos(); CvGame::testVictory(VictoryTypes, TeamTypes, bool*) const; CvTeam::getVictoryCountdown(VictoryTypes) const; CvTeam::getVictoryDelay(VictoryTypes) const; CvTeam::setVictoryCountdown(VictoryTypes, int); CvTeam::changeVictoryCountdown(VictoryTypes, int); CvGame::getSorenRandNum(int, char const*); CvTeam::getLaunchSuccessRate(VictoryTypes) const; CvTeam::resetVictoryProgress(); CvGame::setWinner(TeamTypes, VictoryTypes); CvGame::getMaxTurns() const; CvGame::getElapsedGameTurns() const; CvDLLUtilityIFaceBase::GetAutorun(…); CvGame::getAIAutoPlay(PlayerTypes); CvGame::getActivePlayer() const; CvGame::setGameState(GameStateTypes)

## CvPlayer::calculateScore(bool, bool) [7593] CvPlayer.cpp:4561-4583 (depth 0)
    4564: if (!isAlive())
    4566: return 0;
    4569: if (GET_TEAM(getTeam()).getNumMembers() == 0)
    4571: return 0;
    4582: return ((int)lScore);
    calls: CvPlayer::isAlive() const; CvPlayer::getTeam() const; CvTeam::getNumMembers() const; CvTeamAI::getTeam(TeamTypes); CyArgsList::CyArgsList(); CvPlayer::getID() const; CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs()

## CvPlayer::doEspionagePoints() [7385] CvPlayer.cpp:15423-15450 (depth 0)
    15424: if (getCommerceRate(COMMERCE_ESPIONAGE) > 0)
    15431: for (int iLoop = 0; iLoop < MAX_CIV_TEAMS; iLoop++)
    15433: if (getTeam() != iLoop)
    15435: if (GET_TEAM((TeamTypes)iLoop).isAlive())
    15437: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)iLoop))
    15441: if (iSpending > 0)
    calls: CvPlayer::getCommerceRate(CommerceTypes) const; CvPlayer::getTeam() const; CvTeam::changeEspionagePointsEver(int); CvTeamAI::getTeam(TeamTypes); CvTeam::isAlive() const; CvTeam::isHasMet(TeamTypes) const; CvPlayer::getEspionageSpending(TeamTypes) const; CvTeam::changeEspionagePointsAgainstTeam(TeamTypes, int)

## CvGame::doDiploVote() [2524] CvGame.cpp:7730-7734 (depth 0)
    calls: CvGame::doVoteResults(); CvGame::doVoteSelection()

## CvGame::doHeadquarters() [2523] CvGame.cpp:7600-7726 (depth 0)
    7603: if (lResult == 1)
    7605: return;
    7608: if (getElapsedGameTurns() < 5)
    7610: return;
    7613: for (int iI = 0; iI < GC.getNumCorporationInfos(); iI++)
    7616: if (!isCorporationFounded((CorporationTypes)iI))
    7621: for (int iJ = 0; iJ < MAX_TEAMS; iJ++)
    7624: if (kLoopTeam.isAlive())
    7626: if (NO_TECH != kCorporation.getTechPrereq() && kLoopTeam.isHasTech((TechTypes)(kCorporation.getTechPrereq())))
    7628: if (kLoopTeam.getNumCities() > 0)
    7631: for (int i = 0; i < GC.getNUM_CORPORATION_PREREQ_BONUSES(); ++i)
    7633: if (NO_BONUS != kCorporation.getPrereqBonus(i) && kLoopTeam.hasBonus((BonusTypes)kCorporation.getPrereqBonus(i)))
    7636: break;
    7640: if (bHasBonus)
    7644: for (int iK = 0; iK < GC.getNumCorporationInfos(); iK++)
    7648: if (iCorporationCount > 0)
    7654: if (iValue < iBestValue)
    7665: if (eBestTeam != NO_TEAM)
    7670: for (int iJ = 0; iJ < MAX_PLAYERS; iJ++)
    7673: if (kLoopPlayer.isAlive())
    7675: if (kLoopPlayer.getTeam() == eBestTeam)
    7677: if (kLoopPlayer.getNumCities() > 0)
    7680: for (int i = 0; i < GC.getNUM_CORPORATION_PREREQ_BONUSES(); ++i)
    7682: if (NO_BONUS != kCorporation.getPrereqBonus(i) && kLoopPlayer.hasBonus((BonusTypes)kCorporation.getPrereqBonus(i)))
    7685: break;
    7689: if (bHasBonus)
    7693: if (!kLoopPlayer.isHuman())
    7698: for (int iK = 0; iK < GC.getNumCorporationInfos(); iK++)
    7702: if (iCorporationCount > 0)
    7708: if (iValue < iBestValue)
    7719: if (eBestPlayer != NO_PLAYER)
    calls: CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvGame::getElapsedGameTurns() const; CvGlobals::getNumCorporationInfos(); CvGlobals::getCorporationInfo(CorporationTypes); CvGame::isCorporationFounded(CorporationTypes); CvTeamAI::getTeam(TeamTypes); CvTeam::isAlive() const; CvCorporationInfo::getTechPrereq() const; CvTeam::isHasTech(TechTypes) const; CvTeam::getNumCities() const; CvGlobals::getNUM_CORPORATION_PREREQ_BONUSES(); CvCorporationInfo::getPrereqBonus(int) const; CvTeam::hasBonus(BonusTypes) const; CvGame::getSorenRandNum(int, char const*); CvPlayer::getHasCorporationCount(CorporationTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isAlive() const; CvPlayer::getTeam() const; CvPlayer::getNumCities() const; CvPlayer::hasBonus(BonusTypes) const; CvPlayer::isHuman() const; CvPlayer::foundCorporation(CorporationTypes)

## CvPlayerAI::AI_isFinancialTrouble() const [8067] CvPlayerAI.cpp:4188-4249 (depth 0)
    4194: if( isBarbarian() )
    4196: return false;
    4206: if (iDivertedPercent > 0)
    4227: if (AI_avoidScience())
    4232: if (GET_TEAM(getTeam()).getAnyWarPlanCount(true))
    4237: if (isCurrentResearchRepeat())
    4242: if (iFundedPercent < iSafePercent)
    4244: return true;
    4248: return false;
    calls: CvPlayer::isBarbarian() const; CvPlayer::getCommercePercent(CommerceTypes) const; CvPlayer::calculateTotalCommerce() const; CvPlayer::getCommerceRate(CommerceTypes) const; CvPlayer::getGoldPerTurn() const; CvPlayer::calculateInflatedCosts() const; CvPlayerAI::AI_avoidScience() const; CvPlayer::getTeam() const; CvTeam::getAnyWarPlanCount(bool) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::isCurrentResearchRepeat() const
