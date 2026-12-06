# Query: Which sources make up the AI's attitude toward another player

From CvPlayerAI::AI_getAttitudeVal(PlayerTypes, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_getAttitudeVal(PlayerTypes, bool) const [8108] (384 below)

## CvPlayerAI::AI_getAttitudeVal(PlayerTypes, bool) const [8108] CvPlayerAI.cpp:7514-7645 (depth 0)
    7523: if (bForced)
    7525: if (getTeam() == GET_PLAYER(ePlayer).getTeam() || (GET_TEAM(getTeam()).isVassal(GET_PLAYER(ePlayer).getTeam()) && !GET_TEAM(getTeam()).isCapitulated()))
    7527: return 100;
    7530: if (isBarbarian() || GET_PLAYER(ePlayer).isBarbarian())
    7532: return -100;
    7543: if (m_aiAttitudeCache[ePlayer] != MAX_INT)
    7545: return m_aiAttitudeCache[ePlayer];
    7563: if (!(GET_PLAYER(ePlayer).isHuman()))
    7573: if (iRankDifference > 0)
    7577: else
    7582: if ((GC.getGameINLINE().getPlayerRank(getID()) >= (GC.getGameINLINE().countCivPlayersEverAlive() / 2)) && (GC.getGameINLINE().getPlayerRank(ePlayer) >= (GC.getGameINLINE().countCivPlayersEverAlive() / 2)))
    7588: if (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).AI_getWarSuccess(getTeam()) > GET_TEAM(getTeam()).AI_getWarSuccess(GET_PLAYER(ePlayer).getTeam()))
    7608: for (iI = 0; iI < NUM_MEMORY_TYPES; iI++)
    7621: if( GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isRebelAgainst(getTeam()) )
    7625: else if( GET_TEAM(getTeam()).isRebelAgainst(GET_PLAYER(ePlayer).getTeam()) )
    7644: return range(iAttitude, -100, 100);
    calls: CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::isVassal(TeamTypes) const; CvTeam::isCapitulated() const; CvTeamAI::getTeam(TeamTypes); CvPlayer::isBarbarian() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getBaseAttitude() const; CvPlayer::getPersonalityType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAttitudeChange() const; CvPlayer::getHandicapType() const; CvPlayer::isHuman() const; CvPlayerAI::AI_getPeaceWeight() const; CvLeaderHeadInfo::getWarmongerRespect() const; CvTeam::getNumMembers() const; CvGame::getPlayerRank(PlayerTypes) const; CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvGame::countCivPlayersEverAlive() const; CvLeaderHeadInfo::getWorseRankDifferenceAttitudeChange() const; CvLeaderHeadInfo::getBetterRankDifferenceAttitudeChange() const; CvTeamAI::AI_getWarSuccess(TeamTypes) const; CvLeaderHeadInfo::getLostWarAttitudeChange() const; CvPlayerAI::AI_getCloseBordersAttitude(PlayerTypes) const; CvPlayerAI::AI_getWarAttitude(PlayerTypes) const; CvPlayerAI::AI_getPeaceAttitude(PlayerTypes) const; CvPlayerAI::AI_getSameReligionAttitude(PlayerTypes) const; CvPlayerAI::AI_getDifferentReligionAttitude(PlayerTypes) const; CvPlayerAI::AI_getBonusTradeAttitude(PlayerTypes) const; CvPlayerAI::AI_getOpenBordersAttitude(PlayerTypes) const; CvPlayerAI::AI_getDefensivePactAttitude(PlayerTypes) const; CvPlayerAI::AI_getRivalDefensivePactAttitude(PlayerTypes) const; CvPlayerAI::AI_getRivalVassalAttitude(PlayerTypes) const; CvPlayerAI::AI_getShareWarAttitude(PlayerTypes) const; CvPlayerAI::AI_getFavoriteCivicAttitude(PlayerTypes) const; CvPlayerAI::AI_getTradeAttitude(PlayerTypes) const; CvPlayerAI::AI_getRivalTradeAttitude(PlayerTypes) const; CvPlayerAI::AI_getMemoryAttitude(PlayerTypes, MemoryTypes) const; CvPlayerAI::AI_getColonyAttitude(PlayerTypes) const; CvPlayerAI::AI_getAttitudeExtra(PlayerTypes) const; CvTeam::isRebelAgainst(TeamTypes) const; range(int, int, int)
