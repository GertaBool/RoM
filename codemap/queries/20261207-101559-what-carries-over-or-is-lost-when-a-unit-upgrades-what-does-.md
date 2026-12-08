# Query: What carries over or is lost when a unit upgrades, what does an upgrade cost, does research get cheaper when other teams know a tech, and is an improvement's growth lost when it is replaced?

From CvUnit::upgrade(UnitTypes), CvUnit::upgradePrice(UnitTypes) const, CvPlayer::calculateResearchModifier(TechTypes) const, CvPlot::setImprovementType(ImprovementTypes), CvUnit::convert(CvUnit*); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 5 functions.

Not expanded (calls below depth 0): CvUnit::upgrade(UnitTypes) [10215] (5019 below); CvUnit::upgradePrice(UnitTypes) const [10202] (52 below); CvPlayer::calculateResearchModifier(TechTypes) const [7675] (33 below); CvPlot::setImprovementType(ImprovementTypes) [8374] (5006 below); CvUnit::convert(CvUnit*) [10135] (5010 below)

## CvUnit::upgrade(UnitTypes) [10215] CvUnit.cpp:8466-8515 (depth 0)
    8469: if (!canUpgrade(eUnit))
    8471: return;
    8489: if (pUpgradeUnit->getLeaderUnitType() == NO_UNIT)
    8491: if (pUpgradeUnit->getExperience() > GC.getDefineINT("MAX_EXPERIENCE_AFTER_UPGRADE"))
    8506: if( gUnitLogLevel > 2 )
    calls: CvUnit::canUpgrade(UnitTypes, bool) const; CvUnit::upgradePrice(UnitTypes) const; CvPlayer::changeGold(int); CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvPlayer::initUnit(UnitTypes, int, int, UnitAITypes, DirectionTypes); CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvUnit::AI_getUnitAIType(…); CvUnit::getGroup() const; CvUnit::joinGroup(CvSelectionGroup*, bool, bool); CvUnit::convert(CvUnit*); CvUnit::finishMoves(); CvUnit::getLeaderUnitType() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvUnit::getExperience() const; CvUnit::setExperience(int, int); CvEventReporter::getInstance(); CvEventReporter::unitUpgraded(CvUnit*, CvUnit*, int); CvWString::CvWString(); getUnitAIString(CvWString&, UnitAITypes); logBBAI(char*, ...); CvPlayer::getCivilizationDescription(unsigned int) const; CvWString::~CvWString(); CvWString::GetCString() const; CvUnit::getName(unsigned int) const; CvUnitAI::AI_getUnitAIType() const

## CvUnit::upgradePrice(UnitTypes) const [10202] CvUnit.cpp:8039-8094 (depth 0)
    8047: if(GC.getUSE_UPGRADE_UNIT_PRICE_CALLBACK())
    8055: if (lResult >= 0)
    8057: return lResult;
    8063: if (isBarbarian())
    8065: return 0;
    8072: if (!isHuman() && !isBarbarian())
    8093: return iPrice;
    calls: CvGlobals::getUSE_UPGRADE_UNIT_PRICE_CALLBACK(); CvGlobals::getInstance(); CyArgsList::CyArgsList(); CvUnit::getOwnerINLINE() const; CyArgsList::add(int); CvUnit::getID() const; CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs(); CvUnit::isBarbarian() const; CvGlobals::getDefineINT(char const*) const; CvPlayer::getProductionNeeded(UnitTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getUnitType() const; CvUnit::isHuman() const; CvGame::getHandicapType() const; CvGlobals::getHandicapInfo(HandicapTypes); CvGlobals::getGameINLINE(); CvHandicapInfo::getAIUnitUpgradePercent() const; CvHandicapInfo::getAIPerEraModifier() const; CvPlayer::getCurrentEra() const; CvPlayer::getUnitUpgradePriceModifier() const; CvUnit::getUpgradeDiscount() const

## CvPlayer::calculateResearchModifier(TechTypes) const [7675] CvPlayer.cpp:8351-8469 (depth 0)
    8354: if (NO_TECH == eTech)
    8356: return iModifier;
    8367: if( GC.getDefineINT("TECH_DIFFUSION_ENABLE") )
    8371: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    8373: if (GET_TEAM((TeamTypes)iI).isAlive())
    8375: if (GET_TEAM((TeamTypes)iI).isHasTech(eTech))
    8377: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)iI))
    8381: if( GET_TEAM(getTeam()).isOpenBorders((TeamTypes)iI) || GET_TEAM((TeamTypes)iI).isVassal(getTeam()) )
    8385: else if( GET_TEAM(getTeam()).isAtWar((TeamTypes)iI) || GET_TEAM(getTeam()).isVassal((TeamTypes)iI) )
    8395: if (knownExp > 0.0)
    8403: if( iTechScorePercent < iWelfareThreshold )
    8405: if( knownExp > 0.0 )
    8411: else
    8414: for (int iI = 0; iI < MAX_CIV_TEAMS; iI++)
    8416: if (GET_TEAM((TeamTypes)iI).isAlive())
    8418: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)iI))
    8420: if (GET_TEAM((TeamTypes)iI).isHasTech(eTech))
    8430: if (iPossibleKnownCount > 0)
    8439: for (int iI = 0; iI < GC.getNUM_OR_TECH_PREREQS(); iI++)
    8441: if (GC.getTechInfo(eTech).getPrereqOrTechs(iI) != NO_TECH)
    8443: if (!(GET_TEAM(getTeam()).isHasTech((TechTypes)(GC.getTechInfo(eTech).getPrereqOrTechs(iI)))))
    8454: if( iPossiblePaths > iUnknownPaths )
    8465: return iModifier;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvTeam::isHasTech(TechTypes) const; CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvTeam::isOpenBorders(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; CvTeam::isAtWar(TeamTypes) const; CvGlobals::getTECH_DIFFUSION_KNOWN_TEAM_MODIFIER(); CvTeam::getBestKnownTechScorePercent() const; CvGlobals::getTECH_DIFFUSION_WELFARE_THRESHOLD(); CvGame::getCurrentEra() const; CvGlobals::getTECH_DIFFUSION_WELFARE_MODIFIER(); CvGlobals::getGameINLINE(); CvGlobals::getNUM_OR_TECH_PREREQS(); CvGlobals::getTechInfo(TechTypes); CvTechInfo::getPrereqOrTechs(int) const; CvGlobals::getTECH_COST_FIRST_KNOWN_PREREQ_MODIFIER(); CvGlobals::getTECH_COST_KNOWN_PREREQ_MODIFIER(); CvGlobals::getEraInfo(EraTypes); CvTechInfo::getEra() const; CvEraInfo::getTechCostModifier() const; CvGlobals::getTECH_COST_MODIFIER()

## CvPlot::setImprovementType(ImprovementTypes) [8374] CvPlot.cpp:5825-5936 (depth 0)
    5829: if (getImprovementType() != eNewValue)
    5831: if (getImprovementType() != NO_IMPROVEMENT)
    5833: if (area())
    5837: if (isOwned())
    5847: if (getImprovementType() == NO_IMPROVEMENT)
    5854: for (iI = 0; iI < MAX_TEAMS; ++iI)
    5856: if (GET_TEAM((TeamTypes)iI).isAlive())
    5858: if (isVisible((TeamTypes)iI, false))
    5865: if (getImprovementType() != NO_IMPROVEMENT)
    5867: if (area())
    5871: if (isOwned())
    5880: for (iI = 0; iI < NUM_CITY_PLOTS; ++iI)
    5884: if (pLoopPlot != NULL)
    5888: if (pLoopCity != NULL)
    5896: if ( (NO_IMPROVEMENT != getImprovementType() && GC.getImprovementInfo(getImprovementType()).isActsAsCity()) != (NO_IMPROVEMENT != eOldImprovement && GC.getImprovementInfo(eOldImprovement).isActsAsCity()) )
    5902: if (NO_IMPROVEMENT != eOldImprovement && GC.getImprovementInfo(eOldImprovement).isActsAsCity())
    5907: if (GC.getGameINLINE().isDebugMode())
    5912: if (getImprovementType() != NO_IMPROVEMENT)
    5917: if (getImprovementType() == NO_IMPROVEMENT)
    5923: if (NULL != pWorkingCity)
    5925: if ((NO_IMPROVEMENT != eNewValue && pWorkingCity->getImprovementFreeSpecialists(eNewValue) > 0) || (NO_IMPROVEMENT != eOldImprovement && pWorkingCity->getImprovementFreeSpecialists(eOldImprovement) > 0))
    calls: CvPlot::getImprovementType() const; CvPlot::area() const; CvArea::changeNumImprovements(ImprovementTypes, int); CvPlot::isOwned() const; CvPlayer::changeImprovementCount(ImprovementTypes, int); CvPlayerAI::getPlayer(PlayerTypes); CvPlot::getOwnerINLINE() const; CvPlot::updatePlotGroupBonus(bool); CvPlot::setImprovementDuration(int); CvPlot::setUpgradeProgress(int); CvTeam::isAlive() const; CvTeamAI::getTeam(TeamTypes); CvPlot::isVisible(TeamTypes, bool) const; CvPlot::setRevealedImprovementType(TeamTypes, ImprovementTypes); CvPlot::updateIrrigated(); CvPlot::updateYield(); plotCity(int, int, int); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::getPlotCity() const; CvCity::updateFeatureHappiness(); CvGlobals::getImprovementInfo(ImprovementTypes); CvImprovementInfo::isActsAsCity() const; CvGlobals::getInstance(); CvPlot::updatePlotGroup(); CvPlot::verifyUnitValidPlot(); CvGame::isDebugMode() const; CvGlobals::getGameINLINE(); CvPlot::setLayoutDirty(bool); CvEventReporter::getInstance(); CvEventReporter::improvementBuilt(int, int, int); CvEventReporter::improvementDestroyed(int, int, int, int); CvPlot::getWorkingCity() const; CvCity::getImprovementFreeSpecialists(ImprovementTypes) const; CvCity::AI_setAssignWorkDirty(…); CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvCityAI::AI_setAssignWorkDirty(bool)

## CvUnit::convert(CvUnit*) [10135] CvUnit.cpp:533-598 (depth 0)
    536: for (int iI = 0; iI < GC.getNumPromotionInfos(); iI++)
    552: if (pUnit->isDescInName() && getBugOptionBOOL("MiscHover__UpdateUnitNameOnUpgrade", true, "BUG_UPDATE_UNIT_NAME_ON_UPGRADE"))
    563: if (pTransportUnit != NULL)
    571: for (uint i = 0; i < aCargoUnits.size(); ++i)
    583: if (cargoSpaceAvailable(aCargoUnits[i]->getSpecialUnitType(), aCargoUnits[i]->getDomainType()) > 0)
    587: else
    calls: CvUnit::plot() const; CvGlobals::getNumPromotionInfos(); CvGlobals::getInstance(); CvUnitInfo::getFreePromotions(int) const; CvUnit::isHasPromotion(PromotionTypes) const; CvUnit::setHasPromotion(PromotionTypes, bool); CvUnit::getGameTurnCreated() const; CvUnit::setGameTurnCreated(int); CvUnit::getDamage() const; CvUnit::setDamage(int, PlayerTypes, bool); CvUnit::getMoves() const; CvUnit::setMoves(int); CvUnit::getLevel() const; CvUnit::setLevel(int); CvPlayer::getLevelExperienceModifier() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::getExperience() const; CvUnit::setExperience(int, int); CvWString::CvWString(CvWString const&); CvUnit::getNameNoDesc() const; CvUnit::setName(CvWString); getBugOptionBOOL(char const*, bool, char const*); CvUnit::isDescInName() const; CvInfoBase::getDescription(unsigned int) const; CvWString::CvWString(unsigned short const*); CvWString::~CvWString(); CvUnit::getLeaderUnitType() const; CvUnit::setLeaderUnitType(UnitTypes); CvUnit::getTransportUnit() const; CvUnit::setTransportUnit(CvUnit*); CvUnit::getCargoUnits(std::vector<CvUnit*, std::allocator<CvUnit*>>&) const; CvUnit::cargoSpaceAvailable(SpecialUnitTypes, DomainTypes) const; CvUnit::getSpecialUnitType() const; CvUnit::getDomainType() const; CvUnit::jumpToNearestValidPlot(); CvUnit::kill(bool, PlayerTypes)
