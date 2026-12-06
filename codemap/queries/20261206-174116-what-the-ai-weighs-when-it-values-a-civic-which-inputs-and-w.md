# Query: What the AI weighs when it values a civic: which inputs, and whether war plans, strategy or anarchy enter

From CvPlayerAI::AI_civicValue(CivicTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_civicValue(CivicTypes) const [7867] (1219 below)

## CvPlayerAI::AI_civicValue(CivicTypes) const [7867] CvPlayerAI.cpp:13655-14621 (depth 0)
    13679: if( eCivic == NO_CIVIC )
    13681: return 1;
    13687: if( isBarbarian() )
    13689: return 1;
    13695: if( bWarPlan )
    13700: for( int iTeam = 0; iTeam < MAX_CIV_TEAMS; iTeam++ )
    13702: if( GET_TEAM((TeamTypes)iTeam).isAlive() && !GET_TEAM((TeamTypes)iTeam).isMinorCiv() )
    13704: if( GET_TEAM(getTeam()).AI_getWarPlan((TeamTypes)iTeam) != NO_WARPLAN )
    13706: if( GET_TEAM(getTeam()).AI_getWarPlan((TeamTypes)iTeam) == WARPLAN_TOTAL || GET_TEAM(getTeam()).AI_getWarPlan((TeamTypes)iTeam) == WARPLAN_PREPARING_TOTAL )
    13709: break;
    13712: if( GET_TEAM(getTeam()).AI_isLandTarget((TeamTypes)iTeam) )
    13715: break;
    13723: if( !bWarPlan )
    13725: if( iEnemyWarSuccess > std::min(getNumCities(), 4) * GC.getWAR_SUCCESS_CITY_CAPTURING() )
    13730: else if( iEnemyWarSuccess > std::min(getNumCities(), 2) * GC.getWAR_SUCCESS_CITY_CAPTURING() )
    13732: if( GET_TEAM(getTeam()).AI_getEnemyPowerPercent() > 120 )
    13740: if( !bWarPlan )
    13743: if( GET_TEAM(getTeam()).AI_getTotalWarOddsTimes100() > 200 )
    13758: for (CvCity* pTradeCity = firstCity(&iTradeLoop); pTradeCity != NULL; pTradeCity = nextCity(&iTradeLoop))
    13760: for (int iYield = 0; iYield < NUM_YIELD_TYPES; ++iYield)
    13765: for (int iRoute = 0; iRoute < pTradeCity->getTradeRoutes(); ++iRoute)
    13768: if (pPartner != NULL)
    13776: if (pPartner->getTeam() != getTeam())
    13788: if (eBestReligion == NO_RELIGION)
    13792: iHighestReligionCount = ((eBestReligion == NO_RELIGION) ? 0 : getHasReligionCount(eBestReligion));
    13813: if( iTemp > 0 )
    13823: if (iPromotions > 0)
    13827: for (CvCity* pProductionCity = firstCity(&iProductionLoop); pProductionCity != NULL; pProductionCity = nextCity(&iProductionLoop))
    13832: iTempValue = AICivicPolicy::freeExperienceValuePerTurn(iProduction, bWarPlan ? 40 : 20, iPromotions);
    13842: iValue += (kCivic.getMilitaryProductionModifier() * getNumCities() * iWarmongerPercent) / (bWarPlan ? 300 : 500 );
    13854: const CvCivicInfo* pCurrentCivic = eCurrentCivic == NO_CIVIC ? NULL :
    13856: const int iCurrentBaseFreeUnits = pCurrentCivic == NULL ? 0 :
    13858: const int iCurrentFreeUnitsPercent = pCurrentCivic == NULL ? 0 :
    13860: const int iCurrentBaseFreeMilitaryUnits = pCurrentCivic == NULL ? 0 :
    13862: const int iCurrentFreeMilitaryUnitsPercent = pCurrentCivic == NULL ? 0 :
    13878: (pCurrentCivic == NULL ? 0 : pCurrentCivic->getGoldPerUnit()) + kCivic.getGoldPerUnit();
    13880: (pCurrentCivic == NULL ? 0 : pCurrentCivic->getGoldPerMilitaryUnit()) +
    13885: if (!isHuman())
    13905: if (kCivic.isMilitaryFoodProduction())
    13907: for (CvCity* pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop))
    13913: iValue += (bWarPlan ? (iTempValue / 2) : (iTempValue / 10));
    13918: if (kCivic.isUpgradeAnywhere())
    13924: if (getGold() + (calculateBaseNetGold() * 10) > (50 + 100 * getCurrentEra()))
    13926: if (bWarPlan)
    13929: if (bRich)
    13934: else
    13944: if (kCivic.isAllowInquisitions())
    13946: if (getStateReligion() != NO_RELIGION)
    13949: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    13952: if (GC.getCivicInfo(eCivic).getCivicOptionType() != (CivicOptionTypes)iI)
    13954: if (GC.getCivicInfo(getCivics((CivicOptionTypes)iI)).isDisallowInquisitions())
    13960: if (bValid)
    13962: if(hasInquisitionTarget())
    13964: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    13966: if ((ReligionTypes)iI != getStateReligion())
    13968: for (CvCity* pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop))
    13970: if (pLoopCity->isHasReligion((ReligionTypes)iI))
    13980: if(isPushReligiousVictory())
    13983: } else if(isConsiderReligiousVictory())
    13994: if( iTemp > 0 && (pCapital != NULL) )
    13997: if( eConscript != NO_UNIT )
    14001: if( iCombatValue > 33 )
    14003: iTempValue = getNumCities() + ((bWarPlan) ? 30 : 10);
    14012: if( iWarSuccessRatio < -25 )
    14022: iValue += ((kCivic.isNoUnhealthyPopulation()) ? (getTotalPopulation() / 3) : 0);
    14023: if (bWarPlan)
    14027: iValue += ((kCivic.isBuildingOnlyHealthy()) ? (getNumCities() * 3) : 0);
    14028: iValue += -((kCivic.getWarWearinessModifier() * getNumCities()) / ((bWarPlan) ? 10 : 50));
    14039: for (int iYield = 0; iYield < NUM_YIELD_TYPES; ++iYield)
    14041: int iCurrentCivicModifier = pCurrentCivic == NULL ? 0 :
    14052: ? std::max(1, iTotalTradeProfit / iActiveTradeRoutes)
    14057: for (int iYield = 0; iYield < NUM_YIELD_TYPES; ++iYield)
    14064: if (kCivic.isNoForeignTrade() && iForeignTradeRoutes > 0)
    14067: for (int iYield = 0; iYield < NUM_YIELD_TYPES; ++iYield)
    14074: if (kCivic.isNoCorporations())
    14078: if (kCivic.isNoForeignCorporations())
    14080: for (int iCorp = 0; iCorp < GC.getNumCorporationInfos(); ++iCorp)
    14082: if (!GET_TEAM(getTeam()).hasHeadquarters((CorporationTypes)iCorp))
    14088: if (kCivic.getCorporationMaintenanceModifier() != 0)
    14092: for (int iCorp = 0; iCorp < GC.getNumCorporationInfos(); ++iCorp)
    14094: if (GET_TEAM(getTeam()).hasHeadquarters((CorporationTypes)iCorp))
    14104: if (kCivic.getCivicPercentAnger() != 0)
    14118: if (iElapsedTurns > iTargetGameTurn)
    14124: if (kCivic.getExtraHealth() != 0)
    14143: if (kCivic.getHappyPerMilitaryUnit() != 0 && getNumCities() > 0)
    14147: for (CvCity* pHappinessCity = firstCity(&iHappinessLoop); pHappinessCity != NULL; pHappinessCity = nextCity(&iHappinessLoop))
    14155: if (iTempValue != 0)
    14172: if (iTempValue != 0)
    14188: if (kCivic.getWarWearinessModifier() != 0)
    14194: if (iTempValue != 0)
    14212: if (!bHasStateReligionWithCivic)
    14214: for (int iOpt = 0; iOpt < GC.getNumCivicOptionInfos(); ++iOpt)
    14216: if (iOpt != kCivic.getCivicOptionType())
    14219: if (eOther != NO_CIVIC && GC.getCivicInfo(eOther).isStateReligion())
    14222: break;
    14233: if (bHasStateReligionWithCivic && iHighestReligionCount > 0)
    14235: iValue += ((kCivic.isNoNonStateReligionSpread()) ? ((getNumCities() - iHighestReligionCount) * 2) : 0);
    14241: iValue += (kCivic.getStateReligionFreeExperience() * iHighestReligionCount * ((bWarPlan) ? 6 : 2));
    14244: if (kCivic.isStateReligion())
    14246: if (iHighestReligionCount > 0)
    14251: for (int iI = 0; iI < GC.getNumVoteSourceInfos(); ++iI)
    14253: if (GC.getGameINLINE().isDiploVote((VoteSourceTypes)iI))
    14257: if( NO_RELIGION != eReligion && eReligion == eBestReligion )
    14260: if( getTeam() == GC.getGameINLINE().getSecretaryGeneral((VoteSourceTypes)iI) )
    14292: for (int iCommerce = 0; iCommerce < NUM_COMMERCE_TYPES; ++iCommerce)
    14304: for (iI = 0; iI < NUM_YIELD_TYPES; iI++)
    14310: if (pCapital)
    14324: for (iJ = 0; iJ < GC.getNumImprovementInfos(); iJ++)
    14330: if (iI == YIELD_FOOD)
    14334: else if (iI == YIELD_PRODUCTION)
    14336: iTempValue *= ((AI_avoidScience()) ? 6 : 2);
    14338: else if (iI == YIELD_COMMERCE)
    14340: iTempValue *= ((AI_avoidScience()) ? 2 : 4);
    14347: for (iI = 0; iI < NUM_COMMERCE_TYPES; iI++)
    14354: if (iI == COMMERCE_ESPIONAGE)
    14365: if ((iI == COMMERCE_CULTURE) && bCultureVictory2)
    14368: if (bCultureVictory3)
    14378: for (iI = 0; iI < GC.getNumBuildingClassInfos(); iI++)
    14390: if (iTempValue != 0)
    14394: if (!isLimitedWonderClass((BuildingClassTypes)iI))
    14397: if (eOurBuilding != NO_BUILDING)
    14404: if (bHasTech && bHasRel)
    14414: for (iI = 0; iI < GC.getNumFeatureInfos(); iI++)
    14419: if (iHappiness != 0)
    14425: for (iI = 0; iI < GC.getNumHurryInfos(); iI++)
    14427: if (kCivic.isHurry(iI))
    14431: if (GC.getHurryInfo((HurryTypes)iI).getGoldPerProduction() > 0)
    14433: iTempValue += ((((AI_avoidScience()) ? 50 : 25) * getNumCities()) / GC.getHurryInfo((HurryTypes)iI).getGoldPerProduction());
    14437: for (int iOption = 0; iOption < GC.getNumCivicOptionInfos(); ++iOption)
    14440: if (iOption != kCivic.getCivicOptionType() && eCurrent != NO_CIVIC && GC.getCivicInfo(eCurrent).isHurry(iI)) bOtherSource = true;
    14443: if (!bOtherSource)
    14447: iTempValue += (GC.getHurryInfo((HurryTypes)iI).getProductionPerPopulation() * getNumCities() * (bWarPlan ? 2 : 1)) / 5;
    14452: for (iI = 0; iI < GC.getNumSpecialBuildingInfos(); iI++)
    14454: if (kCivic.isSpecialBuildingNotRequired(iI))
    14460: for (iI = 0; iI < GC.getNumSpecialistInfos(); iI++)
    14463: if (kCivic.isSpecialistValid(iI))
    14465: iTempValue += ((getNumCities() * (bCultureVictory3 ? 10 : 1)) + 6);
    14470: if (GC.getLeaderHeadInfo(getPersonalityType()).getFavoriteCivic() == eCivic)
    14472: if (!kCivic.isStateReligion() || iHighestReligionCount > 0)
    14474: if (iValue > 0)
    14484: if (AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2) && (GC.getCivicInfo(eCivic).isNoNonStateReligionSpread()))
    14501: if (isAIEconomy(AI_ECONOMY_CIVIC_COEVAL))
    14505: if (!GC.getGameINLINE().isOption(GAMEOPTION_NO_REVOLUTION))
    14513: if (iRevDist != 0 && iCities > 2)
    14531: if (s_iCivicCacheCount != GC.getNumCivicInfos())
    14547: if (s_eImpCottage != NO_IMPROVEMENT && s_eImpTown != NO_IMPROVEMENT)
    14556: if (iCotNet > 0)
    14560: for (CvCity* pCity = firstCity(&iLoopCity); pCity != NULL; pCity = nextCity(&iLoopCity))
    14564: for (int iP = 1; iP < NUM_CITY_PLOTS && iCityPlots < iCityCap; ++iP)
    14567: if (pPlot != NULL && !pPlot->isWater() && !pPlot->isHills() && !pPlot->isPeak() && pPlot->getBonusType(getTeam()) == NO_BONUS && pPlot->canHaveImprovement(s_eImpCottage, getTeam(), true))
    14582: if (kCivic.getImprovementUpgradeRateModifier() > 0)
    14588: if (s_eImpFishing != NO_IMPROVEMENT)
    14593: if (iFishBoost > 0)
    14597: for (CvCity* pCity = firstCity(&iLoopCity); pCity != NULL; pCity = nextCity(&iLoopCity))
    14599: for (int iP = 1; iP < NUM_CITY_PLOTS; ++iP)
    14602: if (pPlot != NULL && pPlot->isWater() && pPlot->getBonusType(getTeam()) != NO_BONUS && pPlot->getImprovementType() == NO_IMPROVEMENT)
    14614: if (eCivic == s_ePeasantry || eCivic == s_eSlavery || eCivic == s_eAssembly || eCivic == s_eHumanistic)
    14620: return iValue;
    calls: CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvPlayer::isBarbarian() const; CvGlobals::getCivicInfo(CivicTypes); CvGlobals::getInstance(); CvPlayer::getTeam() const; CvTeam::getAnyWarPlanCount(bool) const; CvTeamAI::getTeam(TeamTypes); CvTeam::isMinorCiv() const; CvTeam::isAlive() const; CvTeamAI::AI_getWarPlan(TeamTypes) const; CvTeamAI::AI_isLandTarget(TeamTypes) const; CvTeamAI::AI_getWarSuccess(TeamTypes) const; CvGlobals::getWAR_SUCCESS_CITY_CAPTURING(); CvPlayer::getNumCities() const; CvTeamAI::AI_getEnemyPowerPercent(bool) const; CvTeamAI::AI_getTotalWarOddsTimes100() const; CvPlayer::countPotentialForeignTradeCitiesConnected() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::getTradeYield(YieldTypes) const; CvCity::getTradeRoutes() const; CvCity::getTradeCity(int) const; CvCity::calculateTradeProfit(CvCity*) const; CvCity::getTeam() const; CvPlayer::countTotalHasReligion() const; CvPlayerAI::AI_bestReligion() const; CvPlayer::getStateReligion() const; CvPlayer::getHasReligionCount(ReligionTypes) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getMaxWarRand() const; CvPlayer::getPersonalityType() const; CvCivicInfo::getAIWeight() const; CvPlayer::getCivicPercentAnger(CivicTypes, bool) const; CvCivicInfo::getAnarchyLength() const; CvPlayer::getSingleCivicUpkeep(CivicTypes, bool) const; CvPlayer::getCapitalCity() const; CvCivicInfo::getGreatPeopleRateModifier() const; CvCivicInfo::getGreatGeneralRateModifier() const; CvPlayer::getNumMilitaryUnits() const; CvCivicInfo::getDomesticGreatGeneralRateModifier() const; CvCivicInfo::getDistanceMaintenanceModifier() const; CvCivicInfo::getNumCitiesMaintenanceModifier() const; CvCivicInfo::getFreeExperience() const; calculateLevel(int, PlayerTypes); CvPlayer::getID() const; CvCity::getYieldRate(YieldTypes) const; AICivicPolicy::freeExperienceValuePerTurn(int, int, int); CvCivicInfo::getWorkerSpeedModifier() const; CvPlayerAI::AI_getNumAIUnits(UnitAITypes) const; CvCivicInfo::getImprovementUpgradeRateModifier() const; CvCivicInfo::getMilitaryProductionModifier() const; CvCivicInfo::getBaseFreeUnits() const; CvCivicInfo::getBaseFreeMilitaryUnits() const; CvCivicInfo::getFreeUnitsPopulationPercent() const; CvPlayer::getTotalPopulation() const; CvCivicInfo::getFreeMilitaryUnitsPopulationPercent() const; CvCivicInfo::getCivicOptionType() const; CvPlayer::getCivics(CivicOptionTypes) const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getFreeUnits() const; CvPlayer::getHandicapType() const; CvPlayer::getBaseFreeUnits() const; CvPlayer::getFreeUnitsPopulationPercent() const; CvPlayer::getBaseFreeMilitaryUnits() const; CvPlayer::getFreeMilitaryUnitsPopulationPercent() const; CvPlayer::getFreeUnitCountdown() const; CvCivicInfo::getGoldPerUnit() const; CvPlayer::getGoldPerUnit() const; CvCivicInfo::getGoldPerMilitaryUnit() const; CvPlayer::getGoldPerMilitaryUnit() const; CvHandicapInfo::getUnitCostPercent() const; CvPlayer::isHuman() const; CvGame::getHandicapType() const; CvGlobals::getGameINLINE(); CvHandicapInfo::getAIUnitCostPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const; CvPlayer::calculateInflationRate() const; AICivicPolicy::scaleCostPercent(int, int); AICivicPolicy::applyPenalty(int, int); AICivicPolicy::recurringUnitCostPerTurn(int, int, int, int, int, int); CvPlayer::getNumUnits() const; CvCivicInfo::isMilitaryFoodProduction() const; CvCity::foodDifference(bool) const; CvCivicInfo::isUpgradeAnywhere() const; CvPlayer::calculateBaseNetGold() const; CvPlayer::getGold() const; CvCivicInfo::isAllowInquisitions() const; CvGlobals::getNumCivicOptionInfos(); CvCivicInfo::isDisallowInquisitions() const; CvPlayerAI::hasInquisitionTarget() const; CvGlobals::getNumReligionInfos(); CvCity::isHasReligion(ReligionTypes) const; CvPlayerAI::isPushReligiousVictory() const; CvPlayerAI::isConsiderReligiousVictory() const; CvPlayerAI::countCityReligionRevolts() const; getWorldSizeMaxConscript(CivicTypes); CvCity::getConscriptUnit() const; CvGameAI::AI_combatValue(UnitTypes); range(int, int, int); CvTeamAI::AI_getWarSuccessCapitulationRatio() const; CvCivicInfo::isNoUnhealthyPopulation() const; CvCivicInfo::getExpInBorderModifier() const; CvCivicInfo::isBuildingOnlyHealthy() const; CvCivicInfo::getWarWearinessModifier() const; CvCivicInfo::getFreeSpecialist() const; CvCivicInfo::getTradeYieldModifier(int) const; CvPlayer::getTradeYieldModifier(YieldTypes) const; CvCivicInfo::getTradeRoutes() const; CvPlayerAI::AI_yieldWeight(YieldTypes) const; CvCivicInfo::isNoForeignTrade() const; CvCivicInfo::isNoCorporations() const; CvPlayer::countHeadquarters() const; CvCivicInfo::isNoForeignCorporations() const; CvGlobals::getNumCorporationInfos(); CvTeam::hasHeadquarters(CorporationTypes) const; CvPlayer::countCorporations(CorporationTypes) const; CvCivicInfo::getCorporationMaintenanceModifier() const; CvCivicInfo::getCivicPercentAnger() const; CvGame::getNumCities() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getGrowthPercent() const; CvGame::countCivPlayersEverAlive() const; CvGlobals::getGame(); CvGame::getElapsedGameTurns() const; CvCivicInfo::getExtraHealth() const; CvPlayerAI::AI_getHealthWeight(int, int) const; CvCivicInfo::getHappyPerMilitaryUnit() const; CvCity::getMilitaryHappinessUnits() const; CvPlayerAI::AI_getHappinessWeight(int, int) const; CvCivicInfo::getLargestCityHappiness() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getTargetNumCities() const; CvMap::getWorldSize(); CvPlayer::getWarWearinessPercentAnger() const; CvGlobals::getPERCENT_ANGER_DIVISOR(); CvCivicInfo::isStateReligion() const; CvCivicInfo::getNonStateReligionHappiness() const; CvCivicInfo::isNoNonStateReligionSpread() const; CvCivicInfo::getStateReligionHappiness() const; CvCivicInfo::getStateReligionGreatPeopleRateModifier() const; CvCivicInfo::getStateReligionUnitProductionModifier() const; CvCivicInfo::getStateReligionBuildingProductionModifier() const; CvCivicInfo::getStateReligionFreeExperience() const; CvGlobals::getNumVoteSourceInfos(); CvGame::isDiploVote(VoteSourceTypes) const; CvGame::getVoteSourceReligion(VoteSourceTypes) const; CvGame::getSecretaryGeneral(VoteSourceTypes) const; CvPlayer::getStateReligionBuildingCommerce(CommerceTypes) const; CvPlayerAI::AI_commerceWeight(CommerceTypes, CvCity*) const; CvCivicInfo::getYieldModifier(int) const; CvCivicInfo::getCapitalYieldModifier(int) const; CvCity::getBaseYieldRate(YieldTypes) const; CvGlobals::getNumImprovementInfos(); CvCivicInfo::getImprovementYieldChanges(int, int) const; CvPlayer::getImprovementCount(ImprovementTypes) const; CvPlayerAI::AI_averageYieldMultiplier(YieldTypes) const; CvPlayerAI::AI_avoidScience() const; CvCivicInfo::getCommerceModifier(int) const; CvCivicInfo::getCapitalCommerceModifier(int) const; CvPlayerAI::AI_getEspionageWeight() const; CvCivicInfo::getSpecialistExtraCommerce(int) const; CvGlobals::getNumBuildingClassInfos(); CvCivicInfo::getBuildingHappinessChanges(int) const; CvCivicInfo::getBuildingHealthChanges(int) const; isLimitedWonderClass(BuildingClassTypes); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvPlayer::getCivilizationType() const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getPrereqAndTech() const; CvBuildingInfo::getPrereqReligion() const; CvTeam::isHasTech(TechTypes) const; CvPlayer::getBuildingClassCountPlusMaking(BuildingClassTypes) const; CvGlobals::getNumFeatureInfos(); CvCivicInfo::getFeatureHappinessChanges(int) const; CvPlayer::countCityFeatures(FeatureTypes) const; CvGlobals::getNumHurryInfos(); CvCivicInfo::isHurry(int) const; CvGlobals::getHurryInfo(HurryTypes); CvHurryInfo::getGoldPerProduction() const; AIDecisionPolicy::goldUnlockValue(int, int, int); CvPlayerAI::AI_goldTarget() const; CvHurryInfo::getProductionPerPopulation() const; CvGlobals::getNumSpecialBuildingInfos(); CvCivicInfo::isSpecialBuildingNotRequired(int) const; CvGlobals::getNumSpecialistInfos(); CvCivicInfo::isSpecialistValid(int) const; CvLeaderHeadInfo::getFavoriteCivic() const; CvPlayerAI::AI_RevCalcCivicRelEffect(CivicTypes) const; isAIEconomy(int); CvGame::isOption(GameOptionTypes) const; CvCivicInfo::getRevIdxLocal() const; CvCivicInfo::getRevIdxNational() const; CvCivicInfo::getRevIdxDistanceModifier() const; CvGlobals::getNumCivicInfos(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvCity::getPopulation() const; CvCity::getCityIndexPlot(int) const; CvPlot::isWater() const; CvPlot::isHills() const; CvPlot::isPeak() const; CvPlot::getBonusType(TeamTypes) const; CvPlot::canHaveImprovement(ImprovementTypes, TeamTypes, bool) const; CvPlot::getImprovementType() const
