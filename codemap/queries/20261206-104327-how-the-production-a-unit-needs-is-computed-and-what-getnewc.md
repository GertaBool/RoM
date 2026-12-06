# Query: how the production a unit needs is computed, and what getNewCityProductionValue computes and who uses it (the Settler, iCost 0)

From CvPlayer::getProductionNeeded(UnitTypes) const, CvPlayer::getNewCityProductionValue() const; callees to depth 2. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 75 functions.

Not expanded (calls below depth 2): CvInitCore::getCiv(PlayerTypes) const [6438] (1 below); isWorldWonderClass(BuildingClassTypes) [2769] (3 below); CvPlayer::hasTrait(TraitTypes) const [7535] (8 below); isTeamWonderClass(BuildingClassTypes) [2770] (3 below); isNationalWonderClass(BuildingClassTypes) [2771] (3 below)

## CvPlayer::getProductionNeeded(UnitTypes) const [7644] CvPlayer.cpp:7472-7526 (depth 0)
    7490: if (!isHuman() && !isBarbarian())
    7492: if (isWorldUnitClass(eUnitClass))
    7497: else
    7510: if(GC.getUSE_GET_UNIT_COST_MOD_CALLBACK())
    7518: if (lResult > 1)
    7525: return std::max(1, iProductionNeeded);
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getUnitClassType() const; CvUnitInfo::getProductionCost() const; CvGlobals::getUnitClassInfo(UnitClassTypes); CvUnitClassInfo::getInstanceCostModifier() const; CvPlayer::getUnitClassCount(UnitClassTypes) const; CvGlobals::getDefineINT(char const*) const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getTrainPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getTrainPercent() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; isWorldUnitClass(UnitClassTypes); CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAIWorldTrainPercent() const; CvHandicapInfo::getAITrainPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const; CvPlayer::getUnitExtraCost(UnitClassTypes) const; CvGlobals::getUSE_GET_UNIT_COST_MOD_CALLBACK(); CyArgsList::CyArgsList(); CvPlayer::getID() const; CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs()

## CvPlayer::getNewCityProductionValue() const [7505] CvPlayer.cpp:23675-23705 (depth 0)
    23677: for (int iJ = 0; iJ < GC.getNumBuildingClassInfos(); iJ++)
    23681: if (NO_BUILDING != eBuilding)
    23683: if (GC.getBuildingInfo(eBuilding).getFreeStartEra() != NO_ERA)
    23685: if (GC.getGameINLINE().getStartEra() >= GC.getBuildingInfo(eBuilding).getFreeStartEra())
    23699: for (int i = 1; i <= iPopulation; ++i)
    23704: return iValue;
    calls: CvGlobals::getNumBuildingClassInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvPlayer::getCivilizationType() const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getFreeStartEra() const; CvGame::getStartEra() const; CvGlobals::getGameINLINE(); CvPlayer::getProductionNeeded(BuildingTypes) const; CvPlayer::getProductionModifier(BuildingTypes) const; CvGlobals::getDefineINT(char const*) const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getGrowthPercent() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getFreePopulation() const; CvPlayer::getGrowthThreshold(int) const

## CvPlayer::getUnitExtraCost(UnitClassTypes) const [7475] CvPlayer.cpp:22993-23003 (depth 1, from CvPlayer::getProductionNeeded(UnitTypes) const)
    22994: for (std::vector< std::pair<UnitClassTypes, int> >::const_iterator it = m_aUnitExtraCosts.begin(); it != m_aUnitExtraCosts.end(); ++it)
    22996: if ((*it).first == eUnitClass)
    22998: return ((*it).second);
    23002: return 0;

## CvPlayer::getProductionNeeded(BuildingTypes) const [7645] CvPlayer.cpp:7530-7562 (depth 1, from CvPlayer::getNewCityProductionValue() const)
    7544: if (!isHuman() && !isBarbarian())
    7546: if (isWorldWonderClass((BuildingClassTypes)(GC.getBuildingInfo(eBuilding).getBuildingClassType())))
    7551: else
    7561: return std::max(1, iProductionNeeded);
    calls: CvGlobals::getBuildingInfo(BuildingTypes); CvGlobals::getInstance(); CvBuildingInfo::getProductionCost() const; CvGlobals::getDefineINT(char const*) const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getConstructPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getConstructPercent() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; isWorldWonderClass(BuildingClassTypes); CvBuildingInfo::getBuildingClassType() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAIWorldConstructPercent() const; CvHandicapInfo::getAIConstructPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const

## CvPlayer::getProductionModifier(BuildingTypes) const [7648] CvPlayer.cpp:7626-7657 (depth 1, from CvPlayer::getNewCityProductionValue() const)
    7628: for (int iI = 0; iI < GC.getNumTraitInfos(); iI++)
    7630: if (hasTrait((TraitTypes)iI))
    7634: if (GC.getBuildingInfo(eBuilding).getSpecialBuildingType() != NO_SPECIALBUILDING)
    7641: if (::isWorldWonderClass((BuildingClassTypes)(GC.getBuildingInfo(eBuilding).getBuildingClassType())))
    7646: if (::isTeamWonderClass((BuildingClassTypes)(GC.getBuildingInfo(eBuilding).getBuildingClassType())))
    7651: if (::isNationalWonderClass((BuildingClassTypes)(GC.getBuildingInfo(eBuilding).getBuildingClassType())))
    7656: return iMultiplier;
    calls: CvGlobals::getNumTraitInfos(); CvGlobals::getInstance(); CvPlayer::hasTrait(TraitTypes) const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getProductionTraits(int) const; CvBuildingInfo::getSpecialBuildingType() const; CvGlobals::getSpecialBuildingInfo(SpecialBuildingTypes); CvSpecialBuildingInfo::getProductionTraits(int) const; isWorldWonderClass(BuildingClassTypes); CvBuildingInfo::getBuildingClassType() const; CvPlayer::getMaxGlobalBuildingProductionModifier() const; isTeamWonderClass(BuildingClassTypes); CvPlayer::getMaxTeamBuildingProductionModifier() const; isNationalWonderClass(BuildingClassTypes); CvPlayer::getMaxPlayerBuildingProductionModifier() const

## CvPlayer::getGrowthThreshold(int) const [7506] CvPlayer.cpp:23708-23729 (depth 1, from CvPlayer::getNewCityProductionValue() const)
    23719: if (!isHuman() && !isBarbarian())
    23728: return std::max(1, iThreshold);
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getGrowthPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getGrowthPercent() const; CvPlayer::isHuman() const; CvPlayer::isBarbarian() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvHandicapInfo::getAIGrowthPercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const

## FVariableSystem::GetValue(char const*, int&) const [13898] FVariableSystem.inl:316-328 (depth 2, from CvGlobals::getDefineINT(char const*) const)
    320: if ( iIterator == m_mapVariableMap.end())
    322: return false;
    327: return true;

## CvInitCore::getCiv(PlayerTypes) const [6438] CvInitCore.cpp:1605-1615 (depth 2, from CvPlayer::getCivilizationType() const)
    1607: if ( checkBounds(eID, 0, MAX_PLAYERS) )
    1609: return m_aeCiv[eID];
    1611: else
    1613: return NO_CIVILIZATION;
    calls: CvInitCore::checkBounds(int, int, int) const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvGlobals::getUnitInfo(UnitTypes) [3185] CvGlobals.cpp:1673-1677 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)
    CvUnitInfo::getUnitClassType() const [5829] CvInfos.cpp:4446-4448 (depth 1)
    CvUnitInfo::getProductionCost() const [5776] CvInfos.cpp:4201-4203 (depth 1)
    CvGlobals::getUnitClassInfo(UnitClassTypes) [3285] CvGlobals.cpp:2262-2266 (depth 1)
    CvUnitClassInfo::getInstanceCostModifier() const [6147] CvInfos.cpp:9039-9041 (depth 1)
    CvPlayer::getUnitClassCount(UnitClassTypes) const [7243] CvPlayer.cpp:13701-13705 (depth 1)
    CvGlobals::getDefineINT(char const*) const [3395] CvGlobals.cpp:3110-3114 (depth 1)
    CvGame::getGameSpeedType() const [2442] CvGame.cpp:6089-6091 (depth 1)
    CvGlobals::getGameSpeedInfo(GameSpeedTypes) [3261] CvGlobals.cpp:2126-2130 (depth 1)
    CvGlobals::getGameINLINE() [3827] CvGlobals.h:177-177 (depth 1)
    CvGameSpeedInfo::getTrainPercent() const [4270] CvInfos.cpp:14623-14625 (depth 1)
    CvGame::getStartEra() const [2443] CvGame.cpp:6095-6097 (depth 1)
    CvGlobals::getEraInfo(EraTypes) [3324] CvGlobals.cpp:2486-2490 (depth 1)
    CvEraInfo::getTrainPercent() const [5231] CvInfos.cpp:25108-25110 (depth 1)
    CvPlayer::isHuman() const [7538] CvPlayer.cpp:3435-3437 (depth 1)
    CvPlayer::isBarbarian() const [7540] CvPlayer.cpp:3470-3472 (depth 1)
    isWorldUnitClass(UnitClassTypes) [2765] CvGameCoreUtils.cpp:613-615 (depth 1)
    CvGame::getHandicapType() const [2429] CvGame.cpp:5914-5916 (depth 1)
    CvGlobals::getHandicapInfo(HandicapTypes) [3258] CvGlobals.cpp:2109-2113 (depth 1)
    CvHandicapInfo::getAIWorldTrainPercent() const [4238] CvInfos.cpp:14059-14061 (depth 1)
    CvHandicapInfo::getAITrainPercent() const [4237] CvInfos.cpp:14054-14056 (depth 1)
    CvHandicapInfo::getAIPerEraModifier() const [4249] CvInfos.cpp:14114-14116 (depth 1)
    CvPlayer::getCurrentEra() const [7173] CvPlayer.cpp:12639-12641 (depth 1)
    CvGlobals::getUSE_GET_UNIT_COST_MOD_CALLBACK() [3460] CvGlobals.cpp:3444-3446 (depth 1)
    CyArgsList::CyArgsList() [11006] CyArgsList.h:16-16 (depth 1)
    CvPlayer::getID() const [7167] CvPlayer.cpp:12603-12605 (depth 1)
    CyArgsList::add(int) [10995] CyArgsList.cpp:11-13 (depth 1)
    CvDLLPythonIFaceBase::callFunction(…) [1545] not in the DLL (depth 1)
    CvDLLUtilityIFaceBase::getPythonIFace(…) [1678] not in the DLL (depth 1)
    CvGlobals::getDLLIFace() [3828] CvGlobals.h:937-937 (depth 1)
    CyArgsList::makeFunctionArgs() [11004] CyArgsList.cpp:93-95 (depth 1)
    CvGlobals::getNumBuildingClassInfos() [3274] CvGlobals.cpp:2201-2203 (depth 1)
    CvGlobals::getCivilizationInfo(CivilizationTypes) [3152] CvGlobals.cpp:1483-1487 (depth 1)
    CvCivilizationInfo::getCivilizationBuildings(int) const [4145] CvInfos.cpp:12869-12873 (depth 1)
    CvPlayer::getCivilizationType() const [7169] CvPlayer.cpp:12615-12617 (depth 1)
    CvGlobals::getBuildingInfo(BuildingTypes) [3279] CvGlobals.cpp:2228-2232 (depth 1)
    CvBuildingInfo::getFreeStartEra() const [6162] CvInfos.cpp:9430-9432 (depth 1)
    CvGameSpeedInfo::getGrowthPercent() const [4268] CvInfos.cpp:14618-14620 (depth 1)
    CvEraInfo::getFreePopulation() const [5227] CvInfos.cpp:25093-25095 (depth 1)
    CvGlobals::getDefinesVarSystem() [3391] CvGlobals.cpp:2885-2887 (depth 2)
    CvGlobals::getInitCore() [3743] CvGlobals.cpp:622-624 (depth 2)
    CvInitCore::getGameSpeed() const [6526] CvInitCore.h:114-114 (depth 2)
    CvInitCore::getEra() const [6524] CvInitCore.h:109-109 (depth 2)
    CvUnitClassInfo::getMaxGlobalInstances() const [6144] CvInfos.cpp:9024-9026 (depth 2)
    CyArgsList::push_back(void*) [11009] CyArgsList.h:29-29 (depth 2)
    CvDLLPythonIFaceBase::MakeFunctionArgs(…) [1544] not in the DLL (depth 2)
    CvBuildingInfo::getProductionCost() const [6177] CvInfos.cpp:9495-9497 (depth 2)
    CvGameSpeedInfo::getConstructPercent() const [4271] CvInfos.cpp:14628-14630 (depth 2)
    CvEraInfo::getConstructPercent() const [5232] CvInfos.cpp:25113-25115 (depth 2)
    isWorldWonderClass(BuildingClassTypes) [2769] CvGameCoreUtils.cpp:633-635 (depth 2)
    CvBuildingInfo::getBuildingClassType() const [6160] CvInfos.cpp:9420-9422 (depth 2)
    CvHandicapInfo::getAIWorldConstructPercent() const [4240] CvInfos.cpp:14069-14071 (depth 2)
    CvHandicapInfo::getAIConstructPercent() const [4239] CvInfos.cpp:14064-14066 (depth 2)
    CvGlobals::getNumTraitInfos() [3156] CvGlobals.cpp:1509-1511 (depth 2)
    CvPlayer::hasTrait(TraitTypes) const [7535] CvPlayer.cpp:3410-3414 (depth 2)
    CvBuildingInfo::getProductionTraits(int) const [4030] CvInfos.cpp:10328-10332 (depth 2)
    CvBuildingInfo::getSpecialBuildingType() const [6224] CvInfos.cpp:9715-9717 (depth 2)
    CvGlobals::getSpecialBuildingInfo(SpecialBuildingTypes) [3282] CvGlobals.cpp:2245-2249 (depth 2)
    CvSpecialBuildingInfo::getProductionTraits(int) const [4072] CvInfos.cpp:12165-12169 (depth 2)
    CvPlayer::getMaxGlobalBuildingProductionModifier() const [6980] CvPlayer.cpp:10214-10216 (depth 2)
    isTeamWonderClass(BuildingClassTypes) [2770] CvGameCoreUtils.cpp:638-640 (depth 2)
    CvPlayer::getMaxTeamBuildingProductionModifier() const [6982] CvPlayer.cpp:10226-10228 (depth 2)
    isNationalWonderClass(BuildingClassTypes) [2771] CvGameCoreUtils.cpp:643-645 (depth 2)
    CvPlayer::getMaxPlayerBuildingProductionModifier() const [6984] CvPlayer.cpp:10238-10240 (depth 2)
    CvEraInfo::getGrowthPercent() const [5230] CvInfos.cpp:25103-25105 (depth 2)
    CvHandicapInfo::getAIGrowthPercent() const [4236] CvInfos.cpp:14049-14051 (depth 2)