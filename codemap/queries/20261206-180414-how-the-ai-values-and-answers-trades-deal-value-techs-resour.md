# Query: How the AI values and answers trades: deal value, techs, resources, gold, maps, cities, open borders, pacts, alliances, buying a war, embargo, peace; memory decay; when it ends a war

From CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const, CvPlayerAI::AI_considerOffer(PlayerTypes, CLinkList<TradeData> const*, CLinkList<TradeData> const*, int) const, CvPlayerAI::AI_goldPerTurnTradeVal(int) const, CvPlayerAI::AI_bonusTradeVal(BonusTypes, PlayerTypes, int) const, CvPlayerAI::AI_bonusTrade(BonusTypes, PlayerTypes) const, CvPlayerAI::AI_cityTradeVal(CvCity*) const, CvPlayerAI::AI_stopTradingTradeVal(TeamTypes, PlayerTypes) const, CvPlayerAI::AI_stopTradingTrade(TeamTypes, PlayerTypes) const, CvPlayerAI::AI_getPeacetimeTradeValue(PlayerTypes) const, CvPlayerAI::AI_doCounter(), CvPlayerAI::AI_doDiplo(), CvPlayerAI::AI_goldTradeValuePercent() const, CvTeamAI::AI_endWarVal(TeamTypes) const, CvTeamAI::AI_techTradeVal(TechTypes, TeamTypes) const, CvTeamAI::AI_mapTradeVal(TeamTypes) const, CvTeamAI::AI_makePeaceTradeVal(TeamTypes, TeamTypes) const, CvTeamAI::AI_makePeaceTrade(TeamTypes, TeamTypes) const, CvTeamAI::AI_declareWarTradeVal(TeamTypes, TeamTypes) const, CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const, CvTeamAI::AI_openBordersTradeVal(TeamTypes) const, CvTeamAI::AI_defensivePactTradeVal(TeamTypes) const, CvTeamAI::AI_defensivePactTrade(TeamTypes) const, CvTeamAI::AI_permanentAllianceTrade(TeamTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 23 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const [8138] (1439 below); CvPlayerAI::AI_considerOffer(PlayerTypes, CLinkList<TradeData> const*, CLinkList<TradeData> const*, int) const [8145] (1843 below); CvPlayerAI::AI_goldPerTurnTradeVal(int) const [7809] (364 below); CvPlayerAI::AI_bonusTradeVal(BonusTypes, PlayerTypes, int) const [7814] (794 below); CvPlayerAI::AI_bonusTrade(BonusTypes, PlayerTypes) const [7820] (437 below); CvPlayerAI::AI_cityTradeVal(CvCity*) const [7821] (458 below); CvPlayerAI::AI_stopTradingTradeVal(TeamTypes, PlayerTypes) const [7823] (1439 below); CvPlayerAI::AI_stopTradingTrade(TeamTypes, PlayerTypes) const [7824] (390 below); CvPlayerAI::AI_doCounter() [7919] (66 below); CvPlayerAI::AI_doDiplo() [7946] (5065 below); CvPlayerAI::AI_goldTradeValuePercent() const [7985] (362 below); CvTeamAI::AI_endWarVal(TeamTypes) const [9595] (762 below); CvTeamAI::AI_techTradeVal(TechTypes, TeamTypes) const [9599] (63 below); CvTeamAI::AI_mapTradeVal(TeamTypes) const [9602] (21 below); CvTeamAI::AI_makePeaceTradeVal(TeamTypes, TeamTypes) const [9623] (390 below); CvTeamAI::AI_makePeaceTrade(TeamTypes, TeamTypes) const [9624] (765 below); CvTeamAI::AI_declareWarTradeVal(TeamTypes, TeamTypes) const [9625] (396 below); CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const [9627] (419 below); CvTeamAI::AI_openBordersTradeVal(TeamTypes) const [9629] (2 below); CvTeamAI::AI_defensivePactTradeVal(TeamTypes) const [9632] (2 below); CvTeamAI::AI_defensivePactTrade(TeamTypes) const [9633] (391 below); CvTeamAI::AI_permanentAllianceTrade(TeamTypes) const [9634] (391 below)

## CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const [8138] CvPlayerAI.cpp:8950-9036 (depth 0)
    8959: if (atWar(getTeam(), GET_PLAYER(ePlayer).getTeam()))
    8964: for (pNode = pList->head(); pNode; pNode = pList->next(pNode))
    8968: switch (pNode->m_data.m_eItemType)
    8970: case TRADE_TECHNOLOGIES:
    8972: break;
    8973: case TRADE_RESOURCES:
    8974: if (!bIgnoreAnnual)
    8978: break;
    8979: case TRADE_CITIES:
    8981: if (pCity != NULL)
    8985: break;
    8986: case TRADE_GOLD:
    8989: break;
    8990: case TRADE_GOLD_PER_TURN:
    8991: if (!bIgnoreAnnual)
    8995: break;
    8996: case TRADE_MAPS:
    8998: break;
    8999: case TRADE_SURRENDER:
    9000: if (!bIgnoreAnnual)
    9004: break;
    9005: case TRADE_VASSAL:
    9006: if (!bIgnoreAnnual)
    9010: break;
    9011: case TRADE_OPEN_BORDERS:
    9013: break;
    9014: case TRADE_DEFENSIVE_PACT:
    9016: break;
    9017: case TRADE_PEACE:
    9019: break;
    9020: case TRADE_WAR:
    9022: break;
    9023: case TRADE_EMBARGO:
    9025: break;
    9026: case TRADE_CIVIC:
    9028: break;
    9029: case TRADE_RELIGION:
    9031: break;
    9035: return iValue;
    calls: atWar(TeamTypes, TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::AI_endWarVal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CLinkList<TradeData>::next(CLLNode<TradeData>*) const; CLinkList<TradeData>::head() const; CvTeamAI::AI_techTradeVal(TechTypes, TeamTypes) const; CvPlayerAI::AI_bonusTradeVal(BonusTypes, PlayerTypes, int) const; CvPlayer::getCity(int) const; CvPlayerAI::AI_cityTradeVal(CvCity*) const; AIDiplomacyPolicy::saturatingAdd(int, int); AIDiplomacyPolicy::valueFromGold(int, int); CvPlayerAI::AI_goldTradeValuePercent() const; CvPlayerAI::AI_goldPerTurnTradeVal(int) const; CvTeamAI::AI_mapTradeVal(TeamTypes) const; CvTeamAI::AI_surrenderTradeVal(TeamTypes) const; CvTeamAI::AI_vassalTradeVal(TeamTypes) const; CvTeamAI::AI_openBordersTradeVal(TeamTypes) const; CvTeamAI::AI_defensivePactTradeVal(TeamTypes) const; CvTeamAI::AI_makePeaceTradeVal(TeamTypes, TeamTypes) const; CvTeamAI::AI_declareWarTradeVal(TeamTypes, TeamTypes) const; CvPlayerAI::AI_stopTradingTradeVal(TeamTypes, PlayerTypes) const; CvPlayerAI::AI_civicTradeVal(CivicTypes, PlayerTypes) const; CvPlayerAI::AI_religionTradeVal(ReligionTypes, PlayerTypes) const

## CvPlayerAI::AI_considerOffer(PlayerTypes, CLinkList<TradeData> const*, CLinkList<TradeData> const*, int) const [8145] CvPlayerAI.cpp:9169-9333 (depth 0)
    9175: if (AI_goldDeal(pTheirList) && AI_goldDeal(pOurList))
    9177: return false;
    9180: if (iChange > -1)
    9182: for (pNode = pOurList->head(); pNode; pNode = pOurList->next(pNode))
    9184: if (getTradeDenial(ePlayer, pNode->m_data) != NO_DENIAL)
    9186: return false;
    9191: if (GET_PLAYER(ePlayer).getTeam() == getTeam())
    9193: return true;
    9203: for (pNode = pTheirList->head(); pNode; pNode = pTheirList->next(pNode))
    9205: if( pNode->m_data.m_eItemType == TRADE_VASSAL )
    9209: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; iTeam++)
    9211: if (GET_TEAM((TeamTypes)iTeam).isAlive())
    9213: if (iTeam != getTeam() && iTeam != GET_PLAYER(ePlayer).getTeam() && atWar(GET_PLAYER(ePlayer).getTeam(), (TeamTypes)iTeam) && !atWar(getTeam(), (TeamTypes)iTeam))
    9215: if (GET_TEAM(getTeam()).AI_declareWarTrade((TeamTypes)iTeam, GET_PLAYER(ePlayer).getTeam(), false) != NO_DENIAL)
    9217: return false;
    9223: else if( pNode->m_data.m_eItemType == TRADE_SURRENDER )
    9227: if( !(GET_TEAM(getTeam()).AI_acceptSurrender(GET_PLAYER(ePlayer).getTeam())) )
    9229: return false;
    9234: if( !bVassalTrade )
    9236: if ((pOurList->getLength() == 0) && (pTheirList->getLength() > 0))
    9238: return true;
    9251: if (isAIDiplomacy(AI_DIPLOMACY_NET_VALUE))
    9253: iOurValue = AI_tradeReservationVal(ePlayer, pOurList, iChange, (iChange > -1) ? 40 : 30);
    9255: else
    9263: if (!isAIDiplomacy(AI_DIPLOMACY_NET_VALUE) && isAIDiplomacy(AI_DIPLOMACY_RESOURCE_VALUE) && iChange > -1)
    9266: for (pNode = pOurList->head(); pNode; pNode = pOurList->next(pNode))
    9268: if (pNode->m_data.m_eItemType == TRADE_RESOURCES)
    9276: if (iOurValue > 0 && 0 == pTheirList->getLength() && 0 == iTheirValue)
    9278: if (GET_TEAM(getTeam()).isVassal(GET_PLAYER(ePlayer).getTeam()) && CvDeal::isVassalTributeDeal(pOurList))
    9280: if (AI_getAttitude(ePlayer, false) <= GC.getLeaderHeadInfo(getPersonalityType()).getVassalRefuseAttitudeThreshold() && GET_TEAM(getTeam()).getAtWarCount(true) == 0 && GET_TEAM(GET_PLAYER(ePlayer).getTeam()).getDefensivePactCount() == 0)
    9288: else
    9290: return true;
    9293: else
    9295: if (AI_getAttitude(ePlayer) < ATTITUDE_PLEASED)
    9297: if (AIDiplomacyPolicy::isWeightedGreater(3, GET_TEAM(getTeam()).getPower(false), 4, GET_TEAM(GET_PLAYER(ePlayer).getTeam()).getPower(false)))
    9300: return false;
    9304: if (AI_getMemoryCount(ePlayer, MEMORY_MADE_DEMAND_RECENT) > 0)
    9306: return false;
    9314: if (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).AI_isLandTarget(getTeam()))
    9324: return (iOurValue < iThreshold);
    9327: if (iChange < 0)
    9329: return (((long long)iTheirValue * 110) >= ((long long)iOurValue * 100));
    9332: return (iTheirValue >= iOurValue);
    calls: CvPlayerAI::AI_goldDeal(CLinkList<TradeData> const*) const; CLinkList<TradeData>::next(CLLNode<TradeData>*) const; CLinkList<TradeData>::head() const; CvPlayer::getTradeDenial(PlayerTypes, TradeData) const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); atWar(TeamTypes, TeamTypes); CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const; CvTeamAI::AI_acceptSurrender(TeamTypes); CLinkList<TradeData>::getLength() const; isAIDiplomacy(int); CvPlayerAI::AI_tradeReservationVal(PlayerTypes, CLinkList<TradeData> const*, int, int) const; CvPlayer::getID() const; CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const; CvPlayerAI::AI_bonusTradeVal(BonusTypes, PlayerTypes, int) const; CvDeal::isVassalTributeDeal(CLinkList<TradeData> const*); CvTeam::isVassal(TeamTypes) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getVassalRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const; CvPlayerAI::AI_getAttitude(PlayerTypes, bool) const; CvTeam::getAtWarCount(bool, bool) const; CvGlobals::getInstance(); CvTeam::getDefensivePactCount(TeamTypes) const; AIDiplomacyPolicy::scaleByRatio(int, int, int); CvTeam::getPower(bool) const; AIDiplomacyPolicy::isWeightedGreater(__int64, __int64, __int64, __int64); CvPlayerAI::AI_getMemoryCount(PlayerTypes, MemoryTypes) const; CvTeamAI::AI_getHasMetCounter(TeamTypes) const; CvTeamAI::AI_isLandTarget(TeamTypes) const; CvPlayerAI::AI_getPeacetimeGrantValue(PlayerTypes) const

## CvPlayerAI::AI_goldPerTurnTradeVal(int) const [7809] CvPlayerAI.cpp:10033-10038 (depth 0)
    10036: return AIDiplomacyPolicy::valueFromGold(iGoldPerTurn, AI_goldTradeValuePercent() * std::max(1, GC.getDefineINT("PEACE_TREATY_LENGTH")));
    calls: AIDiplomacyPolicy::valueFromGold(int, int); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayerAI::AI_goldTradeValuePercent() const

## CvPlayerAI::AI_bonusTradeVal(BonusTypes, PlayerTypes, int) const [7814] CvPlayerAI.cpp:10458-10497 (depth 0)
    10463: if (isAIDiplomacy(AI_DIPLOMACY_RESOURCE_VALUE))
    10472: if ((iChange == 0) || (bLosing ? (iCount <= 1) : (iCount == 0)))
    10480: else
    10491: if (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isVassal(getTeam()) && !GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isCapitulated())
    10496: return (iValue * GC.getDefineINT("PEACE_TREATY_LENGTH"));
    calls: isAIDiplomacy(int); CvPlayer::getNumAvailableBonuses(BonusTypes) const; CvPlayerAI::AI_bonusCityValue(BonusTypes, bool) const; CvPlayerAI::AI_bonusUnlockVal(BonusTypes) const; CvPlayer::getNumCities() const; CvPlayerAI::AI_corporationBonusVal(BonusTypes) const; CvPlayerAI::AI_goldTradeValuePercent() const; CvPlayerAI::AI_bonusVal(BonusTypes, int) const; CvPlayerAI::getPlayer(PlayerTypes); CvGlobals::getBonusInfo(BonusTypes); CvGlobals::getInstance(); CvBonusInfo::getAITradeModifier() const; CvPlayer::getTeam() const; CvTeam::isVassal(TeamTypes) const; CvTeam::isCapitulated() const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getDefineINT(char const*) const

## CvPlayerAI::AI_bonusTrade(BonusTypes, PlayerTypes) const [7820] CvPlayerAI.cpp:10834-10957 (depth 0)
    10843: if (isHuman() && GET_PLAYER(ePlayer).isHuman())
    10845: return NO_DENIAL;
    10848: if (GET_TEAM(getTeam()).isVassal(GET_PLAYER(ePlayer).getTeam()))
    10850: return NO_DENIAL;
    10853: if (atWar(getTeam(), GET_PLAYER(ePlayer).getTeam()))
    10855: return NO_DENIAL;
    10858: if (GET_PLAYER(ePlayer).getTeam() == getTeam())
    10860: return NO_DENIAL;
    10863: if (GET_PLAYER(ePlayer).getNumAvailableBonuses(eBonus) > 0 && GET_PLAYER(ePlayer).AI_corporationBonusVal(eBonus) <= 0)
    10865: return (GET_PLAYER(ePlayer).isHuman() ? DENIAL_JOKING : DENIAL_NO_GAIN);
    10868: if (isHuman())
    10870: return NO_DENIAL;
    10873: if (GET_TEAM(getTeam()).AI_getWorstEnemy() == GET_PLAYER(ePlayer).getTeam())
    10875: return DENIAL_WORST_ENEMY;
    10878: if (AI_corporationBonusVal(eBonus) > 0)
    10880: return DENIAL_JOKING;
    10885: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    10887: if (GC.getUnitInfo((UnitTypes) iI).getPrereqAndBonus() == eBonus)
    10892: for (iJ = 0; iJ < GC.getNUM_UNIT_PREREQ_OR_BONUSES(); iJ++)
    10894: if (GC.getUnitInfo((UnitTypes) iI).getPrereqOrBonuses(iJ) == eBonus)
    10909: for (iI = 0; iI < GC.getNumBuildingInfos(); iI++)
    10911: if (GC.getBuildingInfo((BuildingTypes) iI).getPrereqAndBonus() == eBonus)
    10916: if (!bIsNonStrategicOr)
    10918: for (iJ = 0; iJ < GC.getNUM_BUILDING_PREREQ_OR_BONUSES(); iJ++)
    10920: if (GC.getBuildingInfo((BuildingTypes) iI).getPrereqOrBonuses(iJ) == eBonus)
    10932: if (bStrategic)
    10934: if (eAttitude <= GC.getLeaderHeadInfo(getPersonalityType()).getStrategicBonusRefuseAttitudeThreshold())
    10936: return DENIAL_ATTITUDE;
    10940: if (GC.getBonusInfo(eBonus).getHappiness() > 0)
    10942: if (eAttitude <= GC.getLeaderHeadInfo(getPersonalityType()).getHappinessBonusRefuseAttitudeThreshold())
    10944: return DENIAL_ATTITUDE;
    10948: if (GC.getBonusInfo(eBonus).getHealth() > 0)
    10950: if (eAttitude <= GC.getLeaderHeadInfo(getPersonalityType()).getHealthBonusRefuseAttitudeThreshold())
    10952: return DENIAL_ATTITUDE;
    10956: return NO_DENIAL;
    calls: CvPlayer::isHuman() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); atWar(TeamTypes, TeamTypes); CvPlayer::getNumAvailableBonuses(BonusTypes) const; CvPlayerAI::AI_corporationBonusVal(BonusTypes) const; CvTeamAI::AI_getWorstEnemy() const; CvGlobals::getNumUnitInfos(); CvGlobals::getInstance(); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getPrereqAndBonus() const; CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES(); CvUnitInfo::getPrereqOrBonuses(int) const; CvGlobals::getInfoTypeForString(char const*, bool) const; CvGlobals::getBonusInfo(BonusTypes); CvBonusInfo::getBonusClassType() const; CvBonusInfo::getHappiness() const; CvBonusInfo::getHealth() const; CvGlobals::getNumBuildingInfos(); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getPrereqAndBonus() const; CvGlobals::getNUM_BUILDING_PREREQ_OR_BONUSES(); CvBuildingInfo::getPrereqOrBonuses(int) const; CvPlayerAI::AI_getAttitude(PlayerTypes, bool) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getStrategicBonusRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const; CvLeaderHeadInfo::getHappinessBonusRefuseAttitudeThreshold() const; CvLeaderHeadInfo::getHealthBonusRefuseAttitudeThreshold() const

## CvPlayerAI::AI_cityTradeVal(CvCity*) const [7821] CvPlayerAI.cpp:10961-11005 (depth 0)
    10976: for (iI = 0; iI < NUM_CITY_PLOTS; iI++)
    10980: if (pLoopPlot != NULL)
    10982: if (pLoopPlot->getBonusType(getTeam()) != NO_BONUS)
    10989: if (!(pCity->isEverOwned(getID())))
    10997: if (isHuman())
    10999: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    11001: else
    11003: return iValue;
    calls: CvCity::getPopulation() const; CvCity::getCultureLevel() const; CvCity::plot() const; CvCity::getOwnerINLINE() const; CvGame::getElapsedGameTurns() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlot::calculateCulturePercent(PlayerTypes) const; CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotCity(int, int, int); CvPlayer::getTeam() const; CvPlot::getBonusType(TeamTypes) const; CvPlayerAI::AI_bonusVal(BonusTypes, int) const; CvCity::isEverOwned(PlayerTypes) const; CvPlayer::getID() const; CvGlobals::getDefineINT(char const*) const; CvPlayer::isHuman() const

## CvPlayerAI::AI_stopTradingTradeVal(TeamTypes, PlayerTypes) const [7823] CvPlayerAI.cpp:11065-11162 (depth 0)
    11082: switch (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).AI_getAttitude(eTradeTeam))
    11084: case ATTITUDE_FURIOUS:
    11085: break;
    11087: case ATTITUDE_ANNOYED:
    11089: break;
    11091: case ATTITUDE_CAUTIOUS:
    11093: break;
    11095: case ATTITUDE_PLEASED:
    11097: break;
    11099: case ATTITUDE_FRIENDLY:
    11101: break;
    11103: default:
    11105: break;
    11111: if (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isOpenBorders(eTradeTeam))
    11116: if (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isDefensivePact(eTradeTeam))
    11121: for(pLoopDeal = GC.getGameINLINE().firstDeal(&iLoop); pLoopDeal != NULL; pLoopDeal = GC.getGameINLINE().nextDeal(&iLoop))
    11125: if (!(pLoopDeal->isPeaceDeal()))
    11127: if (GET_PLAYER(pLoopDeal->getFirstPlayer()).getTeam() == GET_PLAYER(ePlayer).getTeam() && GET_PLAYER(pLoopDeal->getSecondPlayer()).getTeam() == eTradeTeam && pLoopDeal->isCancelable(pLoopDeal->getFirstPlayer()))
    11130: if (pLoopDeal->getLengthSecondTrades() > 0)
    11132: iValue += (GET_PLAYER(pLoopDeal->getFirstPlayer()).AI_dealVal(pLoopDeal->getSecondPlayer(), pLoopDeal->getSecondTrades()) * ((pLoopDeal->getLengthFirstTrades() == 0) ? 2 : 1));
    11136: if (GET_PLAYER(pLoopDeal->getSecondPlayer()).getTeam() == GET_PLAYER(ePlayer).getTeam() && GET_PLAYER(pLoopDeal->getFirstPlayer()).getTeam() == eTradeTeam && pLoopDeal->isCancelable(pLoopDeal->getSecondPlayer()))
    11139: if (pLoopDeal->getLengthFirstTrades() > 0)
    11141: iValue += (GET_PLAYER(pLoopDeal->getSecondPlayer()).AI_dealVal(pLoopDeal->getFirstPlayer(), pLoopDeal->getFirstTrades()) * ((pLoopDeal->getLengthSecondTrades() == 0) ? 2 : 1));
    11147: if (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isVassal(getTeam()))
    11154: if (isHuman())
    11156: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    11158: else
    11160: return iValue;
    calls: CvGame::getGameTurn(); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeam::getNumCities() const; CvTeamAI::getTeam(TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvTeam::isOpenBorders(TeamTypes) const; CvTeam::isDefensivePact(TeamTypes) const; CvGame::firstDeal(int*, bool); CvGame::nextDeal(int*, bool); CvDeal::isPeaceDeal() const; CvDeal::getFirstPlayer() const; CvDeal::isCancelable(PlayerTypes, CvWString*); CvDeal::getSecondPlayer() const; CvDeal::getLengthSecondTrades() const; CvDeal::getLengthFirstTrades() const; CvDeal::getSecondTrades() const; CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const; CvDeal::getFirstTrades() const; CvTeam::isVassal(TeamTypes) const; CvGlobals::getDefineINT(char const*) const; CvPlayer::isHuman() const

## CvPlayerAI::AI_stopTradingTrade(TeamTypes, PlayerTypes) const [7824] CvPlayerAI.cpp:11166-11225 (depth 0)
    11177: if (isHuman())
    11179: return NO_DENIAL;
    11182: if (GET_TEAM(getTeam()).isVassal(GET_PLAYER(ePlayer).getTeam()))
    11184: return NO_DENIAL;
    11187: if (GET_TEAM(getTeam()).isVassal(eTradeTeam))
    11189: return DENIAL_POWER_THEM;
    11194: for (iI = 0; iI < MAX_PLAYERS; iI++)
    11196: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    11198: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getTeam())
    11200: if (eAttitude <= GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getStopTradingRefuseAttitudeThreshold())
    11202: return DENIAL_ATTITUDE;
    11210: for (iI = 0; iI < MAX_PLAYERS; iI++)
    11212: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    11214: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getTeam())
    11216: if (eAttitudeThem > GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getStopTradingThemRefuseAttitudeThreshold())
    11218: return DENIAL_ATTITUDE_THEM;
    11224: return NO_DENIAL;
    calls: CvPlayer::isHuman() const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvPlayer::isAlive() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getStopTradingRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const; CvLeaderHeadInfo::getStopTradingThemRefuseAttitudeThreshold() const

## CvPlayerAI::AI_getPeacetimeTradeValue(PlayerTypes) const [7903] CvPlayerAI.cpp:15819-15823 (depth 0)
    15822: return m_aiPeacetimeTradeValue[eIndex];

## CvPlayerAI::AI_doCounter() [7919] CvPlayerAI.cpp:16104-16207 (depth 0)
    16108: for (iI = 0; iI < MAX_PLAYERS; iI++)
    16110: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    16112: if (GET_PLAYER((PlayerTypes)iI).getTeam() != getTeam())
    16114: if (GET_TEAM(getTeam()).isHasMet(GET_PLAYER((PlayerTypes)iI).getTeam()))
    16116: if ((getStateReligion() != NO_RELIGION) && (getStateReligion() == GET_PLAYER((PlayerTypes)iI).getStateReligion()))
    16121: else
    16123: if (AI_getSameReligionCounter((PlayerTypes)iI) > 0)
    16129: if ((getStateReligion() != NO_RELIGION) && (GET_PLAYER((PlayerTypes)iI).getStateReligion() != NO_RELIGION) && (getStateReligion() != GET_PLAYER((PlayerTypes)iI).getStateReligion()))
    16135: else
    16137: if (AI_getDifferentReligionCounter((PlayerTypes)iI) > 0)
    16143: if (GC.getLeaderHeadInfo(getPersonalityType()).getFavoriteCivic() != NO_CIVIC)
    16145: if (isCivic((CivicTypes)(GC.getLeaderHeadInfo(getPersonalityType()).getFavoriteCivic())) && GET_PLAYER((PlayerTypes)iI).isCivic((CivicTypes)(GC.getLeaderHeadInfo(getPersonalityType()).getFavoriteCivic())))
    16150: else
    16152: if (AI_getFavoriteCivicCounter((PlayerTypes)iI) > 0)
    16161: if (iBonusImports > 0)
    16165: else
    16174: for (iI = 0; iI < MAX_PLAYERS; iI++)
    16176: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    16178: for (iJ = 0; iJ < NUM_CONTACT_TYPES; iJ++)
    16180: if (AI_getContactTimer(((PlayerTypes)iI), ((ContactTypes)iJ)) > 0)
    16188: for (iI = 0; iI < MAX_PLAYERS; iI++)
    16190: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    16192: for (iJ = 0; iJ < NUM_MEMORY_TYPES; iJ++)
    16194: if (AI_getMemoryCount(((PlayerTypes)iI), ((MemoryTypes)iJ)) > 0)
    16196: if (GC.getLeaderHeadInfo(getPersonalityType()).getMemoryDecayRand(iJ) > 0)
    16198: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getMemoryDecayRand(iJ), "Memory Decay") == 0)
    calls: CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::getStateReligion() const; CvPlayerAI::AI_changeSameReligionCounter(PlayerTypes, int); CvPlayerAI::AI_getSameReligionCounter(PlayerTypes) const; CvPlayerAI::AI_changeDifferentReligionCounter(PlayerTypes, int); CvPlayerAI::AI_getDifferentReligionCounter(PlayerTypes) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getFavoriteCivic() const; CvPlayer::getPersonalityType() const; CvPlayer::isCivic(CivicTypes) const; CvPlayerAI::AI_changeFavoriteCivicCounter(PlayerTypes, int); CvPlayerAI::AI_getFavoriteCivicCounter(PlayerTypes) const; CvPlayer::getNumTradeBonusImports(PlayerTypes) const; CvPlayerAI::AI_changeBonusTradeCounter(PlayerTypes, int); CvPlayer::getNumCities() const; CvPlayerAI::AI_getBonusTradeCounter(PlayerTypes) const; CvPlayerAI::AI_getContactTimer(PlayerTypes, ContactTypes) const; CvPlayerAI::AI_changeContactTimer(PlayerTypes, ContactTypes, int); CvPlayerAI::AI_getMemoryCount(PlayerTypes, MemoryTypes) const; CvLeaderHeadInfo::getMemoryDecayRand(int) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvPlayerAI::AI_changeMemoryCount(PlayerTypes, MemoryTypes, int)

## CvPlayerAI::AI_doDiplo() [7946] CvPlayerAI.cpp:17883-19982 (depth 0)
    17927: if (lResult == 1)
    17929: return;
    17934: for (iI = 0; iI < MAX_TEAMS; iI++)
    17939: for (iPass = 0; iPass < 2; iPass++)
    17941: for (iI = 0; iI < MAX_CIV_PLAYERS; iI++)
    17943: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    17945: if (GET_PLAYER((PlayerTypes)iI).isHuman() == (iPass == 1))
    17947: if (iI != getID())
    17949: if (GET_PLAYER((PlayerTypes)iI).getTeam() != getTeam())
    17951: for(pLoopDeal = GC.getGameINLINE().firstDeal(&iLoop); pLoopDeal != NULL; pLoopDeal = GC.getGameINLINE().nextDeal(&iLoop))
    17953: if (pLoopDeal->isCancelable(getID()))
    17955: if ((GC.getGameINLINE().getGameTurn() - pLoopDeal->getInitialGameTurn()) >= (GC.getDefineINT("PEACE_TREATY_LENGTH") * 2))
    17959: if ((pLoopDeal->getFirstPlayer() == getID()) && (pLoopDeal->getSecondPlayer() == ((PlayerTypes)iI)))
    17961: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    17963: if (!AI_considerOffer(((PlayerTypes)iI), pLoopDeal->getSecondTrades(), pLoopDeal->getFirstTrades(), -1))
    17968: else
    17971: for (pNode = pLoopDeal->getFirstTrades()->head(); pNode; pNode = pLoopDeal->getFirstTrades()->next(pNode))
    17973: if (pNode->m_data.m_eItemType == TRADE_GOLD_PER_TURN)
    17977: if (getTradeDenial(((PlayerTypes)iI), pNode->m_data) != NO_DENIAL)
    17980: break;
    17983: if (!bCancelDeal && bPayingGpt && isAIDiplomacy(AI_DIPLOMACY_NET_VALUE) && !AI_considerOffer(((PlayerTypes)iI), pLoopDeal->getSecondTrades(), pLoopDeal->getFirstTrades(), -1))
    17990: else if ((pLoopDeal->getFirstPlayer() == ((PlayerTypes)iI)) && (pLoopDeal->getSecondPlayer() == getID()))
    17992: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    17994: if (!AI_considerOffer(((PlayerTypes)iI), pLoopDeal->getFirstTrades(), pLoopDeal->getSecondTrades(), -1))
    17999: else
    18002: for (pNode = pLoopDeal->getSecondTrades()->head(); pNode; pNode = pLoopDeal->getSecondTrades()->next(pNode))
    18004: if (pNode->m_data.m_eItemType == TRADE_GOLD_PER_TURN)
    18008: if (getTradeDenial(((PlayerTypes)iI), pNode->m_data) != NO_DENIAL)
    18011: break;
    18014: if (!bCancelDeal && bPayingGpt && isAIDiplomacy(AI_DIPLOMACY_NET_VALUE) && !AI_considerOffer(((PlayerTypes)iI), pLoopDeal->getFirstTrades(), pLoopDeal->getSecondTrades(), -1))
    18022: if (!bCancelDeal && isAICunning(AI_CUNNING_STAGED_THREAT))
    18025: for (pNode = pLoopDeal->headFirstTradesNode(); pNode != NULL; pNode = pLoopDeal->nextFirstTradesNode(pNode))
    18027: if (pNode->m_data.m_eItemType == TRADE_OPEN_BORDERS)
    18030: break;
    18033: if (bIsOpenBordersDeal)
    18040: if (!bFriendly && !bVassalRel && !bWar)
    18043: for (CvCity* pOwnCity = firstCity(&iCityLoop); pOwnCity != NULL && !bCancelDeal; pOwnCity = nextCity(&iCityLoop))
    18046: for (int iDX = -2; iDX <= 2; ++iDX)
    18048: for (int iDY = -2; iDY <= 2; ++iDY)
    18051: if (pNear == NULL || !pNear->isVisible(getTeam(), false)) continue;
    18053: while (pUNode != NULL)
    18057: if (pU != NULL && pU->getTeam() == eOtherTeam && pU->getDomainType() == DOMAIN_LAND && pU->canAttack())
    18064: if (iPartnerStaged > 0)
    18067: if (AIStrategicDefensePolicy::shouldCancelOpenBordersForStaging(iPartnerStaged, iLocalDef, bFriendly, bVassalRel, bWar))
    18077: if (bCancelDeal)
    18079: if (canContact((PlayerTypes)iI) && AI_isWillingToTalk((PlayerTypes)iI))
    18081: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18086: for (pNode = pLoopDeal->headFirstTradesNode(); (pNode != NULL); pNode = pLoopDeal->nextFirstTradesNode(pNode))
    18088: if (pLoopDeal->getFirstPlayer() == getID())
    18092: else
    18098: for (pNode = pLoopDeal->headSecondTradesNode(); (pNode != NULL); pNode = pLoopDeal->nextSecondTradesNode(pNode))
    18100: if (pLoopDeal->getSecondPlayer() == getID())
    18104: else
    18113: if (pLoopDeal->isVassalDeal())
    18130: else
    18159: if (canContact((PlayerTypes)iI) && AI_isWillingToTalk((PlayerTypes)iI))
    18161: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getTeam() || GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).isVassal(getTeam()))
    18168: for (iJ = 0; iJ < GC.getNumBonusInfos(); iJ++)
    18170: if (getNumTradeableBonuses((BonusTypes)iJ) > 1)
    18172: if ((GET_PLAYER((PlayerTypes)iI).AI_bonusTradeVal(((BonusTypes)iJ), getID(), 1) > 0) && (GET_PLAYER((PlayerTypes)iI).AI_bonusVal((BonusTypes)iJ, 1) > AI_bonusVal((BonusTypes)iJ, -1)))
    18177: if (canTradeItem(((PlayerTypes)iI), item, true))
    18181: if (iValue > iBestValue)
    18191: if (eBestGiveBonus != NO_BONUS)
    18199: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18201: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18222: else
    18229: if (GET_PLAYER((PlayerTypes)iI).getTeam() != getTeam() && GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).isVassal(getTeam()))
    18240: if( GET_PLAYER((PlayerTypes)iI).getTechScore()*10 < getTechScore()*9 )
    18242: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    18248: if (canTradeItem(((PlayerTypes)iI), item, true))
    18252: if (iValue > iBestValue)
    18265: if (eBestGiveTech != NO_TECH)
    18273: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18275: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18296: else
    18303: if (GET_PLAYER((PlayerTypes)iI).getTeam() != getTeam() && !(GET_TEAM(getTeam()).isHuman()) && (GET_PLAYER((PlayerTypes)iI).isHuman() || !(GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).isHuman())))
    18308: if (GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).isVassal(getTeam()))
    18313: for (iJ = 0; iJ < GC.getNumBonusInfos(); iJ++)
    18315: if (GET_PLAYER((PlayerTypes)iI).getNumTradeableBonuses((BonusTypes)iJ) > 0 && getNumAvailableBonuses((BonusTypes)iJ) == 0)
    18319: if (iValue > iBestValue)
    18327: if (eBestGiveBonus != NO_BONUS)
    18335: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18337: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18340: if (pInfo)
    18350: else if (GET_PLAYER((PlayerTypes)iI).AI_considerOffer(getID(), &ourList, &theirList))
    18357: if (!(GET_TEAM(getTeam()).isAtWar(GET_PLAYER((PlayerTypes)iI).getTeam())))
    18359: if (AI_getAttitude((PlayerTypes)iI) >= ATTITUDE_CAUTIOUS)
    18361: for (pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop))
    18363: if (pLoopCity->getPreviousOwner() != ((PlayerTypes)iI))
    18365: if (((pLoopCity->getGameTurnAcquired() + 4) % 20) == (GC.getGameINLINE().getGameTurn() % 20))
    18370: for (iJ = 0; iJ < NUM_CITY_PLOTS; iJ++)
    18374: if (pLoopPlot != NULL)
    18376: if (pLoopPlot->getOwnerINLINE() == iI)
    18385: if (iCount >= (iPossibleCount / 2))
    18389: if (canTradeItem(((PlayerTypes)iI), item, true))
    18395: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18418: else
    18429: if (GET_TEAM(getTeam()).getLeaderID() == getID())
    18431: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_PERMANENT_ALLIANCE) == 0)
    18434: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_PERMANENT_ALLIANCE), "AI Diplo Alliance") == 0)
    18438: if (canTradeItem(((PlayerTypes)iI), item, true) && GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    18448: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18450: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18473: else
    18476: break;
    18481: if (!bOffered)
    18485: if (canTradeItem((PlayerTypes)iI, item, true))
    18492: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    18494: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18517: else
    18521: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; iTeam++)
    18523: if (GET_TEAM((TeamTypes)iTeam).isAlive())
    18525: if (iTeam != getTeam() && iTeam != eMasterTeam && atWar(getTeam(), (TeamTypes)iTeam) && !atWar(eMasterTeam, (TeamTypes)iTeam))
    18527: if (GET_TEAM(eMasterTeam).AI_declareWarTrade((TeamTypes)iTeam, getTeam(), false) != NO_DENIAL)
    18530: break;
    18536: if (bAccepted)
    18546: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()) && !GET_TEAM(getTeam()).isVassal(GET_PLAYER((PlayerTypes)iI).getTeam()))
    18548: if (getStateReligion() != NO_RELIGION)
    18550: if (GET_PLAYER((PlayerTypes)iI).canConvert(getStateReligion()))
    18552: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_RELIGION_PRESSURE) == 0)
    18554: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_RELIGION_PRESSURE), "AI Diplo Religion Pressure") == 0)
    18556: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18582: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()) && !GET_TEAM(getTeam()).isVassal(GET_PLAYER((PlayerTypes)iI).getTeam()))
    18586: if (eFavoriteCivic != NO_CIVIC)
    18588: if (isCivic(eFavoriteCivic))
    18590: if (GET_PLAYER((PlayerTypes)iI).canDoCivics(eFavoriteCivic) && !(GET_PLAYER((PlayerTypes)iI).isCivic(eFavoriteCivic)))
    18592: if (GET_PLAYER((PlayerTypes)iI).canRevolution(NULL))
    18594: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_CIVIC_PRESSURE) == 0)
    18596: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_CIVIC_PRESSURE), "AI Diplo Civic Pressure") == 0)
    18598: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18626: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()))
    18628: if ((AI_getMemoryCount(((PlayerTypes)iI), MEMORY_DECLARED_WAR) == 0) && (AI_getMemoryCount(((PlayerTypes)iI), MEMORY_HIRED_WAR_ALLY) == 0))
    18630: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_JOIN_WAR) == 0)
    18632: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_JOIN_WAR), "AI Diplo Join War") == 0)
    18637: for (iJ = 0; iJ < MAX_CIV_TEAMS; iJ++)
    18639: if (GET_TEAM((TeamTypes)iJ).isAlive())
    18641: if (atWar(((TeamTypes)iJ), getTeam()) && !atWar(((TeamTypes)iJ), GET_PLAYER((PlayerTypes)iI).getTeam()))
    18643: if (GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).isHasMet((TeamTypes)iJ))
    18645: if (GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).canDeclareWar((TeamTypes)iJ))
    18649: if (iValue > iBestValue)
    18660: if (eBestTeam != NO_TEAM)
    18662: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18689: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()) && !GET_TEAM(getTeam()).isVassal(GET_PLAYER((PlayerTypes)iI).getTeam()))
    18691: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_STOP_TRADING) == 0)
    18693: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_STOP_TRADING), "AI Diplo Stop Trading") == 0)
    18697: if ((eBestTeam != NO_TEAM) && GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).isHasMet(eBestTeam) && !GET_TEAM(eBestTeam).isVassal(GET_PLAYER((PlayerTypes)iI).getTeam()))
    18699: if (GET_PLAYER((PlayerTypes)iI).canStopTradingWithTeam(eBestTeam))
    18704: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18731: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()))
    18733: if (GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).getAssets() < (GET_TEAM(getTeam()).getAssets() / 2))
    18735: if (AI_getAttitude((PlayerTypes)iI) > GC.getLeaderHeadInfo(getPersonalityType()).getNoGiveHelpAttitudeThreshold())
    18737: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_GIVE_HELP) == 0)
    18739: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_GIVE_HELP), "AI Diplo Give Help") == 0)
    18746: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    18750: if (canTradeItem(((PlayerTypes)iI), item, true))
    18754: if (iValue > iBestValue)
    18762: if (eBestGiveTech != NO_TECH)
    18769: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18797: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()))
    18799: if (GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).getAssets() > (GET_TEAM(getTeam()).getAssets() / 2))
    18801: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_ASK_FOR_HELP) == 0)
    18810: if( iTechPerc < 90 )
    18817: if (GC.getGameINLINE().getSorenRandNum(iRand, "AI Diplo Ask For Help") == 0)
    18825: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    18829: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    18831: iValue = isAIDiplomacy(AI_DIPLOMACY_OFFERS) ? AI_techOfferValue((TechTypes)iJ, GET_PLAYER((PlayerTypes)iI).getTeam()) : (1 + GC.getGameINLINE().getSorenRandNum(10000, "AI Asking For Help"));
    18833: if (iValue > iBestValue)
    18841: if (eBestReceiveTech != NO_TECH)
    18848: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18881: if (GET_PLAYER((PlayerTypes)iI).isHuman() && (GET_TEAM(getTeam()).getLeaderID() == getID()))
    18893: if (GET_TEAM(getTeam()).canDeclareWar(GET_PLAYER((PlayerTypes)iI).getTeam()) && !GET_TEAM(getTeam()).AI_isChosenWar(GET_PLAYER((PlayerTypes)iI).getTeam()))
    18898: if (GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).getDefensivePower() < GET_TEAM(getTeam()).getPower(true))
    18900: if (AI_getAttitude((PlayerTypes)iI) <= GC.getLeaderHeadInfo(getPersonalityType()).getDemandTributeAttitudeThreshold())
    18902: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_DEMAND_TRIBUTE) == 0)
    18904: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_DEMAND_TRIBUTE), "AI Diplo Demand Tribute") == 0)
    18910: if (iReceiveGold > 50)
    18917: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18941: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_DEMAND_TRIBUTE), "AI Diplo Demand Tribute") == 0)
    18943: if (GET_TEAM(getTeam()).AI_mapTradeVal(GET_PLAYER((PlayerTypes)iI).getTeam()) > 100)
    18950: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    18974: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_DEMAND_TRIBUTE), "AI Diplo Demand Tribute") == 0)
    18979: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    18983: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    18985: if (GC.getGameINLINE().countKnownTechNumTeams((TechTypes)iJ) > 1)
    18989: if (iValue > iBestValue)
    18998: if (eBestReceiveTech != NO_TECH)
    19005: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19029: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_DEMAND_TRIBUTE), "AI Diplo Demand Tribute") == 0)
    19034: for (iJ = 0; iJ < GC.getNumBonusInfos(); iJ++)
    19036: if (GET_PLAYER((PlayerTypes)iI).getNumTradeableBonuses((BonusTypes)iJ) > 1)
    19038: if (AI_bonusTradeVal(((BonusTypes)iJ), ((PlayerTypes)iI), 1) > 0)
    19042: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19046: if (iValue > iBestValue)
    19056: if (eBestReceiveBonus != NO_BONUS)
    19063: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19095: if (GET_TEAM(getTeam()).getLeaderID() == getID())
    19097: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_OPEN_BORDERS) == 0)
    19099: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_OPEN_BORDERS), "AI Diplo Open Borders") == 0)
    19103: if (canTradeItem(((PlayerTypes)iI), item, true) && GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19111: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19113: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19136: else
    19145: if (GET_TEAM(getTeam()).getLeaderID() == getID())
    19147: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_DEFENSIVE_PACT) == 0)
    19149: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_DEFENSIVE_PACT), "AI Diplo Defensive Pact") == 0)
    19153: if (canTradeItem(((PlayerTypes)iI), item, true) && GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19161: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19163: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19186: else
    19195: if (!(GET_PLAYER((PlayerTypes)iI).isHuman()) || (GET_TEAM(getTeam()).getLeaderID() == getID()))
    19197: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_TRADE_TECH) == 0)
    19206: if( iTechPerc < 90 )
    19212: if( AI_isDoVictoryStrategy(AI_VICTORY_SPACE1) )
    19218: if (GC.getGameINLINE().getSorenRandNum(iRand, "AI Diplo Trade Tech") == 0)
    19226: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    19230: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19232: iValue = isAIDiplomacy(AI_DIPLOMACY_OFFERS) ? AI_techOfferValue((TechTypes)iJ, GET_PLAYER((PlayerTypes)iI).getTeam()) : (1 + GC.getGameINLINE().getSorenRandNum(10000, "AI Tech Trading #1"));
    19234: if (iValue > iBestValue)
    19242: if (eBestReceiveTech != NO_TECH)
    19247: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    19251: if (canTradeItem(((PlayerTypes)iI), item, true))
    19253: iValue = isAIDiplomacy(AI_DIPLOMACY_OFFERS) ? std::max(1, MAX_INT / 2 - abs(GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).AI_techTradeVal((TechTypes)iJ, getTeam()) - GET_TEAM(getTeam()).AI_techTradeVal(eBestReceiveTech, GET_PLAYER((PlayerTypes)iI).getTeam()))) : (1 + GC.getGameINLINE().getSorenRandNum(10000, "AI Tech Trading #2"));
    19255: if (iValue > iBestValue)
    19264: if (eBestGiveTech != NO_TECH)
    19268: else
    19276: if (iTheirValue > iOurValue)
    19284: if (iGold > 0)
    19288: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19296: else if (iOurValue > iTheirValue)
    19304: if (isAIDiplomacy(AI_DIPLOMACY_RESERVE))
    19309: if (iGold > 0)
    19313: if (canTradeItem(((PlayerTypes)iI), item, true))
    19322: if (!(GET_PLAYER((PlayerTypes)iI).isHuman()) || (iOurValue >= iTheirValue))
    19324: if ((iOurValue > ((int)(((long long)iTheirValue * 2) / 3))) && (iTheirValue > ((int)(((long long)iOurValue * 2) / 3))))
    19329: if (eBestGiveTech != NO_TECH)
    19338: if (iGiveGold != 0)
    19344: if (iReceiveGold != 0)
    19350: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19352: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19375: else
    19387: else
    19392: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    19396: if (canTradeItem(((PlayerTypes)iI), item, true))
    19398: iValue = !isAIDiplomacy(AI_DIPLOMACY_OFFERS) ? (1 + GC.getGameINLINE().getSorenRandNum(10000, "AI Tech Selling")) : ((GC.getGameINLINE().getTeamRank(GET_PLAYER((PlayerTypes)iI).getTeam()) < GC.getGameINLINE().getTeamRank(getTeam())) ? 0 : GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).AI_techTradeVal((TechTypes)iJ, getTeam()));
    19400: if (iValue > iBestValue)
    19408: if (eBestGiveTech != NO_TECH)
    19415: if (iGold > 0 && GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19419: if (GET_PLAYER((PlayerTypes)iI).isHuman() ? (iOurValue >= iTheirValue) : ((iOurValue > ((int)(((long long)iTheirValue * 2) / 3))) && (iTheirValue > ((int)(((long long)iOurValue * 2) / 3)))))
    19431: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19433: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19446: else
    19458: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_TRADE_BONUS) == 0)
    19460: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_TRADE_BONUS), "AI Diplo Trade Bonus") == 0)
    19465: for (iJ = 0; iJ < GC.getNumBonusInfos(); iJ++)
    19467: if (GET_PLAYER((PlayerTypes)iI).getNumTradeableBonuses((BonusTypes)iJ) > 1)
    19469: if (GET_PLAYER((PlayerTypes)iI).AI_corporationBonusVal((BonusTypes)iJ) == 0)
    19471: if (AI_bonusTradeVal(((BonusTypes)iJ), ((PlayerTypes)iI), 1) > 0)
    19475: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19477: iValue = isAIDiplomacy(AI_DIPLOMACY_OFFERS) ? AI_bonusTradeVal(((BonusTypes)iJ), ((PlayerTypes)iI), 1) : (1 + GC.getGameINLINE().getSorenRandNum(10000, "AI Bonus Trading #1"));
    19479: if (iValue > iBestValue)
    19490: if (eBestReceiveBonus != NO_BONUS)
    19495: for (iJ = 0; iJ < GC.getNumBonusInfos(); iJ++)
    19497: if (iJ != eBestReceiveBonus)
    19499: if (getNumTradeableBonuses((BonusTypes)iJ) > 1)
    19501: if (GET_PLAYER((PlayerTypes)iI).AI_bonusTradeVal(((BonusTypes)iJ), getID(), 1) > 0)
    19505: if (canTradeItem(((PlayerTypes)iI), item, true))
    19507: iValue = isAIDiplomacy(AI_DIPLOMACY_OFFERS) ? std::max(1, MAX_INT / 2 - AI_bonusTradeVal(((BonusTypes)iJ), ((PlayerTypes)iI), -1)) : (1 + GC.getGameINLINE().getSorenRandNum(10000, "AI Bonus Trading #2"));
    19509: if (iValue > iBestValue)
    19520: if (eBestGiveBonus != NO_BONUS)
    19530: if (isAIDiplomacy(AI_DIPLOMACY_NET_VALUE))
    19540: else
    19542: bAcceptSwap = (GET_PLAYER((PlayerTypes)iI).isHuman() ? (iReceiveBonusValue >= iGiveBonusValue) : (3 * iReceiveBonusValue > 2 * iGiveBonusValue && 3 * iGiveBonusValue > 2 * iReceiveBonusValue))
    19546: if (!bAcceptSwap && isAIEconomy(AI_ECONOMY_TECH_AND_CORP) && isAIDiplomacy(AI_DIPLOMACY_NET_VALUE))
    19549: for (int iRec = 0; iRec < GC.getNumBonusInfos(); ++iRec)
    19551: if (GET_PLAYER((PlayerTypes)iI).getNumTradeableBonuses((BonusTypes)iRec) <= 1 || GET_PLAYER((PlayerTypes)iI).AI_corporationBonusVal((BonusTypes)iRec) != 0)
    19554: continue;
    19557: if (iRecVal <= 0) continue;
    19559: if (!GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true)) continue;
    19561: for (int iGiv = 0; iGiv < GC.getNumBonusInfos(); ++iGiv)
    19563: if (iGiv == iRec || getNumTradeableBonuses((BonusTypes)iGiv) <= 1) continue;
    19565: if (iGivVal <= 0) continue;
    19567: if (!canTradeItem((PlayerTypes)iI, item, true)) continue;
    19573: if (bPairOk && iOurNet > iBestPairGain)
    19583: if (bAcceptSwap)
    19594: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19596: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19619: else
    19631: else
    19638: if (isAIDiplomacy(AI_DIPLOMACY_NET_VALUE))
    19649: else
    19656: if (iGoldPerTurn > 0 && canTradeItem(((PlayerTypes)iI), item, true))
    19659: if (isAIDiplomacy(AI_DIPLOMACY_NET_VALUE))
    19667: else
    19671: bAcceptGptDeal = GET_PLAYER((PlayerTypes)iI).isHuman() ? (iOurValue >= iTheirValue) :
    19675: if (bAcceptGptDeal)
    19686: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19688: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19701: else
    19712: if (AI_getContactTimer(((PlayerTypes)iI), CONTACT_TRADE_MAP) == 0)
    19714: if (GC.getGameINLINE().getSorenRandNum(GC.getLeaderHeadInfo(getPersonalityType()).getContactRand(CONTACT_TRADE_MAP), "AI Diplo Trade Map") == 0)
    19718: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true) && canTradeItem(((PlayerTypes)iI), item, true))
    19722: if ((iOurMapVal > 0 || iTheirMapVal > 0) && (!(GET_PLAYER((PlayerTypes)iI).isHuman()) || (iOurMapVal >= iTheirMapVal)))
    19734: if (GET_PLAYER((PlayerTypes)iI).isHuman())
    19736: if (!(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19759: else
    19769: if (!(GET_PLAYER((PlayerTypes)iI).isHuman()) || !(abContacted[GET_PLAYER((PlayerTypes)iI).getTeam()]))
    19773: for (iJ = 0; iJ < MAX_CIV_TEAMS; iJ++)
    19775: if (GET_TEAM((TeamTypes)iJ).isAlive())
    19777: if (atWar(((TeamTypes)iJ), getTeam()))
    19780: if (GET_TEAM(getTeam()).AI_getWarPlan((TeamTypes)iJ) == WARPLAN_DOGPILE)
    19790: if (iMinAtWarCounter < 10)
    19797: if (iMinAtWarCounter < 4)
    19803: if (GC.getGameINLINE().getSorenRandNum(iDeclareWarTradeRand, "AI Diplo Declare War Trade") == 0)
    19808: for (iJ = 0; iJ < MAX_CIV_TEAMS; iJ++)
    19810: if (GET_TEAM((TeamTypes)iJ).isAlive())
    19812: if (atWar(((TeamTypes)iJ), getTeam()) && !atWar(((TeamTypes)iJ), GET_PLAYER((PlayerTypes)iI).getTeam()))
    19814: if (GET_TEAM((TeamTypes)iJ).getAtWarCount(true) < std::max(2, (GC.getGameINLINE().countCivTeamsAlive() / 2)))
    19819: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true) && (!isAICunning(32) || GET_TEAM(GET_PLAYER((PlayerTypes)iI).getTeam()).AI_isNearTarget((TeamTypes)iJ)))
    19827: if (iValue > iBestValue)
    19838: if (eBestTeam != NO_TEAM)
    19843: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    19847: if (canTradeItem(((PlayerTypes)iI), item, true))
    19853: if (iValue > iBestValue)
    19862: if (eBestGiveTech != NO_TECH)
    19866: else
    19874: if ((iTheirValue < iOurValue) && (eBestGiveTech != NO_TECH))
    19876: for (iJ = 0; iJ < GC.getNumTechInfos(); iJ++)
    19878: if (iJ != eBestGiveTech)
    19882: if (canTradeItem(((PlayerTypes)iI), item, true))
    19888: if (iValue > iBestValue2)
    19897: if (eBestGiveTech2 != NO_TECH)
    19906: if (iTheirValue > iOurValue)
    19910: if (iGold > 0)
    19914: if (GET_PLAYER((PlayerTypes)iI).canTradeItem(getID(), item, true))
    19921: else if (iOurValue > iTheirValue)
    19925: if (iGold > 0)
    19929: if (canTradeItem(((PlayerTypes)iI), item, true))
    19937: if (iTheirValue > (iOurValue * 3 / 4))
    19942: if (eBestGiveTech != NO_TECH)
    19948: if (eBestGiveTech2 != NO_TECH)
    19957: if (iGiveGold != 0)
    19963: if (iReceiveGold != 0)
    calls: CLinkList<TradeData>::CLinkList<struct TradeData>(); CyArgsList::CyArgsList(); CvPlayer::getID() const; CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CLinkList<TradeData>::~CLinkList<struct TradeData>(); CvPlayerAI::AI_goldTradeValuePercent() const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isHuman() const; CvPlayer::getTeam() const; CvGame::firstDeal(int*, bool); CvGame::nextDeal(int*, bool); CvGlobals::getGameINLINE(); CvDeal::isCancelable(PlayerTypes, CvWString*); CvDeal::getInitialGameTurn() const; CvGame::getGameTurn(); CvGlobals::getDefineINT(char const*) const; CvDeal::getFirstPlayer() const; CvDeal::getSecondPlayer() const; CvDeal::getFirstTrades() const; CvDeal::getSecondTrades() const; CvPlayerAI::AI_considerOffer(PlayerTypes, CLinkList<TradeData> const*, CLinkList<TradeData> const*, int) const; CLinkList<TradeData>::next(CLLNode<TradeData>*) const; CLinkList<TradeData>::head() const; CvPlayer::getTradeDenial(PlayerTypes, TradeData) const; isAIDiplomacy(int); isAICunning(int); CvDeal::nextFirstTradesNode(CLLNode<TradeData>*) const; CvDeal::headFirstTradesNode() const; CvPlayerAI::AI_getAttitude(PlayerTypes, bool) const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvTeam::isAtWar(TeamTypes) const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotXY(int, int, int, int); CvPlot::isVisible(TeamTypes, bool) const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getTeam() const; CvUnit::getDomainType() const; CvUnit::canAttack() const; CvUnit::currCombatStr(CvPlot const*, CvUnit const*, CombatDetails*) const; CvCity::plot() const; CvPlayerAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool) const; AIStrategicDefensePolicy::shouldCancelOpenBordersForStaging(int, int, bool, bool, bool); CvPlayer::canContact(PlayerTypes) const; CvPlayerAI::AI_isWillingToTalk(PlayerTypes) const; CLinkList<TradeData>::clear(); CLinkList<TradeData>::insertAtEnd(TradeData const&); CvDeal::nextSecondTradesNode(CLLNode<TradeData>*) const; CvDeal::headSecondTradesNode() const; CvDiploParameters::CvDiploParameters(PlayerTypes); operator new(unsigned int); CvDeal::isVassalDeal() const; CvDiploParameters::setDiploComment(DiploCommentTypes, std::vector<FVariable, std::allocator<FVariable>> const*); CvGlobals::getInfoTypeForString(char const*, bool) const; CvDiploParameters::setAIContact(bool); CvPlayerAI::AI_beginDiplomacy(CvDiploParameters*, PlayerTypes); CvDiploParameters::setOurOfferList(CLinkList<TradeData> const&); CvDiploParameters::setTheirOfferList(CLinkList<TradeData> const&); CvDeal::kill(bool); CvGlobals::getNumBonusInfos(); CvPlayer::getNumTradeableBonuses(BonusTypes) const; CvPlayerAI::AI_bonusTradeVal(BonusTypes, PlayerTypes, int) const; CvPlayerAI::AI_bonusVal(BonusTypes, int) const; setTradeItem(TradeData*, TradeableItems, int); CvPlayer::canTradeItem(PlayerTypes, TradeData, bool) const; CvGame::getSorenRandNum(int, char const*); CvGame::implementDeal(PlayerTypes, PlayerTypes, CLinkList<TradeData>*, CLinkList<TradeData>*, bool); CvPlayer::getTechScore() const; CvGlobals::getNumTechInfos(); CvTeam::isHuman() const; CvPlayer::getNumAvailableBonuses(BonusTypes) const; CvPopupInfo::CvPopupInfo(ButtonPopupTypes, int, int, int, int, bool, bool); CvDLLInterfaceIFaceBase::addPopup(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvCity::getPreviousOwner() const; CvCity::getGameTurnAcquired() const; plotCity(int, int, int); CvPlot::getOwnerINLINE() const; CvCity::getID() const; CvTeam::getLeaderID() const; CvPlayerAI::AI_getContactTimer(PlayerTypes, ContactTypes) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getContactRand(int) const; CvPlayer::getPersonalityType() const; CvLeaderHeadInfo::getContactDelay(int) const; CvPlayerAI::AI_changeContactTimer(PlayerTypes, ContactTypes, int); CvTeam::isAlive() const; atWar(TeamTypes, TeamTypes); CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const; CvPlayer::getStateReligion() const; CvPlayer::canConvert(ReligionTypes) const; CvLeaderHeadInfo::getFavoriteCivic() const; CvPlayer::isCivic(CivicTypes) const; CvPlayer::canDoCivics(CivicTypes) const; CvPlayer::canRevolution(CivicTypes*) const; CvDiploParameters::setDiploComment(DiploCommentTypes, CvWString, CvWString, CvWString); CvGlobals::getCivicInfo(CivicTypes); CvInfoBase::getTextKeyWide() const; CvWString::CvWString(char const*); CvWString::CvWString(unsigned short const*); CvPlayerAI::AI_getMemoryCount(PlayerTypes, MemoryTypes) const; CvTeam::isHasMet(TeamTypes) const; CvTeam::canDeclareWar(TeamTypes) const; CvPlayer::getCivilizationAdjectiveKey() const; CvDiploParameters::setData(int); CvTeamAI::AI_getWorstEnemy() const; CvPlayer::canStopTradingWithTeam(TeamTypes, bool) const; CvTeam::getAssets() const; CvLeaderHeadInfo::getNoGiveHelpAttitudeThreshold() const; CvTeam::getBestKnownTechScorePercent() const; CvPlayerAI::AI_techOfferValue(TechTypes, TeamTypes) const; CvTeamAI::AI_isChosenWar(TeamTypes) const; CvTeam::getPower(bool) const; CvTeam::getDefensivePower() const; CvLeaderHeadInfo::getDemandTributeAttitudeThreshold() const; CvPlayer::getGold() const; CvPlayerAI::AI_goldTarget() const; CvTeamAI::AI_mapTradeVal(TeamTypes) const; CvGame::countKnownTechNumTeams(TechTypes); CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvTeamAI::AI_techTradeVal(TechTypes, TeamTypes) const; AIDiplomacyPolicy::goldForValueGap(int, int, bool); CvPlayerAI::AI_maxGoldTrade(PlayerTypes) const; AIDiplomacyPolicy::saturatingAdd(int, int); AIDiplomacyPolicy::valueFromGold(int, int); CvGame::getTeamRank(TeamTypes) const; CvPlayerAI::AI_corporationBonusVal(BonusTypes) const; isAIEconomy(int); AIDiplomacyPolicy::maxAffordableGoldPerTurn(int, int, int, int, int, int, int, bool); CvPlayerAI::AI_maxGoldPerTurnTrade(PlayerTypes) const; CvPlayer::calculateGoldRate() const; CvPlayerAI::AI_goldPerTurnCostVal(int) const; CvPlayerAI::AI_goldPerTurnTradeVal(int) const; CvLeaderHeadInfo::getDeclareWarTradeRand() const; CvTeamAI::AI_getAtWarCounter(TeamTypes) const; CvTeamAI::AI_getWarPlan(TeamTypes) const; CvGame::countCivTeamsAlive() const; CvTeam::getAtWarCount(bool, bool) const; CvTeamAI::AI_isNearTarget(TeamTypes) const; CvTeamAI::AI_getAttitudeWeight(TeamTypes); CvTeam::getResearchLeft(TechTypes) const; CvTeamAI::AI_declareWarTradeVal(TeamTypes, TeamTypes) const; operator delete(void*); CvWString::~CvWString()

## CvPlayerAI::AI_goldTradeValuePercent() const [7985] CvPlayerAI.cpp:23667-23675 (depth 0)
    23669: if (AI_isFinancialTrouble())
    23673: return 100 * iValue;
    calls: CvPlayerAI::AI_isFinancialTrouble() const

## CvTeamAI::AI_endWarVal(TeamTypes) const [9595] CvTeamAI.cpp:1384-1554 (depth 0)
    1410: if (!isHuman() && iOurPower > AIDiplomacyPolicy::scaleByRatio64(120, iTheirPower, 100))
    1415: for (int iI = 0; iI < MAX_PLAYERS; iI++)
    1417: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    1419: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    1421: if (GET_PLAYER((PlayerTypes)iI).AI_isDoStrategy(AI_STRATEGY_DAGGER))
    1426: if (GET_PLAYER((PlayerTypes)iI).AI_isFinancialTrouble())
    1435: if (bDagger)
    1443: if (iLandRatio > 120)
    1450: if (bAnyFinancialTrouble)
    1454: switch (eWarPlan)
    1456: case WARPLAN_TOTAL:
    1458: if (bDagger || AI_maxWarRand() < 100)
    1462: break;
    1464: case WARPLAN_LIMITED:
    1466: if (AI_limitedWarRand() < 100)
    1470: break;
    1472: case WARPLAN_DOGPILE:
    1474: if (AI_dogpileWarRand() < 100)
    1478: break;
    1489: if( AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_CULTURE4) )
    1493: else if( AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_CULTURE3) || AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_SPACE4) )
    1499: if ((!(isHuman()) && (eWarPlan == WARPLAN_TOTAL)) || (!(GET_TEAM(eTeam).isHuman()) && (GET_TEAM(eTeam).AI_getWarPlan(getID()) == WARPLAN_TOTAL)))
    1504: else if ((!(isHuman()) && (eWarPlan == WARPLAN_DOGPILE) && (GET_TEAM(eTeam).getAtWarCount(true) > 1)) || (!(GET_TEAM(eTeam).isHuman()) && (GET_TEAM(eTeam).AI_getWarPlan(getID()) == WARPLAN_DOGPILE) && (getAtWarCount(true) > 1)))
    1513: for( int iPlayer = 0; iPlayer < MAX_CIV_PLAYERS; iPlayer++ )
    1515: if( GET_PLAYER((PlayerTypes)iPlayer).getTeam() == getID() )
    1523: for(pLoopArea = GC.getMapINLINE().firstArea(&iLoop); pLoopArea != NULL; pLoopArea = GC.getMapINLINE().nextArea(&iLoop))
    1530: if( GC.getGameINLINE().isOption(GAMEOPTION_AGGRESSIVE_AI) )
    1535: else
    1546: if (isHuman())
    1548: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    1550: else
    1552: return iValue;
    calls: CvTeam::getNumCities() const; CvTeamAI::getTeam(TeamTypes); CvTeam::getTotalPopulation(bool) const; CvTeam::getID() const; CvTeamAI::AI_getWarSuccess(TeamTypes) const; CvTeam::getPower(bool) const; CvTeam::getDefensivePower() const; AIDiplomacyPolicy::scaleByRatio(int, int, int); CvTeamAI::AI_getWarPlan(TeamTypes) const; AIDiplomacyPolicy::scaleByRatio64(__int64, __int64, __int64); CvTeam::isHuman() const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvPlayerAI::AI_isDoStrategy(int) const; CvPlayerAI::AI_isFinancialTrouble() const; CvTeam::getTotalLand(bool) const; CvTeamAI::AI_maxWarRand() const; CvTeamAI::AI_limitedWarRand() const; CvTeamAI::AI_dogpileWarRand() const; CvTeamAI::AI_isAnyMemberDoVictoryStrategy(int) const; CvTeam::getAtWarCount(bool, bool) const; CvPlayerAI::AI_enemyTargetMissions(TeamTypes, CvSelectionGroup*) const; CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::firstArea(int*, bool); CvMap::nextArea(int*, bool); CvTeam::countEnemyDangerByArea(CvArea*, TeamTypes) const; CvGame::getCurrentEra() const; CvGlobals::getGameINLINE(); CvGame::isOption(GameOptionTypes) const; range(int, int, int); CvGlobals::getDefineINT(char const*) const

## CvTeamAI::AI_techTradeVal(TechTypes, TeamTypes) const [9599] CvTeamAI.cpp:1698-1754 (depth 0)
    1710: if (isAIDiplomacy(AI_DIPLOMACY_TECH_COST) && getLeaderID() != NO_PLAYER)
    1720: for (iI = 0; iI < MAX_CIV_TEAMS; iI++)
    1722: if (GET_TEAM((TeamTypes)iI).isAlive())
    1724: if (iI != getID())
    1726: if (isHasMet((TeamTypes)iI))
    1728: if (GET_TEAM((TeamTypes)iI).isHasTech(eTech))
    1746: if (isHuman())
    1748: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    1750: else
    1752: return iValue;
    calls: CvTeam::getResearchCost(TechTypes) const; CvTeam::getResearchProgress(TechTypes) const; isAIDiplomacy(int); CvTeam::getLeaderID() const; CvPlayer::calculateResearchModifier(TechTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvTeam::getID() const; CvTeam::isHasMet(TeamTypes) const; CvTeam::isHasTech(TechTypes) const; CvGlobals::getTechInfo(TechTypes); CvGlobals::getInstance(); CvTechInfo::getAITradeModifier() const; CvGlobals::getDefineINT(char const*) const; CvTeam::isHuman() const

## CvTeamAI::AI_mapTradeVal(TeamTypes) const [9602] CvTeamAI.cpp:1960-2003 (depth 0)
    1969: for (iI = 0; iI < GC.getMapINLINE().numPlotsINLINE(); iI++)
    1973: if (!(pLoopPlot->isRevealed(getID(), false)) && pLoopPlot->isRevealed(eTeam, false))
    1975: if (pLoopPlot->isWater())
    1979: else
    1988: if (GET_TEAM(eTeam).isVassal(getID()))
    1995: if (isHuman())
    1997: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    1999: else
    2001: return iValue;
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::numPlotsINLINE() const; CvMap::plotByIndexINLINE(int) const; CvPlot::isRevealed(TeamTypes, bool) const; CvTeam::getID() const; CvPlot::isWater() const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getDefineINT(char const*) const; CvTeam::isHuman() const

## CvTeamAI::AI_makePeaceTradeVal(TeamTypes, TeamTypes) const [9623] CvTeamAI.cpp:3077-3133 (depth 0)
    3091: switch ((GET_TEAM(eTeam).AI_getAttitude(ePeaceTeam) + GET_TEAM(ePeaceTeam).AI_getAttitude(eTeam)) / 2)
    3093: case ATTITUDE_FURIOUS:
    3095: break;
    3097: case ATTITUDE_ANNOYED:
    3099: break;
    3101: case ATTITUDE_CAUTIOUS:
    3103: break;
    3105: case ATTITUDE_PLEASED:
    3107: break;
    3109: case ATTITUDE_FRIENDLY:
    3110: break;
    3112: default:
    3114: break;
    3125: if (isHuman())
    3127: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    3129: else
    3131: return iValue;
    calls: CvGame::getGameTurn(); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeam::getNumCities() const; CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvTeamAI::AI_getAtWarCounter(TeamTypes) const; CvGlobals::getDefineINT(char const*) const; CvTeam::isHuman() const

## CvTeamAI::AI_makePeaceTrade(TeamTypes, TeamTypes) const [9624] CvTeamAI.cpp:3137-3175 (depth 0)
    3143: if (GET_TEAM(ePeaceTeam).isHuman())
    3145: return DENIAL_CONTACT_THEM;
    3148: if (GET_TEAM(ePeaceTeam).isAVassal())
    3150: return DENIAL_VASSAL;
    3153: if (isHuman())
    3155: return NO_DENIAL;
    3158: if (!canChangeWarPeace(ePeaceTeam))
    3160: return DENIAL_VASSAL;
    3163: if (AI_endWarVal(ePeaceTeam) > (GET_TEAM(ePeaceTeam).AI_endWarVal(getID()) * 2))
    3165: return DENIAL_CONTACT_THEM;
    3169: if (iLandRatio > 250)
    3171: return DENIAL_VICTORY;
    3174: return NO_DENIAL;
    calls: CvTeam::isHuman() const; CvTeamAI::getTeam(TeamTypes); CvTeam::isAVassal() const; CvTeam::canChangeWarPeace(TeamTypes, bool) const; CvTeam::getID() const; CvTeamAI::AI_endWarVal(TeamTypes) const; CvTeam::getTotalLand(bool) const

## CvTeamAI::AI_declareWarTradeVal(TeamTypes, TeamTypes) const [9625] CvTeamAI.cpp:3179-3311 (depth 0)
    3196: switch (GET_TEAM(eTeam).AI_getAttitude(eWarTeam))
    3198: case ATTITUDE_FURIOUS:
    3199: break;
    3201: case ATTITUDE_ANNOYED:
    3203: break;
    3205: case ATTITUDE_CAUTIOUS:
    3207: break;
    3209: case ATTITUDE_PLEASED:
    3211: break;
    3213: case ATTITUDE_FRIENDLY:
    3215: break;
    3217: default:
    3219: break;
    3230: 50 + (((long long)100 * iWarTeamPower) / ((iPowerSum > 0) ? iPowerSum : (long long)1)), 100);
    3232: if (!(GET_TEAM(eTeam).AI_isAllyLandTarget(eWarTeam)))
    3237: if (!isAtWar(eWarTeam))
    3241: else
    3250: if (isAtWar(eWarTeam))
    3252: switch (GET_TEAM(eTeam).AI_getAttitude(getID()))
    3254: case ATTITUDE_FURIOUS:
    3255: case ATTITUDE_ANNOYED:
    3256: case ATTITUDE_CAUTIOUS:
    3258: break;
    3260: case ATTITUDE_PLEASED:
    3262: break;
    3264: case ATTITUDE_FRIENDLY:
    3266: break;
    3268: default:
    3270: break;
    3278: if (GET_TEAM(eWarTeam).getAtWarCount(false) == 0)
    3282: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    3284: if (GET_TEAM((TeamTypes)iI).isAlive())
    3286: if (iI != getID() && iI != eWarTeam && iI != eTeam)
    3288: if (GET_TEAM(eWarTeam).isDefensivePact((TeamTypes)iI))
    3303: if (isHuman())
    3305: return std::max(iValue, GC.getDefineINT("DIPLOMACY_VALUE_REMAINDER"));
    3307: else
    3309: return iValue;
    calls: CvTeam::getNumCities() const; CvTeamAI::getTeam(TeamTypes); CvTeam::getTotalPopulation(bool) const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvTeam::getPower(bool) const; AIDiplomacyPolicy::scaleByRatio64(__int64, __int64, __int64); CvTeamAI::AI_isAllyLandTarget(TeamTypes) const; CvTeam::isAtWar(TeamTypes) const; CvTeamAI::AI_getWarSuccess(TeamTypes) const; CvTeam::getID() const; CvTeam::getAtWarCount(bool, bool) const; CvTeam::getNumNukeUnits() const; CvTeam::isAlive() const; CvTeam::isDefensivePact(TeamTypes) const; CvGame::getGameTurn(); CvGame::getEstimateEndTurn() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGlobals::getDefineINT(char const*) const; CvTeam::isHuman() const

## CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const [9627] CvTeamAI.cpp:3315-3452 (depth 0)
    3328: if (GET_TEAM(eWarTeam).isVassal(eTeam) || GET_TEAM(eWarTeam).isDefensivePact(eTeam))
    3330: return DENIAL_JOKING;
    3333: if (isHuman())
    3335: return NO_DENIAL;
    3338: if (!canDeclareWar(eWarTeam))
    3340: return DENIAL_VASSAL;
    3355: if( getAtWarCount(true) > 0 )
    3357: return DENIAL_TOO_MANY_WARS;
    3363: if (bConsiderPower && isAICunning(32))
    3370: const int iAllyReach = atWar(eWarTeam, eTeam) ? GET_TEAM(eTeam).AI_getReachablePower(eWarTeam) : 0;
    3371: if (!AI_isNearTarget(eWarTeam) && 2 * iOurReach < iDefence)
    3373: return DENIAL_NO_GAIN;
    3375: if (iDefence > iOurReach + iAllyReach)
    3377: return AI_isAllyLandTarget(eWarTeam) ? DENIAL_POWER_THEM : DENIAL_NO_GAIN;
    3380: else if (bConsiderPower)
    3384: if ((GET_TEAM(eWarTeam).getDefensivePower() / ((bLandTarget) ? 2 : 1)) > (getPower(true) + ((atWar(eWarTeam, eTeam)) ? GET_TEAM(eTeam).getPower(true) : 0)))
    3387: if (bLandTarget)
    3389: return DENIAL_POWER_THEM;
    3391: else
    3393: return DENIAL_NO_GAIN;
    3400: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3402: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3404: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3406: if (eAttitude <= GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getDeclareWarRefuseAttitudeThreshold())
    3408: return DENIAL_ATTITUDE;
    3416: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3418: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3420: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3422: if (eAttitudeThem > GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getDeclareWarThemRefuseAttitudeThreshold())
    3424: return DENIAL_ATTITUDE_THEM;
    3430: if (!atWar(eWarTeam, eTeam))
    3432: if (GET_TEAM(eWarTeam).getNumNukeUnits() > 0)
    3434: return DENIAL_JOKING;
    3443: if (getAnyWarPlanCount(true) > 0)
    3445: return DENIAL_TOO_MANY_WARS;
    3451: return NO_DENIAL;
    calls: CvTeam::isDefensivePact(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvTeam::isHuman() const; CvTeam::canDeclareWar(TeamTypes) const; CvTeam::getAtWarCount(bool, bool) const; isAICunning(int); CvTeamAI::AI_getReachableDefence() const; CvTeamAI::AI_getReachablePower(TeamTypes) const; atWar(TeamTypes, TeamTypes); CvTeamAI::AI_isNearTarget(TeamTypes) const; CvTeamAI::AI_isAllyLandTarget(TeamTypes) const; CvTeam::getDefensivePower() const; CvTeam::getPower(bool) const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::getID() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getDeclareWarRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const; CvLeaderHeadInfo::getDeclareWarThemRefuseAttitudeThreshold() const; CvTeam::getNumNukeUnits() const; CvTeam::getAnyWarPlanCount(bool) const

## CvTeamAI::AI_openBordersTradeVal(TeamTypes) const [9629] CvTeamAI.cpp:3456-3458 (depth 0)
    3457: return (getNumCities() + GET_TEAM(eTeam).getNumCities());
    calls: CvTeam::getNumCities() const; CvTeamAI::getTeam(TeamTypes)

## CvTeamAI::AI_defensivePactTradeVal(TeamTypes) const [9632] CvTeamAI.cpp:3516-3518 (depth 0)
    3517: return ((getNumCities() + GET_TEAM(eTeam).getNumCities()) * 3);
    calls: CvTeam::getNumCities() const; CvTeamAI::getTeam(TeamTypes)

## CvTeamAI::AI_defensivePactTrade(TeamTypes) const [9633] CvTeamAI.cpp:3522-3562 (depth 0)
    3530: if (isHuman())
    3532: return NO_DENIAL;
    3535: if (GC.getGameINLINE().countCivTeamsAlive() == 2)
    3537: return DENIAL_NO_GAIN;
    3540: if (AI_getWorstEnemy() == eTeam)
    3542: return DENIAL_WORST_ENEMY;
    3547: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3549: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3551: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3553: if (eAttitude <= GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getDefensivePactRefuseAttitudeThreshold())
    3555: return DENIAL_ATTITUDE;
    3561: return NO_DENIAL;
    calls: CvTeam::isHuman() const; CvGame::countCivTeamsAlive() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeamAI::AI_getWorstEnemy() const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::getID() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getDefensivePactRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const

## CvTeamAI::AI_permanentAllianceTrade(TeamTypes) const [9634] CvTeamAI.cpp:3566-3618 (depth 0)
    3574: if (isHuman())
    3576: return NO_DENIAL;
    3579: if (AI_getWorstEnemy() == eTeam)
    3581: return DENIAL_WORST_ENEMY;
    3584: if ((getPower(true) + GET_TEAM(eTeam).getPower(true)) > (GC.getGameINLINE().countTotalCivPower() / 2))
    3586: if (getPower(true) > GET_TEAM(eTeam).getPower(true))
    3588: return DENIAL_POWER_US;
    3590: else
    3592: return DENIAL_POWER_YOU;
    3596: if ((AI_getDefensivePactCounter(eTeam) + AI_getShareWarCounter(eTeam)) < 40)
    3598: return DENIAL_NOT_ALLIED;
    3603: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3605: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3607: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3609: if (eAttitude <= GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getPermanentAllianceRefuseAttitudeThreshold())
    3611: return DENIAL_ATTITUDE;
    3617: return NO_DENIAL;
    calls: CvTeam::isHuman() const; CvTeamAI::AI_getWorstEnemy() const; CvGame::countTotalCivPower(); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeam::getPower(bool) const; CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_getDefensivePactCounter(TeamTypes) const; CvTeamAI::AI_getShareWarCounter(TeamTypes) const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::getID() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getPermanentAllianceRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const
