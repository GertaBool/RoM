# Query: What the AI weighs when it grants open borders, and whether foreign units or power near its cities enter the decision

From CvTeamAI::AI_openBordersTrade(TeamTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvTeamAI::AI_openBordersTrade(TeamTypes) const [9630] (392 below)

## CvTeamAI::AI_openBordersTrade(TeamTypes) const [9630] CvTeamAI.cpp:3462-3512 (depth 0)
    3470: if (isHuman())
    3472: return NO_DENIAL;
    3475: if (isVassal(eTeam))
    3477: return NO_DENIAL;
    3480: if (AI_shareWar(eTeam))
    3482: return NO_DENIAL;
    3485: if (AI_getMemoryCount(eTeam, MEMORY_CANCELLED_OPEN_BORDERS) > 0)
    3487: return DENIAL_RECENT_CANCEL;
    3490: if (AI_getWorstEnemy() == eTeam)
    3492: return DENIAL_WORST_ENEMY;
    3497: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3499: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3501: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3503: if (eAttitude <= GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getOpenBordersRefuseAttitudeThreshold())
    3505: return DENIAL_ATTITUDE;
    3511: return NO_DENIAL;
    calls: CvTeam::isHuman() const; CvTeam::isVassal(TeamTypes) const; CvTeamAI::AI_shareWar(TeamTypes) const; CvTeamAI::AI_getMemoryCount(TeamTypes, MemoryTypes) const; CvTeamAI::AI_getWorstEnemy() const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::getID() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvGlobals::getInstance(); CvLeaderHeadInfo::getOpenBordersRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const
