# Query: when a building that needs a unit level can be built, where the level is read and raised

From CvPlayer::canConstruct(BuildingTypes, bool, bool, bool) const, CvBuildingInfo::read(CvXMLLoadUtility*), CvUnit::setLevel(int); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 3 functions.

Not expanded (calls below depth 0): CvPlayer::canConstruct(BuildingTypes, bool, bool, bool) const [7637] (86 below); CvBuildingInfo::read(CvXMLLoadUtility*) [4054] (127 below); CvUnit::setLevel(int) [9806] (13 below)

## CvPlayer::canConstruct(BuildingTypes, bool, bool, bool) const [7637] CvPlayer.cpp:7067-7278 (depth 0)
    7081: if (GC.getCivilizationInfo(getCivilizationType()).getCivilizationBuildings(eBuildingClass) != eBuilding)
    7083: return false;
    7091: if (kBuilding.getPrereqGameOption() != NO_GAMEOPTION)
    7093: if (!(GC.getGameINLINE().isOption((GameOptionTypes)kBuilding.getPrereqGameOption())))
    7095: return false;
    7099: if (kBuilding.getNotGameOption() != NO_GAMEOPTION)
    7101: if (GC.getGameINLINE().isOption((GameOptionTypes)kBuilding.getNotGameOption()))
    7103: return false;
    7110: if (!bIgnoreCost)
    7112: if (kBuilding.getProductionCost() == -1)
    7114: return false;
    7118: if (!(currentTeam.isHasTech((TechTypes)(kBuilding.getPrereqAndTech()))))
    7120: return false;
    7123: for (iI = 0; iI < GC.getNUM_BUILDING_AND_TECH_PREREQS(); iI++)
    7125: if (kBuilding.getPrereqAndTechs(iI) != NO_TECH)
    7127: if (!(currentTeam.isHasTech((TechTypes)(kBuilding.getPrereqAndTechs(iI)))))
    7129: return false;
    7134: if (currentTeam.isObsoleteBuilding(eBuilding))
    7136: return false;
    7139: if (kBuilding.getSpecialBuildingType() != NO_SPECIALBUILDING)
    7141: if (!(currentTeam.isHasTech((TechTypes)(GC.getSpecialBuildingInfo((SpecialBuildingTypes) kBuilding.getSpecialBuildingType()).getTechPrereq()))))
    7143: return false;
    7147: if (kBuilding.getStateReligion() != NO_RELIGION)
    7149: if (getStateReligion() != kBuilding.getStateReligion())
    7151: return false;
    7155: if (GC.getGameINLINE().countCivTeamsEverAlive() < kBuilding.getNumTeamsPrereq())
    7157: return false;
    7160: if (kBuilding.getVictoryPrereq() != NO_VICTORY)
    7162: if (!(GC.getGameINLINE().isVictoryValid((VictoryTypes)(kBuilding.getVictoryPrereq()))))
    7164: return false;
    7167: if (isMinorCiv())
    7169: return false;
    7172: if (currentTeam.getVictoryCountdown((VictoryTypes)kBuilding.getVictoryPrereq()) >= 0)
    7174: return false;
    7178: if (kBuilding.getMaxStartEra() != NO_ERA)
    7180: if (GC.getGameINLINE().getStartEra() > kBuilding.getMaxStartEra())
    7182: return false;
    7186: if (GC.getGameINLINE().isBuildingClassMaxedOut(eBuildingClass))
    7188: return false;
    7191: if (currentTeam.isBuildingClassMaxedOut(eBuildingClass))
    7193: return false;
    7196: if (isBuildingClassMaxedOut(eBuildingClass))
    7198: return false;
    7203: for (iI = 0; iI < numBuildingClassInfos; iI++)
    7207: if (NO_BUILDING != ePrereqBuilding && currentTeam.isObsoleteBuilding(ePrereqBuilding))
    7209: if (getBuildingClassCount((BuildingClassTypes)iI) < getBuildingClassPrereqBuilding(eBuilding, (BuildingClassTypes)iI, 0))
    7211: return false;
    7216: if (!bTestVisible)
    7218: if (GC.getGameINLINE().isBuildingClassMaxedOut(eBuildingClass, (currentTeam.getBuildingClassMaking(eBuildingClass) + ((bContinue) ? -1 : 0))))
    7220: return false;
    7223: if (currentTeam.isBuildingClassMaxedOut(eBuildingClass, (currentTeam.getBuildingClassMaking(eBuildingClass) + ((bContinue) ? -1 : 0))))
    7225: return false;
    7228: if (isBuildingClassMaxedOut(eBuildingClass, (getBuildingClassMaking(eBuildingClass) + ((bContinue) ? -1 : 0))))
    7230: return false;
    7233: if (GC.getGameINLINE().isNoNukes())
    7235: if (kBuilding.isAllowsNukes())
    7237: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    7239: if (GC.getUnitInfo((UnitTypes)iI).getNukeRange() != -1)
    7241: return false;
    7247: if (kBuilding.getSpecialBuildingType() != NO_SPECIALBUILDING)
    7249: if (!(GC.getGameINLINE().isSpecialBuildingValid((SpecialBuildingTypes)(kBuilding.getSpecialBuildingType()))))
    7251: return false;
    7255: if (getNumCities() < kBuilding.getNumCitiesPrereq())
    7257: return false;
    7260: if (getHighestUnitLevel() < kBuilding.getUnitLevelPrereq())
    7265: return false;
    7268: for (iI = 0; iI < numBuildingClassInfos; iI++)
    7270: if (getBuildingClassCount((BuildingClassTypes)iI) < getBuildingClassPrereqBuilding(eBuilding, ((BuildingClassTypes)iI), ((bContinue) ? 0 : getBuildingClassMaking(eBuildingClass))))
    7272: return false;
    7277: return true;
    calls: CvPlayer::getTeam() const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getBuildingInfo(BuildingTypes); CvGlobals::getInstance(); CvBuildingInfo::getBuildingClassType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvPlayer::getCivilizationType() const; CvBuildingInfo::getPrereqGameOption() const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getGameINLINE(); CvBuildingInfo::getNotGameOption() const; CvBuildingInfo::getProductionCost() const; CvBuildingInfo::getPrereqAndTech() const; CvTeam::isHasTech(TechTypes) const; CvGlobals::getNUM_BUILDING_AND_TECH_PREREQS(); CvBuildingInfo::getPrereqAndTechs(int) const; CvTeam::isObsoleteBuilding(BuildingTypes) const; CvBuildingInfo::getSpecialBuildingType() const; CvGlobals::getSpecialBuildingInfo(SpecialBuildingTypes); CvSpecialBuildingInfo::getTechPrereq() const; CvBuildingInfo::getStateReligion() const; CvPlayer::getStateReligion() const; CvGame::countCivTeamsEverAlive() const; CvBuildingInfo::getNumTeamsPrereq() const; CvBuildingInfo::getVictoryPrereq() const; CvGame::isVictoryValid(VictoryTypes) const; CvPlayer::isMinorCiv() const; CvTeam::getVictoryCountdown(VictoryTypes) const; CvBuildingInfo::getMaxStartEra() const; CvGame::getStartEra() const; CvGame::isBuildingClassMaxedOut(BuildingClassTypes, int); CvTeam::isBuildingClassMaxedOut(BuildingClassTypes, int) const; CvPlayer::isBuildingClassMaxedOut(BuildingClassTypes, int) const; CvGlobals::getNumBuildingClassInfos(); CvPlayer::getBuildingClassCount(BuildingClassTypes) const; CvPlayer::getBuildingClassPrereqBuilding(BuildingTypes, BuildingClassTypes, int) const; CvTeam::getBuildingClassMaking(BuildingClassTypes) const; CvPlayer::getBuildingClassMaking(BuildingClassTypes) const; CvGame::isNoNukes() const; CvBuildingInfo::isAllowsNukes() const; CvGlobals::getNumUnitInfos(); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getNukeRange() const; CvGame::isSpecialBuildingValid(SpecialBuildingTypes); CvBuildingInfo::getNumCitiesPrereq() const; CvPlayer::getNumCities() const; CvBuildingInfo::getUnitLevelPrereq() const; CvPlayer::getHighestUnitLevel() const

## CvBuildingInfo::read(CvXMLLoadUtility*) [4054] CvInfos.cpp:11038-11680 (depth 0)
    11049: if (!CvHotkeyInfo::read(pXML))
    11051: return false;
    11139: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"TechTypes"))
    11141: if (pXML->SkipToNextVal())
    11146: if (0 < iNumSibs)
    11148: if (pXML->GetChildXmlVal(szTextVal))
    11151: for (j=0;j<iNumSibs;j++)
    11154: if (!pXML->GetNextXmlVal(szTextVal))
    11156: break;
    11172: else
    11184: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"PrereqBonuses"))
    11188: if (pXML->SkipToNextVal())
    11194: if (0 < iNumChildren)
    11198: if (pXML->GetChildXmlVal(szTextVal))
    11202: for (j=0;j<iNumChildren;j++)
    11211: if (!pXML->GetNextXmlVal(szTextVal))
    11213: break;
    11231: else
    11376: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"SeaPlotYieldChanges"))
    11382: else
    11388: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"RiverPlotYieldChanges"))
    11394: else
    11400: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"GlobalSeaPlotYieldChanges"))
    11406: else
    11412: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"YieldChanges"))
    11418: else
    11424: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"YieldModifiers"))
    11430: else
    11436: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"PowerYieldModifiers"))
    11442: else
    11448: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"AreaYieldModifiers"))
    11454: else
    11460: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"GlobalYieldModifiers"))
    11466: else
    11471: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"CommerceChanges"))
    11476: else
    11481: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"ObsoleteSafeCommerceChanges"))
    11486: else
    11491: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"CommerceChangeDoubleTimes"))
    11496: else
    11501: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"CommerceModifiers"))
    11506: else
    11511: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"GlobalCommerceModifiers"))
    11516: else
    11521: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"SpecialistExtraCommerces"))
    11526: else
    11531: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"StateReligionCommerces"))
    11536: else
    11541: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"CommerceHappinesses"))
    11546: else
    11556: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"CommerceFlexibles"))
    11561: else
    11566: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"CommerceChangeOriginalOwners"))
    11571: else
    11592: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"SpecialistYieldChanges"))
    11596: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"SpecialistYieldChange"))
    11598: for(j=0;j<iNumChildren;j++)
    11602: if (k > -1)
    11606: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"YieldChanges"))
    11612: else
    11618: if (!gDLL->getXMLIFace()->NextSibling(pXML->GetXML()))
    11620: break;
    11633: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"BonusYieldModifiers"))
    11637: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"BonusYieldModifier"))
    11639: for(j=0;j<iNumChildren;j++)
    11643: if (k > -1)
    11647: if (gDLL->getXMLIFace()->SetToChildByTagName(pXML->GetXML(),"YieldModifiers"))
    11653: else
    11660: if (!gDLL->getXMLIFace()->NextSibling(pXML->GetXML()))
    11662: break;
    11679: return true;
    calls: CvString::CvString(); CvHotkeyInfo::read(CvXMLLoadUtility*); CvString::~CvString(); CvXMLLoadUtility::GetChildXmlValByName(std::basic_string<char, std::char_traits<char>, std::allocator<char>>&, char const*, char*); CvString::operator char const *() const; CvXMLLoadUtility::FindInInfoClass(char const*, bool); CvBuildingInfo::setArtDefineTag(char const*); CvBuildingInfo::setMovieDefineTag(char const*); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::SetToChildByTagName(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvXMLLoadUtility::GetXML(); CvXMLLoadUtility::SkipToNextVal(); CvDLLXmlIFaceBase::GetNumChildren(…); CvGlobals::getNUM_BUILDING_AND_TECH_PREREQS(); CvXMLLoadUtility::InitList<int>(int**, int, int); CvXMLLoadUtility::GetChildXmlVal(std::basic_string<char, std::char_traits<char>, std::allocator<char>>&, char*); CvXMLLoadUtility::GetNextXmlVal(std::basic_string<char, std::char_traits<char>, std::allocator<char>>&, char*); CvDLLXmlIFaceBase::SetToParent(…); CvGlobals::getNUM_BUILDING_PREREQ_OR_BONUSES(); CvGlobals::getNumTraitInfos(); CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, int, int, int); CvXMLLoadUtility::GetChildXmlValByName(int*, char const*, int); CvXMLLoadUtility::GetChildXmlValByName(bool*, char const*, bool); CvXMLLoadUtility::GetChildXmlValByName(float*, char const*, float); CvXMLLoadUtility::SetYields(int**); CvXMLLoadUtility::SetCommerce<int>(int**); CvGlobals::getNumReligionInfos(); CvGlobals::getNumSpecialistInfos(); CvXMLLoadUtility::SetCommerce<bool>(bool**); CvXMLLoadUtility::InitList<bool>(bool**, int, bool); CvBuildingInfo::setConstructSound(char const*); CvGlobals::getNumBonusInfos(); CvGlobals::getNumUnitCombatInfos(); CvGlobals::getNumBuildingClassInfos(); CvXMLLoadUtility::SetVariableListTagPair(bool**, char const*, int, int, bool); CvXMLLoadUtility::Init2DIntList(int***, int, int); operator delete[](void*); CvDLLXmlIFaceBase::NextSibling(…); CvGlobals::getNumFlavorTypes(); CvGlobals::getFlavorTypes(); CvXMLLoadUtility::SetVariableListTagPair(int**, char const*, CvString*, int, int); CvGlobals::getNumImprovementInfos()

## CvUnit::setLevel(int) [9806] CvUnit.cpp:11386-11402 (depth 0)
    11387: if (getLevel() != iNewValue)
    11392: if (getLevel() > GET_PLAYER(getOwnerINLINE()).getHighestUnitLevel())
    11397: if (IsSelected())
    calls: CvUnit::getLevel() const; CvPlayer::getHighestUnitLevel() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvPlayer::setHighestUnitLevel(int); CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace()
