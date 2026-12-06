# Query: Player economy: gold income and expenses (city maintenance by distance, number of cities, colonies, corporations; civic upkeep; unit cost and supply; inflation) and research rate

From CvPlayer::calculateUnitCost(int&, int&, int&, int&, int&, int&, int&) const, CvPlayer::calculateUnitCost() const, CvPlayer::calculateUnitSupply() const, CvPlayer::calculateUnitSupply(int&, int&) const, AIBuildingLinePolicy::djenneWonderValue(int, int, bool), CvCity::calculateCorporationMaintenanceTimes100() const, CvCity::calculateCorporationMaintenanceTimes100(CorporationTypes) const, AIBuildingLinePolicy::djenneWonderValue(int, int, bool), CvPlayer::calculatePreInflatedCosts() const, CvPlayer::calculateInflationRate() const, CvPlayer::calculateInflatedCosts() const, CvPlayer::calculateBaseNetGold() const, CvPlayer::calculateResearchModifier(TechTypes) const, CvPlayer::calculateBaseNetResearch(TechTypes) const, CvPlayer::calculateGoldRate() const, CvPlayer::calculateResearchRate(TechTypes) const, CvPlayer::getCivicUpkeep(CivicTypes*, bool) const, CvPlayer::doGold(), CvPlayer::doResearch(), CvCity::calculateDistanceMaintenanceTimes100() const, CvCity::calculateNumCitiesMaintenanceTimes100() const, CvCity::calculateColonyMaintenanceTimes100() const, CvCity::calculateBaseMaintenanceTimes100() const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 23 functions.

Not expanded (calls below depth 0): CvPlayer::calculateUnitCost(int&, int&, int&, int&, int&, int&, int&) const [7665] (28 below); CvPlayer::calculateUnitCost() const [7666] (31 below); CvPlayer::calculateUnitSupply() const [7667] (17 below); CvPlayer::calculateUnitSupply(int&, int&) const [7668] (14 below); AIBuildingLinePolicy::djenneWonderValue(int, int, bool) [2] (1 below); CvCity::calculateCorporationMaintenanceTimes100() const [803] (86 below); CvCity::calculateCorporationMaintenanceTimes100(CorporationTypes) const [804] (46 below); AIBuildingLinePolicy::djenneWonderValue(int, int, bool) [2] (1 below); CvPlayer::calculatePreInflatedCosts() const [7669] (65 below); CvPlayer::calculateInflationRate() const [7670] (26 below); CvPlayer::calculateBaseNetGold() const [7674] (84 below); CvPlayer::calculateResearchModifier(TechTypes) const [7675] (33 below); CvPlayer::calculateBaseNetResearch(TechTypes) const [7676] (42 below); CvPlayer::calculateGoldRate() const [7677] (128 below); CvPlayer::calculateResearchRate(TechTypes) const [7678] (128 below); CvPlayer::getCivicUpkeep(CivicTypes*, bool) const [7288] (35 below); CvPlayer::doGold() [7383] (5012 below); CvPlayer::doResearch() [7384] (5016 below); CvCity::calculateDistanceMaintenanceTimes100() const [797] (44 below); CvCity::calculateNumCitiesMaintenanceTimes100() const [799] (26 below); CvCity::calculateColonyMaintenanceTimes100() const [801] (85 below)

## CvPlayer::calculateUnitCost(int&, int&, int&, int&, int&, int&, int&) const [7665] CvPlayer.cpp:8104-8173 (depth 0)
    8161: if (!isHuman() && !isBarbarian())
    8172: return std::max(0, iSupport);
    calls: CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvHandicapInfo::getFreeUnits() const; CvPlayer::getHandicapType() const; CvPlayer::getBaseFreeUnits() const; CvPlayer::getFreeUnitsPopulationPercent() const; CvPlayer::getTotalPopulation() const; CvPlayer::getBaseFreeMilitaryUnits() const; CvPlayer::getFreeMilitaryUnitsPopulationPercent() const; CvPlayer::getFreeUnitCountdown() const; CvPlayer::getNumUnits() const; CvPlayer::getNumMilitaryUnits() const; CvPlayer::getGoldPerUnit() const; CvPlayer::getGoldPerMilitaryUnit() const; CvPlayer::getExtraUnitCost() const; CvHandicapInfo::getUnitCostPercent() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvGlobals::getGameINLINE(); CvHandicapInfo::getAIUnitCostPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const

## CvPlayer::calculateUnitCost() const [7666] CvPlayer.cpp:8177-8192 (depth 0)
    8178: if (isAnarchy())
    8180: return 0;
    8191: return calculateUnitCost(iFreeUnits, iFreeMilitaryUnits, iPaidUnits, iPaidMilitaryUnits, iBaseUnitCost, iMilitaryCost, iExtraCost);
    calls: CvPlayer::isAnarchy() const; CvPlayer::calculateUnitCost(int&, int&, int&, int&, int&, int&, int&) const

## CvPlayer::calculateUnitSupply() const [7667] CvPlayer.cpp:8195-8205 (depth 0)
    8199: if (isAnarchy())
    8201: return 0;
    8204: return calculateUnitSupply(iPaidUnits, iBaseSupplyCost);
    calls: CvPlayer::isAnarchy() const; CvPlayer::calculateUnitSupply(int&, int&) const

## CvPlayer::calculateUnitSupply(int&, int&) const [7668] CvPlayer.cpp:8208-8230 (depth 0)
    8218: if (!isHuman() && !isBarbarian())
    8229: return iSupply;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayer::getNumOutsideUnits() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getGameINLINE(); CvHandicapInfo::getAIUnitSupplyPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const

## AIBuildingLinePolicy::djenneWonderValue(int, int, bool) [2] AIBuildingLinePolicy.h:110-113 (depth 0)
    112: return clamp(iDesertPlotsInRadius * 28 + (bHasStateReligion ? iNumCities * 8 : 0), 0, 500);
    calls: AIBuildingLinePolicy::clamp(int, int, int)

## CvCity::calculateCorporationMaintenanceTimes100() const [803] CvCity.cpp:6649-6663 (depth 0)
    6652: for (int iCorporation = 0; iCorporation < GC.getNumCorporationInfos(); ++iCorporation)
    6654: if (isActiveCorporation((CorporationTypes)iCorporation))
    6662: return iMaintenance;
    calls: CvGlobals::getNumCorporationInfos(); CvGlobals::getInstance(); CvCity::isActiveCorporation(CorporationTypes) const; CvCity::calculateCorporationMaintenanceTimes100(CorporationTypes) const

## CvCity::calculateCorporationMaintenanceTimes100(CorporationTypes) const [804] CvCity.cpp:6666-6708 (depth 0)
    6669: for (int iCommerce = 0; iCommerce < NUM_COMMERCE_TYPES; ++iCommerce)
    6675: for (int i = 0; i < GC.getNUM_CORPORATION_PREREQ_BONUSES(); ++i)
    6678: if (NO_BONUS != eBonus)
    6699: if (iInflation > 0)
    6707: return iMaintenance;
    calls: CvGlobals::getCorporationInfo(CorporationTypes); CvGlobals::getInstance(); CvCorporationInfo::getHeadquarterCommerce(int) const; CvGlobals::getNUM_CORPORATION_PREREQ_BONUSES(); CvCorporationInfo::getPrereqBonus(int) const; CvCity::getNumBonuses(BonusTypes) const; CvCorporationInfo::getMaintenance() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getCorporationMaintenancePercent() const; CvMap::getWorldSize(); CvCity::getPopulation() const; CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getCorporationMaintenancePercent() const; CvCity::getOwnerINLINE() const; CvPlayer::getCorporationMaintenanceModifier() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::calculateInflationRate() const

## AIBuildingLinePolicy::djenneWonderValue(int, int, bool) [2] AIBuildingLinePolicy.h:110-113 (depth 0)
    112: return clamp(iDesertPlotsInRadius * 28 + (bHasStateReligion ? iNumCities * 8 : 0), 0, 500);
    calls: AIBuildingLinePolicy::clamp(int, int, int)

## CvPlayer::calculatePreInflatedCosts() const [7669] CvPlayer.cpp:8234-8252 (depth 0)
    8239: if (iUseCallback < 0)
    8241: iUseCallback = GC.getDefineINT("USE_GET_EXTRA_COST_CALLBACK") != 0 ? 1 : 0;
    8244: if (iUseCallback)
    8251: return (calculateUnitCost() + calculateUnitSupply() + getTotalMaintenance() + getCivicUpkeep() + (int)lResult);
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CyArgsList::CyArgsList(); CvPlayer::getID() const; CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CvPlayer::getTotalMaintenance() const; CvPlayer::getCivicUpkeep(CivicTypes*, bool) const; CvPlayer::calculateUnitCost() const; CvPlayer::calculateUnitSupply() const

## CvPlayer::calculateInflationRate() const [7670] CvPlayer.cpp:8256-8305 (depth 0)
    8259: if (GC.getGameINLINE().getMaxTurns() > 0)
    8266: if (iTurns <= 0)
    8268: return 0;
    8276: if (!isHuman() && !isBarbarian())
    8290: if( isRebel() )
    8304: return iRatePercent;
    calls: CvGame::getGameTurn(); CvGame::getElapsedGameTurns() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGame::getMaxTurns() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getInflationOffset() const; CvGameSpeedInfo::getInflationPercent() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getInflationPercent() const; CvPlayer::getHandicapType() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvHandicapInfo::getAIInflationPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const; CvPlayer::isRebel() const

## CvPlayer::calculateInflatedCosts() const [7671] CvPlayer.cpp:8309-8318 (depth 0)
    8317: return iCosts;
    calls: CvPlayer::calculatePreInflatedCosts() const; CvPlayer::calculateInflationRate() const

## CvPlayer::calculateBaseNetGold() const [7674] CvPlayer.cpp:8340-8348 (depth 0)
    8347: return iNetGold;
    calls: CvPlayer::getCommerceRate(CommerceTypes) const; CvPlayer::getGoldPerTurn() const; CvPlayer::calculateInflatedCosts() const

## CvPlayer::calculateResearchModifier(TechTypes) const [7675] CvPlayer.cpp:8351-8469 (depth 0)
    8354: if (NO_TECH == eTech)
    8356: return iModifier;
    8367: if( GC.getDefineINT("TECH_DIFFUSION_ENABLE") )
    8371: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    8373: if (GET_TEAM((TeamTypes)iI).isAlive())
    8375: if (GET_TEAM((TeamTypes)iI).isHasTech(eTech))
    8377: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)iI))
    8381: if( GET_TEAM(getTeam()).isOpenBorders((TeamTypes)iI) || GET_TEAM((TeamTypes)iI).isVassal(getTeam()) )
    8385: else if( GET_TEAM(getTeam()).isAtWar((TeamTypes)iI) || GET_TEAM(getTeam()).isVassal((TeamTypes)iI) )
    8395: if (knownExp > 0.0)
    8403: if( iTechScorePercent < iWelfareThreshold )
    8405: if( knownExp > 0.0 )
    8411: else
    8414: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    8416: if (GET_TEAM((TeamTypes)iI).isAlive())
    8418: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)iI))
    8420: if (GET_TEAM((TeamTypes)iI).isHasTech(eTech))
    8430: if (iPossibleKnownCount > 0)
    8439: for (int iI = 0; iI < GC.getNUM_OR_TECH_PREREQS(); iI++)
    8441: if (GC.getTechInfo(eTech).getPrereqOrTechs(iI) != NO_TECH)
    8443: if (!(GET_TEAM(getTeam()).isHasTech((TechTypes)(GC.getTechInfo(eTech).getPrereqOrTechs(iI)))))
    8454: if( iPossiblePaths > iUnknownPaths )
    8465: return iModifier;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvTeam::isHasTech(TechTypes) const; CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvTeam::isOpenBorders(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; CvTeam::isAtWar(TeamTypes) const; CvGlobals::getTECH_DIFFUSION_KNOWN_TEAM_MODIFIER(); CvTeam::getBestKnownTechScorePercent() const; CvGlobals::getTECH_DIFFUSION_WELFARE_THRESHOLD(); CvGame::getCurrentEra() const; CvGlobals::getTECH_DIFFUSION_WELFARE_MODIFIER(); CvGlobals::getGameINLINE(); CvGlobals::getNUM_OR_TECH_PREREQS(); CvGlobals::getTechInfo(TechTypes); CvTechInfo::getPrereqOrTechs(int) const; CvGlobals::getTECH_COST_FIRST_KNOWN_PREREQ_MODIFIER(); CvGlobals::getTECH_COST_KNOWN_PREREQ_MODIFIER(); CvGlobals::getEraInfo(EraTypes); CvTechInfo::getEra() const; CvEraInfo::getTechCostModifier() const; CvGlobals::getTECH_COST_MODIFIER()

## CvPlayer::calculateBaseNetResearch(TechTypes) const [7676] CvPlayer.cpp:8472-8485 (depth 0)
    8475: if (eTech != NO_TECH)
    8479: else
    8484: return (((GC.getDefineINT("BASE_RESEARCH_RATE") + getCommerceRate(COMMERCE_RESEARCH)) * calculateResearchModifier(eResearchTech)) / 100);
    calls: CvPlayer::getCurrentResearch() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayer::getCommerceRate(CommerceTypes) const; CvPlayer::calculateResearchModifier(TechTypes) const

## CvPlayer::calculateGoldRate() const [7677] CvPlayer.cpp:8489-8502 (depth 0)
    8492: if (isCommerceFlexible(COMMERCE_RESEARCH))
    8496: else
    8501: return iRate;
    calls: CvPlayer::isCommerceFlexible(CommerceTypes) const; CvPlayer::calculateBaseNetGold() const; CvPlayer::calculateBaseNetResearch(TechTypes) const

## CvPlayer::calculateResearchRate(TechTypes) const [7678] CvPlayer.cpp:8506-8519 (depth 0)
    8509: if (isCommerceFlexible(COMMERCE_RESEARCH))
    8513: else
    8518: return iRate;
    calls: CvPlayer::isCommerceFlexible(CommerceTypes) const; CvPlayer::calculateBaseNetResearch(TechTypes) const; CvPlayer::calculateBaseNetGold() const

## CvPlayer::getCivicUpkeep(CivicTypes*, bool) const [7288] CvPlayer.cpp:14232-14259 (depth 0)
    14236: if (paeCivics == NULL)
    14243: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    14253: if( isRebel() )
    14258: return iTotalUpkeep;
    calls: CvGlobals::getNumCivicOptionInfos(); CvGlobals::getInstance(); CvPlayer::getSingleCivicUpkeep(CivicTypes, bool) const; CvPlayer::isRebel() const

## CvPlayer::doGold() [7383] CvPlayer.cpp:15289-15356 (depth 0)
    15300: if(GC.getUSE_CAN_DO_GOLD_CALLBACK())
    15306: if (lResult == 1)
    15308: return;
    15322: if (getGold() < 0)
    15326: if (!isBarbarian() && (getNumCities() > 0))
    15332: if (bStrike)
    15337: if (getStrikeTurns() > 1)
    15341: for (iI = 0; iI < iDisbandUnit; iI++)
    15345: if (calculateGoldRate() >= 0)
    15347: break;
    15352: else
    calls: CvGlobals::getUSE_CAN_DO_GOLD_CALLBACK(); CvGlobals::getInstance(); CyArgsList::CyArgsList(); CvPlayer::getID() const; CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CvPlayer::calculateGoldRate() const; CvPlayer::changeGold(int); CvPlayer::getGold() const; CvPlayer::setGold(int); CvPlayer::getNumCities() const; CvPlayer::isBarbarian() const; CvPlayer::setStrike(bool); CvPlayer::changeStrikeTurns(int); CvPlayer::getStrikeTurns() const; CvPlayer::disbandUnit(bool)

## CvPlayer::doResearch() [7384] CvPlayer.cpp:15360-15420 (depth 0)
    15369: if(GC.getUSE_CAN_DO_RESEARCH_CALLBACK())
    15375: if (lResult == 1)
    15377: return;
    15383: if (isResearch())
    15387: if (getCurrentResearch() == NO_TECH)
    15389: if (getID() == GC.getGameINLINE().getActivePlayer())
    15394: if (GC.getGameINLINE().getElapsedGameTurns() > 4)
    15403: if (eCurrentTech == NO_TECH)
    15408: else
    15415: if (bForceResearchChoice)
    calls: CvGlobals::getUSE_CAN_DO_RESEARCH_CALLBACK(); CvGlobals::getInstance(); CyArgsList::CyArgsList(); CvPlayer::getID() const; CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CvPlayer::isResearch() const; CvPlayer::getCurrentResearch() const; CvGame::getActivePlayer() const; CvGlobals::getGameINLINE(); CvPlayer::chooseTech(int, CvWString, bool); CvWString::CvWString(char const*); CvGame::getElapsedGameTurns() const; CvPlayer::AI_chooseResearch(…); CvPlayer::calculateResearchModifier(TechTypes) const; CvPlayer::calculateResearchRate(TechTypes) const; CvPlayer::changeOverflowResearch(int); CvPlayer::getOverflowResearch() const; CvPlayer::setOverflowResearch(int); CvPlayer::getTeam() const; CvTeam::changeResearchProgress(TechTypes, int, PlayerTypes); CvTeamAI::getTeam(TeamTypes); CvPlayer::clearResearchQueue(); CvPlayerAI::AI_chooseResearch()

## CvCity::calculateDistanceMaintenanceTimes100() const [797] CvCity.cpp:6518-6558 (depth 0)
    6528: for (pLoopCity = GET_PLAYER(getOwnerINLINE()).firstCity(&iLoop); pLoopCity != NULL; pLoopCity = GET_PLAYER(getOwnerINLINE()).nextCity(&iLoop))
    6548: if (pLoopCity->isGovernmentCenter())
    6557: return iTempMaintenance;
    calls: CvCity::getOwnerINLINE() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotDistance(int, int, int, int); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvCity::getPopulation() const; CvPlayer::getDistanceMaintenanceModifier() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getDistanceMaintenancePercent() const; CvMap::getWorldSize(); CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getDistanceMaintenancePercent() const; CvMap::maxPlotDistance(); CvCity::isGovernmentCenter() const

## CvCity::calculateNumCitiesMaintenanceTimes100() const [799] CvCity.cpp:6566-6599 (depth 0)
    6579: for (int iPlayer = 0; iPlayer < MAX_CIV_PLAYERS; iPlayer++)
    6582: if (kLoopPlayer.getTeam() != getTeam() && GET_TEAM(kLoopPlayer.getTeam()).isVassal(getTeam()))
    6598: return iNumCitiesMaintenance;
    calls: CvCity::getPopulation() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvWorldInfo::getNumCitiesMaintenancePercent() const; CvMap::getWorldSize(); CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getNumCitiesMaintenancePercent() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getTeam() const; CvPlayer::getTeam() const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::getNumCities() const; CvTeam::getNumMembers() const; CvCity::getOwnerINLINE() const; CvHandicapInfo::getMaxNumCitiesMaintenance() const; CvPlayer::getNumCitiesMaintenanceModifier() const

## CvCity::calculateColonyMaintenanceTimes100() const [801] CvCity.cpp:6608-6640 (depth 0)
    6609: if (GC.getGameINLINE().isOption(GAMEOPTION_NO_VASSAL_STATES))
    6611: return 0;
    6615: if (pCapital && pCapital->area() == area())
    6617: return 0;
    6639: return iMaintenance;
    calls: CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvCity::getOwnerINLINE() const; CvPlayer::getCapitalCity() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::area() const; CvCity::getPopulation() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getColonyMaintenancePercent() const; CvMap::getWorldSize(); CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getColonyMaintenancePercent() const; CvArea::getCitiesPerPlayer(PlayerTypes) const; CvCity::calculateDistanceMaintenanceTimes100() const; CvHandicapInfo::getMaxColonyMaintenance() const

## CvCity::calculateBaseMaintenanceTimes100() const [805] CvCity.cpp:6712-6714 (depth 0)
    6713: return (calculateDistanceMaintenanceTimes100() + calculateNumCitiesMaintenanceTimes100() + calculateColonyMaintenanceTimes100() + calculateCorporationMaintenanceTimes100());
    calls: CvCity::calculateDistanceMaintenanceTimes100() const; CvCity::calculateNumCitiesMaintenanceTimes100() const; CvCity::calculateColonyMaintenanceTimes100() const; CvCity::calculateCorporationMaintenanceTimes100() const
