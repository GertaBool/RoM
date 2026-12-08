# Query: Which deals does the war log record: every deal, or only those involving the human?

From CvDeal::addTrades(CLinkList<TradeData>*, CLinkList<TradeData>*, bool); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvDeal::addTrades(CLinkList<TradeData>*, CLinkList<TradeData>*, bool) [1912] (5006 below)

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
