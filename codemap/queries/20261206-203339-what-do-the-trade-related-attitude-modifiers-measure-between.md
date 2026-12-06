# Query: What do the trade-related attitude modifiers measure between two players?

From CvPlayerAI::AI_getBonusTradeAttitude(PlayerTypes) const, CvPlayerAI::AI_getTradeAttitude(PlayerTypes) const, CvPlayerAI::AI_getRivalTradeAttitude(PlayerTypes) const, CvPlayerAI::AI_getShareWarAttitude(PlayerTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_getBonusTradeAttitude(PlayerTypes) const [8124] (12 below); CvPlayerAI::AI_getTradeAttitude(PlayerTypes) const [8131] (8 below); CvPlayerAI::AI_getRivalTradeAttitude(PlayerTypes) const [8132] (7 below); CvPlayerAI::AI_getShareWarAttitude(PlayerTypes) const [8129] (23 below)

## CvPlayerAI::AI_getBonusTradeAttitude(PlayerTypes) const [8124] CvPlayerAI.cpp:7988-8001 (depth 0)
    7991: if (!atWar(getTeam(), GET_PLAYER(ePlayer).getTeam()))
    7993: if (GC.getLeaderHeadInfo(getPersonalityType()).getBonusTradeAttitudeDivisor() != 0)
    7996: return range(iAttitudeChange, -(abs(GC.getLeaderHeadInfo(getPersonalityType()).getBonusTradeAttitudeChangeLimit())), abs(GC.getLeaderHeadInfo(getPersonalityType()).getBonusTradeAttitudeChangeLimit()));
    8000: return 0;
    calls: atWar(TeamTypes, TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getBonusTradeAttitudeDivisor() const; CvPlayer::getPersonalityType() const; CvPlayerAI::AI_getBonusTradeCounter(PlayerTypes) const; range(int, int, int); CvLeaderHeadInfo::getBonusTradeAttitudeChangeLimit() const

## CvPlayerAI::AI_getTradeAttitude(PlayerTypes) const [8131] CvPlayerAI.cpp:8131-8134 (depth 0)
    8133: return range(((AI_getPeacetimeGrantValue(ePlayer) + std::max(0, (AI_getPeacetimeTradeValue(ePlayer) - GET_PLAYER(ePlayer).AI_getPeacetimeTradeValue(getID())))) / ((GET_TEAM(getTeam()).AI_getHasMetCounter(GET_PLAYER(ePlayer).getTeam()) + 1) * 5)), 0, 4);
    calls: range(int, int, int); CvPlayer::getID() const; CvPlayer::getTeam() const; CvPlayerAI::AI_getPeacetimeTradeValue(PlayerTypes) const; CvPlayerAI::AI_getPeacetimeGrantValue(PlayerTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::AI_getHasMetCounter(TeamTypes) const; CvTeamAI::getTeam(TeamTypes)

## CvPlayerAI::AI_getRivalTradeAttitude(PlayerTypes) const [8132] CvPlayerAI.cpp:8138-8141 (depth 0)
    8140: return -(range(((GET_TEAM(getTeam()).AI_getEnemyPeacetimeGrantValue(GET_PLAYER(ePlayer).getTeam()) + (GET_TEAM(getTeam()).AI_getEnemyPeacetimeTradeValue(GET_PLAYER(ePlayer).getTeam()) / 3)) / ((GET_TEAM(getTeam()).AI_getHasMetCounter(GET_PLAYER(ePlayer).getTeam()) + 1) * 10)), 0, 4));
    calls: range(int, int, int); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::AI_getHasMetCounter(TeamTypes) const; CvTeamAI::AI_getEnemyPeacetimeTradeValue(TeamTypes) const; CvTeamAI::AI_getEnemyPeacetimeGrantValue(TeamTypes) const; CvTeamAI::getTeam(TeamTypes)

## CvPlayerAI::AI_getShareWarAttitude(PlayerTypes) const [8129] CvPlayerAI.cpp:8080-8101 (depth 0)
    8086: if (!atWar(getTeam(), GET_PLAYER(ePlayer).getTeam()))
    8088: if (GET_TEAM(getTeam()).AI_shareWar(GET_PLAYER(ePlayer).getTeam()))
    8093: if (GC.getLeaderHeadInfo(getPersonalityType()).getShareWarAttitudeDivisor() != 0)
    8100: return iAttitude;
    calls: atWar(TeamTypes, TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::AI_shareWar(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getShareWarAttitudeChange() const; CvPlayer::getPersonalityType() const; CvLeaderHeadInfo::getShareWarAttitudeDivisor() const; CvTeamAI::AI_getShareWarCounter(TeamTypes) const; range(int, int, int); CvLeaderHeadInfo::getShareWarAttitudeChangeLimit() const
