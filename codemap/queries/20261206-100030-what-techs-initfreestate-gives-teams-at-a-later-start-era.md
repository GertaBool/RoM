# Query: what techs initFreeState gives teams at a later start era

From CvGame::initFreeState(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvGame::initFreeState() [2526] (5013 below)

## CvGame::initFreeState() [2526] CvGame.cpp:791-847 (depth 0)
    795: for (iI = 0; iI < GC.getNumTechInfos(); iI++)
    797: for (iJ = 0; iJ < MAX_TEAMS; iJ++)
    799: if (GET_TEAM((TeamTypes)iJ).isAlive())
    803: if (!bValid)
    805: if ((GC.getHandicapInfo(getHandicapType()).isFreeTechs(iI)) || (!(GET_TEAM((TeamTypes)iJ).isHuman())&& GC.getHandicapInfo(getHandicapType()).isAIFreeTechs(iI)) || (GC.getTechInfo((TechTypes)iI).getEra() < getStartEra()))
    813: if (!bValid)
    815: for (iK = 0; iK < MAX_PLAYERS; iK++)
    817: if (GET_PLAYER((PlayerTypes)iK).isAlive())
    819: if (GET_PLAYER((PlayerTypes)iK).getTeam() == iJ)
    821: if (GC.getCivilizationInfo(GET_PLAYER((PlayerTypes)iK).getCivilizationType()).isCivilizationFreeTechs(iI))
    824: break;
    832: if (bValid && GC.getTechInfo((TechTypes)iI).isMapVisible())
    840: for (iI = 0; iI < MAX_PLAYERS; iI++)
    842: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    calls: CvGlobals::getNumTechInfos(); CvGlobals::getInstance(); CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::isFreeTechs(int) const; CvHandicapInfo::isAIFreeTechs(int) const; CvTeam::isHuman() const; CvGame::getStartEra() const; CvGlobals::getTechInfo(TechTypes); CvTechInfo::getEra() const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::isCivilizationFreeTechs(int) const; CvPlayer::getCivilizationType() const; CvTeam::setHasTech(TechTypes, bool, PlayerTypes, bool, bool); CvTechInfo::isMapVisible() const; CvGlobals::getMapINLINE(); CvMap::setRevealedPlots(TeamTypes, bool, bool); CvPlayer::initFreeState()
