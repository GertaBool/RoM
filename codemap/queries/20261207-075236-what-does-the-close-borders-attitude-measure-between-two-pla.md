# Query: What does the close-borders attitude measure between two players?

From CvPlayerAI::AI_getCloseBordersAttitude(PlayerTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_getCloseBordersAttitude(PlayerTypes) const [8119] (304 below)

## CvPlayerAI::AI_getCloseBordersAttitude(PlayerTypes) const [8119] CvPlayerAI.cpp:7857-7894 (depth 0)
    7858: if (m_aiCloseBordersAttitudeCache[ePlayer] == MAX_INT)
    7863: if (getTeam() == GET_PLAYER(ePlayer).getTeam() || GET_TEAM(getTeam()).isVassal(GET_PLAYER(ePlayer).getTeam()) || GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isVassal(getTeam()))
    7865: return 0;
    7870: if (GET_TEAM(getTeam()).AI_isLandTarget(GET_PLAYER(ePlayer).getTeam()))
    7882: if( AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST3) )
    7893: return m_aiCloseBordersAttitudeCache[ePlayer];
    calls: CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::isVassal(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlayerAI::AI_calculateStolenCityRadiusPlots(PlayerTypes) const; CvTeamAI::AI_isLandTarget(TeamTypes) const; CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getCloseBordersAttitudeChange() const; CvPlayer::getPersonalityType() const
