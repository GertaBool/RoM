# Query: Civics and domestic costs: civic upkeep, switching and anarchy length, war weariness anger, upgrade price, city maintenance by number of cities and colonies

From CvPlayer::getSingleCivicUpkeep(CivicTypes, bool) const, CvPlayer::getCivicUpkeep(CivicTypes*, bool) const, CvPlayer::setCivics(CivicOptionTypes, CivicTypes), CvPlayer::revolution(CivicTypes*, bool), CvPlayer::getCivicAnarchyLength(CivicTypes*) const, CvPlayer::canRevolution(CivicTypes*) const, CvPlayer::getModifiedWarWearinessPercentAnger(int) const, CvPlayer::getWarWearinessPercentAnger() const, CvPlayer::updateWarWearinessPercentAnger(), CvTeam::doWarWeariness(), CvUnit::upgradePrice(UnitTypes) const, CvCity::calculateNumCitiesMaintenance() const, CvCity::calculateColonyMaintenance() const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 13 functions.

Not expanded (calls below depth 0): CvPlayer::getSingleCivicUpkeep(CivicTypes, bool) const [7287] (33 below); CvPlayer::getCivicUpkeep(CivicTypes*, bool) const [7288] (35 below); CvPlayer::setCivics(CivicOptionTypes, CivicTypes) [7289] (5006 below); CvPlayer::revolution(CivicTypes*, bool) [7691] (5006 below); CvPlayer::getCivicAnarchyLength(CivicTypes*) const [7707] (31 below); CvPlayer::canRevolution(CivicTypes*) const [7690] (31 below); CvPlayer::getModifiedWarWearinessPercentAnger(int) const [7078] (32 below); CvPlayer::updateWarWearinessPercentAnger() [7077] (60 below); CvTeam::doWarWeariness() [9520] (21 below); CvUnit::upgradePrice(UnitTypes) const [10202] (52 below); CvCity::calculateNumCitiesMaintenance() const [798] (27 below); CvCity::calculateColonyMaintenance() const [800] (86 below)

## CvPlayer::getSingleCivicUpkeep(CivicTypes, bool) const [7287] CvPlayer.cpp:14180-14228 (depth 0)
    14183: if (eCivic == NO_CIVIC)
    14185: return 0;
    14188: if (isNoCivicUpkeep((CivicOptionTypes)(GC.getCivicInfo(eCivic).getCivicOptionType())))
    14190: return 0;
    14193: if (GC.getCivicInfo(eCivic).getUpkeep() == NO_UPKEEP)
    14195: return 0;
    14198: if (!bIgnoreAnarchy)
    14200: if (isAnarchy())
    14202: return 0;
    14218: if (!isHuman() && !isBarbarian())
    14227: return std::max(0, iUpkeep);
    calls: CvGlobals::getCivicInfo(CivicTypes); CvGlobals::getInstance(); CvCivicInfo::getCivicOptionType() const; CvPlayer::isNoCivicUpkeep(CivicOptionTypes) const; CvCivicInfo::getUpkeep() const; CvPlayer::isAnarchy() const; CvGlobals::getUpkeepInfo(UpkeepTypes); CvGlobals::getDefineINT(char const*) const; CvUpkeepInfo::getPopulationPercent() const; CvPlayer::getTotalPopulation() const; CvGlobals::getNumCivicOptionInfos(); CvUpkeepInfo::getCityPercent() const; CvPlayer::getNumCities() const; CvPlayer::getUpkeepModifier() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getCivicUpkeepPercent() const; CvPlayer::getHandicapType() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvGlobals::getGameINLINE(); CvHandicapInfo::getAICivicUpkeepPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const

## CvPlayer::getCivicUpkeep(CivicTypes*, bool) const [7288] CvPlayer.cpp:14232-14259 (depth 0)
    14236: if (paeCivics == NULL)
    14243: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    14253: if( isRebel() )
    14258: return iTotalUpkeep;
    calls: CvGlobals::getNumCivicOptionInfos(); CvGlobals::getInstance(); CvPlayer::getSingleCivicUpkeep(CivicTypes, bool) const; CvPlayer::isRebel() const

## CvPlayer::setCivics(CivicOptionTypes, CivicTypes) [7289] CvPlayer.cpp:14263-14354 (depth 0)
    14275: if (eOldCivic != eNewValue)
    14279: if (eOldCivic != NO_CIVIC)
    14283: if (getCivics(eIndex) != NO_CIVIC)
    14292: if (GC.getGameINLINE().isFinalInitialized())
    14294: if (gDLL->isDiplomacy() && (gDLL->getDiplomacyPlayer() == getID()))
    14309: if (!isBarbarian() && !isMinorCiv() && isAlive())
    14314: if (getCivics(eIndex) != NO_CIVIC)
    14316: if (getCivics(eIndex) != GC.getCivilizationInfo(getCivilizationType()).getCivilizationInitialCivics(eIndex))
    14318: for (iI = 0; iI < MAX_PLAYERS; iI++)
    14320: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    14322: if (GET_TEAM(getTeam()).isHasMet(GET_PLAYER((PlayerTypes)iI).getTeam()))
    14344: for (int iI = 0; iI < MAX_PLAYERS; iI++)
    calls: CvWString::CvWString(); CvPlayer::getCivics(CivicOptionTypes) const; CvPlayer::processCivics(CivicTypes, int); CvGame::updateSecretaryGeneral(); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGameAI::AI_makeAssignWorkDirty(); CvGame::isFinalInitialized() const; CvDLLUtilityIFaceBase::isDiplomacy(…); CvDLLUtilityIFaceBase::getDiplomacyPlayer(…); CvGlobals::getDLLIFace(); CvPlayer::getID() const; CvDLLUtilityIFaceBase::updateDiplomacyAttitude(…); CvPlayer::isBarbarian() const; CvPlayer::isMinorCiv() const; CvPlayer::isAlive() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationInitialCivics(int) const; CvPlayer::getCivilizationType() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getCivicInfo(CivicTypes); CvInfoBase::getTextKeyWide() const; CvPlayer::getNameKey() const; CvWString::CvWString(char const*); CvWString::~CvWString(); CvWString::operator=(CvWString const&); CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvWString::CvWString(CvWString const&); CvGame::addReplayMessage(ReplayMessageTypes, PlayerTypes, CvWString, int, int, ColorTypes); CvPlayerAI::AI_invalidateAttitudeCache(PlayerTypes)

## CvPlayer::revolution(CivicTypes*, bool) [7691] CvPlayer.cpp:8922-8970 (depth 0)
    8926: if (!bForce && !canRevolution(paeNewCivics))
    8928: return;
    8934: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    8942: if (iAnarchyLength > 0)
    8946: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    8951: else
    8953: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    8961: if (getID() == GC.getGameINLINE().getActivePlayer())
    calls: CvPlayer::canRevolution(CivicTypes*) const; operator new[](unsigned int); CvGlobals::getNumCivicOptionInfos(); CvGlobals::getInstance(); CvPlayer::getCivics(CivicOptionTypes) const; CvPlayer::getCivicAnarchyLength(CivicTypes*) const; CvPlayer::changeAnarchyTurns(int); CvPlayer::setCivics(CivicOptionTypes, CivicTypes); CvGlobals::getDefineINT(char const*) const; CvPlayer::getAnarchyModifier() const; CvPlayer::setRevolutionTimer(int); CvGame::getActivePlayer() const; CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvEventReporter::getInstance(); CvEventReporter::playerRevolution(PlayerTypes, int, CivicTypes*, CivicTypes*); operator delete[](void*)

## CvPlayer::getCivicAnarchyLength(CivicTypes*) const [7707] CvPlayer.cpp:9415-9475 (depth 0)
    9420: if (getMaxAnarchyTurns() == 0)
    9422: return 0;
    9425: if (isGoldenAge())
    9427: return 0;
    9434: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    9436: if (paeNewCivics[iI] != getCivics((CivicOptionTypes)iI))
    9444: if (bChange)
    9453: if (iAnarchyLength == 0)
    9455: return 0;
    9469: if( isRebel() )
    9474: return range(iAnarchyLength, 1, getMaxAnarchyTurns());
    calls: CvPlayer::getMaxAnarchyTurns() const; CvPlayer::isGoldenAge() const; CvGlobals::getNumCivicOptionInfos(); CvGlobals::getInstance(); CvPlayer::getCivics(CivicOptionTypes) const; CvGlobals::getCivicInfo(CivicTypes); CvCivicInfo::getAnarchyLength() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getNumCitiesAnarchyPercent() const; CvMap::getWorldSize(); CvPlayer::getNumCities() const; CvPlayer::getAnarchyModifier() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getAnarchyPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getAnarchyPercent() const; CvPlayer::isRebel() const; range(int, int, int)

## CvPlayer::canRevolution(CivicTypes*) const [7690] CvPlayer.cpp:8871-8918 (depth 0)
    8874: if (isAnarchy())
    8876: return false;
    8879: if (getRevolutionTimer() > 0)
    8881: return false;
    8884: if (paeNewCivics == NULL)
    8887: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    8889: if (canDoCivics((CivicTypes)iI))
    8891: if (getCivics((CivicOptionTypes)GC.getCivicInfo((CivicTypes) iI).getCivicOptionType()) != iI)
    8893: return true;
    8898: else
    8900: for (iI = 0; iI < GC.getNumCivicOptionInfos(); ++iI)
    8902: if (GC.getGameINLINE().isForceCivicOption((CivicOptionTypes)iI))
    8904: if (!GC.getGameINLINE().isForceCivic(paeNewCivics[iI]))
    8906: return false;
    8910: if (getCivics((CivicOptionTypes)iI) != paeNewCivics[iI])
    8912: return true;
    8917: return false;
    calls: CvPlayer::isAnarchy() const; CvPlayer::getRevolutionTimer() const; CvGlobals::getNumCivicInfos(); CvGlobals::getInstance(); CvPlayer::canDoCivics(CivicTypes) const; CvGlobals::getCivicInfo(CivicTypes); CvCivicInfo::getCivicOptionType() const; CvPlayer::getCivics(CivicOptionTypes) const; CvGlobals::getNumCivicOptionInfos(); CvGame::isForceCivicOption(CivicOptionTypes) const; CvGlobals::getGameINLINE(); CvGame::isForceCivic(CivicTypes) const

## CvPlayer::getModifiedWarWearinessPercentAnger(int) const [7078] CvPlayer.cpp:11066-11094 (depth 0)
    11069: if (GC.getGameINLINE().isOption(GAMEOPTION_ALWAYS_WAR) || GC.getGameINLINE().isOption(GAMEOPTION_NO_CHANGING_WAR_PEACE))
    11075: if (GC.getGameINLINE().isGameMultiPlayer())
    11084: if (!isHuman() && !isBarbarian() && !isMinorCiv())
    11093: return iWarWearinessPercentAnger;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvGame::isOption(GameOptionTypes) const; CvGlobals::getGameINLINE(); CvGame::isGameMultiPlayer() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getWarWearinessModifier() const; CvMap::getWorldSize(); CvPlayer::isMinorCiv() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAIWarWearinessPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const

## CvPlayer::getWarWearinessPercentAnger() const [7076] CvPlayer.cpp:11028-11030 (depth 0)
    11029: return m_iWarWearinessPercentAnger;

## CvPlayer::updateWarWearinessPercentAnger() [7077] CvPlayer.cpp:11034-11063 (depth 0)
    11040: if (!isBarbarian() && !isMinorCiv())
    11042: for (iI = 0; iI < MAX_CIV_TEAMS; iI++)
    11045: if (kTeam.isAlive() && !kTeam.isMinorCiv())
    11047: if (kTeam.isAtWar(getTeam()))
    11057: if (getWarWearinessPercentAnger() != iNewWarWearinessPercentAnger)
    calls: CvPlayer::isMinorCiv() const; CvPlayer::isBarbarian() const; CvTeamAI::getTeam(TeamTypes); CvTeam::isMinorCiv() const; CvTeam::isAlive() const; CvPlayer::getTeam() const; CvTeam::isAtWar(TeamTypes) const; CvTeam::getEnemyWarWearinessModifier() const; CvTeam::getWarWeariness(TeamTypes) const; CvPlayer::getModifiedWarWearinessPercentAnger(int) const; CvPlayer::getWarWearinessPercentAnger() const; CvPlayer::AI_makeAssignWorkDirty(…); CvPlayerAI::AI_makeAssignWorkDirty()

## CvTeam::doWarWeariness() [9520] CvTeam.cpp:6606-6631 (depth 0)
    6609: for (iI = 0; iI < MAX_TEAMS; iI++)
    6611: if (getWarWeariness((TeamTypes)iI) > 0)
    6622: if ( ( !(GET_TEAM((TeamTypes)iI).isAlive()) || GET_TEAM((TeamTypes)iI).getNumMilitaryUnits() == 0 ) || !isAtWar((TeamTypes)iI) || GC.getGameINLINE().isOption(GAMEOPTION_ALWAYS_WAR) || GC.getGameINLINE().isOption(GAMEOPTION_NO_CHANGING_WAR_PEACE))
    calls: CvTeam::getWarWeariness(TeamTypes) const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvTeam::changeWarWeariness(TeamTypes, int); CvGame::isOption(GameOptionTypes) const; CvGlobals::getGameINLINE(); CvTeam::isAlive() const; CvTeam::isAtWar(TeamTypes) const; CvTeam::getNumMilitaryUnits() const; CvTeamAI::getTeam(TeamTypes); CvTeam::setWarWeariness(TeamTypes, int)

## CvUnit::upgradePrice(UnitTypes) const [10202] CvUnit.cpp:8039-8094 (depth 0)
    8047: if(GC.getUSE_UPGRADE_UNIT_PRICE_CALLBACK())
    8055: if (lResult >= 0)
    8057: return lResult;
    8063: if (isBarbarian())
    8065: return 0;
    8072: if (!isHuman() && !isBarbarian())
    8093: return iPrice;
    calls: CvGlobals::getUSE_UPGRADE_UNIT_PRICE_CALLBACK(); CvGlobals::getInstance(); CyArgsList::CyArgsList(); CvUnit::getOwnerINLINE() const; CyArgsList::add(int); CvUnit::getID() const; CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CvUnit::isBarbarian() const; CvGlobals::getDefineINT(char const*) const; CvPlayer::getProductionNeeded(UnitTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getUnitType() const; CvUnit::isHuman() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getGameINLINE(); CvHandicapInfo::getAIUnitUpgradePercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const; CvPlayer::getUnitUpgradePriceModifier() const; CvUnit::getUpgradeDiscount() const

## CvCity::calculateNumCitiesMaintenance() const [798] CvCity.cpp:6561-6563 (depth 0)
    6562: return (calculateNumCitiesMaintenanceTimes100() / 100);
    calls: CvCity::calculateNumCitiesMaintenanceTimes100() const

## CvCity::calculateColonyMaintenance() const [800] CvCity.cpp:6603-6605 (depth 0)
    6604: return (calculateColonyMaintenanceTimes100() / 100);
    calls: CvCity::calculateColonyMaintenanceTimes100() const
