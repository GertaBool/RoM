# Query: when two players' networks can trade, and what stopping trade cancels

From CvPlayer::canTradeNetworkWith(PlayerTypes) const, CvPlayer::stopTradingWithTeam(TeamTypes), CvPlayer::canStopTradingWithTeam(TeamTypes, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvPlayer::canTradeNetworkWith(PlayerTypes) const [7615] (46 below); CvPlayer::stopTradingWithTeam(TeamTypes) [7622] (5006 below); CvPlayer::canStopTradingWithTeam(TeamTypes, bool) const [7621] (77 below)

## CvPlayer::canTradeNetworkWith(PlayerTypes) const [7615] CvPlayer.cpp:5805-5819 (depth 0)
    5810: if (pOurCapitalCity != NULL)
    5812: if (pOurCapitalCity->isConnectedToCapital(ePlayer))
    5814: return true;
    5818: return false;
    calls: CvPlayer::getCapitalCity() const; CvCity::isConnectedToCapital(PlayerTypes) const

## CvPlayer::stopTradingWithTeam(TeamTypes) [7622] CvPlayer.cpp:5961-5991 (depth 0)
    5968: for(pLoopDeal = GC.getGameINLINE().firstDeal(&iLoop); pLoopDeal != NULL; pLoopDeal = GC.getGameINLINE().nextDeal(&iLoop))
    5970: if (pLoopDeal->isCancelable(getID()) && !(pLoopDeal->isPeaceDeal()))
    5972: if (((pLoopDeal->getFirstPlayer() == getID()) && (GET_PLAYER(pLoopDeal->getSecondPlayer()).getTeam() == eTeam)) || ((pLoopDeal->getSecondPlayer() == getID()) && (GET_PLAYER(pLoopDeal->getFirstPlayer()).getTeam() == eTeam)))
    5980: for (iI = 0; iI < MAX_PLAYERS; iI++)
    5982: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    5984: if (GET_PLAYER((PlayerTypes)iI).getTeam() == eTeam)
    calls: CvGame::firstDeal(int*, bool); CvGame::nextDeal(int*, bool); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvDeal::isCancelable(PlayerTypes, CvWString*); CvDeal::isPeaceDeal() const; CvPlayer::getID() const; CvDeal::getFirstPlayer() const; CvDeal::getSecondPlayer() const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvDeal::kill(bool); CvPlayer::isAlive() const; CvPlayerAI::AI_changeMemoryCount(PlayerTypes, MemoryTypes, int)

## CvPlayer::canStopTradingWithTeam(TeamTypes, bool) const [7621] CvPlayer.cpp:5935-5957 (depth 0)
    5936: if (eTeam == getTeam())
    5938: return false;
    5941: if (GET_TEAM(getTeam()).isVassal(eTeam))
    5943: return false;
    5946: if (!isTradingWithTeam(eTeam, false))
    5948: if (bContinueNotTrading && !isTradingWithTeam(eTeam, true))
    5950: return true;
    5953: return false;
    5956: return true;
    calls: CvPlayer::getTeam() const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::isTradingWithTeam(TeamTypes, bool) const
