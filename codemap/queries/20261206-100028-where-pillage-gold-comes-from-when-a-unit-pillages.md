# Query: where pillage gold comes from when a unit pillages

From CvUnit::pillage(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvUnit::pillage() [10137] (5006 below)

## CvUnit::pillage() [10137] CvUnit.cpp:5420-5590 (depth 0)
    5429: if (!canPillage(pPlot))
    5431: return false;
    5434: if (pPlot->isOwned())
    5437: if (!isEnemy(pPlot->getTeam(), pPlot))
    5439: if ((pPlot->getImprovementType() == NO_IMPROVEMENT) || (pPlot->getOwnerINLINE() != getOwnerINLINE()))
    5441: return false;
    5446: if (pPlot->isWater())
    5454: if (NULL != pInterceptor)
    5463: return false;
    5467: if (pPlot->getImprovementType() != NO_IMPROVEMENT)
    5471: if (pPlot->getTeam() != getTeam())
    5490: if (iPillageGold > 0)
    5499: if (GC.getDefineINT("IDW_ENABLED") && GC.getDefineINT("IDW_PILLAGE_INFLUENCE_ENABLED"))
    5501: if (atWar(pPlot->getTeam(), getTeam()))
    5522: if (fInfluenceRatio > 0.0f)
    5536: if (pPlot->isOwned())
    5545: if (fInfluenceRatio > 0.0f)
    5564: else if (pPlot->isRoute())
    5572: if (pPlot->isActiveVisible(false))
    5584: if (eTempImprovement != NO_IMPROVEMENT || eTempRoute != NO_ROUTE)
    5589: return true;
    calls: CvWString::CvWString(); CvUnit::plot() const; CvUnit::canPillage(CvPlot const*) const; CvWString::~CvWString(); CvPlot::isOwned() const; CvPlot::getTeam() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvPlot::getImprovementType() const; CvPlot::getOwnerINLINE() const; CvUnit::getOwnerINLINE() const; CvPlot::isWater() const; CvUnit::bestSeaPillageInterceptor(CvUnit*, int) const; CvGlobals::getCOMBAT_DIE_SIDES(); CvGlobals::getInstance(); CvUnit::setMadeAttack(bool); CvUnit::withdrawalProbability() const; CvUnit::changeExtraWithdrawal(int); CvUnit::attack(CvPlot*, bool); CvUnit::getTeam() const; operator new(unsigned int); CyPlot::CyPlot(CvPlot*); CyUnit::CyUnit(CvUnit*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyPlot>(CyPlot*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::makePythonObject<class CyUnit>(CyUnit*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvGlobals::getDefineINT(char const*) const; atWar(TeamTypes, TeamTypes); CvUnit::doPillageInfluence(); CvPlayer::changeGold(int); CvPlayerAI::getPlayer(PlayerTypes); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getImprovementInfo(ImprovementTypes); CvInfoBase::getTextKeyWide() const; CvWString::CvWString(char const*); CvWString::operator=(CvWString const&); CvWString::Format(unsigned short const*, ...); CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvWString::CvWString(CvWString const&); CvUnit::getButton() const; CvUnit::getNameKey() const; CvUnit::getVisualCivAdjective(TeamTypes) const; CvImprovementInfo::getImprovementPillage() const; CvPlot::setImprovementType(ImprovementTypes); CvPlot::isRoute() const; CvPlot::getRouteType() const; CvPlot::setRouteType(RouteTypes, bool); CvGlobals::getMOVE_DENOMINATOR(); CvUnit::changeMoves(int); CvPlot::isActiveVisible(bool) const; CvMissionDefinition::CvMissionDefinition(); CvDLLUtilityIFaceBase::getSecsPerTurn(…); CvGlobals::getMissionInfo(MissionTypes); CvMissionInfo::getTime() const; CvMissionDefinition::setMissionTime(float); CvMissionDefinition::setMissionType(MissionTypes); CvMissionDefinition::setPlot(CvPlot const*); CvMissionDefinition::setUnit(BattleUnitTypes, CvUnit*); addEntityMission(CvMissionDefinition const*); CvEventReporter::getInstance(); CvEventReporter::unitPillage(CvUnit*, ImprovementTypes, RouteTypes, PlayerTypes)
