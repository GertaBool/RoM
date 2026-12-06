# Query: whether a unit with iCost -1 can be trained (the production cost test in canTrain)

From CvPlayer::canTrain(UnitTypes, bool, bool, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlayer::canTrain(UnitTypes, bool, bool, bool) const [7635] (69 below)

## CvPlayer::canTrain(UnitTypes, bool, bool, bool) const [7635] CvPlayer.cpp:6844-7063 (depth 0)
    6857: if (GC.getCivilizationInfo(getCivilizationType()).getCivilizationUnits(eUnitClass) != eUnit)
    6859: return false;
    6862: if (!bIgnoreCost)
    6864: if (kUnit.getProductionCost() == -1)
    6866: return false;
    6870: if (GC.getGameINLINE().isOption(GAMEOPTION_ONE_CITY_CHALLENGE) && isHuman())
    6872: if (kUnit.isFound())
    6874: return false;
    6878: if (GC.getGameINLINE().isOption(GAMEOPTION_NO_ESPIONAGE))
    6880: if (kUnit.isSpy() || kUnit.getEspionagePoints() > 0)
    6882: return false;
    6886: if (!(GET_TEAM(getTeam()).isHasTech((TechTypes)(kUnit.getPrereqAndTech()))))
    6888: return false;
    6896: if (kUnit.getMaxStartEra() != NO_ERA)
    6898: if (GC.getGameINLINE().getStartEra() > kUnit.getMaxStartEra())
    6900: return false;
    6904: if (kUnit.getForceObsoleteTech() != NO_TECH)
    6906: if (GET_TEAM(getTeam()).isHasTech((TechTypes)(kUnit.getForceObsoleteTech())))
    6908: return false;
    6912: if (kUnit.getPrereqGameOption() != NO_GAMEOPTION)
    6914: if (!(GC.getGameINLINE().isOption((GameOptionTypes)kUnit.getPrereqGameOption())))
    6916: return false;
    6920: if (kUnit.getNotGameOption() != NO_GAMEOPTION)
    6922: if (GC.getGameINLINE().isOption((GameOptionTypes)kUnit.getNotGameOption()))
    6924: return false;
    6930: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    6932: if (kUnit.isPrereqOrCivics(iI))
    6935: if (GET_TEAM(getTeam()).isHasTech((TechTypes)(GC.getCivicInfo(CivicTypes(iI))).getTechPrereq()))
    6941: if (!bNoReqCivic && !bHasReqTech)
    6943: return false;
    6949: for (iI = 0; iI < GC.getNUM_UNIT_AND_TECH_PREREQS(); iI++)
    6951: if (kUnit.getPrereqAndTechs(iI) != NO_TECH)
    6953: if (!(GET_TEAM(getTeam()).isHasTech((TechTypes)(kUnit.getPrereqAndTechs(iI)))))
    6955: return false;
    6960: if (kUnit.getStateReligion() != NO_RELIGION)
    6962: if (getStateReligion() != kUnit.getStateReligion())
    6964: return false;
    6968: if (GC.getGameINLINE().isUnitClassMaxedOut(eUnitClass))
    6970: return false;
    6973: if (GET_TEAM(getTeam()).isUnitClassMaxedOut(eUnitClass))
    6975: return false;
    6978: if (isUnitClassMaxedOut(eUnitClass))
    6980: return false;
    6983: if (!bTestVisible)
    6985: if (GC.getGameINLINE().isUnitClassMaxedOut(eUnitClass, (GET_TEAM(getTeam()).getUnitClassMaking(eUnitClass) + ((bContinue) ? -1 : 0))))
    6987: return false;
    6990: if (GET_TEAM(getTeam()).isUnitClassMaxedOut(eUnitClass, (GET_TEAM(getTeam()).getUnitClassMaking(eUnitClass) + ((bContinue) ? -1 : 0))))
    6992: return false;
    6995: if (isUnitClassMaxedOut(eUnitClass, (getUnitClassMaking(eUnitClass) + ((bContinue) ? -1 : 0))))
    6997: return false;
    7000: if (GC.getGameINLINE().isNoNukes() || !GC.getGameINLINE().isNukesValid())
    7002: if (kUnit.getNukeRange() != -1)
    7004: return false;
    7008: if (kUnit.getSpecialUnitType() != NO_SPECIALUNIT)
    7010: if (!(GC.getGameINLINE().isSpecialUnitValid((SpecialUnitTypes)(kUnit.getSpecialUnitType()))))
    7012: return false;
    7023: for (iI = 0; iI < GC.getNumCivicInfos(); iI++)
    7025: if (kUnit.isPrereqOrCivics(iI))
    7028: if (isCivic(CivicTypes(iI)))
    7034: if (!bNoReqCivic && !bValid)
    7036: return false;
    7039: if (kUnit.isStateReligion())
    7041: if (getStateReligion() == NO_RELIGION)
    7043: return false;
    7047: if(kUnit.isInquisitor())
    7049: if(!(isInquisitionConditions()))
    7051: return false;
    7062: return true;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getUnitClassType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvUnitInfo::getProductionCost() const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getGameINLINE(); CvPlayer::isHuman() const; CvUnitInfo::isFound() const; CvUnitInfo::getEspionagePoints() const; CvUnitInfo::isSpy() const; CvUnitInfo::getPrereqAndTech() const; CvPlayer::getTeam() const; CvTeam::isHasTech(TechTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnitInfo::getMaxStartEra() const; CvGame::getStartEra() const; CvUnitInfo::getForceObsoleteTech() const; CvUnitInfo::getPrereqGameOption() const; CvUnitInfo::getNotGameOption() const; CvGlobals::getNumCivicInfos(); CvUnitInfo::isPrereqOrCivics(int) const; CvGlobals::getCivicInfo(CivicTypes); CvCivicInfo::getTechPrereq() const; CvGlobals::getNUM_UNIT_AND_TECH_PREREQS(); CvUnitInfo::getPrereqAndTechs(int) const; CvUnitInfo::getStateReligion() const; CvPlayer::getStateReligion() const; CvGame::isUnitClassMaxedOut(UnitClassTypes, int); CvTeam::isUnitClassMaxedOut(UnitClassTypes, int) const; CvPlayer::isUnitClassMaxedOut(UnitClassTypes, int) const; CvTeam::getUnitClassMaking(UnitClassTypes) const; CvPlayer::getUnitClassMaking(UnitClassTypes) const; CvGame::isNoNukes() const; CvGame::isNukesValid() const; CvUnitInfo::getNukeRange() const; CvUnitInfo::getSpecialUnitType() const; CvGame::isSpecialUnitValid(SpecialUnitTypes); CvPlayer::isCivic(CivicTypes) const; CvUnitInfo::isStateReligion() const; CvUnitInfo::isInquisitor() const; CvPlayer::isInquisitionConditions() const
