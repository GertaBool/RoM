# Query: Who records a deal between two other players as trade with an enemy, and what does reachable power read?

From CvPlayerAI::AI_changePeacetimeTradeValue(PlayerTypes, int), CvPlayerAI::AI_changePeacetimeGrantValue(PlayerTypes, int), `anonymous namespace'::powerInTargetAreas(TeamTypes, TeamTypes), CvTeamAI::AI_getReachablePower(TeamTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_changePeacetimeTradeValue(PlayerTypes, int) [7904] (12 below); CvPlayerAI::AI_changePeacetimeGrantValue(PlayerTypes, int) [7906] (12 below); `anonymous namespace'::powerInTargetAreas(TeamTypes, TeamTypes) [9675] (25 below); CvTeamAI::AI_getReachablePower(TeamTypes) const [9677] (26 below)

## CvPlayerAI::AI_changePeacetimeTradeValue(PlayerTypes, int) [7904] CvPlayerAI.cpp:15827-15890 (depth 0)
    15835: if (iChange != 0)
    15855: if (iChange > 0)
    15857: if (GET_PLAYER(eIndex).getTeam() != getTeam())
    15859: for (iI = 0; iI < MAX_CIV_TEAMS; iI++)
    15861: if (GET_TEAM((TeamTypes)iI).isAlive())
    15863: if (GET_TEAM((TeamTypes)iI).AI_getWorstEnemy() == getTeam())
    15877: if (GET_TEAM((TeamTypes)iI).isHasMet(GET_PLAYER(eIndex).getTeam()))
    calls: CvPlayerAI::AI_invalidateAttitudeCache(PlayerTypes); CvPlayer::getID() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_getWorstEnemy() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::AI_changeEnemyPeacetimeTradeValue(TeamTypes, int)

## CvPlayerAI::AI_changePeacetimeGrantValue(PlayerTypes, int) [7906] CvPlayerAI.cpp:15902-15955 (depth 0)
    15910: if (iChange != 0)
    15920: if (iChange > 0)
    15922: if (GET_PLAYER(eIndex).getTeam() != getTeam())
    15924: for (iI = 0; iI < MAX_CIV_TEAMS; iI++)
    15926: if (GET_TEAM((TeamTypes)iI).isAlive())
    15928: if (GET_TEAM((TeamTypes)iI).AI_getWorstEnemy() == getTeam())
    15942: if (GET_TEAM((TeamTypes)iI).isHasMet(GET_PLAYER(eIndex).getTeam()))
    calls: CvPlayerAI::AI_invalidateAttitudeCache(PlayerTypes); CvPlayer::getID() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_getWorstEnemy() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::AI_changeEnemyPeacetimeGrantValue(TeamTypes, int)

## `anonymous namespace'::powerInTargetAreas(TeamTypes, TeamTypes) [9675] CvTeamAI.cpp:4085-4104 (depth 0)
    4088: for (CvArea* pArea = GC.getMapINLINE().firstArea(&iLoop); pArea != NULL; pArea = GC.getMapINLINE().nextArea(&iLoop))
    4090: if (pArea->isWater() || GET_TEAM(eTarget).countNumCitiesByArea(pArea) == 0)
    4092: continue;
    4094: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; iTeam++)
    4097: if (kLoopTeam.isAlive() && (iTeam == eTeam || kLoopTeam.isVassal(eTeam)))
    4103: return iPower;
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::firstArea(int*, bool); CvMap::nextArea(int*, bool); CvArea::isWater() const; CvTeam::countNumCitiesByArea(CvArea*) const; CvTeamAI::getTeam(TeamTypes); CvTeam::isAlive() const; CvTeam::isVassal(TeamTypes) const; CvTeam::countPowerByArea(CvArea*) const

## CvTeamAI::AI_getReachablePower(TeamTypes) const [9677] CvTeamAI.cpp:4110-4112 (depth 0)
    4111: return powerInTargetAreas(getID(), eTarget);
    calls: CvTeam::getID() const; `anonymous namespace'::powerInTargetAreas(TeamTypes, TeamTypes)
