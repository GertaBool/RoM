# Query: What does an AI's attitude toward another player respond to: which terms make up the attitude value, and do any read the other's military power or build-up?

From CvPlayerAI::AI_getAttitudeVal(PlayerTypes, bool) const, CvPlayerAI::AI_getBetterRankDifferenceAttitude(PlayerTypes) const, CvPlayerAI::AI_getWorseRankDifferenceAttitude(PlayerTypes) const, CvPlayerAI::AI_getLowRankAttitude(PlayerTypes) const, CvPlayerAI::AI_getLostWarAttitude(PlayerTypes) const, CvPlayerAI::AI_getFirstImpressionAttitude(PlayerTypes) const, CvPlayerAI::AI_getTeamSizeAttitude(PlayerTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 7 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_getAttitudeVal(PlayerTypes, bool) const [8108] (384 below); CvPlayerAI::AI_getBetterRankDifferenceAttitude(PlayerTypes) const [8114] (31 below); CvPlayerAI::AI_getWorseRankDifferenceAttitude(PlayerTypes) const [8115] (31 below); CvPlayerAI::AI_getLowRankAttitude(PlayerTypes) const [8116] (24 below); CvPlayerAI::AI_getLostWarAttitude(PlayerTypes) const [8117] (19 below); CvPlayerAI::AI_getFirstImpressionAttitude(PlayerTypes) const [8111] (22 below); CvPlayerAI::AI_getTeamSizeAttitude(PlayerTypes) const [8112] (4 below)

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

## CvPlayerAI::AI_getBetterRankDifferenceAttitude(PlayerTypes) const [8114] CvPlayerAI.cpp:7732-7754 (depth 0)
    7733: if (!isShowPersonalityModifiers())
    7735: return 0;
    7739: if (isShowSpoilerModifiers())
    7743: else
    7748: if (iRankDifference > 0)
    7750: return GC.getLeaderHeadInfo(getPersonalityType()).getBetterRankDifferenceAttitudeChange() * iRankDifference / (GC.getGameINLINE().countCivPlayersEverAlive() + 1);
    7753: return 0;
    calls: isShowPersonalityModifiers(); isShowSpoilerModifiers(); CvGame::getPlayerRank(PlayerTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvPlayerAI::AI_getKnownPlayerRank(PlayerTypes) const; CvGame::countCivPlayersEverAlive() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getBetterRankDifferenceAttitudeChange() const; CvPlayer::getPersonalityType() const

## CvPlayerAI::AI_getWorseRankDifferenceAttitude(PlayerTypes) const [8115] CvPlayerAI.cpp:7757-7779 (depth 0)
    7758: if (!isShowPersonalityModifiers())
    7760: return 0;
    7764: if (isShowSpoilerModifiers())
    7768: else
    7773: if (iRankDifference > 0)
    7775: return GC.getLeaderHeadInfo(getPersonalityType()).getWorseRankDifferenceAttitudeChange() * iRankDifference / (GC.getGameINLINE().countCivPlayersEverAlive() + 1);
    7778: return 0;
    calls: isShowPersonalityModifiers(); isShowSpoilerModifiers(); CvGame::getPlayerRank(PlayerTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvPlayerAI::AI_getKnownPlayerRank(PlayerTypes) const; CvGame::countCivPlayersEverAlive() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getWorseRankDifferenceAttitudeChange() const; CvPlayer::getPersonalityType() const

## CvPlayerAI::AI_getLowRankAttitude(PlayerTypes) const [8116] CvPlayerAI.cpp:7782-7798 (depth 0)
    7785: if (isShowSpoilerModifiers())
    7790: else
    7797: return (iThisPlayerRank >= iMedianRank && iPlayerRank >= iMedianRank) ? 1 : 0;
    calls: isShowSpoilerModifiers(); CvGame::getPlayerRank(PlayerTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvPlayerAI::AI_getKnownPlayerRank(PlayerTypes) const; CvGame::countCivPlayersEverAlive() const

## CvPlayerAI::AI_getLostWarAttitude(PlayerTypes) const [8117] CvPlayerAI.cpp:7801-7823 (depth 0)
    7802: if (!isShowPersonalityModifiers())
    7804: return 0;
    7808: if (!isShowSpoilerModifiers() && NO_PLAYER != GC.getGameINLINE().getActivePlayer())
    7811: if (GC.getGameINLINE().getActiveTeam() != getTeam() && GC.getGameINLINE().getActiveTeam() != eTeam)
    7813: return 0;
    7817: if (GET_TEAM(eTeam).AI_getWarSuccess(getTeam()) > GET_TEAM(getTeam()).AI_getWarSuccess(eTeam))
    7819: return GC.getLeaderHeadInfo(getPersonalityType()).getLostWarAttitudeChange();
    7822: return 0;
    calls: isShowPersonalityModifiers(); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvGame::getActivePlayer() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); isShowSpoilerModifiers(); CvGame::getActiveTeam() const; CvTeamAI::AI_getWarSuccess(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getLostWarAttitudeChange() const; CvPlayer::getPersonalityType() const

## CvPlayerAI::AI_getFirstImpressionAttitude(PlayerTypes) const [8111] CvPlayerAI.cpp:7668-7693 (depth 0)
    7673: if (bShowPersonalityAttitude)
    7676: if (!kPlayer.isHuman())
    7678: if (isShowSpoilerModifiers())
    7683: else
    7692: return iAttitude;
    calls: isShowPersonalityModifiers(); CvPlayerAI::getPlayer(PlayerTypes); CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvHandicapInfo::getAttitudeChange() const; CvPlayer::getHandicapType() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getBaseAttitude() const; CvPlayer::getPersonalityType() const; CvPlayer::isHuman() const; isShowSpoilerModifiers(); CvPlayerAI::AI_getPeaceWeight() const; CvLeaderHeadInfo::getBasePeaceWeight() const; CvLeaderHeadInfo::getWarmongerRespect() const

## CvPlayerAI::AI_getTeamSizeAttitude(PlayerTypes) const [8112] CvPlayerAI.cpp:7696-7698 (depth 0)
    7697: return -std::max(0, (GET_TEAM(GET_PLAYER(ePlayer).getTeam()).getNumMembers() - GET_TEAM(getTeam()).getNumMembers()));
    calls: CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::getNumMembers() const; CvTeamAI::getTeam(TeamTypes)
