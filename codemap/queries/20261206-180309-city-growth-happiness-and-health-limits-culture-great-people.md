# Query: City growth, happiness and health limits, culture, great people and golden ages, religion spread: the rules each turn

From CvCity::doGrowth(), CvCity::growthThreshold() const, CvCity::foodDifference(bool) const, CvCity::angryPopulation(int) const, CvCity::unhappyLevel(int) const, CvCity::happyLevel() const, CvCity::healthRate(bool, int) const, CvCity::goodHealth() const, CvCity::badHealth(bool, int) const, CvCity::doCulture(), CvCity::doGreatPeople(), CvPlayer::greatPeopleThreshold(bool) const, CvPlayer::getGoldenAgeLength() const, CvPlayer::unitsRequiredForGoldenAge() const, CvPlayer::changeGoldenAgeTurns(int), CvCity::doReligion(), CvGame::doHolyCity(), CvPlayer::getGrowthThreshold(int) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 18 functions.

Not expanded (calls below depth 0): CvCity::doGrowth() [498] (625 below); CvCity::growthThreshold() const [704] (26 below); CvCity::foodDifference(bool) const [703] (225 below); CvCity::angryPopulation(int) const [690] (156 below); CvCity::unhappyLevel(int) const [688] (144 below); CvCity::happyLevel() const [689] (103 below); CvCity::goodHealth() const [699] (60 below); CvCity::badHealth(bool, int) const [700] (179 below); CvCity::doCulture() [499] (5008 below); CvCity::doGreatPeople() [505] (5013 below); CvPlayer::greatPeopleThreshold(bool) const [7713] (17 below); CvPlayer::getGoldenAgeLength() const [7736] (12 below); CvPlayer::unitsRequiredForGoldenAge() const [7709] (5 below); CvPlayer::changeGoldenAgeTurns(int) [7735] (634 below); CvCity::doReligion() [504] (438 below); CvGame::doHolyCity() [2522] (5007 below); CvPlayer::getGrowthThreshold(int) const [7506] (22 below)

## CvCity::doGrowth() [498] CvCity.cpp:13487-13541 (depth 0)
    13494: if(GC.getUSE_CAN_DO_GROWTH_CALLBACK())
    13502: if (lResult == 1)
    13504: return;
    13517: if (getFood() >= growthThreshold())
    13519: if (AI_isEmphasizeAvoidGrowth())
    13523: else
    13532: else if (getFood() < 0)
    13536: if (getPopulation() > 1)
    calls: CvGlobals::getUSE_CAN_DO_GROWTH_CALLBACK(); CvGlobals::getInstance(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::foodDifference(bool) const; CvCity::changeFood(int); CvCity::changeFoodKept(int); CvCity::growthThreshold() const; CvCity::getFoodKept() const; CvCity::setFoodKept(int); CvCity::getMaxFoodKeptPercent() const; range(int, int, int); CvCity::getFood() const; CvCity::AI_isEmphasizeAvoidGrowth(…); CvCity::setFood(int); CvCity::changePopulation(int); CvCity::getOwnerINLINE() const; CvEventReporter::getInstance(); CvEventReporter::cityGrowth(CvCity*, PlayerTypes); CvCity::getPopulation() const; CvCityAI::AI_isEmphasizeAvoidGrowth()

## CvCity::growthThreshold() const [704] CvCity.cpp:5433-5435 (depth 0)
    5434: return (GET_PLAYER(getOwnerINLINE()).getGrowthThreshold(getPopulation()));
    calls: CvCity::getPopulation() const; CvCity::getOwnerINLINE() const; CvPlayer::getGrowthThreshold(int) const; CvPlayerAI::getPlayer(PlayerTypes)

## CvCity::foodDifference(bool) const [703] CvCity.cpp:5403-5429 (depth 0)
    5406: if (isDisorder())
    5408: return 0;
    5411: if (isFoodProduction())
    5415: else
    5420: if (bBottom)
    5422: if ((getPopulation() == 1) && (getFood() == 0))
    5428: return iDifference;
    calls: CvCity::isDisorder() const; CvCity::isFoodProduction() const; CvCity::foodConsumption(bool, int) const; CvCity::getYieldRate(YieldTypes) const; CvCity::getPopulation() const; CvCity::getFood() const

## CvCity::angryPopulation(int) const [690] CvCity.cpp:5190-5194 (depth 0)
    5193: return range((unhappyLevel(iExtra) - happyLevel()), 0, (getPopulation() + iExtra));
    calls: CvCity::unhappyLevel(int) const; CvCity::happyLevel() const; CvCity::getPopulation() const; range(int, int, int)

## CvCity::unhappyLevel(int) const [688] CvCity.cpp:5091-5146 (depth 0)
    5098: if (!isNoUnhappiness())
    5121: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    5145: return std::max(0, iUnhappiness);
    calls: CvCity::isNoUnhappiness() const; CvCity::getOvercrowdingPercentAnger(int) const; CvCity::getNoMilitaryPercentAnger() const; CvCity::getCulturePercentAnger() const; CvCity::getReligionPercentAnger() const; CvCity::getHurryPercentAnger(int) const; CvCity::getConscriptPercentAnger(int) const; CvCity::getDefyResolutionPercentAnger(int) const; CvCity::getWarWearinessPercentAnger() const; CvCity::getRevRequestPercentAnger(int) const; CvCity::getRevIndexPercentAnger(int) const; CvGlobals::getNumCivicInfos(); CvGlobals::getInstance(); CvCity::getOwnerINLINE() const; CvPlayer::getCivicPercentAnger(CivicTypes, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getPopulation() const; CvGlobals::getPERCENT_ANGER_DIVISOR(); CvCity::getLargestCityHappiness() const; CvCity::getMilitaryHappiness() const; CvCity::getCurrentStateReligionHappiness() const; CvCity::getBuildingBadHappiness() const; CvCity::getExtraBuildingBadHappiness() const; CvCity::getFeatureBadHappiness() const; CvCity::getBonusBadHappiness() const; CvCity::getReligionBadHappiness() const; CvCity::getCommerceHappiness() const; CvArea::getBuildingHappiness(PlayerTypes) const; CvCity::area() const; CvPlayer::getBuildingHappiness() const; CvCity::getExtraHappiness() const; CvPlayer::getExtraHappiness() const; CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getHappyBonus() const; CvCity::getVassalUnhappiness() const; CvCity::getEspionageHappinessCounter() const

## CvCity::happyLevel() const [689] CvCity.cpp:5150-5186 (depth 0)
    5179: if (getHappinessTimer() > 0)
    5185: return std::max(0, iHappiness);
    calls: CvCity::getRevSuccessHappiness() const; CvCity::getLargestCityHappiness() const; CvCity::getMilitaryHappiness() const; CvCity::getCurrentStateReligionHappiness() const; CvCity::getBuildingGoodHappiness() const; CvCity::getExtraBuildingGoodHappiness() const; CvCity::getFeatureGoodHappiness() const; CvCity::getBonusGoodHappiness() const; CvCity::getReligionGoodHappiness() const; CvCity::getCommerceHappiness() const; CvArea::getBuildingHappiness(PlayerTypes) const; CvCity::area() const; CvCity::getOwnerINLINE() const; CvPlayer::getBuildingHappiness() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getExtraHappiness() const; CvPlayer::getExtraHappiness() const; CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvHandicapInfo::getHappyBonus() const; CvCity::getVassalHappiness() const; CvCity::getHappinessTimer() const; CvGlobals::getDefineINT(char const*) const

## CvCity::healthRate(bool, int) const [701] CvCity.cpp:5391-5393 (depth 0)
    5392: return std::min(0, (goodHealth() - badHealth(bNoAngry, iExtra)));
    calls: CvCity::goodHealth() const; CvCity::badHealth(bool, int) const

## CvCity::goodHealth() const [699] CvCity.cpp:5273-5322 (depth 0)
    5280: if (iHealth > 0)
    5286: if (iHealth > 0)
    5292: if (iHealth > 0)
    5298: if (iHealth > 0)
    5304: if (iHealth > 0)
    5310: if (iHealth > 0)
    5316: if (iHealth > 0)
    5321: return iTotalHealth;
    calls: CvCity::getFreshWaterGoodHealth() const; CvCity::getFeatureGoodHealth() const; CvCity::getPowerGoodHealth() const; CvCity::getBonusGoodHealth() const; CvCity::totalGoodBuildingHealth() const; CvCity::getExtraHealth() const; CvCity::getOwnerINLINE() const; CvPlayer::getExtraHealth() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvHandicapInfo::getHealthBonus() const

## CvCity::badHealth(bool, int) const [700] CvCity.cpp:5326-5387 (depth 0)
    5333: if (iHealth > 0)
    5339: if (iHealth < 0)
    5345: if (iHealth < 0)
    5351: if (iHealth < 0)
    5357: if (iHealth < 0)
    5363: if (iHealth < 0)
    5369: if (iHealth < 0)
    5375: if (iHealth < 0)
    5381: if (iHealth < 0)
    5386: return (unhealthyPopulation(bNoAngry, iExtra) - iTotalHealth);
    calls: CvCity::getEspionageHealthCounter() const; CvCity::getFreshWaterBadHealth() const; CvCity::getFeatureBadHealth() const; CvCity::getPowerBadHealth() const; CvCity::getBonusBadHealth() const; CvCity::totalBadBuildingHealth() const; CvCity::getExtraHealth() const; CvCity::getOwnerINLINE() const; CvPlayer::getExtraHealth() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getInstance(); CvHandicapInfo::getHealthBonus() const; CvCity::getExtraBuildingBadHealth() const; CvCity::unhealthyPopulation(bool, int) const

## CvCity::doCulture() [499] CvCity.cpp:13545-13568 (depth 0)
    13551: if(GC.getUSE_CAN_DO_CULTURE_CALLBACK())
    13559: if (lResult == 1)
    13561: return;
    calls: CvGlobals::getUSE_CAN_DO_CULTURE_CALLBACK(); CvGlobals::getInstance(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::changeCultureTimes100(PlayerTypes, int, bool, bool); CvCity::getCommerceRateTimes100(CommerceTypes) const; CvCity::getOwnerINLINE() const

## CvCity::doGreatPeople() [505] CvCity.cpp:14000-14070 (depth 0)
    14006: if(GC.getUSE_CAN_DO_GREATPEOPLE_CALLBACK())
    14014: if (lResult == 1)
    14016: return;
    14022: if (isDisorder())
    14024: return;
    14029: for (int iI = 0; iI < GC.getNumUnitInfos(); iI++)
    14034: if (getGreatPeopleProgress() >= GET_PLAYER(getOwnerINLINE()).greatPeopleThreshold(false))
    14037: for (int iI = 0; iI < GC.getNumUnitInfos(); iI++)
    14045: for (int iI = 0; iI < GC.getNumUnitInfos(); iI++)
    14047: if (iGreatPeopleUnitRand < getGreatPeopleUnitProgress((UnitTypes)iI))
    14050: break;
    14052: else
    14058: if (eGreatPeopleUnit != NO_UNIT)
    14062: for (int iI = 0; iI < GC.getNumUnitInfos(); iI++)
    calls: CvGlobals::getUSE_CAN_DO_GREATPEOPLE_CALLBACK(); CvGlobals::getInstance(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::isDisorder() const; CvCity::getGreatPeopleRate() const; CvCity::changeGreatPeopleProgress(int); CvGlobals::getNumUnitInfos(); CvCity::getGreatPeopleUnitRate(UnitTypes) const; CvCity::changeGreatPeopleUnitProgress(UnitTypes, int); CvCity::getGreatPeopleProgress() const; CvCity::getOwnerINLINE() const; CvPlayer::greatPeopleThreshold(bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getGreatPeopleUnitProgress(UnitTypes) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvCity::setGreatPeopleUnitProgress(UnitTypes, int); CvCity::createGreatPeople(UnitTypes, bool, bool)

## CvPlayer::greatPeopleThreshold(bool) const [7713] CvPlayer.cpp:9648-9675 (depth 0)
    9651: if (bMilitary)
    9655: else
    9661: if (bMilitary)
    9665: else
    9674: return std::max(1, iThreshold);
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayer::getGreatGeneralsThresholdModifier() const; CvPlayer::getGreatPeopleThresholdModifier() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getGreatPeoplePercent() const; CvGameSpeedInfo::getTrainPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getGreatPeoplePercent() const

## CvPlayer::getGoldenAgeLength() const [7736] CvPlayer.cpp:9955-9957 (depth 0)
    9956: return (GC.getGameINLINE().goldenAgeLength() * std::max(0, 100 + getGoldenAgeModifier())) / 100;
    calls: CvGame::goldenAgeLength() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::getGoldenAgeModifier() const

## CvPlayer::unitsRequiredForGoldenAge() const [7709] CvPlayer.cpp:9515-9517 (depth 0)
    9516: return (GC.getDefineINT("BASE_GOLDEN_AGE_UNITS") + (getNumUnitGoldenAges() * GC.getDefineINT("GOLDEN_AGE_UNITS_MULTIPLIER")));
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayer::getNumUnitGoldenAges() const

## CvPlayer::changeGoldenAgeTurns(int) [7735] CvPlayer.cpp:9893-9952 (depth 0)
    9898: if (iChange != 0)
    9905: if (bOldGoldenAge != isGoldenAge())
    9907: if (isGoldenAge())
    9914: if (isGoldenAge())
    9921: else
    9926: for (iI = 0; iI < MAX_PLAYERS; iI++)
    9928: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    9930: if (GET_TEAM(getTeam()).isHasMet(GET_PLAYER((PlayerTypes)iI).getTeam()))
    9932: if (isGoldenAge())
    9937: else
    9947: if (getID() == GC.getGameINLINE().getActivePlayer())
    calls: CvWString::CvWString(); CvPlayer::isGoldenAge() const; CvPlayer::getAnarchyTurns() const; CvPlayer::changeAnarchyTurns(int); CvPlayer::updateYield(); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvPlayer::getNameKey() const; CvWString::CvWString(char const*); CvWString::~CvWString(); CvWString::operator=(CvWString const&); CvGame::addReplayMessage(ReplayMessageTypes, PlayerTypes, CvWString, int, int, ColorTypes); CvGlobals::getInfoTypeForString(char const*, bool) const; CvGlobals::getGameINLINE(); CvPlayer::getID() const; CvWString::CvWString(CvWString const&); CvEventReporter::getInstance(); CvEventReporter::goldenAge(PlayerTypes); CvEventReporter::endGoldenAge(PlayerTypes); CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvGame::getActivePlayer() const; CvDLLInterfaceIFaceBase::setDirty(…)

## CvCity::doReligion() [504] CvCity.cpp:13924-13996 (depth 0)
    13936: if(GC.getUSE_CAN_DO_RELIGION_CALLBACK())
    13944: if (lResult == 1)
    13946: return;
    13952: if (getReligionCount() == 0)
    13954: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    13956: if (!isHasReligion((ReligionTypes)iI))
    13958: if ((iI == GET_PLAYER(getOwnerINLINE()).getStateReligion()) || !(GET_PLAYER(getOwnerINLINE()).isNoNonStateReligionSpread()))
    13962: for (iJ = 0; iJ < MAX_PLAYERS; iJ++)
    13964: if (GET_PLAYER((PlayerTypes)iJ).isAlive())
    13966: for (pLoopCity = GET_PLAYER((PlayerTypes)iJ).firstCity(&iLoop); pLoopCity != NULL; pLoopCity = GET_PLAYER((PlayerTypes)iJ).nextCity(&iLoop))
    13968: if (pLoopCity->isConnectedTo(this))
    13974: if (iSpread > 0)
    13987: if (GC.getGameINLINE().getSorenRandNum(GC.getDefineINT("RELIGION_SPREAD_RAND"), "Religion Spread") < iRandThreshold)
    13990: break;
    calls: CvGlobals::getUSE_CAN_DO_RELIGION_CALLBACK(); CvGlobals::getInstance(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::getReligionCount() const; CvGlobals::getNumReligionInfos(); CvCity::isHasReligion(ReligionTypes) const; CvCity::getOwnerINLINE() const; CvPlayer::isNoNonStateReligionSpread() const; CvPlayer::getStateReligion() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isAlive() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::isConnectedTo(CvCity*) const; CvCity::getReligionInfluence(ReligionTypes) const; CvGlobals::getReligionInfo(ReligionTypes); CvReligionInfo::getSpreadFactor() const; CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotDistance(int, int, int, int); CvGlobals::getDefineINT(char const*) const; CvGlobals::getMapINLINE(); CvMap::maxPlotDistance(); CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvCity::setHasReligion(ReligionTypes, bool, bool, bool)

## CvGame::doHolyCity() [2522] CvGame.cpp:7468-7596 (depth 0)
    7478: if (lResult == 1)
    7480: return;
    7483: if (getElapsedGameTurns() < 5 && !isOption(GAMEOPTION_ADVANCED_START))
    7485: return;
    7489: for (int iLoop = 0; iLoop < GC.getNumReligionInfos(); ++iLoop)
    7493: if (!isReligionSlotTaken((ReligionTypes)iI))
    7498: for (iJ = 0; iJ < MAX_TEAMS; iJ++)
    7500: if (GET_TEAM((TeamTypes)iJ).isAlive())
    7502: if (GET_TEAM((TeamTypes)iJ).isHasTech((TechTypes)(GC.getReligionInfo((ReligionTypes)iI).getTechPrereq())))
    7504: if (GET_TEAM((TeamTypes)iJ).getNumCities() > 0)
    7508: for (iK = 0; iK < GC.getNumReligionInfos(); iK++)
    7512: if (iReligionCount > 0)
    7518: if (iValue < iBestValue)
    7528: if (eBestTeam != NO_TEAM)
    7533: for (iJ = 0; iJ < MAX_PLAYERS; iJ++)
    7535: if (GET_PLAYER((PlayerTypes)iJ).isAlive())
    7537: if (GET_PLAYER((PlayerTypes)iJ).getTeam() == eBestTeam)
    7539: if (GET_PLAYER((PlayerTypes)iJ).getNumCities() > 0)
    7543: if (!(GET_PLAYER((PlayerTypes)iJ).isHuman()))
    7548: for (iK = 0; iK < GC.getNumReligionInfos(); iK++)
    7552: if (iReligionCount > 0)
    7558: if (iValue < iBestValue)
    7568: if (eBestPlayer != NO_PLAYER)
    7572: if (isOption(GAMEOPTION_PICK_RELIGION))
    7577: if (NO_RELIGION != eReligion)
    7584: if(GET_PLAYER(eBestPlayer).canFoundReligion())
    calls: CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvGame::getElapsedGameTurns() const; CvGame::isOption(GameOptionTypes) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getNumReligionInfos(); CvGame::isReligionSlotTaken(ReligionTypes) const; CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getReligionInfo(ReligionTypes); CvReligionInfo::getTechPrereq() const; CvTeam::isHasTech(TechTypes) const; CvTeam::getNumCities() const; CvTeam::getHasReligionCount(ReligionTypes) const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvPlayer::getNumCities() const; CvPlayer::isHuman() const; CvPlayer::getHasReligionCount(ReligionTypes) const; CvPlayerAI::AI_chooseReligion(); CvPlayer::canFoundReligion() const; CvPlayer::foundReligion(ReligionTypes, ReligionTypes, bool)

## CvPlayer::getGrowthThreshold(int) const [7506] CvPlayer.cpp:23708-23729 (depth 0)
    23719: if (!isHuman() && !isBarbarian())
    23728: return std::max(1, iThreshold);
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getGrowthPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getGrowthPercent() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAIGrowthPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const
