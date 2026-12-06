# Query: How does the AI learn of deals between other players, and does it read other teams' power without any espionage test?

From CvDeal::addTrades(CLinkList<TradeData>*, CLinkList<TradeData>*, bool), CvDeal::doTurn(), CvTeamAI::AI_getEnemyPowerPercent(bool) const, CvTeamAI::AI_getEnemyPeacetimeTradeValue(TeamTypes) const, CvTeamAI::AI_getReachableDefence() const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 5 functions.

Not expanded (calls below depth 0): CvDeal::addTrades(CLinkList<TradeData>*, CLinkList<TradeData>*, bool) [1912] (5006 below); CvDeal::doTurn() [1927] (1448 below); CvTeamAI::AI_getEnemyPowerPercent(bool) const [9614] (79 below); CvTeamAI::AI_getReachableDefence() const [9678] (28 below)

## CvDeal::addTrades(CLinkList<TradeData>*, CLinkList<TradeData>*, bool) [1912] CvDeal.cpp:119-294 (depth 0)
    126: if (isVassalTrade(pFirstList) && isVassalTrade(pSecondList))
    128: return;
    131: if (pFirstList != NULL)
    133: for (pNode = pFirstList->head(); pNode; pNode = pFirstList->next(pNode))
    135: if (bCheckAllowed)
    137: if (!(GET_PLAYER(getFirstPlayer()).canTradeItem(getSecondPlayer(), pNode->m_data)))
    139: return;
    145: if (pSecondList != NULL)
    147: for (pNode = pSecondList->head(); pNode; pNode = pSecondList->next(pNode))
    149: if (bCheckAllowed && !(GET_PLAYER(getSecondPlayer()).canTradeItem(getFirstPlayer(), pNode->m_data)))
    151: return;
    159: if (atWar(eFirstTeam, eSecondTeam))
    162: if (isVassalTrade(pSecondList))
    164: for (int iI = 0; iI < MAX_TEAMS; iI++)
    168: if ((eLoopTeam != eFirstTeam) && (eLoopTeam != eSecondTeam))
    170: if (kLoopTeam.isAlive() && kLoopTeam.isVassal(eSecondTeam))
    180: if (isVassalTrade(pFirstList))
    182: for (int iI = 0; iI < MAX_TEAMS; iI++)
    186: if ((eLoopTeam != eFirstTeam) && (eLoopTeam != eSecondTeam))
    188: if (kLoopTeam.isAlive() && kLoopTeam.isVassal(eFirstTeam))
    200: else
    202: if (!isPeaceDealBetweenOthers(pFirstList, pSecondList))
    204: if ((pSecondList != NULL) && (pSecondList->getLength() > 0))
    208: if ((pFirstList != NULL) && (pFirstList->getLength() > 0))
    212: else
    217: if ((pFirstList != NULL) && (pFirstList->getLength() > 0))
    221: if ((pSecondList != NULL) && (pSecondList->getLength() > 0))
    225: else
    233: if (pFirstList != NULL)
    235: for (pNode = pFirstList->head(); pNode; pNode = pFirstList->next(pNode))
    239: if (bSave)
    246: if (pSecondList != NULL)
    248: for (pNode = pSecondList->head(); pNode; pNode = pSecondList->next(pNode))
    252: if (bSave)
    261: if (pFirstList != NULL)
    263: for (pNode = pFirstList->head(); pNode; pNode = pFirstList->next(pNode))
    265: if (pNode->m_data.m_eItemType == TRADE_PERMANENT_ALLIANCE)
    272: if (pSecondList != NULL)
    274: for (pNode = pSecondList->head(); pNode; pNode = pSecondList->next(pNode))
    276: if (pNode->m_data.m_eItemType == TRADE_PERMANENT_ALLIANCE)
    283: if (bAlliance)
    285: if (eFirstTeam < eSecondTeam)
    289: else if (eSecondTeam < eFirstTeam)
    calls: CvDeal::getFirstPlayer() const; CvDeal::getSecondPlayer() const; warLogDeal(PlayerTypes, PlayerTypes, CLinkList<TradeData>*, CLinkList<TradeData>*); CvDeal::isVassalTrade(CLinkList<TradeData> const*); CLinkList<TradeData>::next(CLLNode<TradeData>*) const; CLinkList<TradeData>::head() const; CvPlayer::canTradeItem(PlayerTypes, TradeData, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; atWar(TeamTypes, TeamTypes); CvTeamAI::getTeam(TeamTypes); CvTeam::isAlive() const; CvTeam::isVassal(TeamTypes) const; CvTeam::freeVassal(TeamTypes) const; CvGlobals::getWAR_SUCCESS_CITY_CAPTURING(); CvGlobals::getInstance(); CvTeam::getNumCities() const; CvTeamAI::AI_getWarSuccess(TeamTypes) const; CvTeamAI::AI_setWarSuccess(TeamTypes, int); CvTeam::makePeace(TeamTypes, bool); CvDeal::isPeaceDealBetweenOthers(CLinkList<TradeData>*, CLinkList<TradeData>*) const; CLinkList<TradeData>::getLength() const; CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const; CvPlayerAI::AI_changePeacetimeTradeValue(PlayerTypes, int); CvPlayerAI::AI_changePeacetimeGrantValue(PlayerTypes, int); CvDeal::startTrade(TradeData, PlayerTypes, PlayerTypes); CvDeal::insertAtEndFirstTrades(TradeData); CvDeal::insertAtEndSecondTrades(TradeData); CvTeam::addTeam(TeamTypes)

## CvDeal::doTurn() [1927] CvDeal.cpp:298-331 (depth 0)
    301: if (!isPeaceDeal())
    303: if (getLengthSecondTrades() > 0)
    307: if (getLengthFirstTrades() > 0)
    311: else
    317: if (getLengthFirstTrades() > 0)
    321: if (getLengthSecondTrades() > 0)
    325: else
    calls: CvDeal::isPeaceDeal() const; CvDeal::getLengthSecondTrades() const; CvDeal::getFirstPlayer() const; CvDeal::getSecondPlayer() const; CvDeal::getSecondTrades() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayerAI::AI_dealVal(PlayerTypes, CLinkList<TradeData> const*, bool, int) const; CvPlayerAI::getPlayer(PlayerTypes); CvDeal::getLengthFirstTrades() const; CvPlayerAI::AI_changePeacetimeTradeValue(PlayerTypes, int); CvPlayerAI::AI_changePeacetimeGrantValue(PlayerTypes, int); CvDeal::getFirstTrades() const

## CvTeamAI::AI_getEnemyPowerPercent(bool) const [9614] CvTeamAI.cpp:2567-2599 (depth 0)
    2570: for( int iI = 0; iI < MAX_CIV_TEAMS; iI++ )
    2572: if( iI != getID() )
    2574: if( GET_TEAM((TeamTypes)iI).isAlive() && isHasMet((TeamTypes)iI) )
    2576: if( isAtWar((TeamTypes)iI) )
    2579: iTempPower /= (AI_hasCitiesInPrimaryArea((TeamTypes)iI) ? 2 : 3);
    2580: iTempPower /= (GET_TEAM((TeamTypes)iI).isMinorCiv() ? 3 : 1);
    2581: iTempPower /= std::max(1, (bConsiderOthers ? GET_TEAM((TeamTypes)iI).getAtWarCount(true,true) : 1));
    2584: else if( AI_isChosenWar((TeamTypes)iI) )
    2588: iTempPower /= (AI_hasCitiesInPrimaryArea((TeamTypes)iI) ? 2 : 3);
    2589: iTempPower /= 1 + (bConsiderOthers ? GET_TEAM((TeamTypes)iI).getAtWarCount(true,true) : 0);
    2596: const long long iDenom = std::max(1, (isAVassal() ? getCurrentMasterPower(true) : getPower(true)));
    2598: return (iPercent > MAX_INT) ? MAX_INT : ((iPercent < 0) ? 0 : (int)iPercent);
    calls: CvTeam::getID() const; CvTeam::isAlive() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvTeam::isAtWar(TeamTypes) const; CvTeam::getPower(bool) const; CvTeamAI::AI_hasCitiesInPrimaryArea(TeamTypes) const; CvTeam::isMinorCiv() const; CvTeam::getAtWarCount(bool, bool) const; CvTeamAI::AI_isChosenWar(TeamTypes) const; CvTeam::getDefensivePower() const; CvTeam::isAVassal() const; CvTeam::getCurrentMasterPower(bool) const

## CvTeamAI::AI_getEnemyPeacetimeTradeValue(TeamTypes) const [9663] CvTeamAI.cpp:3894-3898 (depth 0)
    3897: return m_aiEnemyPeacetimeTradeValue[eIndex];

## CvTeamAI::AI_getReachableDefence() const [9678] CvTeamAI.cpp:4118-4132 (depth 0)
    4120: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    4123: if (kLoopTeam.isAlive() && !kLoopTeam.isAVassal())
    4125: if (getID() == iI || isVassal((TeamTypes)iI) || isDefensivePact((TeamTypes)iI))
    4131: return iPower;
    calls: CvTeamAI::getTeam(TeamTypes); CvTeam::isAVassal() const; CvTeam::isAlive() const; CvTeam::getID() const; CvTeam::isDefensivePact(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; `anonymous namespace'::powerInTargetAreas(TeamTypes, TeamTypes)
