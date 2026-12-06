# Query: do the pillage searches value plots other than the unit's own (AI_pillageValue's plot argument)

From CvUnitAI::AI_pillageRange(int, int), CvUnitAI::AI_pillageAroundCity(CvCity*, int, int), CvUnitAI::AI_pillage(int); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvUnitAI::AI_pillageRange(int, int) [10391] (5018 below); CvUnitAI::AI_pillageAroundCity(CvCity*, int, int) [10380] (5016 below); CvUnitAI::AI_pillage(int) [10389] (5016 below)

## CvUnitAI::AI_pillageRange(int, int) [10391] CvUnitAI.cpp:17046-17152 (depth 0)
    17064: for (iDX = -(iSearchRange); iDX <= iSearchRange; iDX++)
    17066: for (iDY = -(iSearchRange); iDY <= iSearchRange; iDY++)
    17070: if (pLoopPlot != NULL)
    17072: if (AI_plotValid(pLoopPlot) && !(pLoopPlot->isBarbarian()))
    17074: if (potentialWarAction(pLoopPlot))
    17078: if (pWorkingCity != NULL)
    17080: if (!(pWorkingCity == area()->getTargetCity(getOwnerINLINE())) && canPillage(pLoopPlot))
    17082: if (!(pLoopPlot->isVisibleEnemyUnit(this)))
    17084: if (GET_PLAYER(getOwnerINLINE()).AI_plotTargetMissionAIs(pLoopPlot, MISSIONAI_PILLAGE, getGroup()) == 0)
    17086: if (generatePath(pLoopPlot, 0, true, &iPathTurns))
    17088: if (getPathLastNode()->m_iData1 == 0)
    17093: if (iPathTurns <= iRange)
    17103: if (!isEnemy(pLoopPlot->getTeam()) && plot()->getTeam() == pLoopPlot->getTeam())
    17108: if (iValue > iBestValue)
    17126: if ((pBestPlot != NULL) && (pBestPillagePlot != NULL))
    17128: if (atPlot(pBestPillagePlot) && !isEnemy(pBestPillagePlot->getTeam()))
    17132: return false;
    17135: if (atPlot(pBestPillagePlot))
    17137: if (isEnemy(pBestPillagePlot->getTeam()))
    17140: return true;
    17143: else
    17147: return true;
    17151: return false;
    calls: CvUnitAI::AI_searchRange(int); plotXY(int, int, int, int); CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvPlot::isBarbarian() const; CvUnitAI::AI_plotValid(CvPlot*); CvUnit::potentialWarAction(CvPlot const*) const; CvPlot::getWorkingCity() const; CvArea::getTargetCity(PlayerTypes) const; CvUnit::area() const; CvUnit::canPillage(CvPlot const*) const; CvUnit::getOwnerINLINE() const; CvPlot::isVisibleEnemyUnit(CvUnit const*) const; CvPlayerAI::AI_plotTargetMissionAIs(CvPlot*, MissionAITypes, CvSelectionGroup*, int) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getGroup() const; CvUnit::generatePath(CvPlot const*, int, bool, int*) const; CvUnit::getPathLastNode() const; CvUnitAI::AI_pillageValue(CvPlot*, int); CvPlot::getTeam() const; CvUnit::plot() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvUnit::getPathEndTurnPlot() const; CvUnit::atPlot(CvPlot const*) const; CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const

## CvUnitAI::AI_pillageAroundCity(CvCity*, int, int) [10380] CvUnitAI.cpp:15729-15823 (depth 0)
    15743: for( int iI = 0; iI < NUM_CITY_PLOTS; iI++ )
    15747: if (pLoopPlot != NULL)
    15749: if (AI_plotValid(pLoopPlot) && !(pLoopPlot->isBarbarian()))
    15751: if (potentialWarAction(pLoopPlot) && (pLoopPlot->getTeam() == pTargetCity->getTeam()))
    15753: if (canPillage(pLoopPlot))
    15755: if (!(pLoopPlot->isVisibleEnemyUnit(this)))
    15757: if (GET_PLAYER(getOwnerINLINE()).AI_plotTargetMissionAIs(pLoopPlot, MISSIONAI_PILLAGE, getGroup()) == 0)
    15759: if (generatePath(pLoopPlot, 0, true, &iPathTurns))
    15761: if (getPathLastNode()->m_iData1 == 0)
    15766: if ( iPathTurns <= iMaxPathTurns )
    15776: if (!isEnemy(pLoopPlot->getTeam()) && plot()->getTeam() == pLoopPlot->getTeam())
    15781: if (iValue > iBestValue)
    15797: if ((pBestPlot != NULL) && (pBestPillagePlot != NULL))
    15799: if (atPlot(pBestPillagePlot) && !isEnemy(pBestPillagePlot->getTeam()))
    15803: return false;
    15806: if (atPlot(pBestPillagePlot))
    15808: if (isEnemy(pBestPillagePlot->getTeam()))
    15811: return true;
    15814: else
    15818: return true;
    15822: return false;
    calls: CvCity::getCityIndexPlot(int) const; CvPlot::isBarbarian() const; CvUnitAI::AI_plotValid(CvPlot*); CvCity::getTeam() const; CvPlot::getTeam() const; CvUnit::potentialWarAction(CvPlot const*) const; CvUnit::canPillage(CvPlot const*) const; CvPlot::isVisibleEnemyUnit(CvUnit const*) const; CvPlayerAI::AI_plotTargetMissionAIs(CvPlot*, MissionAITypes, CvSelectionGroup*, int) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getGroup() const; CvUnit::getOwnerINLINE() const; CvUnit::generatePath(CvPlot const*, int, bool, int*) const; CvUnit::getPathLastNode() const; CvUnitAI::AI_pillageValue(CvPlot*, int); CvPlot::defenseModifier(TeamTypes, bool, bool) const; CvUnit::getTeam() const; CvUnit::plot() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvUnit::getPathEndTurnPlot() const; CvUnit::atPlot(CvPlot const*) const; CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const

## CvUnitAI::AI_pillage(int) [10389] CvUnitAI.cpp:16903-17003 (depth 0)
    16918: for (iI = 0; iI < GC.getMapINLINE().numPlotsINLINE(); iI++)
    16922: if (AI_plotValid(pLoopPlot) && !(pLoopPlot->isBarbarian()))
    16930: if( pLoopPlot->isOwned() && isEnemy(pLoopPlot->getTeam(),pLoopPlot) )
    16934: if (pWorkingCity != NULL)
    16936: if (!(pWorkingCity == area()->getTargetCity(getOwnerINLINE())) && canPillage(pLoopPlot))
    16938: if (!(pLoopPlot->isVisibleEnemyUnit(this)))
    16940: if (GET_PLAYER(getOwnerINLINE()).AI_plotTargetMissionAIs(pLoopPlot, MISSIONAI_PILLAGE, getGroup(), 1) == 0)
    16947: if (!isEnemy(pLoopPlot->getTeam()) && plot()->getTeam() == pLoopPlot->getTeam())
    16952: if( iValue > iBestValue )
    16954: if (generatePath(pLoopPlot, 0, true, &iPathTurns))
    16958: if (iValue > iBestValue)
    16977: if ((pBestPlot != NULL) && (pBestPillagePlot != NULL))
    16979: if (atPlot(pBestPillagePlot) && !isEnemy(pBestPillagePlot->getTeam()))
    16983: return false;
    16986: if (atPlot(pBestPillagePlot))
    16988: if (isEnemy(pBestPillagePlot->getTeam()))
    16991: return true;
    16994: else
    16998: return true;
    17002: return false;
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::numPlotsINLINE() const; CvMap::plotByIndexINLINE(int) const; CvPlot::isBarbarian() const; CvUnitAI::AI_plotValid(CvPlot*); CvPlot::isOwned() const; CvPlot::getTeam() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvPlot::getWorkingCity() const; CvArea::getTargetCity(PlayerTypes) const; CvUnit::area() const; CvUnit::canPillage(CvPlot const*) const; CvUnit::getOwnerINLINE() const; CvPlot::isVisibleEnemyUnit(CvUnit const*) const; CvPlayerAI::AI_plotTargetMissionAIs(CvPlot*, MissionAITypes, CvSelectionGroup*, int) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getGroup() const; CvUnitAI::AI_pillageValue(CvPlot*, int); CvUnit::plot() const; CvUnit::generatePath(CvPlot const*, int, bool, int*) const; CvUnit::getPathEndTurnPlot() const; CvUnit::atPlot(CvPlot const*) const; CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const
