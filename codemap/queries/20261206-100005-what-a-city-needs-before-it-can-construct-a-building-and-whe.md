# Query: what a city needs before it can construct a building, and when a building costs no maintenance

From CvCity::canConstruct(BuildingTypes, bool, bool, bool) const, CvCity::updateMaintenance(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvCity::canConstruct(BuildingTypes, bool, bool, bool) const [581] (230 below); CvCity::updateMaintenance() [795] (151 below)

## CvCity::canConstruct(BuildingTypes, bool, bool, bool) const [581] CvCity.cpp:2332-2606 (depth 0)
    2345: if (eBuilding == NO_BUILDING)
    2347: return false;
    2350: if(GC.getUSE_CAN_CONSTRUCT_CALLBACK())
    2362: if (lResult == 1)
    2364: return true;
    2368: if (!(GET_PLAYER(getOwnerINLINE()).canConstruct(eBuilding, bContinue, bTestVisible, bIgnoreCost)))
    2370: return false;
    2373: if (getNumBuilding(eBuilding) >= GC.getCITY_MAX_NUM_BUILDINGS())
    2375: return false;
    2378: if (kBuilding.isPrereqReligion())
    2380: if (getReligionCount() > 0)
    2382: return false;
    2386: if (kBuilding.isStateReligion())
    2389: if (NO_RELIGION == eStateReligion || !isHasReligion(eStateReligion))
    2391: return false;
    2395: if (kBuilding.getPrereqReligion() != NO_RELIGION)
    2397: if (!(isHasReligion((ReligionTypes)(kBuilding.getPrereqReligion()))))
    2399: return false;
    2404: if (eCorporation != NO_CORPORATION)
    2406: if (!isHasCorporation(eCorporation))
    2408: return false;
    2413: if (eCorporation != NO_CORPORATION)
    2415: if (GC.getGameINLINE().isCorporationFounded(eCorporation))
    2417: return false;
    2420: for (int iCorporation = 0; iCorporation < GC.getNumCorporationInfos(); ++iCorporation)
    2422: if (isHeadquarters((CorporationTypes)iCorporation))
    2424: if (GC.getGameINLINE().isCompetingCorporation((CorporationTypes)iCorporation, eCorporation))
    2426: return false;
    2432: if (!isValidBuildingLocation(eBuilding))
    2434: return false;
    2437: if (kBuilding.isGovernmentCenter())
    2439: if (isGovernmentCenter())
    2441: return false;
    2445: if (!bTestVisible)
    2447: if (!bContinue)
    2449: if (getFirstBuildingOrder(eBuilding) != -1)
    2451: return false;
    2455: if (!(GC.getBuildingClassInfo((BuildingClassTypes)(kBuilding.getBuildingClassType())).isNoLimit()))
    2457: if (isWorldWonderClass((BuildingClassTypes)(kBuilding.getBuildingClassType())))
    2459: if (isWorldWondersMaxed())
    2461: return false;
    2464: else if (isTeamWonderClass((BuildingClassTypes)(kBuilding.getBuildingClassType())))
    2466: if (isTeamWondersMaxed())
    2468: return false;
    2471: else if (isNationalWonderClass((BuildingClassTypes)(kBuilding.getBuildingClassType())))
    2473: if (isNationalWondersMaxed())
    2475: return false;
    2478: else
    2480: if (isBuildingsMaxed())
    2482: return false;
    2487: if (kBuilding.getHolyCity() != NO_RELIGION)
    2489: if (!isHolyCity(((ReligionTypes)(kBuilding.getHolyCity()))))
    2491: return false;
    2495: if (kBuilding.getPrereqAndBonus() != NO_BONUS)
    2497: if (!hasBonus((BonusTypes)kBuilding.getPrereqAndBonus()))
    2499: return false;
    2504: if (eCorporation != NO_CORPORATION)
    2506: if (GC.getGameINLINE().isCorporationFounded(eCorporation))
    2508: return false;
    2511: if (GET_PLAYER(getOwnerINLINE()).isNoCorporations())
    2513: return false;
    2517: for (int i = 0; i < GC.getNUM_CORPORATION_PREREQ_BONUSES(); ++i)
    2520: if (NO_BONUS != eBonus)
    2522: if (hasBonus(eBonus))
    2525: break;
    2530: if (!bValid)
    2532: return false;
    2536: if (plot()->getLatitude() > kBuilding.getMaxLatitude())
    2538: return false;
    2541: if (plot()->getLatitude() < kBuilding.getMinLatitude())
    2543: return false;
    2549: for (iI = 0; iI < GC.getNUM_BUILDING_PREREQ_OR_BONUSES(); iI++)
    2551: if (kBuilding.getPrereqOrBonuses(iI) != NO_BONUS)
    2555: if (hasBonus((BonusTypes)kBuilding.getPrereqOrBonuses(iI)))
    2562: if (bRequiresBonus && bNeedsBonus)
    2564: return false;
    2568: for (iI = 0; iI < GC.getNumBuildingClassInfos(); iI++)
    2570: if (kBuilding.isBuildingClassNeededInCity(iI))
    2576: if (ePrereqBuilding != NO_BUILDING)
    2578: if (0 == getNumBuilding(ePrereqBuilding) )
    2580: return false;
    2587: if(GC.getUSE_CANNOT_CONSTRUCT_CALLBACK())
    2599: if (lResult == 1)
    2601: return false;
    2605: return true;
    calls: CvGlobals::getBuildingInfo(BuildingTypes); CvGlobals::getInstance(); CvGlobals::getUSE_CAN_CONSTRUCT_CALLBACK(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::getOwnerINLINE() const; CvPlayer::canConstruct(BuildingTypes, bool, bool, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getNumBuilding(BuildingTypes) const; CvGlobals::getCITY_MAX_NUM_BUILDINGS(); CvBuildingInfo::isPrereqReligion() const; CvCity::getReligionCount() const; CvBuildingInfo::isStateReligion() const; CvPlayer::getStateReligion() const; CvCity::isHasReligion(ReligionTypes) const; CvBuildingInfo::getPrereqReligion() const; CvBuildingInfo::getPrereqCorporation() const; CvCity::isHasCorporation(CorporationTypes) const; CvBuildingInfo::getFoundsCorporation() const; CvGame::isCorporationFounded(CorporationTypes); CvGlobals::getGameINLINE(); CvGlobals::getNumCorporationInfos(); CvCity::isHeadquarters(CorporationTypes) const; CvGame::isCompetingCorporation(CorporationTypes, CorporationTypes) const; CvCity::isValidBuildingLocation(BuildingTypes) const; CvBuildingInfo::isGovernmentCenter() const; CvCity::isGovernmentCenter() const; CvCity::getFirstBuildingOrder(BuildingTypes) const; CvGlobals::getBuildingClassInfo(BuildingClassTypes); CvBuildingClassInfo::isNoLimit() const; CvBuildingInfo::getBuildingClassType() const; isWorldWonderClass(BuildingClassTypes); CvCity::isWorldWondersMaxed() const; isTeamWonderClass(BuildingClassTypes); CvCity::isTeamWondersMaxed() const; isNationalWonderClass(BuildingClassTypes); CvCity::isNationalWondersMaxed() const; CvCity::isBuildingsMaxed() const; CvBuildingInfo::getHolyCity() const; CvCity::isHolyCity(ReligionTypes) const; CvBuildingInfo::getPrereqAndBonus() const; CvCity::hasBonus(BonusTypes) const; CvPlayer::isNoCorporations() const; CvGlobals::getNUM_CORPORATION_PREREQ_BONUSES(); CvGlobals::getCorporationInfo(CorporationTypes); CvCorporationInfo::getPrereqBonus(int) const; CvCity::plot() const; CvBuildingInfo::getMaxLatitude() const; CvPlot::getLatitude() const; CvBuildingInfo::getMinLatitude() const; CvGlobals::getNUM_BUILDING_PREREQ_OR_BONUSES(); CvBuildingInfo::getPrereqOrBonuses(int) const; CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvGlobals::getNumBuildingClassInfos(); CvBuildingInfo::isBuildingClassNeededInCity(int) const; CvCivilizationInfo::getCivilizationBuildings(int) const; CvGlobals::getUSE_CANNOT_CONSTRUCT_CALLBACK()

## CvCity::updateMaintenance() [795] CvCity.cpp:6477-6510 (depth 0)
    6485: if (!isDisorder() && !isWeLoveTheKingDay() && (getPopulation() > 0))
    6494: if( GET_PLAYER(getOwnerINLINE()).isRebel() )
    6500: if (iOldMaintenance != iNewMaintenance)
    calls: CvCity::getMaintenanceTimes100() const; CvCity::isDisorder() const; CvCity::getPopulation() const; CvCity::isWeLoveTheKingDay() const; CvCity::calculateBaseMaintenanceTimes100() const; CvCity::getMaintenanceModifier() const; CvCity::getOwnerINLINE() const; CvPlayer::isRebel() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::changeTotalMaintenance(int)
