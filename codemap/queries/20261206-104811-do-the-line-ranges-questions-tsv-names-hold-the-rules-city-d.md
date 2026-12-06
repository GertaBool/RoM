# Query: do the line ranges questions.tsv names hold the rules: city defence heal in doTurn, war weariness changes in updateCombat, free experience and promotions in CvUnit::init

From CvCity::doTurn(), CvUnit::init(int, UnitTypes, UnitAITypes, PlayerTypes, int, int, DirectionTypes), CvUnit::updateCombat(bool); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvCity::doTurn() [475] (5086 below); CvUnit::init(int, UnitTypes, UnitAITypes, PlayerTypes, int, int, DirectionTypes) [9731] (5006 below); CvUnit::updateCombat(bool) [9994] (5006 below)

## CvCity::doTurn() [475] CvCity.cpp:1230-1422 (depth 0)
    1236: if (!isBombarded())
    1270: if (!isDisorder())
    1272: for (iI = 0; iI < NUM_CITY_PLOTS; iI++)
    1276: if (pLoopPlot != NULL)
    1278: if (pLoopPlot->getWorkingCity() == this)
    1280: if (pLoopPlot->isBeingWorked())
    1289: if (getCultureUpdateTimer() > 0)
    1294: if (getOccupationTimer() > 0)
    1299: if (getHurryAngerTimer() > 0)
    1309: if( getRevRequestAngerTimer() > 0 )
    1314: if (getRevSuccessTimer() > 0)
    1322: if (getConscriptAngerTimer() > 0)
    1327: if (getDefyResolutionAngerTimer() > 0)
    1332: if (getHappinessTimer() > 0)
    1337: if (getEspionageHealthCounter() > 0)
    1342: if (getEspionageHappinessCounter() > 0)
    1347: if (isOccupation() || (angryPopulation() > 0) || (healthRate() < 0))
    1351: else if ((getPopulation() >= GC.getDefineINT("WE_LOVE_THE_KING_POPULATION_MIN_POPULATION")) && (GC.getGameINLINE().getSorenRandNum(GC.getDefineINT("WE_LOVE_THE_KING_RAND"), "Do We Love The King?") < getPopulation()))
    1355: else
    1370: for (iI = 0; iI < NUM_YIELD_TYPES; iI++)
    1377: for (iJ = 0; iJ < NUM_CITY_PLOTS; iJ++)
    1379: if (isWorkingPlot(iJ))
    1383: if (pPlot != NULL)
    1390: for (iJ = 0; iJ < GC.getNumSpecialistInfos(); iJ++)
    1395: for (iJ = 0; iJ < GC.getNumBuildingInfos(); iJ++)
    1406: for (iI = 0; iI < NUM_COMMERCE_TYPES; iI++)
    1415: for (iI = 0; iI < GC.getNumBonusInfos(); iI++)
    1417: FAssert(isNoBonus((BonusTypes)iI) || getNumBonuses((BonusTypes)iI) >= ((isConnectedToCapital()) ? (GET_PLAYER(getOwnerINLINE()).getBonusImport((BonusTypes)iI) - GET_PLAYER(getOwnerINLINE()).getBonusExport((BonusTypes)iI)) : 0));
    calls: CvCity::isBombarded() const; CvCity::changeDefenseDamage(int); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvCity::getDefenseDamage() const; CvCity::setLastDefenseDamage(int); CvCity::setBombarded(bool); CvCity::setPlundered(bool); CvCity::setDrafted(bool); CvCity::setAirliftTargeted(bool); CvCity::setCurrAirlift(int); CvCity::AI_doTurn(…); CvCity::doCheckProduction(); CvCity::doGrowth(); CvCity::doCulture(); CvCity::doPlotCulture(bool, PlayerTypes, int); CvCity::getCommerceRate(CommerceTypes) const; CvCity::getOwnerINLINE() const; CvCity::doProduction(bool); CvCity::doDecay(); CvCity::doReligion(); CvCity::doGreatPeople(); CvCity::doMeltdown(); CvCity::updateEspionageVisibility(bool); CvCity::isDisorder() const; CvCity::getCityIndexPlot(int) const; CvPlot::getWorkingCity() const; CvPlot::isBeingWorked() const; CvPlot::doImprovement(); CvCity::getCultureUpdateTimer() const; CvCity::changeCultureUpdateTimer(int); CvCity::getOccupationTimer() const; CvCity::changeOccupationTimer(int); CvCity::getHurryAngerTimer() const; CvCity::changeHurryAngerTimer(int); CvCity::getRevRequestAngerTimer() const; CvCity::changeRevRequestAngerTimer(int); CvCity::getRevSuccessTimer() const; CvCity::changeRevSuccessTimer(int); CvCity::getConscriptAngerTimer() const; CvCity::changeConscriptAngerTimer(int); CvCity::getDefyResolutionAngerTimer() const; CvCity::changeDefyResolutionAngerTimer(int); CvCity::getHappinessTimer() const; CvCity::changeHappinessTimer(int); CvCity::getEspionageHealthCounter() const; CvCity::changeEspionageHealthCounter(int); CvCity::getEspionageHappinessCounter() const; CvCity::changeEspionageHappinessCounter(int); CvCity::angryPopulation(int) const; CvCity::healthRate(bool, int) const; CvCity::isOccupation() const; CvCity::setWeLoveTheKingDay(bool); CvCity::getPopulation() const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvEventReporter::getInstance(); CvEventReporter::cityDoTurn(CvCity*, PlayerTypes); CvCityAI::AI_doTurn()

## CvUnit::init(int, UnitTypes, UnitAITypes, PlayerTypes, int, int, DirectionTypes) [9731] CvUnit.cpp:101-267 (depth 0)
    112: if(eFacingDirection == NO_DIRECTION)
    114: else
    136: if (iUnitName < iNumNames)
    140: for (iI = 0; iI < iNumNames; iI++)
    144: if (!GC.getGameINLINE().isGreatPersonBorn(szName))
    148: break;
    163: if (m_pUnitInfo->getNukeRange() != -1)
    168: if (m_pUnitInfo->isMilitarySupport())
    177: for (iI = 0; iI < GC.getNumPromotionInfos(); iI++)
    179: if (m_pUnitInfo->getFreePromotions(iI))
    186: for (iI = 0; iI < GC.getNumTraitInfos(); iI++)
    188: if (GET_PLAYER(getOwnerINLINE()).hasTrait((TraitTypes)iI))
    190: for (iJ = 0; iJ < GC.getNumPromotionInfos(); iJ++)
    192: if (GC.getTraitInfo((TraitTypes) iI).isFreePromotion(iJ))
    194: if ((getUnitCombatType() != NO_UNITCOMBAT) && GC.getTraitInfo((TraitTypes) iI).isFreePromotionUnitCombat(getUnitCombatType()))
    203: if (NO_UNITCOMBAT != getUnitCombatType())
    205: for (iJ = 0; iJ < GC.getNumPromotionInfos(); iJ++)
    207: if (GET_PLAYER(getOwnerINLINE()).isFreePromotion(getUnitCombatType(), (PromotionTypes)iJ))
    214: if (NO_UNITCLASS != getUnitClassType())
    216: for (iJ = 0; iJ < GC.getNumPromotionInfos(); iJ++)
    218: if (GET_PLAYER(getOwnerINLINE()).isFreePromotion(getUnitClassType(), (PromotionTypes)iJ))
    225: if (getDomainType() == DOMAIN_LAND)
    227: if (baseCombatStr() > 0)
    229: if ((GC.getGameINLINE().getBestLandUnit() == NO_UNIT) || (baseCombatStr() > GC.getGameINLINE().getBestLandUnitCombat()))
    236: if (getOwnerINLINE() == GC.getGameINLINE().getActivePlayer())
    241: if (isWorldUnitClass((UnitClassTypes)(m_pUnitInfo->getUnitClassType())))
    243: for (iI = 0; iI < MAX_PLAYERS; iI++)
    245: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    247: if (GET_TEAM(getTeam()).isHasMet(GET_PLAYER((PlayerTypes)iI).getTeam()))
    252: else
    calls: CvWString::CvWString(); CvUnit::reset(int, UnitTypes, PlayerTypes, bool); CvUnit::setXY(int, int, bool, bool, bool, bool); CvUnit::setupGraphical(); CvPlot::updateCenterUnit(); CvUnit::plot() const; CvPlot::setFlagDirty(bool); CvGame::getUnitCreatedCount(UnitTypes); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvUnit::getUnitType() const; CvUnitInfo::getNumUnitNames() const; CvGame::getSorenRandNum(int, char const*); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getDLLIFace(); CvUnitInfo::getUnitNames(int) const; CvWString::CvWString(char const*); CvGame::isGreatPersonBorn(CvWString&) const; CvWString::CvWString(CvWString const&); CvUnit::setName(CvWString); CvGame::addGreatPersonBornName(CvWString const&); CvWString::~CvWString(); CvGame::getGameTurn(); CvUnit::setGameTurnCreated(int); CvGame::incrementUnitCreatedCount(UnitTypes); CvGame::incrementUnitClassCreatedCount(UnitClassTypes); CvUnitInfo::getUnitClassType() const; CvTeam::changeUnitClassCount(UnitClassTypes, int); CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvPlayer::changeUnitClassCount(UnitClassTypes, int); CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnitInfo::getExtraCost() const; CvPlayer::changeExtraUnitCost(int); CvUnitInfo::getNukeRange() const; CvPlayer::changeNumNukeUnits(int); CvUnitInfo::isMilitarySupport() const; CvPlayer::changeNumMilitaryUnits(int); CvUnitInfo::getAssetValue() const; CvPlayer::changeAssets(int); CvUnitInfo::getPowerValue() const; CvPlayer::changePower(int); CvGlobals::getNumPromotionInfos(); CvUnitInfo::getFreePromotions(int) const; CvUnit::setHasPromotion(PromotionTypes, bool); CvGlobals::getNumTraitInfos(); CvPlayer::hasTrait(TraitTypes) const; CvGlobals::getTraitInfo(TraitTypes); CvTraitInfo::isFreePromotion(int) const; CvTraitInfo::isFreePromotionUnitCombat(int) const; CvUnit::getUnitCombatType() const; CvPlayer::isFreePromotion(UnitCombatTypes, PromotionTypes) const; CvUnit::getUnitClassType() const; CvPlayer::isFreePromotion(UnitClassTypes, PromotionTypes) const; CvUnit::getDomainType() const; CvUnit::baseCombatStr() const; CvGame::getBestLandUnit() const; CvGame::getBestLandUnitCombat() const; CvGame::setBestLandUnit(UnitTypes); CvGame::getActivePlayer() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); isWorldUnitClass(UnitClassTypes); CvPlayer::isAlive() const; CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvPlayer::getNameKey() const; CvWString::operator=(CvWString const&); CvUnit::getNameKey() const; CvDLLInterfaceIFaceBase::addMessage(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvUnit::getButton() const; CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvGame::addReplayMessage(ReplayMessageTypes, PlayerTypes, CvWString, int, int, ColorTypes); CvUnit::AI_init(…); CvEventReporter::getInstance(); CvEventReporter::unitCreated(CvUnit*); CvUnitAI::AI_init(UnitAITypes)

## CvUnit::updateCombat(bool) [9994] CvUnit.cpp:1415-1871 (depth 0)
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
