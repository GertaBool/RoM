# Query: What does an AI answer when asked to declare war on a third team, and what does each refusal reveal about its war plans?

From CvPlayer::getTradeDenial(PlayerTypes, TradeData) const, CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvPlayer::getTradeDenial(PlayerTypes, TradeData) const [7614] (1415 below); CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const [9627] (419 below)

## CvPlayer::getTradeDenial(PlayerTypes, TradeData) const [7614] CvPlayer.cpp:5727-5801 (depth 0)
    5730: switch (item.m_eItemType)
    5732: case TRADE_TECHNOLOGIES:
    5733: return GET_TEAM(getTeam()).AI_techTrade(((TechTypes)(item.m_iData)), GET_PLAYER(eWhoTo).getTeam());
    5734: break;
    5736: case TRADE_RESOURCES:
    5737: return AI_bonusTrade(((BonusTypes)(item.m_iData)), eWhoTo);
    5738: break;
    5740: case TRADE_CITIES:
    5742: if (pCity != NULL)
    5744: return AI_cityTrade(pCity, eWhoTo);
    5746: break;
    5748: case TRADE_GOLD:
    5749: case TRADE_GOLD_PER_TURN:
    5750: break;
    5752: case TRADE_MAPS:
    5753: return GET_TEAM(getTeam()).AI_mapTrade(GET_PLAYER(eWhoTo).getTeam());
    5754: break;
    5756: case TRADE_SURRENDER:
    5757: return GET_TEAM(getTeam()).AI_surrenderTrade(GET_PLAYER(eWhoTo).getTeam(), 140);
    5758: break;
    5760: case TRADE_VASSAL:
    5761: return GET_TEAM(getTeam()).AI_vassalTrade(GET_PLAYER(eWhoTo).getTeam());
    5762: break;
    5764: case TRADE_PEACE:
    5765: return GET_TEAM(getTeam()).AI_makePeaceTrade(((TeamTypes)(item.m_iData)), GET_PLAYER(eWhoTo).getTeam());
    5766: break;
    5768: case TRADE_WAR:
    5769: return GET_TEAM(getTeam()).AI_declareWarTrade(((TeamTypes)(item.m_iData)), GET_PLAYER(eWhoTo).getTeam());
    5770: break;
    5772: case TRADE_EMBARGO:
    5773: return AI_stopTradingTrade(((TeamTypes)(item.m_iData)), eWhoTo);
    5774: break;
    5776: case TRADE_CIVIC:
    5777: return AI_civicTrade(((CivicTypes)(item.m_iData)), eWhoTo);
    5778: break;
    5780: case TRADE_RELIGION:
    5781: return AI_religionTrade(((ReligionTypes)(item.m_iData)), eWhoTo);
    5782: break;
    5784: case TRADE_OPEN_BORDERS:
    5785: return GET_TEAM(getTeam()).AI_openBordersTrade(GET_PLAYER(eWhoTo).getTeam());
    5786: break;
    5788: case TRADE_DEFENSIVE_PACT:
    5789: return GET_TEAM(getTeam()).AI_defensivePactTrade(GET_PLAYER(eWhoTo).getTeam());
    5790: break;
    5792: case TRADE_PERMANENT_ALLIANCE:
    5793: return GET_TEAM(getTeam()).AI_permanentAllianceTrade(GET_PLAYER(eWhoTo).getTeam());
    5794: break;
    5796: case TRADE_PEACE_TREATY:
    5797: break;
    5800: return NO_DENIAL;
    calls: CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::AI_techTrade(TechTypes, TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::AI_bonusTrade(…); CvPlayer::getCity(int) const; CvPlayer::AI_cityTrade(…); CvTeamAI::AI_mapTrade(TeamTypes) const; CvTeamAI::AI_surrenderTrade(TeamTypes, int) const; CvTeamAI::AI_vassalTrade(TeamTypes) const; CvTeamAI::AI_makePeaceTrade(TeamTypes, TeamTypes) const; CvTeamAI::AI_declareWarTrade(TeamTypes, TeamTypes, bool) const; CvPlayer::AI_stopTradingTrade(…); CvPlayer::AI_civicTrade(…); CvPlayer::AI_religionTrade(…); CvTeamAI::AI_openBordersTrade(TeamTypes) const; CvTeamAI::AI_defensivePactTrade(TeamTypes) const; CvTeamAI::AI_permanentAllianceTrade(TeamTypes) const; CvPlayerAI::AI_bonusTrade(BonusTypes, PlayerTypes) const; CvPlayerAI::AI_cityTrade(CvCity*, PlayerTypes) const; CvPlayerAI::AI_stopTradingTrade(TeamTypes, PlayerTypes) const; CvPlayerAI::AI_civicTrade(CivicTypes, PlayerTypes) const; CvPlayerAI::AI_religionTrade(ReligionTypes, PlayerTypes) const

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
