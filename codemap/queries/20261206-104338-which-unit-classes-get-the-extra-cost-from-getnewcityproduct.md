# Query: which unit classes get the extra cost from getNewCityProductionValue, at init and when civ effects reset

From CvPlayer::resetCivTypeEffects(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlayer::resetCivTypeEffects() [7314] (5022 below)

## CvPlayer::resetCivTypeEffects() [7314] CvPlayer.cpp:1477-1513 (depth 0)
    1480: if( !isAlive() )
    1482: for (iI = 0; iI < GC.getNumCivicOptionInfos(); iI++)
    1487: for (iI = 0; iI < GC.getNumEventInfos(); iI++)
    1492: for (iI = 0; iI < GC.getNumEventTriggerInfos(); iI++)
    1494: if( (!GC.getEventTriggerInfo((EventTriggerTypes)iI).isGlobal()) && (!GC.getEventTriggerInfo((EventTriggerTypes)iI).isTeam() || GET_TEAM(getTeam()).getNumMembers() == 1) )
    1501: for (iI = 0; iI < GC.getNumUnitClassInfos(); ++iI)
    1505: if (NO_UNIT != eUnit)
    1507: if (GC.getUnitInfo(eUnit).isFound())
    calls: CvPlayer::isAlive() const; CvGlobals::getNumCivicOptionInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationInitialCivics(int) const; CvPlayer::getCivilizationType() const; CvPlayer::setCivics(CivicOptionTypes, CivicTypes); CvGlobals::getNumEventInfos(); CvPlayer::resetEventOccured(EventTypes, bool); CvGlobals::getNumEventTriggerInfos(); CvGlobals::getEventTriggerInfo(EventTriggerTypes); CvEventTriggerInfo::isTeam() const; CvEventTriggerInfo::isGlobal() const; CvPlayer::getTeam() const; CvTeam::getNumMembers() const; CvTeamAI::getTeam(TeamTypes); CvPlayer::resetTriggerFired(EventTriggerTypes); CvGlobals::getNumUnitClassInfos(); CvCivilizationInfo::getCivilizationUnits(int) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::isFound() const; CvPlayer::setUnitExtraCost(UnitClassTypes, int); CvPlayer::getNewCityProductionValue() const
