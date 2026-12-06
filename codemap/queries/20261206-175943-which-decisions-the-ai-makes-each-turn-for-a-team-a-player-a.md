# Query: Which decisions the AI makes each turn for a team, a player, a city and a unit

From CvTeamAI::AI_doTurnPost(), CvPlayerAI::AI_doTurnPre(), CvPlayerAI::AI_doTurnPost(), CvPlayerAI::AI_doTurnUnitsPre(), CvPlayerAI::AI_doTurnUnitsPost(), CvCityAI::AI_doTurn(), CvUnitAI::AI_update(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 7 functions.

Not expanded (calls below depth 0): CvTeamAI::AI_doTurnPost() [9601] (5068 below); CvPlayerAI::AI_doTurnPre() [8072] (5078 below); CvPlayerAI::AI_doTurnPost() [8093] (5066 below); CvPlayerAI::AI_doTurnUnitsPre() [8094] (843 below); CvPlayerAI::AI_doTurnUnitsPost() [8095] (5866 below); CvCityAI::AI_doTurn() [1176] (5026 below); CvUnitAI::AI_update() [10409] (5345 below)

## CvTeamAI::AI_doTurnPost() [9601] CvTeamAI.cpp:189-210 (depth 0)
    194: if (isHuman())
    196: return;
    199: if (isBarbarian())
    201: return;
    204: if (isMinorCiv())
    206: return;
    calls: CvTeamAI::AI_updateWorstEnemy(); CvTeamAI::AI_updateAreaStragies(bool); CvTeam::isHuman() const; CvTeam::isBarbarian() const; CvTeam::isMinorCiv() const; CvTeamAI::AI_doWar()

## CvPlayerAI::AI_doTurnPre() [8072] CvPlayerAI.cpp:432-505 (depth 0)
    459: if (isHuman())
    461: return;
    496: if (isBarbarian())
    498: return;
    501: if (isMinorCiv())
    503: return;
    calls: CvPlayerAI::AI_invalidateCloseBordersAttitudeCache(); CvPlayerAI::AI_doCounter(); CvPlayerAI::AI_invalidateAttitudeCache(); CvPlayerAI::AI_updateBonusValue(); CvPlayerAI::AI_doEnemyUnitData(); CvPlayer::isHuman() const; AIStrategicContextPolicy::Snapshot::Snapshot(); CvPlayerAI::AI_updateAgenda(bool); CvPlayerAI::AI_doResearch(); CvPlayerAI::AI_doCommerce(); CvPlayerAI::AI_doMilitary(); CvPlayerAI::AI_doCivics(); CvPlayerAI::AI_doReligion(); CvPlayerAI::AI_setPushReligiousVictory(); CvPlayerAI::AI_setConsiderReligiousVictory(); CvPlayerAI::AI_setHasInquisitionTarget(); CvPlayerAI::AI_doCheckFinancialTrouble(); CvPlayer::isBarbarian() const; CvPlayer::isMinorCiv() const

## CvPlayerAI::AI_doTurnPost() [8093] CvPlayerAI.cpp:545-579 (depth 0)
    548: if (isHuman())
    550: return;
    553: if (isBarbarian())
    555: return;
    558: if (isMinorCiv())
    560: return;
    575: for (int i = 0; i < GC.getNumVictoryInfos(); ++i)
    calls: CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvPlayer::isMinorCiv() const; CvPlayerAI::AI_doDiplo(); CvGlobals::getNumVictoryInfos(); CvGlobals::getInstance(); CvPlayerAI::AI_launch(VictoryTypes)

## CvPlayerAI::AI_doTurnUnitsPre() [8094] CvPlayerAI.cpp:583-623 (depth 0)
    593: if (bSettlerActive || m_iFoundValuesCacheTurn < 0 || GC.getGameINLINE().getGameTurn() - m_iFoundValuesCacheTurn >= iFoundValueInterval)
    602: if (GET_TEAM(getTeam()).getAnyWarPlanCount(true) > 0 || GC.getGameINLINE().getSorenRandNum(8, "AI Update Area Targets") == 0)
    609: if (isHuman())
    611: return;
    614: if (isBarbarian())
    616: return;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvPlayerAI::AI_getNumTrainAIUnits(UnitAITypes) const; CvGame::getGameTurn(); CvGlobals::getGameINLINE(); CvPlayerAI::AI_updateFoundValues(bool) const; CvPlayer::getTeam() const; CvTeam::getAnyWarPlanCount(bool) const; CvTeamAI::getTeam(TeamTypes); CvGame::getSorenRandNum(int, char const*); CvPlayerAI::AI_updateAreaTargets(); CvPlayer::isHuman() const; CvPlayer::isBarbarian() const

## CvPlayerAI::AI_doTurnUnitsPost() [8095] CvPlayerAI.cpp:627-919 (depth 0)
    636: if (!isHuman() || isOption(PLAYEROPTION_AUTO_PROMOTION))
    638: for(pLoopUnit = firstUnit(&iLoop); pLoopUnit != NULL; pLoopUnit = nextUnit(&iLoop))
    644: if (isHuman())
    646: return;
    657: int iUpgradeWishlist = AI_goldToUpgradeAllUnits() / (bAtWar ? 1 : 2);
    662: if( AI_isFinancialTrouble() )
    675: if (isAICunning(AI_CUNNING_TACTICAL_MASTERY) && getGold() > 0)
    679: for (pLoopUnit = firstUnit(&iLoop); pLoopUnit != NULL; pLoopUnit = nextUnit(&iLoop))
    681: if (!pLoopUnit->canFight() || pLoopUnit->isAnimal())
    683: continue;
    688: if (pPlot->isCity() && AI_getAnyPlotDanger(pPlot, 2, false))
    691: if (pPlot->getBestDefender(getID()) == pLoopUnit)
    696: else if (AI_getAnyPlotDanger(pPlot, 3, false) || (bAtWar && pPlot->getOwnerINLINE() != getID()))
    701: if (pLoopUnit->getExperience() >= 5 || pLoopUnit->getLevel() >= 3)
    706: if (GC.getUnitClassInfo(pLoopUnit->getUnitClassType()).getMaxPlayerInstances() > 0)
    711: if (iPriority >= 100)
    719: for (size_t iIdx = 0; iIdx < aCandidates.size(); ++iIdx)
    722: if (!bThreatened && (iStartingGold - getGold()) >= iUpgradeBudget)
    724: break;
    727: if (pTarget != NULL)
    735: for (iPass = 0; iPass < 4; iPass++)
    737: for(pLoopUnit = firstUnit(&iLoop); pLoopUnit != NULL; pLoopUnit = nextUnit(&iLoop))
    742: switch (iPass)
    744: case 0:
    747: if (AI_unitImpassableCount(pLoopUnit->getUnitType()) > 0)
    751: break;
    752: case 1:
    754: if (pUnitPlot->isCity())
    756: if (pUnitPlot->getBestDefender(getID()) == pLoopUnit)
    770: if (!bValid && (pLastUpgradePlot != pUnitPlot) && ((AI_getAnyPlotDanger(pUnitPlot, 1, false))))
    780: break;
    781: case 2:
    796: if ( (pLoopUnit->cargoSpace() > 0) && (pLoopUnit->specialCargo() == NO_SPECIALUNIT) )
    801: if ( pLoopUnit->AI_getUnitAIType() == UNITAI_ESCORT_SEA )
    809: break;
    810: case 3:
    826: break;
    827: default:
    829: break;
    832: if (bValid)
    835: if (!bNoDisband)
    838: if (pLoopUnit->canFight() && !(pLoopUnit->isAnimal()))
    843: if (pPlotCity != NULL && pPlotCity->getOwnerINLINE() == getID())
    849: if (iCityExp > 0)
    851: if ((iExp == 0) || (iExp < (iCityExp + 1) / 2))
    858: if ((pLoopUnit->getDomainType() != DOMAIN_LAND) || pLoopUnit->plot()->plotCount(PUF_isMilitaryHappiness, -1, -1, getID()) > 1)
    863: if ((calculateUnitCost() > 0) && !AI_getAnyPlotDanger( pLoopUnit->plot(), 2, false))
    879: if (!bKilled)
    887: if (isBarbarian())
    889: return;
    897: if( gPlayerLogLevel > 2 )
    899: if( iStartingGold - getGold() > 0 )
    calls: CvPlayer::isOption(PlayerOptionTypes) const; CvPlayer::isHuman() const; CvPlayer::firstUnit(int*, bool) const; CvPlayer::nextUnit(int*, bool) const; CvUnit::AI_promote(…); CvPlayer::getTeam() const; CvTeam::getAtWarCount(bool, bool) const; CvTeamAI::getTeam(TeamTypes); CvPlayer::getGold() const; CvPlayerAI::AI_goldTarget() const; CvPlayerAI::AI_goldToUpgradeAllUnits(int) const; CvPlayerAI::AI_isFinancialTrouble() const; isAICunning(int); CvUnit::isAnimal() const; CvUnit::canFight() const; CvUnit::plot() const; CvPlayerAI::AI_getAnyPlotDanger(CvPlot*, int, bool) const; CvPlot::isCity(bool, TeamTypes) const; CvPlayer::getID() const; CvPlot::getBestDefender(PlayerTypes, PlayerTypes, CvUnit const*, bool, bool, bool) const; CvPlot::getOwnerINLINE() const; CvUnit::getExperience() const; CvUnit::getLevel() const; CvGlobals::getUnitClassInfo(UnitClassTypes); CvGlobals::getInstance(); CvUnitClassInfo::getMaxPlayerInstances() const; CvUnit::getUnitClassType() const; CvUnit::getID() const; CvPlayer::getUnit(int) const; CvUnit::AI_upgrade(…); CvPlayerAI::AI_unitImpassableCount(UnitTypes) const; CvUnit::getUnitType() const; CvUnit::specialCargo() const; CvUnit::cargoSpace() const; CvUnit::AI_getUnitAIType(…); CvPlot::getPlotCity() const; CvCity::getOwnerINLINE() const; CvCity::getFreeExperience() const; CvCity::getDomainFreeExperience(DomainTypes) const; CvUnit::getDomainType() const; CvCity::getUnitCombatFreeExperience(UnitCombatTypes) const; CvUnit::getUnitCombatType() const; PUF_isMilitaryHappiness(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvPlayer::calculateUnitCost() const; CvUnit::kill(bool, PlayerTypes); CvPlayer::isBarbarian() const; logBBAI(char*, ...); CvPlayer::getCivilizationDescription(unsigned int) const; CvPlayerAI::AI_doSplit(); CvUnitAI::AI_promote(); CvUnitAI::AI_upgrade(); CvUnitAI::AI_getUnitAIType() const

## CvCityAI::AI_doTurn() [1176] CvCityAI.cpp:189-244 (depth 0)
    194: if (!isHuman())
    196: for (iI = 0; iI < GC.getNumSpecialistInfos(); iI++)
    202: if (!isHuman())
    226: if (isHuman())
    228: if (isProductionAutomated())
    232: return;
    calls: CvCity::isHuman() const; CvGlobals::getNumSpecialistInfos(); CvGlobals::getInstance(); CvCity::setForceSpecialistCount(SpecialistTypes, int); CvCityAI::AI_stealPlots(); CvCityAI::AI_updateBestBuild(); CvCityAI::AI_updateWorkersNeededHere(); CvCityAI::AI_updateRouteToCity(); CvCity::isProductionAutomated() const; CvCityAI::AI_doHurry(bool); CvCityAI::AI_updateLocalGovernor(); CvCityAI::AI_doPanic(); CvCityAI::AI_doDraft(bool); CvCityAI::AI_doEmphasize()

## CvUnitAI::AI_update() [10409] CvUnitAI.cpp:195-551 (depth 0)
    206: if (GC.getDefineINT("USE_AI_UNIT_UPDATE_CALLBACK") != 0)
    214: if (lResult == 1)
    216: return false;
    220: if (AI_handleSettlerTransport()) return false;
    222: if (getDomainType() == DOMAIN_LAND)
    224: if (plot()->isWater() && !canMoveAllTerrain())
    227: return false;
    229: else
    233: if (pTransportUnit != NULL)
    235: if (pTransportUnit->getGroup()->hasMoved() || (pTransportUnit->getGroup()->headMissionQueueNode() != NULL))
    238: return false;
    244: if (AI_afterAttack())
    246: return false;
    251: if (isAICunning(64) && !getGroup()->isAutomated() && getDomainType() == DOMAIN_LAND && plot()->isCity() && plot()->getOwnerINLINE() == getOwnerINLINE() && canRangeStrike())
    254: if (AI_rangeAttack(1))
    256: return false;
    260: if (getGroup()->isAutomated())
    262: switch (getGroup()->getAutomateType())
    264: case AUTOMATE_BUILD:
    265: if (AI_getUnitAIType() == UNITAI_WORKER)
    269: else if (AI_getUnitAIType() == UNITAI_WORKER_SEA)
    273: else
    277: break;
    279: case AUTOMATE_NETWORK:
    282: break;
    284: case AUTOMATE_CITY:
    287: break;
    289: case AUTOMATE_EXPLORE:
    290: switch (getDomainType())
    292: case DOMAIN_SEA:
    294: break;
    296: case DOMAIN_AIR:
    299: if (pTransportUnit != NULL)
    301: if (pTransportUnit->isAutomated() && pTransportUnit->canMove() && pTransportUnit->getGroup()->getActivityType() != ACTIVITY_HOLD)
    304: break;
    317: break;
    319: case DOMAIN_LAND:
    321: break;
    323: default:
    325: break;
    329: if (hasCargo() && domainCargo() == DOMAIN_AIR && (!canMove() || getGroup()->getActivityType() == ACTIVITY_HOLD))
    333: for (uint i = 0; i < aCargoUnits.size() && isAutomated(); ++i)
    336: if (pCargoUnit->getDomainType() == DOMAIN_AIR)
    338: if (pCargoUnit->canMove())
    346: break;
    348: case AUTOMATE_RELIGION:
    349: if (AI_getUnitAIType() == UNITAI_MISSIONARY)
    353: break;
    355: default:
    357: break;
    361: return !getGroup()->isAutomated();
    363: else
    365: if (AI_operationMove()) return false;
    367: switch (AI_getUnitAIType())
    369: case UNITAI_UNKNOWN:
    371: break;
    373: case UNITAI_ANIMAL:
    375: break;
    377: case UNITAI_SETTLE:
    379: break;
    381: case UNITAI_WORKER:
    383: break;
    385: case UNITAI_ATTACK:
    386: if (isBarbarian())
    390: else
    394: break;
    396: case UNITAI_ATTACK_CITY:
    398: break;
    400: case UNITAI_COLLATERAL:
    402: break;
    404: case UNITAI_PILLAGE:
    406: break;
    408: case UNITAI_RESERVE:
    410: break;
    412: case UNITAI_COUNTER:
    414: break;
    416: case UNITAI_PARADROP:
    418: break;
    420: case UNITAI_CITY_DEFENSE:
    422: break;
    424: case UNITAI_CITY_COUNTER:
    425: case UNITAI_CITY_SPECIAL:
    427: break;
    429: case UNITAI_EXPLORE:
    431: break;
    433: case UNITAI_MISSIONARY:
    435: break;
    437: case UNITAI_PROPHET:
    439: break;
    441: case UNITAI_ARTIST:
    443: break;
    445: case UNITAI_SCIENTIST:
    447: break;
    449: case UNITAI_GENERAL:
    451: break;
    453: case UNITAI_MERCHANT:
    455: break;
    457: case UNITAI_ENGINEER:
    459: break;
    461: case UNITAI_SPY:
    463: break;
    465: case UNITAI_ICBM:
    467: break;
    469: case UNITAI_WORKER_SEA:
    471: break;
    473: case UNITAI_ATTACK_SEA:
    474: if (isBarbarian())
    478: else
    482: break;
    484: case UNITAI_RESERVE_SEA:
    486: break;
    488: case UNITAI_ESCORT_SEA:
    490: break;
    492: case UNITAI_EXPLORE_SEA:
    494: break;
    496: case UNITAI_ASSAULT_SEA:
    498: break;
    500: case UNITAI_SETTLER_SEA:
    502: break;
    504: case UNITAI_MISSIONARY_SEA:
    506: break;
    508: case UNITAI_SPY_SEA:
    510: break;
    512: case UNITAI_CARRIER_SEA:
    514: break;
    516: case UNITAI_MISSILE_CARRIER_SEA:
    518: break;
    520: case UNITAI_PIRATE_SEA:
    522: break;
    524: case UNITAI_ATTACK_AIR:
    526: break;
    528: case UNITAI_DEFENSE_AIR:
    530: break;
    532: case UNITAI_CARRIER_AIR:
    534: break;
    536: case UNITAI_MISSILE_AIR:
    538: break;
    540: case UNITAI_ATTACK_CITY_LEMMING:
    542: break;
    544: default:
    546: break;
    550: return false;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); operator new(unsigned int); CyUnit::CyUnit(CvUnit*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyUnit>(CyUnit*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvUnitAI::AI_handleSettlerTransport(); CvUnit::getDomainType() const; CvPlot::isWater() const; CvUnit::canMoveAllTerrain() const; CvUnit::plot() const; CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvUnit::getGroup() const; CvUnit::getTransportUnit() const; CvSelectionGroup::hasMoved(); CvSelectionGroup::headMissionQueueNode() const; CvUnitAI::AI_afterAttack(); isAICunning(int); CvSelectionGroup::isAutomated(); CvPlot::isCity(bool, TeamTypes) const; CvPlot::getOwnerINLINE() const; CvUnit::canRangeStrike() const; CvUnit::getOwnerINLINE() const; CvUnitAI::AI_rangeAttack(int); CvSelectionGroup::getAutomateType() const; CvUnitAI::AI_getUnitAIType() const; CvUnitAI::AI_workerMove(); CvUnitAI::AI_workerSeaMove(); CvUnitAI::AI_networkAutomated(); CvUnitAI::AI_cityAutomated(); CvUnitAI::AI_exploreSeaMove(); CvSelectionGroup::getActivityType() const; CvUnit::canMove() const; CvUnit::isAutomated() const; CvUnitAI::AI_exploreAirMove(); CvUnitAI::AI_exploreMove(); CvUnit::domainCargo() const; CvUnit::hasCargo() const; CvUnit::getCargoUnits(std::vector<CvUnit*, std::allocator<CvUnit*>>&) const; CvSelectionGroup::setAutomateType(AutomateTypes); CvSelectionGroup::setActivityType(ActivityTypes); CvUnitAI::AI_missionaryMove(); CvUnitAI::AI_operationMove(); CvUnitAI::AI_animalMove(); CvUnitAI::AI_settleMove(); CvUnit::isBarbarian() const; CvUnitAI::AI_barbAttackMove(); CvUnitAI::AI_attackMove(); CvUnitAI::AI_attackCityMove(); CvUnitAI::AI_collateralMove(); CvUnitAI::AI_pillageMove(); CvUnitAI::AI_reserveMove(); CvUnitAI::AI_counterMove(); CvUnitAI::AI_paratrooperMove(); CvUnitAI::AI_cityDefenseMove(); CvUnitAI::AI_cityDefenseExtraMove(); CvUnitAI::AI_prophetMove(); CvUnitAI::AI_artistMove(); CvUnitAI::AI_scientistMove(); CvUnitAI::AI_generalMove(); CvUnitAI::AI_merchantMove(); CvUnitAI::AI_engineerMove(); CvUnitAI::AI_spyMove(); CvUnitAI::AI_ICBMMove(); CvUnitAI::AI_barbAttackSeaMove(); CvUnitAI::AI_attackSeaMove(); CvUnitAI::AI_reserveSeaMove(); CvUnitAI::AI_escortSeaMove(); CvUnitAI::AI_assaultSeaMove(); CvUnitAI::AI_settlerSeaMove(); CvUnitAI::AI_missionarySeaMove(); CvUnitAI::AI_spySeaMove(); CvUnitAI::AI_carrierSeaMove(); CvUnitAI::AI_missileCarrierSeaMove(); CvUnitAI::AI_pirateSeaMove(); CvUnitAI::AI_attackAirMove(); CvUnitAI::AI_defenseAirMove(); CvUnitAI::AI_carrierAirMove(); CvUnitAI::AI_missileAirMove(); CvUnitAI::AI_attackCityLemmingMove()
