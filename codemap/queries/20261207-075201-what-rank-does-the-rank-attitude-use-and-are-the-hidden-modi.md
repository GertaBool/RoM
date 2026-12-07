# Query: What rank does the rank attitude use, and are the hidden modifiers shown?

From CvPlayerAI::AI_getKnownPlayerRank(PlayerTypes) const, isShowPersonalityModifiers(), isShowSpoilerModifiers(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_getKnownPlayerRank(PlayerTypes) const [8113] (18 below); isShowPersonalityModifiers() [8109] (7 below); isShowSpoilerModifiers() [8110] (3 below)

## CvPlayerAI::AI_getKnownPlayerRank(PlayerTypes) const [8113] CvPlayerAI.cpp:7702-7729 (depth 0)
    7704: if (NO_PLAYER == eActivePlayer || GC.getGameINLINE().isDebugMode()) {
    7706: return GC.getGameINLINE().getPlayerRank(ePlayer);
    7711: for (int iI = 0; iI < MAX_CIV_PLAYERS; iI++)
    7714: if (eRankPlayer != NO_PLAYER)
    7717: if (kRankTeam.isAlive() && (kRankTeam.isHasMet(eActiveTeam) || kRankTeam.isHuman()))
    7719: if (eRankPlayer == ePlayer) {
    7720: return iRank;
    7728: return iRank + 1;
    calls: CvGame::getActivePlayer() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGame::isDebugMode() const; CvGame::getPlayerRank(PlayerTypes) const; CvGame::getActiveTeam() const; CvGame::getRankPlayer(int) const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeamAI::getTeam(TeamTypes); CvTeam::isHuman() const; CvTeam::isAlive() const; CvTeam::isHasMet(TeamTypes) const

## isShowPersonalityModifiers() [8109] CvPlayerAI.cpp:7650-7656 (depth 0)
    7652: return true;
    7654: return !GC.getGameINLINE().isOption(GAMEOPTION_RANDOM_PERSONALITIES) || GC.getGameINLINE().isDebugMode();
    calls: CvGame::isDebugMode() const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE()

## isShowSpoilerModifiers() [8110] CvPlayerAI.cpp:7659-7665 (depth 0)
    7661: return true;
    7663: return GC.getGameINLINE().isDebugMode();
    calls: CvGame::isDebugMode() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE()
