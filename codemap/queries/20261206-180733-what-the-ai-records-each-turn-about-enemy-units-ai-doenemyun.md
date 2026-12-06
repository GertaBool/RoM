# Query: What the AI records each turn about enemy units (AI_doEnemyUnitData): what it keeps, from what it can see, and who reads it

From CvPlayerAI::AI_doEnemyUnitData(), CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const, CvPlayerAI::AI_getAnyPlotDanger(CvPlot*, int, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvPlayerAI::AI_doEnemyUnitData() [8030] (111 below); CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const [8064] (653 below); CvPlayerAI::AI_getAnyPlotDanger(CvPlot*, int, bool) const [8063] (659 below)

## CvPlayerAI::AI_doEnemyUnitData() [8030] CvPlayerAI.cpp:25762-25906 (depth 0)
    25775: for (iI = 0; iI < GC.getMapINLINE().numPlotsINLINE(); iI++)
    25779: if (pLoopPlot->isVisible(getTeam(), false))
    25783: while (pUnitNode != NULL)
    25788: if (pLoopUnit->canFight())
    25797: if( GET_TEAM(getTeam()).AI_getWarPlan(pLoopUnit->getTeam()) != NO_WARPLAN )
    25804: if ((pLoopPlot->getOwnerINLINE() == getID()))
    25808: else if (atWar(getTeam(), pLoopPlot->getTeam()))
    25810: if (iAdjacentAttackers == -1)
    25814: if (iAdjacentAttackers > 0)
    25820: else if (pLoopUnit->getOwnerINLINE() != getID())
    25822: iUnitValue += pLoopUnit->canAttack() ? 4 : 1;
    25823: if (pLoopPlot->getCulture(getID()) > 0)
    25825: iUnitValue += pLoopUnit->canAttack() ? 4 : 1;
    25830: if (m_aiUnitClassWeights[pLoopUnit->getUnitClassType()] == 0)
    25844: if (iNewTotal == 0)
    25847: return;
    25851: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    25859: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    25861: if (aiUnitCounts[iI] > 0)
    25867: int iEraDiff = (eTech == NO_TECH) ? 4 : std::min(4, getCurrentEra() - GC.getTechInfo(eTech).getEra());
    25869: if (iEraDiff > 1)
    25880: for (iI = 0; iI < GC.getNumUnitCombatInfos(); ++iI)
    25885: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    25887: if (m_aiUnitClassWeights[iI] > 0)
    25895: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    25897: if (m_aiUnitCombatWeights[iI] > 25)
    25901: else if (m_aiUnitCombatWeights[iI] > 0)
    calls: CvGlobals::getNumUnitInfos(); CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::numPlotsINLINE() const; CvMap::plotByIndexINLINE(int) const; CvPlayer::getTeam() const; CvPlot::isVisible(TeamTypes, bool) const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::canFight() const; CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvTeamAI::AI_getWarPlan(TeamTypes) const; CvPlayer::getID() const; CvPlot::getOwnerINLINE() const; atWar(TeamTypes, TeamTypes); CvPlot::getTeam() const; CvPlayerAI::AI_adjacentPotentialAttackers(CvPlot*, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::canAttack() const; CvPlot::getCulture(PlayerTypes) const; CvUnit::getUnitClassType() const; CvUnit::baseCombatStr() const; CvUnit::getUnitType() const; CvUnit::getDomainType() const; CvGlobals::getNumUnitClassInfos(); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getPrereqAndTech() const; CvGlobals::getTechInfo(TechTypes); CvTechInfo::getEra() const; CvPlayer::getCurrentEra() const; CvUnitInfo::getDomainType() const; CvUnitInfo::getUnitClassType() const; CvGlobals::getNumUnitCombatInfos(); CvGlobals::getUnitClassInfo(UnitClassTypes); CvUnitClassInfo::getDefaultUnitIndex() const; CvUnitInfo::getUnitCombatType() const

## CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const [8064] CvPlayerAI.cpp:3880-3990 (depth 0)
    3897: if (iRange == -1)
    3902: if( bTestMoves && isTurnActive() )
    3904: if( (iRange <= DANGER_RANGE) && pPlot->isActivePlayerNoDangerCache() )
    3906: return 0;
    3910: for (iDX = -(iRange); iDX <= iRange; iDX++)
    3912: for (iDY = -(iRange); iDY <= iRange; iDY++)
    3916: if (pLoopPlot != NULL)
    3918: if (pLoopPlot->area() == pPlotArea)
    3921: if (atWar(pLoopPlot->getTeam(), eTeam))
    3923: if (iDistance == 1)
    3927: else if ((iDistance == 2) && (pLoopPlot->isRoute()))
    3936: while (pUnitNode != NULL)
    3942: if( pLoopUnit->getTeam() == eTeam )
    3944: if( !(pLoopUnit->alwaysInvisible()) && (pLoopUnit->getInvisibleType() == NO_INVISIBLE) )
    3946: break;
    3950: if (pLoopUnit->isEnemy(eTeam))
    3952: if (pLoopUnit->canAttack())
    3954: if (!(pLoopUnit->isInvisible(eTeam, false)))
    3956: if (pLoopUnit->canMoveOrAttackInto(pPlot))
    3958: if (!bTestMoves)
    3962: else
    3965: iDangerRange += ((pLoopPlot->isValidRoute(pLoopUnit)) ? 1 : 0);
    3966: if (iDangerRange >= iDistance)
    3981: if (iBorderDanger > 0)
    3983: if (!isHuman() && !pPlot->isCity())
    3989: return iCount;
    calls: CvPlot::area() const; CvPlayer::getTeam() const; CvPlayer::isTurnActive() const; CvPlot::isActivePlayerNoDangerCache() const; plotXY(int, int, int, int); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; stepDistance(int, int, int, int); atWar(TeamTypes, TeamTypes); CvPlot::getTeam() const; CvPlot::isRoute() const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getTeam() const; CvUnit::alwaysInvisible() const; CvUnit::getInvisibleType() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvUnit::canAttack() const; CvUnit::isInvisible(TeamTypes, bool, bool) const; CvUnit::canMoveOrAttackInto(CvPlot const*, bool) const; CvUnit::baseMoves() const; CvPlot::isValidRoute(CvUnit const*) const; CvPlayer::isHuman() const; CvPlot::isCity(bool, TeamTypes) const

## CvPlayerAI::AI_getAnyPlotDanger(CvPlot*, int, bool) const [8063] CvPlayerAI.cpp:3748-3876 (depth 0)
    3751: if (iRange == -1)
    3756: if( bTestMoves && isTurnActive() )
    3758: if( (iRange <= DANGER_RANGE) && pPlot->isActivePlayerNoDangerCache() )
    3760: return false;
    3767: if( bCheckBorder )
    3769: if( (iRange >= DANGER_RANGE) && pPlot->isTeamBorderCache(eTeam) )
    3771: return true;
    3783: for (iDX = -(iRange); iDX <= iRange; iDX++)
    3785: for (iDY = -(iRange); iDY <= iRange; iDY++)
    3789: if (pLoopPlot != NULL)
    3791: if (pLoopPlot->area() == pPlotArea)
    3794: if( bCheckBorder )
    3796: if (atWar(pLoopPlot->getTeam(), eTeam))
    3803: if (iDistance == 1 || ((iDistance == 2) && (pLoopPlot->isRoute())))
    3806: return true;
    3813: while (pUnitNode != NULL)
    3819: if( pLoopUnit->getTeam() == eTeam )
    3821: if( !(pLoopUnit->alwaysInvisible()) && (pLoopUnit->getInvisibleType() == NO_INVISIBLE) )
    3823: break;
    3827: if (pLoopUnit->isEnemy(eTeam))
    3829: if (pLoopUnit->canAttack())
    3831: if (!(pLoopUnit->isInvisible(eTeam, false)))
    3833: if (pLoopUnit->canMoveOrAttackInto(pPlot))
    3835: if (!bTestMoves)
    3837: return true;
    3839: else
    3842: iDangerRange += ((pLoopPlot->isValidRoute(pLoopUnit)) ? 1 : 0);
    3843: if (iDangerRange >= iDistance)
    3845: return true;
    3866: if( isTurnActive() )
    3868: if( !(GC.getGameINLINE().isMPOption(MPOPTION_SIMULTANEOUS_TURNS)) && (GC.getGameINLINE().getNumGameTurnActive() == 1) )
    3875: return false;
    calls: CvPlayer::isTurnActive() const; CvPlot::isActivePlayerNoDangerCache() const; CvPlayer::getTeam() const; CvPlayer::isHuman() const; CvPlot::isCity(bool, TeamTypes) const; CvPlot::isTeamBorderCache(TeamTypes) const; CvPlot::area() const; plotXY(int, int, int, int); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; stepDistance(int, int, int, int); atWar(TeamTypes, TeamTypes); CvPlot::getTeam() const; CvPlot::isRoute() const; CvPlot::setIsTeamBorderCache(TeamTypes, bool); CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getTeam() const; CvUnit::alwaysInvisible() const; CvUnit::getInvisibleType() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvUnit::canAttack() const; CvUnit::isInvisible(TeamTypes, bool, bool) const; CvUnit::canMoveOrAttackInto(CvPlot const*, bool) const; CvUnit::baseMoves() const; CvPlot::isValidRoute(CvUnit const*) const; CvGame::getNumGameTurnActive(); CvGame::isMPOption(MultiplayerOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlot::setIsActivePlayerNoDangerCache(bool)
