# Query: What do the espionage missions that reveal information let a player see (investigate city, city visibility)?

From CvCity::canBeSelected() const, CvCity::updateEspionageVisibility(bool); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvCity::canBeSelected() const [509] (300 below); CvCity::updateEspionageVisibility(bool) [386] (5006 below)

## CvCity::canBeSelected() const [509] CvCity.cpp:1432-1461 (depth 0)
    1433: if ((getTeam() == GC.getGameINLINE().getActiveTeam()) || GC.getGameINLINE().isDebugMode())
    1435: return true;
    1438: if (GC.getGameINLINE().getActiveTeam() != NO_TEAM)
    1440: if (plot()->isInvestigate(GC.getGameINLINE().getActiveTeam()))
    1442: return true;
    1447: for (int iLoop = 0; iLoop < GC.getNumEspionageMissionInfos(); iLoop++)
    1450: if (GC.getEspionageMissionInfo((EspionageMissionTypes)iLoop).isPassive() && GC.getEspionageMissionInfo((EspionageMissionTypes)iLoop).isInvestigateCity())
    1453: if (GET_PLAYER(GC.getGameINLINE().getActivePlayer()).canDoEspionageMission((EspionageMissionTypes)iLoop, getOwnerINLINE(), plot(), -1, NULL))
    1455: return true;
    1460: return false;
    calls: CvCity::getTeam() const; CvGame::getActiveTeam() const; CvGame::isDebugMode() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvCity::plot() const; CvPlot::isInvestigate(TeamTypes) const; CvGlobals::getNumEspionageMissionInfos(); CvGlobals::getEspionageMissionInfo(EspionageMissionTypes); CvEspionageMissionInfo::isPassive() const; CvEspionageMissionInfo::isInvestigateCity() const; CvCity::getOwnerINLINE() const; CvGame::getActivePlayer() const; CvPlayer::canDoEspionageMission(EspionageMissionTypes, PlayerTypes, CvPlot const*, int, CvUnit const*) const; CvPlayerAI::getPlayer(PlayerTypes)

## CvCity::updateEspionageVisibility(bool) [386] CvCity.cpp:10955-10998 (depth 0)
    10957: for (int iMission = 0; iMission < GC.getNumEspionageMissionInfos(); ++iMission)
    10959: if (GC.getEspionageMissionInfo((EspionageMissionTypes)iMission).isPassive() && GC.getEspionageMissionInfo((EspionageMissionTypes)iMission).getVisibilityLevel() > 0)
    10965: for (int iTeam = 0; iTeam < MAX_CIV_TEAMS; ++iTeam)
    10969: if (iTeam != getTeam())
    10971: if (isRevealed((TeamTypes)iTeam, false))
    10973: for (int iPlayer = 0; iPlayer < MAX_CIV_PLAYERS; ++iPlayer)
    10976: if (kPlayer.isAlive() && kPlayer.getTeam() == iTeam)
    10978: for (std::vector<EspionageMissionTypes>::iterator it = aMission.begin(); it != aMission.end(); ++it)
    10980: if (kPlayer.canDoEspionageMission(*it, getOwnerINLINE(), plot(), -1, NULL))
    10983: break;
    10987: if (bVisibility)
    10989: break;
    calls: CvGlobals::getNumEspionageMissionInfos(); CvGlobals::getInstance(); CvGlobals::getEspionageMissionInfo(EspionageMissionTypes); CvEspionageMissionInfo::isPassive() const; CvEspionageMissionInfo::getVisibilityLevel() const; CvCity::getTeam() const; CvCity::isRevealed(TeamTypes, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isAlive() const; CvPlayer::getTeam() const; CvCity::plot() const; CvCity::getOwnerINLINE() const; CvPlayer::canDoEspionageMission(EspionageMissionTypes, PlayerTypes, CvPlot const*, int, CvUnit const*) const; CvCity::setEspionageVisibility(TeamTypes, bool, bool)
