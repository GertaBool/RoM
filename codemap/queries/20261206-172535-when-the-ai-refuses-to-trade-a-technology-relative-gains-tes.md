# Query: When the AI refuses to trade a technology: relative-gains tests (tech whore, monopoly), the partner's lead, and what the partner can do with the tech

From CvTeamAI::AI_techTrade(TechTypes, TeamTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvTeamAI::AI_techTrade(TechTypes, TeamTypes) const [9600] (443 below)

## CvTeamAI::AI_techTrade(TechTypes, TeamTypes) const [9600] CvTeamAI.cpp:1758-1956 (depth 0)
    1780: for (iI = 0; iI < MAX_PLAYERS; iI++)
    1783: if (kLoopPlayer.isAlive() && kLoopPlayer.getTeam() == eTeam && kLoopPlayer.getCurrentResearch() == eTech)
    1786: break;
    1791: if (GC.getGameINLINE().isOption(GAMEOPTION_NO_TECH_BROKERING))
    1795: if (!kTeam.isHasTech(eTech))
    1797: if (!kTeam.isHuman())
    1799: if (bReceiverResearching || (GC.getGameINLINE().isOption(GAMEOPTION_NO_TECH_DIFFUSION)))
    1801: if (2 * kTeam.getResearchProgress(eTech) > kTeam.getResearchCost(eTech))
    1803: return DENIAL_NO_GAIN;
    1814: if (isHuman())
    1816: return NO_DENIAL;
    1819: if (isVassal(eTeam))
    1821: return NO_DENIAL;
    1824: if (isAtWar(eTeam))
    1826: return NO_DENIAL;
    1829: if (AI_getWorstEnemy() == eTeam)
    1831: return DENIAL_WORST_ENEMY;
    1836: for (iI = 0; iI < MAX_PLAYERS; iI++)
    1838: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    1840: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    1842: if (eAttitude <= GC.getLeaderHeadInfo(GET_PLAYER((PlayerTypes)iI).getPersonalityType()).getTechRefuseAttitudeThreshold())
    1844: return DENIAL_ATTITUDE;
    1850: if (eAttitude < ATTITUDE_FRIENDLY)
    1852: if ((GC.getGameINLINE().getTeamRank(getID()) < (GC.getGameINLINE().countCivTeamsEverAlive() / 2)) || (GC.getGameINLINE().getTeamRank(eTeam) < (GC.getGameINLINE().countCivTeamsEverAlive() / 2)))
    1860: if (AI_getMemoryCount(eTeam, MEMORY_RECEIVED_TECH_FROM_ANY) > iNoTechTradeThreshold)
    1862: return DENIAL_TECH_WHORE;
    1869: for (iI = 0; iI < MAX_CIV_TEAMS; iI++)
    1871: if (GET_TEAM((TeamTypes)iI).isAlive())
    1873: if ((iI != getID()) && (iI != eTeam))
    1875: if (isHasMet((TeamTypes)iI))
    1877: if (GET_TEAM((TeamTypes)iI).isHasTech(eTech))
    1896: if ((iPossibleKnownCount > 0) ? (((iKnownCount * 100) / iPossibleKnownCount) < iTechTradeKnownPercent) : (iTechTradeKnownPercent > 0))
    1898: return DENIAL_TECH_MONOPOLY;
    1902: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    1904: if (isTechRequiredForUnit(eTech, ((UnitTypes)iI)))
    1906: if (isWorldUnitClass((UnitClassTypes)(GC.getUnitInfo((UnitTypes)iI).getUnitClassType())))
    1908: if (getUnitClassMaking((UnitClassTypes)(GC.getUnitInfo((UnitTypes)iI).getUnitClassType())) > 0)
    1910: return DENIAL_MYSTERY;
    1916: for (iI = 0; iI < GC.getNumBuildingInfos(); iI++)
    1918: if (isTechRequiredForBuilding(eTech, ((BuildingTypes)iI)))
    1920: if (isWorldWonderClass((BuildingClassTypes)(GC.getBuildingInfo((BuildingTypes)iI).getBuildingClassType())))
    1922: if (getBuildingClassMaking((BuildingClassTypes)(GC.getBuildingInfo((BuildingTypes)iI).getBuildingClassType())) > 0)
    1924: return DENIAL_MYSTERY;
    1930: for (iI = 0; iI < GC.getNumProjectInfos(); iI++)
    1932: if (GC.getProjectInfo((ProjectTypes)iI).getTechPrereq() == eTech)
    1934: if (isWorldProject((ProjectTypes)iI))
    1936: if (getProjectMaking((ProjectTypes)iI) > 0)
    1938: return DENIAL_MYSTERY;
    1942: for (iJ = 0; iJ < GC.getNumVictoryInfos(); iJ++)
    1944: if (GC.getGameINLINE().isVictoryValid((VictoryTypes)iJ))
    1946: if (GC.getProjectInfo((ProjectTypes)iI).getVictoryThreshold((VictoryTypes)iJ))
    1948: return DENIAL_VICTORY;
    1955: return NO_DENIAL;
    calls: CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isAlive() const; CvPlayer::getTeam() const; CvPlayer::getCurrentResearch() const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeamAI::getTeam(TeamTypes); CvTeam::isHasTech(TechTypes) const; CvTeam::isHuman() const; CvTeam::getResearchCost(TechTypes) const; CvTeam::getResearchProgress(TechTypes) const; CvTeam::isVassal(TeamTypes) const; CvTeam::isAtWar(TeamTypes) const; CvTeamAI::AI_getWorstEnemy() const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvTeam::getID() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getTechRefuseAttitudeThreshold() const; CvPlayer::getPersonalityType() const; CvGame::countCivTeamsEverAlive() const; CvGame::getTeamRank(TeamTypes) const; CvTeamAI::AI_noTechTradeThreshold() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getNoTechTradeModifier() const; CvTeam::getHandicapType() const; CvTeamAI::AI_getMemoryCount(TeamTypes, MemoryTypes) const; CvTeam::isAlive() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::AI_techTradeKnownPercent() const; CvHandicapInfo::getTechTradeKnownModifier() const; CvTeamAI::AI_getTechMonopolyValue(TechTypes, TeamTypes) const; CvGlobals::getNumUnitInfos(); isTechRequiredForUnit(TechTypes, UnitTypes); isWorldUnitClass(UnitClassTypes); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getUnitClassType() const; CvTeam::getUnitClassMaking(UnitClassTypes) const; CvGlobals::getNumBuildingInfos(); isTechRequiredForBuilding(TechTypes, BuildingTypes); isWorldWonderClass(BuildingClassTypes); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getBuildingClassType() const; CvTeam::getBuildingClassMaking(BuildingClassTypes) const; CvGlobals::getNumProjectInfos(); CvGlobals::getProjectInfo(ProjectTypes); CvProjectInfo::getTechPrereq() const; isWorldProject(ProjectTypes); CvTeam::getProjectMaking(ProjectTypes) const; CvGlobals::getNumVictoryInfos(); CvGame::isVictoryValid(VictoryTypes) const; CvProjectInfo::getVictoryThreshold(int) const
