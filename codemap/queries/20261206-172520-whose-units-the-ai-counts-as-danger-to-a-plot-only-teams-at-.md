# Query: Whose units the AI counts as danger to a plot: only teams at war, or also units of players at peace inside its borders under open borders

From CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 26 functions.

Not expanded (calls below depth 1): CvPlot::area() const [8298] (31 below); plotXY(int, int, int, int) [2796] (10 below); stepDistance(int, int, int, int) [2793] (9 below); atWar(TeamTypes, TeamTypes) [2669] (2 below); CvPlot::getTeam() const [8372] (4 below); CvPlot::isRoute() const [8279] (1 below); CvPlot::headUnitNode() const [8480] (1 below); getUnit(IDInfo) [2677] (29 below); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const [8478] (1 below); CvUnit::getTeam() const [9923] (3 below); CvUnit::alwaysInvisible() const [9721] (1 below); CvUnit::getInvisibleType() const [10223] (1 below); CvUnit::isEnemy(TeamTypes, CvPlot const*) const [9989] (60 below); CvUnit::canAttack() const [10270] (4 below); CvUnit::isInvisible(TeamTypes, bool, bool) const [9730] (51 below); CvUnit::canMoveOrAttackInto(CvPlot const*, bool) const [10079] (645 below); CvUnit::baseMoves() const [10230] (10 below); CvPlot::isValidRoute(CvUnit const*) const [8280] (65 below); CvPlot::isCity(bool, TeamTypes) const [8261] (45 below)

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

## CvPlot::area() const [8298] CvPlot.cpp:4306-4313 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    4307: if(m_pPlotArea == NULL)
    4312: return m_pPlotArea;
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::getArea(int); CvPlot::getArea() const

## atWar(TeamTypes, TeamTypes) [2669] CvGameCoreUtils.cpp:164-174 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    165: if ((eTeamA == NO_TEAM) || (eTeamB == NO_TEAM))
    167: return false;
    173: return GET_TEAM(eTeamA).isAtWar(eTeamB);
    calls: CvTeam::isAtWar(TeamTypes) const; CvTeamAI::getTeam(TeamTypes)

## CvPlot::getTeam() const [8372] CvPlot.cpp:581-590 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    582: if (isOwned())
    584: return GET_PLAYER(getOwnerINLINE()).getTeam();
    586: else
    588: return NO_TEAM;
    calls: CvPlot::isOwned() const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::getOwnerINLINE() const

## getUnit(IDInfo) [2677] CvGameCoreUtils.cpp:212-219 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    213: if ((unit.eOwner >= 0) && unit.eOwner < MAX_PLAYERS)
    215: return (GET_PLAYER((PlayerTypes)unit.eOwner).getUnit(unit.iID));
    218: return NULL;
    calls: CvPlayer::getUnit(int) const; CvPlayerAI::getPlayer(PlayerTypes)

## CvUnit::isEnemy(TeamTypes, CvPlot const*) const [9989] CvUnit.cpp:14075-14082 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    14076: if (NULL == pPlot)
    14081: return (atWar(GET_PLAYER(getCombatOwner(eTeam, pPlot)).getTeam(), eTeam));
    calls: CvUnit::plot() const; atWar(TeamTypes, TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getCombatOwner(TeamTypes, CvPlot const*) const

## CvUnit::canAttack() const [10270] CvUnit.cpp:9510-9522 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    9511: if (!canFight())
    9513: return false;
    9516: if (isOnlyDefensive())
    9518: return false;
    9521: return true;
    calls: CvUnit::canFight() const; CvUnit::isOnlyDefensive() const

## CvUnit::isInvisible(TeamTypes, bool, bool) const [9730] CvUnit.cpp:10071-10098 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    10072: if (bDebug && GC.getGameINLINE().isDebugMode())
    10074: return false;
    10077: if (getTeam() == eTeam)
    10079: return false;
    10082: if (alwaysInvisible())
    10084: return true;
    10087: if (bCheckCargo && isCargo())
    10089: return true;
    10092: if (getInvisibleType() == NO_INVISIBLE)
    10094: return false;
    10097: return !(plot()->isInvisibleVisible(eTeam, getInvisibleType()));
    calls: CvGame::isDebugMode() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvUnit::getTeam() const; CvUnit::alwaysInvisible() const; CvUnit::isCargo() const; CvUnit::getInvisibleType() const; CvPlot::isInvisibleVisible(TeamTypes, InvisibleTypes) const; CvUnit::plot() const

## CvPlot::isValidRoute(CvUnit const*) const [8280] CvPlot.cpp:3974-3984 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    3975: if (isRoute())
    3977: if (!pUnit->isEnemy(getTeam(), this) || pUnit->isEnemyRoute())
    3979: return true;
    3983: return false;
    calls: CvPlot::isRoute() const; CvPlot::getTeam() const; CvUnit::isEnemyRoute() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const

## CvPlot::isCity(bool, TeamTypes) const [8261] CvPlot.cpp:3723-3736 (depth 1, from CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const)
    3724: if (bCheckImprovement && NO_IMPROVEMENT != getImprovementType())
    3726: if (GC.getImprovementInfo(getImprovementType()).isActsAsCity())
    3728: if (NO_TEAM == eForTeam || (NO_TEAM == getTeam() && GC.getImprovementInfo(getImprovementType()).isOutsideBorders()) || GET_TEAM(eForTeam).isFriendlyTerritory(getTeam()))
    3730: return true;
    3735: return (getPlotCity() != NULL);
    calls: CvPlot::getImprovementType() const; CvGlobals::getImprovementInfo(ImprovementTypes); CvGlobals::getInstance(); CvImprovementInfo::isActsAsCity() const; CvImprovementInfo::isOutsideBorders() const; CvPlot::getTeam() const; CvTeam::isFriendlyTerritory(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlot::getPlotCity() const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvPlayer::getTeam() const [7181] CvPlayer.cpp:12846-12848 (depth 1)
    CvPlayer::isTurnActive() const [7152] CvPlayer.cpp:12128-12130 (depth 1)
    CvPlot::isActivePlayerNoDangerCache() const [8238] CvPlot.cpp:3309-3311 (depth 1)
    plotXY(int, int, int, int) [2796] CvGameCoreUtils.h:193-195 (depth 1)
    CvPlot::getX_INLINE() const [8510] CvPlot.h:263-265 (depth 1)
    CvPlot::getY_INLINE() const [8511] CvPlot.h:270-272 (depth 1)
    stepDistance(int, int, int, int) [2793] CvGameCoreUtils.h:171-173 (depth 1)
    CvPlot::isRoute() const [8279] CvPlot.cpp:3968-3970 (depth 1)
    CvPlot::headUnitNode() const [8480] CvPlot.cpp:8742-8744 (depth 1)
    CvPlot::nextUnitNode(CLLNode<IDInfo>*) const [8478] CvPlot.cpp:8730-8732 (depth 1)
    CvUnit::getTeam() const [9923] CvUnit.cpp:12271-12273 (depth 1)
    CvUnit::alwaysInvisible() const [9721] CvUnit.cpp:10019-10021 (depth 1)
    CvUnit::getInvisibleType() const [10223] CvUnit.cpp:8565-8567 (depth 1)
    CvUnit::canMoveOrAttackInto(CvPlot const*, bool) const [10079] CvUnit.cpp:3042-3044 (depth 1)
    CvUnit::baseMoves() const [10230] CvUnit.cpp:8605-8607 (depth 1)
    CvPlayer::isHuman() const [7538] CvPlayer.cpp:3435-3437 (depth 1)