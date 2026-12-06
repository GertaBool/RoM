# Query: How a stack attack resolves: one attacker per attack against the plot's best defender, and how AI_compareStacks sums the strength of the two stacks

From CvUnit::attack(CvPlot*, bool), CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const, CvSelectionGroupAI::AI_compareStacks(CvPlot const*, bool, bool, bool) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 26 functions.

Not expanded (calls below depth 1): CvUnit::setAttackPlot(CvPlot const*, bool) [9812] (8 below); CvUnit::updateCombat(bool) [9994] (5006 below); CvPlot::headUnitNode() const [8480] (1 below); getUnit(IDInfo) [2677] (29 below); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const [8478] (1 below); CvUnit::isInvisible(TeamTypes, bool, bool) const [9730] (51 below); CvUnit::isEnemy(TeamTypes, CvPlot const*) const [9989] (60 below); CvUnit::isPotentialEnemy(TeamTypes, CvPlot const*) const [9990] (90 below); CvUnit::isCargo() const [9934] (31 below); CvUnit::canMove() const [10233] (20 below); CvUnit::getDomainType() const [10222] (1 below); CvUnit::airCombatLimit() const [10281] (1 below); CvUnit::isBetterDefenderThan(CvUnit const*, CvUnit const*, int*) const [10066] (292 below); CvSelectionGroup::getDomainType() const [8753] (35 below); CvPlot::isWater() const [8351] (1 below); CvSelectionGroupAI::AI_sumStrength(CvPlot const*, DomainTypes, bool, bool) const [8898] (646 below); CvSelectionGroup::getHeadOwner() const [8811] (34 below); CvPlot::AI_sumStrength(PlayerTypes, PlayerTypes, DomainTypes, bool, bool, bool) const [8221] (252 below)

## CvUnit::attack(CvPlot*, bool) [10081] CvUnit.cpp:3054-3061 (depth 0)
    calls: CvUnit::setAttackPlot(CvPlot const*, bool); CvUnit::updateCombat(bool)

## CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const [8220] CvPlot.cpp:2747-2801 (depth 0)
    2763: while (pUnitNode != NULL)
    2768: if ((eOwner == NO_PLAYER) || (pLoopUnit->getOwnerINLINE() == eOwner))
    2770: if ((eAttackingPlayer == NO_PLAYER) || !(pLoopUnit->isInvisible(GET_PLAYER(eAttackingPlayer).getTeam(), false)))
    2772: if (!bTestAtWar || eAttackingPlayer == NO_PLAYER || pLoopUnit->isEnemy(GET_PLAYER(eAttackingPlayer).getTeam(), this) || (NULL != pAttacker && pAttacker->isEnemy(GET_PLAYER(pLoopUnit->getOwnerINLINE()).getTeam(), this)))
    2774: if (!bTestPotentialEnemy || (eAttackingPlayer == NO_PLAYER) || pLoopUnit->isPotentialEnemy(GET_PLAYER(eAttackingPlayer).getTeam(), this) || (NULL != pAttacker && pAttacker->isPotentialEnemy(GET_PLAYER(pLoopUnit->getOwnerINLINE()).getTeam(), this)))
    2776: if (!bTestCanMove || (pLoopUnit->canMove() && !(pLoopUnit->isCargo())))
    2778: if ((pAttacker == NULL) || (pAttacker->getDomainType() != DOMAIN_AIR) || (pLoopUnit->getDamage() < pAttacker->airCombatLimit()))
    2784: if (pLoopUnit->isBetterDefenderThan(pBestUnit, pAttacker, &iBestUnitRank))
    2800: return pBestUnit;
    calls: CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getOwnerINLINE() const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::isInvisible(TeamTypes, bool, bool) const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvUnit::isPotentialEnemy(TeamTypes, CvPlot const*) const; CvUnit::isCargo() const; CvUnit::canMove() const; CvUnit::getDamage() const; CvUnit::getDomainType() const; CvUnit::airCombatLimit() const; CvUnit::isBetterDefenderThan(CvUnit const*, CvUnit const*, int*) const

## CvSelectionGroupAI::AI_compareStacks(CvPlot const*, bool, bool, bool) const [8897] CvSelectionGroupAI.cpp:569-611 (depth 0)
    576: if (eDomainType != DOMAIN_AIR)
    578: if (pPlot->isWater())
    580: else
    589: if (eOwner == NO_PLAYER)
    610: return compareRatio;
    calls: CvSelectionGroup::getDomainType() const; CvPlot::isWater() const; CvSelectionGroupAI::AI_sumStrength(CvPlot const*, DomainTypes, bool, bool) const; CvSelectionGroup::getOwnerINLINE() const; CvSelectionGroup::getHeadOwner() const; CvPlot::AI_sumStrength(PlayerTypes, PlayerTypes, DomainTypes, bool, bool, bool) const

## CvUnit::setAttackPlot(CvPlot const*, bool) [9812] CvUnit.cpp:11449-11465 (depth 1, from CvUnit::attack(CvPlot*, bool))
    11450: if (getAttackPlot() != pNewValue)
    11452: if (pNewValue != NULL)
    11457: else
    calls: CvUnit::getAttackPlot() const; CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const

## CvUnit::updateCombat(bool) [9994] CvUnit.cpp:1415-1871 (depth 1, from CvUnit::attack(CvPlot*, bool))
    1420: if (GC.getDCM_STACK_ATTACK())
    1423: return;
    1435: if (getCombatTimer() > 0)
    1439: if (getCombatTimer() > 0)
    1441: return;
    1443: else
    1451: if (pPlot == NULL)
    1453: return;
    1456: if (getDomainType() == DOMAIN_AIR)
    1459: return;
    1463: if (bFinish)
    1467: else
    1472: if (pDefender == NULL)
    1477: getGroup()->groupMove(pPlot, true, ((canAdvance(pPlot, 0)) ? this : NULL));
    1481: return;
    1485: if (!bQuick)
    1493: if (!bFinish)
    1495: if (!isFighting())
    1497: if (plot()->isFighting() || pPlot->isFighting())
    1499: return;
    1506: if (newDirection != NO_DIRECTION)
    1513: if (newDirection != NO_DIRECTION)
    1526: if (bFocused)
    1535: gDLL->getInterfaceIFace()->lookAt(lookAtPoint, (((getOwnerINLINE() != GC.getGameINLINE().getActivePlayer()) || gDLL->getGraphicOption(GRAPHICOPTION_NO_COMBAT_ZOOM)) ? CAMERALOOKAT_BATTLE : CAMERALOOKAT_BATTLE_ZOOM_IN), attackDirection);
    1537: else
    1541: if (BARBARIAN_PLAYER != eAttacker)
    1545: else
    1559: if (!pDefender->canDefend())
    1561: if (!bVisible)
    1565: else
    1584: else
    1594: if (!bVisible)
    1598: else
    1604: if (isRanged() && pDefender->isRanged())
    1609: else
    1621: if (pPlot->isActiveVisible(false))
    1630: if (bFinish)
    1632: if (bVisible)
    1634: if (isCombatFocus() && gDLL->getInterfaceIFace()->isCombatFocus())
    1636: if (getOwnerINLINE() == GC.getGameINLINE().getActivePlayer())
    1652: if (isDead())
    1654: if (isBarbarian())
    1659: if (!m_pUnitInfo->isHiddenNationality() && !pDefender->getUnitInfo().isHiddenNationality())
    1674: if (GC.getDefineINT("IDW_ENABLED"))
    1695: if (GC.getDefineINT("IDW_ENABLED"))
    1712: else if (pDefender->isDead())
    1714: if (pDefender->isBarbarian())
    1719: if (!m_pUnitInfo->isHiddenNationality() && !pDefender->getUnitInfo().isHiddenNationality())
    1735: if (GC.getDefineINT("IDW_ENABLED"))
    1749: if (getVisualOwner(pDefender->getTeam()) != getOwnerINLINE())
    1753: else
    1763: if (GC.getDefineINT("IDW_ENABLED"))
    1782: if (isSuicide())
    1789: else
    1791: bAdvance = canAdvance(pPlot, ((pDefender->canDefend()) ? 1 : 0));
    1793: if (bAdvance)
    1795: if (!isNoCapture())
    1805: if (!bAdvance)
    1818: if( getGroup() != NULL )
    1820: if (pPlot->getNumVisibleEnemyDefenders(this) == 0)
    1822: getGroup()->groupMove(pPlot, true, ((bAdvance) ? this : NULL));
    1833: else
    1848: if (GC.getDefineINT("IDW_ENABLED"))
    1850: if (!canMove() || !isBlitz())
    1852: if (IsSelected())
    1854: if (gDLL->getInterfaceIFace()->getLengthSelectionList() > 1)
    calls: CvGlobals::getDCM_STACK_ATTACK(); CvGlobals::getInstance(); CvUnit::updateStackCombat(bool); CvWString::CvWString(); CvUnit::getCombatTimer() const; CvUnit::changeCombatTimer(int); CvWString::~CvWString(); CvUnit::getAttackPlot() const; CvUnit::getDomainType() const; CvUnit::updateAirStrike(CvPlot*, bool, bool); CvUnit::getCombatUnit() const; CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const; CvUnit::getOwnerINLINE() const; CvUnit::setAttackPlot(CvPlot const*, bool); CvUnit::setCombatUnit(CvUnit*, bool); CvSelectionGroup::groupMove(CvPlot*, bool, CvUnit*, bool); CvUnit::getGroup() const; CvUnit::canAdvance(CvPlot const*, int) const; CvSelectionGroup::clearMissionQueue(); CvUnit::isCombatVisible(CvUnit const*) const; CvUnit::isFighting() const; CvPlot::isFighting() const; CvUnit::plot() const; CvUnit::setMadeAttack(bool); estimateDirection(CvPlot const*, CvPlot const*); CvUnit::setFacingDirection(DirectionTypes); warLogCombat(CvUnit*, CvUnit*); CvDLLInterfaceIFaceBase::isCombatFocus(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvUnit::isCombatFocus() const; directionXY(CvPlot const*, CvPlot const*); NiPoint2::NiPoint2(float, float); NiPoint3::NiPoint3(float, float, float); CvGlobals::getPLOT_SIZE(); CvPlot::getPoint() const; NiPoint3::Unitize(); CvDLLInterfaceIFaceBase::lookAt(…); CvDLLUtilityIFaceBase::getGraphicOption(…); CvGame::getActivePlayer() const; CvGlobals::getGameINLINE(); CvUnit::getVisualOwner(TeamTypes) const; CvUnit::getTeam() const; CvDLLUtilityIFaceBase::getText(…); CvPlayer::getNameKey() const; CvPlayerAI::getPlayer(PlayerTypes); CvWString::CvWString(char const*); CvWString::operator=(CvWString const&); CvDLLInterfaceIFaceBase::addMessage(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvWString::CvWString(CvWString const&); CvUnit::getButton() const; CvUnit::canDefend(CvPlot const*) const; CvMissionDefinition::CvMissionDefinition(); CvDLLUtilityIFaceBase::getSecsPerTurn(…); CvMissionDefinition::setMissionTime(float); CvMissionDefinition::setMissionType(MissionTypes); CvMissionDefinition::setUnit(BattleUnitTypes, CvUnit*); CvMissionDefinition::setPlot(CvPlot const*); addEntityMission(CvMissionDefinition const*); CvGlobals::getMissionInfo(MissionTypes); CvMissionInfo::getTime() const; CvUnit::setCombatTimer(int); CvGame::incrementTurnTimer(int); CvGlobals::getMAX_HIT_POINTS(); CvUnit::setDamage(int, PlayerTypes, bool); CvBattleDefinition::CvBattleDefinition(); CvBattleDefinition::setDamage(BattleUnitTypes, BattleTimeTypes, int); CvUnit::getDamage() const; CvUnit::resolveCombat(CvUnit*, CvPlot*, CvBattleDefinition&); CvBattleDefinition::setAdvanceSquare(bool); CvUnit::isRanged() const; CvBattleDefinition::getDamage(BattleUnitTypes, BattleTimeTypes) const; CvBattleDefinition::addDamage(BattleUnitTypes, BattleTimeTypes, int); CvUnit::planBattle(CvBattleDefinition&) const; CvPlot::isActiveVisible(bool) const; CvDLLEntity::ExecuteMove(float, bool); CvBattleDefinition::~CvBattleDefinition(); CvDLLInterfaceIFaceBase::releaseLockedCamera(…); CvDLLEntityIFaceBase::RemoveUnitFromBattle(…); CvDLLUtilityIFaceBase::getEntityIFace(…); CvUnit::NotifyEntity(MissionTypes); CvUnit::isDead() const; CvUnit::isBarbarian() const; CvPlayer::changeWinsVsBarbs(int); CvUnitInfo::isHiddenNationality() const; CvUnit::getUnitInfo() const; CvGlobals::getDefineINT(char const*) const; CvTeam::changeWarWeariness(TeamTypes, CvPlot const&, int); CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_changeWarSuccess(TeamTypes, int); CvUnit::getNameKey() const; CvUnit::doVictoryInfluence(CvUnit*, bool, bool); CvWString::Format(unsigned short const*, ...); CvGame::getCurrentEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getAudioUnitDefeatScript() const; CvUnit::getVisualCivAdjective(TeamTypes) const; CvEraInfo::getAudioUnitVictoryScript() const; CvEventReporter::getInstance(); CvEventReporter::combatResult(CvUnit*, CvUnit*); CvUnit::isSuicide() const; CvUnit::kill(bool, PlayerTypes); CvUnit::isNoCapture() const; CvUnit::setCapturingPlayer(PlayerTypes); CvGlobals::getMOVE_DENOMINATOR(); CvPlot::movementCost(CvUnit const*, CvPlot const*) const; CvUnit::changeMoves(int); CvUnit::checkRemoveSelectionAfterAttack(); CvPlot::getNumVisibleEnemyDefenders(CvUnit const*) const; CvUnit::isBlitz() const; CvUnit::canMove() const; CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::getLengthSelectionList(…); CvDLLInterfaceIFaceBase::removeFromSelectionList(…)

## getUnit(IDInfo) [2677] CvGameCoreUtils.cpp:212-219 (depth 1, from CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const)
    213: if ((unit.eOwner >= 0) && unit.eOwner < MAX_PLAYERS)
    215: return (GET_PLAYER((PlayerTypes)unit.eOwner).getUnit(unit.iID));
    218: return NULL;
    calls: CvPlayer::getUnit(int) const; CvPlayerAI::getPlayer(PlayerTypes)

## CvUnit::isInvisible(TeamTypes, bool, bool) const [9730] CvUnit.cpp:10071-10098 (depth 1, from CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const)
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

## CvUnit::isEnemy(TeamTypes, CvPlot const*) const [9989] CvUnit.cpp:14075-14082 (depth 1, from CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const)
    14076: if (NULL == pPlot)
    14081: return (atWar(GET_PLAYER(getCombatOwner(eTeam, pPlot)).getTeam(), eTeam));
    calls: CvUnit::plot() const; atWar(TeamTypes, TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getCombatOwner(TeamTypes, CvPlot const*) const

## CvUnit::isPotentialEnemy(TeamTypes, CvPlot const*) const [9990] CvUnit.cpp:14085-14092 (depth 1, from CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const)
    14086: if (NULL == pPlot)
    14091: return (::isPotentialEnemy(GET_PLAYER(getCombatOwner(eTeam, pPlot)).getTeam(), eTeam));
    calls: CvUnit::plot() const; isPotentialEnemy(TeamTypes, TeamTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getCombatOwner(TeamTypes, CvPlot const*) const

## CvUnit::canMove() const [10233] CvUnit.cpp:8623-8640 (depth 1, from CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const)
    8624: if (isDead())
    8626: return false;
    8629: if (getMoves() >= maxMoves())
    8631: return false;
    8634: if (getImmobileTimer() > 0)
    8636: return false;
    8639: return true;
    calls: CvUnit::isDead() const; CvUnit::getMoves() const; CvUnit::maxMoves() const; CvUnit::getImmobileTimer() const

## CvUnit::isBetterDefenderThan(CvUnit const*, CvUnit const*, int*) const [10066] CvUnit.cpp:2125-2311 (depth 1, from CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const)
    2129: if (pDefender == NULL)
    2131: return true;
    2135: if (NULL != pAttacker)
    2140: if (canCoexistWithEnemyUnit(eAttackerTeam))
    2142: return false;
    2145: if (!canDefend())
    2147: return false;
    2150: if (canDefend() && !(pDefender->canDefend()))
    2152: return true;
    2155: if (pAttacker)
    2157: if (isTargetOf(*pAttacker) && !pDefender->isTargetOf(*pAttacker))
    2159: return true;
    2162: if (!isTargetOf(*pAttacker) && pDefender->isTargetOf(*pAttacker))
    2164: return false;
    2167: if (pAttacker->canAttack(*pDefender) && !pAttacker->canAttack(*this))
    2169: return false;
    2172: if (pAttacker->canAttack(*this) && !pAttacker->canAttack(*pDefender))
    2174: return true;
    2181: if (GC.getLFBEnable())
    2182: return LFBisBetterDefenderThan(pDefender, pAttacker, pBestDefenderRank);
    2186: if (::isWorldUnitClass(getUnitClassType()))
    2191: if (NULL == pAttacker)
    2193: if (pDefender->collateralDamage() > 0)
    2199: if (pDefender->currInterceptionProbability() > 0)
    2205: else
    2207: if (!(pAttacker->immuneToFirstStrikes()))
    2218: if (immuneToFirstStrikes())
    2234: for (uint i = 0; i < aCargoUnits.size(); ++i)
    2241: if (::isWorldUnitClass(pDefender->getUnitClassType()))
    2246: if (NULL == pAttacker)
    2248: if (collateralDamage() > 0)
    2254: if (currInterceptionProbability() > 0)
    2260: else
    2262: if (!(pAttacker->immuneToFirstStrikes()))
    2273: if (pDefender->immuneToFirstStrikes())
    2288: for (uint i = 0; i < aCargoUnits.size(); ++i)
    2294: if (iOurDefense == iTheirDefense)
    2296: if (NO_UNIT == getLeaderUnitType() && NO_UNIT != pDefender->getLeaderUnitType())
    2300: else if (NO_UNIT != getLeaderUnitType() && NO_UNIT == pDefender->getLeaderUnitType())
    2304: else if (isBeforeUnitCycle(this, pDefender))
    2310: return (iOurDefense > iTheirDefense);
    calls: CvUnit::getTeam() const; CvUnit::canCoexistWithEnemyUnit(TeamTypes) const; CvUnit::canDefend(CvPlot const*) const; CvUnit::isTargetOf(CvUnit const&) const; CvUnit::canAttack(CvUnit const&) const; CvGlobals::getLFBEnable(); CvGlobals::getInstance(); CvUnit::LFBisBetterDefenderThan(CvUnit const*, CvUnit const*, int*) const; CvUnit::plot() const; CvUnit::currCombatStr(CvPlot const*, CvUnit const*, CombatDetails*) const; isWorldUnitClass(UnitClassTypes); CvUnit::getUnitClassType() const; CvUnit::collateralDamage() const; CvUnit::currInterceptionProbability() const; CvUnit::immuneToFirstStrikes() const; CvUnit::firstStrikes() const; CvUnit::chanceFirstStrikes() const; CvGlobals::getCOMBAT_DAMAGE(); CvUnitInfo::getAssetValue() const; CvUnit::getUnitInfo() const; CvUnit::getCargoUnits(std::vector<CvUnit*, std::allocator<CvUnit*>>&) const; CvUnit::getLeaderUnitType() const; isBeforeUnitCycle(CvUnit const*, CvUnit const*)

## CvSelectionGroup::getDomainType() const [8753] CvSelectionGroup.cpp:4228-4241 (depth 1, from CvSelectionGroupAI::AI_compareStacks(CvPlot const*, bool, bool, bool) const)
    4233: if (pHeadUnit != NULL)
    4235: return getHeadUnit()->getDomainType();
    4237: else
    4239: return NO_DOMAIN;
    calls: CvSelectionGroup::getHeadUnit() const; CvUnit::getDomainType() const

## CvSelectionGroupAI::AI_sumStrength(CvPlot const*, DomainTypes, bool, bool) const [8898] CvSelectionGroupAI.cpp:614-645 (depth 1, from CvSelectionGroupAI::AI_compareStacks(CvPlot const*, bool, bool, bool) const)
    621: while (pUnitNode != NULL)
    626: if (!pLoopUnit->isDead())
    629: if (pLoopUnit->getDomainType() == DOMAIN_AIR)
    631: else
    634: if (!bCheckCanAttack || bCanAttack)
    636: if (!bCheckCanMove || pLoopUnit->canMove())
    637: if (!bCheckCanMove || pAttackedPlot == NULL || pLoopUnit->canMoveInto(pAttackedPlot, true, true))
    638: if (eDomainType == NO_DOMAIN || pLoopUnit->getDomainType() == eDomainType)
    644: return strSum;
    calls: CvSelectionGroup::headUnitNode() const; getUnit(IDInfo); CvSelectionGroup::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::isDead() const; CvUnit::getDomainType() const; CvUnit::canAirAttack() const; CvUnit::canAttack() const; CvUnit::canMove() const; CvUnit::canMoveInto(CvPlot const*, bool, bool, bool) const; CvUnit::currEffectiveStr(CvPlot const*, CvUnit const*, CombatDetails*) const

## CvSelectionGroup::getHeadOwner() const [8811] CvSelectionGroup.cpp:6084-6095 (depth 1, from CvSelectionGroupAI::AI_compareStacks(CvPlot const*, bool, bool, bool) const)
    6089: if (pHeadUnit != NULL)
    6091: return pHeadUnit->getOwnerINLINE();
    6094: return NO_PLAYER;
    calls: CvSelectionGroup::getHeadUnit() const; CvUnit::getOwnerINLINE() const

## CvPlot::AI_sumStrength(PlayerTypes, PlayerTypes, DomainTypes, bool, bool, bool) const [8221] CvPlot.cpp:2805-2843 (depth 1, from CvSelectionGroupAI::AI_compareStacks(CvPlot const*, bool, bool, bool) const)
    2812: while (pUnitNode != NULL)
    2817: if ((eOwner == NO_PLAYER) || (pLoopUnit->getOwnerINLINE() == eOwner))
    2819: if ((eAttackingPlayer == NO_PLAYER) || !(pLoopUnit->isInvisible(GET_PLAYER(eAttackingPlayer).getTeam(), false)))
    2821: if (!bTestAtWar || (eAttackingPlayer == NO_PLAYER) || atWar(GET_PLAYER(eAttackingPlayer).getTeam(), pLoopUnit->getTeam()))
    2823: if (!bTestPotentialEnemy || (eAttackingPlayer == NO_PLAYER) || pLoopUnit->isPotentialEnemy(GET_PLAYER(eAttackingPlayer).getTeam(), this))
    2827: if (eDomainType == NO_DOMAIN || (pLoopUnit->getDomainType() == eDomainType))
    2831: if (bDefensiveBonuses)
    2842: return strSum;
    calls: CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getOwnerINLINE() const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::isInvisible(TeamTypes, bool, bool) const; atWar(TeamTypes, TeamTypes); CvUnit::getTeam() const; CvUnit::isPotentialEnemy(TeamTypes, CvPlot const*) const; CvUnit::getDomainType() const; CvUnit::currEffectiveStr(CvPlot const*, CvUnit const*, CombatDetails*) const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvPlot::headUnitNode() const [8480] CvPlot.cpp:8742-8744 (depth 1)
    CvPlot::nextUnitNode(CLLNode<IDInfo>*) const [8478] CvPlot.cpp:8730-8732 (depth 1)
    CvUnit::getOwnerINLINE() const [10302] CvUnit.h:688-690 (depth 1)
    CvPlayer::getTeam() const [7181] CvPlayer.cpp:12846-12848 (depth 1)
    CvPlayerAI::getPlayer(PlayerTypes) [8150] CvPlayerAI.h:129-133 (depth 1)
    CvUnit::isCargo() const [9934] CvUnit.cpp:12405-12407 (depth 1)
    CvUnit::getDamage() const [9795] CvUnit.cpp:11229-11231 (depth 1)
    CvUnit::getDomainType() const [10222] CvUnit.cpp:8559-8561 (depth 1)
    CvUnit::airCombatLimit() const [10281] CvUnit.cpp:9684-9686 (depth 1)
    CvPlot::isWater() const [8351] CvPlot.cpp:5275-5277 (depth 1)
    CvSelectionGroup::getOwnerINLINE() const [8847] CvSelectionGroup.h:150-152 (depth 1)