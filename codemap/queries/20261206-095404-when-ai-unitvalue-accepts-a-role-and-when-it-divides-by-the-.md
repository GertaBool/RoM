# Query: when AI_unitValue accepts a role and when it divides by the count of attack and defence units

From CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 102 functions.

Not expanded (calls below depth 1): CvPlayerAI::AI_unitImpassableCount(UnitTypes) const [7829] (11 below); CvPlayerAI::AI_neededMissionaries(CvArea*, ReligionTypes) const [7837] (269 below); CvPlayer::countReligionSpreadUnits(CvArea*, ReligionTypes, bool) const [7596] (37 below); CvPlayerAI::AI_neededExecutives(CvArea*, CorporationTypes) const [7838] (62 below); CvPlayer::countCorporationSpreadUnits(CvArea*, CorporationTypes, bool) const [7597] (59 below); CvGameAI::AI_combatValue(UnitTypes) [2590] (12 below); CvGlobals::getDefineINT(char const*) const [3395] (3 below); CvGlobals::getInfoTypeForString(char const*, bool) const [3535] (15 below); CvPlayerAI::AI_isDoStrategy(int) const [7976] (626 below); CvPlayer::getCivilizationType() const [7169] (5 below); CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const [7831] (2 below); CvTeamAI::AI_getRivalAirPower() const [9616] (22 below); CvPlayer::getStateReligion() const [7176] (3 below); CvPlayer::hasHolyCity(ReligionTypes) const [7697] (35 below); CvPlayerAI::AI_isDoVictoryStrategy(int) const [7969] (263 below); CvPlayer::getNumCities() const [7324] (1 below); CvPlayer::hasHeadquarters(CorporationTypes) const [7703] (35 below); CvArea::countHasCorporation(CorporationTypes, PlayerTypes) const [134] (49 below)

## CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const [7830] CvPlayerAI.cpp:11419-12524 (depth 0)
    11432: if (GC.getUnitInfo(eUnit).getDomainType() != AI_unitAIDomainType(eUnitAI))
    11434: if (eUnitAI != UNITAI_ICBM)
    11436: return 0;
    11440: if (GC.getUnitInfo(eUnit).getNotUnitAIType(eUnitAI))
    11442: return 0;
    11447: if (!bValid)
    11449: switch (eUnitAI)
    11451: case UNITAI_UNKNOWN:
    11452: break;
    11454: case UNITAI_ANIMAL:
    11455: if (GC.getUnitInfo(eUnit).isAnimal())
    11459: break;
    11461: case UNITAI_SETTLE:
    11462: if (GC.getUnitInfo(eUnit).isFound())
    11466: break;
    11468: case UNITAI_WORKER:
    11469: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    11471: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    11474: break;
    11477: break;
    11479: case UNITAI_ATTACK:
    11480: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11482: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11487: break;
    11489: case UNITAI_ATTACK_CITY:
    11490: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11492: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11494: if (!(GC.getUnitInfo(eUnit).isNoCapture()))
    11500: break;
    11502: case UNITAI_COLLATERAL:
    11503: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11505: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11507: if (GC.getUnitInfo(eUnit).getCollateralDamage() > 0)
    11513: break;
    11515: case UNITAI_PILLAGE:
    11516: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11518: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11523: break;
    11525: case UNITAI_RESERVE:
    11526: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11528: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11533: break;
    11535: case UNITAI_COUNTER:
    11536: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11538: if (!(GC.getUnitInfo(eUnit).isOnlyDefensive()))
    11540: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11545: if (!bValid)
    11547: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    11549: if (GC.getUnitInfo(eUnit).getUnitClassAttackModifier(iI) > 0)
    11552: break;
    11555: if (GC.getUnitInfo(eUnit).getTargetUnitClass(iI))
    11558: break;
    11563: if (!bValid)
    11565: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    11567: if (GC.getUnitInfo(eUnit).getUnitCombatModifier(iI) > 0)
    11570: break;
    11573: if (GC.getUnitInfo(eUnit).getTargetUnitCombat(iI))
    11576: break;
    11581: if (!bValid)
    11584: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    11587: if (NO_UNITCLASS != iUnitClass && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitClass(iUnitClass))
    11590: break;
    11594: if (NO_UNITCOMBAT != iUnitCombat && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitCombat(iUnitCombat))
    11597: break;
    11603: break;
    11605: case UNITAI_CITY_DEFENSE:
    11606: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11608: if (!(GC.getUnitInfo(eUnit).isNoDefensiveBonus()))
    11610: if (GC.getUnitInfo(eUnit).getCityDefenseModifier() > 0)
    11616: break;
    11618: case UNITAI_CITY_COUNTER:
    11619: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11621: if (!(GC.getUnitInfo(eUnit).isNoDefensiveBonus()))
    11623: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11628: if (!bValid)
    11630: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    11632: if (GC.getUnitInfo(eUnit).getUnitClassDefenseModifier(iI) > 0)
    11635: break;
    11640: if (!bValid)
    11642: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    11644: if (GC.getUnitInfo(eUnit).getUnitCombatModifier(iI) > 0)
    11647: break;
    11653: break;
    11655: case UNITAI_CITY_SPECIAL:
    11656: break;
    11658: case UNITAI_PARADROP:
    11659: if (GC.getUnitInfo(eUnit).getDropRange() > 0)
    11663: break;
    11665: case UNITAI_EXPLORE:
    11671: if (GC.getUnitInfo(eUnit).getCombat() > 0 && !(GC.getUnitInfo(eUnit).isNoRevealMap()))
    11673: if (0 == AI_unitImpassableCount(eUnit))
    11681: break;
    11683: case UNITAI_MISSIONARY:
    11684: if (pArea != NULL)
    11686: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    11688: if (GC.getUnitInfo(eUnit).getReligionSpreads((ReligionTypes)iI) > 0)
    11692: if (iNeededMissionaries > 0)
    11694: if (iNeededMissionaries > countReligionSpreadUnits(pArea, ((ReligionTypes)iI)))
    11697: break;
    11703: for (iI = 0; iI < GC.getNumCorporationInfos(); iI++)
    11705: if (GC.getUnitInfo(eUnit).getCorporationSpreads((CorporationTypes)iI) > 0)
    11709: if (iNeededMissionaries > 0)
    11711: if (iNeededMissionaries > countCorporationSpreadUnits(pArea, ((CorporationTypes)iI)))
    11714: break;
    11720: break;
    11722: case UNITAI_PROPHET:
    11723: case UNITAI_ARTIST:
    11724: case UNITAI_SCIENTIST:
    11725: case UNITAI_GENERAL:
    11726: case UNITAI_MERCHANT:
    11727: case UNITAI_ENGINEER:
    11728: case UNITAI_SPY:
    11729: break;
    11731: case UNITAI_ICBM:
    11732: if (GC.getUnitInfo(eUnit).getNukeRange() != -1)
    11736: break;
    11738: case UNITAI_WORKER_SEA:
    11739: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    11741: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    11744: break;
    11747: break;
    11749: case UNITAI_ATTACK_SEA:
    11750: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11752: if (GC.getUnitInfo(eUnit).getCargoSpace() == 0)
    11754: if (!(GC.getUnitInfo(eUnit).isInvisible()) && (GC.getUnitInfo(eUnit).getInvisibleType() == NO_INVISIBLE))
    11760: break;
    11762: case UNITAI_RESERVE_SEA:
    11763: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11765: if (GC.getUnitInfo(eUnit).getCargoSpace() == 0)
    11770: break;
    11772: case UNITAI_ESCORT_SEA:
    11773: if (GC.getUnitInfo(eUnit).getCombat() > 0)
    11775: if (GC.getUnitInfo(eUnit).getCargoSpace() == 0)
    11777: if (0 == AI_unitImpassableCount(eUnit))
    11783: break;
    11785: case UNITAI_EXPLORE_SEA:
    11791: if (GC.getUnitInfo(eUnit).getCargoSpace() <= 1 && !(GC.getUnitInfo(eUnit).isNoRevealMap()))
    11798: break;
    11800: case UNITAI_ASSAULT_SEA:
    11801: case UNITAI_SETTLER_SEA:
    11802: if (GC.getUnitInfo(eUnit).getCargoSpace() > 0)
    11804: if (GC.getUnitInfo(eUnit).getSpecialCargo() == NO_SPECIALUNIT)
    11809: break;
    11811: case UNITAI_MISSIONARY_SEA:
    11812: case UNITAI_SPY_SEA:
    11813: case UNITAI_CARRIER_SEA:
    11814: case UNITAI_MISSILE_CARRIER_SEA:
    11815: if (GC.getUnitInfo(eUnit).getCargoSpace() > 0)
    11817: if (GC.getUnitInfo(eUnit).getSpecialCargo() != NO_SPECIALUNIT)
    11819: for (int i = 0; i < NUM_UNITAI_TYPES; ++i)
    11821: if (GC.getSpecialUnitInfo((SpecialUnitTypes)GC.getUnitInfo(eUnit).getSpecialCargo()).isCarrierUnitAIType(eUnitAI))
    11824: break;
    11829: break;
    11831: case UNITAI_PIRATE_SEA:
    11832: if (GC.getUnitInfo(eUnit).isAlwaysHostile() && GC.getUnitInfo(eUnit).isHiddenNationality())
    11836: break;
    11838: case UNITAI_ATTACK_AIR:
    11839: if (GC.getUnitInfo(eUnit).getAirCombat() > 0)
    11841: if (!GC.getUnitInfo(eUnit).isSuicide())
    11846: break;
    11848: case UNITAI_DEFENSE_AIR:
    11849: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11853: break;
    11855: case UNITAI_CARRIER_AIR:
    11856: if (GC.getUnitInfo(eUnit).getAirCombat() > 0)
    11858: if (GC.getUnitInfo(eUnit).getInterceptionProbability() > 0)
    11863: break;
    11865: case UNITAI_MISSILE_AIR:
    11866: if (GC.getUnitInfo(eUnit).getAirCombat() > 0)
    11868: if (GC.getUnitInfo(eUnit).isSuicide())
    11873: break;
    11875: case UNITAI_ATTACK_CITY_LEMMING:
    11877: break;
    11879: default:
    11881: break;
    11885: if (!bValid)
    11887: return 0;
    11898: switch (eUnitAI)
    11900: case UNITAI_UNKNOWN:
    11901: case UNITAI_ANIMAL:
    11902: break;
    11904: case UNITAI_SETTLE:
    11906: if (GC.getDefineINT("ROM_MULTIPLAYER_FIX") <= 0)
    11909: if (iUnitClass == GC.getInfoTypeForString("UNITCLASS_PIONEER"))
    11914: else if (iUnitClass == GC.getInfoTypeForString("UNITCLASS_COLONIST") || iUnitClass == GC.getInfoTypeForString("UNITCLASS_ROMAN_COLONIST"))
    11921: break;
    11923: case UNITAI_WORKER:
    11924: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    11926: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    11932: break;
    11934: case UNITAI_ATTACK:
    11940: iFastMoverMultiplier = AI_isDoStrategy(AI_STRATEGY_FASTMOVERS) ? 3 : 1;
    11948: if (GC.getUnitInfo(eUnit).getCombatLimit() < 100)
    11953: break;
    11955: case UNITAI_ATTACK_CITY:
    11962: iFastMoverMultiplier = AI_isDoStrategy(AI_STRATEGY_FASTMOVERS) ? 4 : 1;
    11966: if (GC.getUnitInfo(eUnit).isNoDefensiveBonus())
    11970: if (GC.getUnitInfo(eUnit).getDropRange() > 0)
    11974: if (GC.getUnitInfo(eUnit).isFirstStrikeImmune())
    11988: if (GC.getUnitInfo(eUnit).getBombardRate() > 0 || (GC.getUnitInfo(eUnit).getCollateralDamageMaxUnits() > 0 && GC.getUnitInfo(eUnit).getCollateralDamage() > 0))
    12001: for (iII = 0; iII < GC.getNumUnitClassInfos(); iII++)
    12004: if (eLoopUnit != NO_UNIT)
    12006: if (GC.getUnitInfo(eLoopUnit).getDomainType() == DOMAIN_LAND)
    12011: if (iBombardRate > 0)
    12013: iTotalBombard += ((iBombardRate * iClassCount * ((GC.getUnitInfo(eLoopUnit).isIgnoreBuildingDefense()) ? 3 : 2)) / 2);
    12017: if (iBombRate > 0)
    12023: if (iCollateralDamageMaxUnits > 0 && GC.getUnitInfo(eLoopUnit).getCollateralDamage() > 0)
    12028: else if (GC.getUnitInfo(eLoopUnit).getUnitCombatCollateralImmune((UnitCombatTypes)GC.getUnitInfo(eUnit).getUnitCombatType()))
    12036: if (iThisBombard == 0)
    12040: else if ((100*iTotalBombard)/(std::max(1, (iThisBombard*AI_totalUnitAIs(UNITAI_ATTACK_CITY)))) >= GC.getDefineINT("BBAI_BOMBARD_ATTACK_CITY_MAX_STACK_FRACTION"))
    12067: if (!bNoBombardValue && !AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ))
    12072: int iBombardValue = GC.getUnitInfo(eUnit).getBombardRate() * ((GC.getUnitInfo(eUnit).isIgnoreBuildingDefense()) ? 3 : 2);
    12081: if (iTotalBombard < iGoalTotalBombard)
    12087: else
    12093: if (iActualBombardFraction < iAIDesiredBombardFraction)
    12099: else
    12105: if (iTempBombardValue > iBombardValue)
    12119: break;
    12121: case UNITAI_COLLATERAL:
    12127: break;
    12129: case UNITAI_PILLAGE:
    12132: break;
    12134: case UNITAI_RESERVE:
    12137: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12145: break;
    12147: case UNITAI_COUNTER:
    12149: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    12152: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getTargetUnitClass(iI) ? 50 : 0)) / 100);
    12154: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12160: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getTargetUnitCombat(iI) ? 50 : 0)) / 100);
    12162: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    12165: if (NO_UNITCLASS != eUnitClass && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitClass(eUnitClass))
    12171: if (NO_UNITCOMBAT != eUnitCombat && GC.getUnitInfo((UnitTypes)iI).getDefenderUnitCombat(eUnitCombat))
    12185: if( GC.getUnitInfo(eUnit).getInterceptionProbability() > 0 )
    12197: break;
    12199: case UNITAI_CITY_DEFENSE:
    12202: break;
    12204: case UNITAI_CITY_COUNTER:
    12205: case UNITAI_CITY_SPECIAL:
    12206: case UNITAI_PARADROP:
    12209: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    12212: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getDefenderUnitClass(iI) ? 50 : 0)) / 100);
    12214: for (iI = 0; iI < GC.getNumUnitCombatInfos(); iI++)
    12217: iValue += ((iCombatValue * (GC.getUnitInfo(eUnit).getDefenderUnitCombat(iI) ? 50 : 0)) / 100);
    12225: if( GC.getUnitInfo(eUnit).getInterceptionProbability() > 0 )
    12237: break;
    12239: case UNITAI_EXPLORE:
    12242: if (GC.getUnitInfo(eUnit).isNoBadGoodies())
    12246: break;
    12248: case UNITAI_MISSIONARY:
    12250: if (getStateReligion() != NO_RELIGION)
    12252: if (GC.getUnitInfo(eUnit).getReligionSpreads(getStateReligion()) > 0)
    12257: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    12259: if (GC.getUnitInfo(eUnit).getReligionSpreads((ReligionTypes)iI) && hasHolyCity((ReligionTypes)iI))
    12262: break;
    12270: if (AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2))
    12276: for (iI = 0; iI < GC.getNumReligionInfos(); iI++)
    12278: if (GC.getUnitInfo(eUnit).getReligionSpreads((ReligionTypes)iI))
    12285: for (iI = 0; iI < GC.getNumCorporationInfos(); ++iI)
    12287: if (hasHeadquarters((CorporationTypes)iI))
    12289: if (GC.getUnitInfo(eUnit).getCorporationSpreads(iI) > 0)
    12298: if( pArea != NULL )
    12308: break;
    12310: case UNITAI_PROPHET:
    12311: case UNITAI_ARTIST:
    12312: case UNITAI_SCIENTIST:
    12313: case UNITAI_GENERAL:
    12314: case UNITAI_MERCHANT:
    12315: case UNITAI_ENGINEER:
    12316: break;
    12318: case UNITAI_SPY:
    12320: if (GC.getUnitInfo(eUnit).isSabotage())
    12324: if (GC.getUnitInfo(eUnit).isDestroy())
    12328: if (GC.getUnitInfo(eUnit).isCounterSpy())
    12332: break;
    12334: case UNITAI_ICBM:
    12335: if (GC.getUnitInfo(eUnit).getNukeRange() != -1)
    12338: if (GC.getUnitInfo(eUnit).getAirRange() == 0)
    12342: else
    12348: break;
    12350: case UNITAI_WORKER_SEA:
    12351: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    12353: if (GC.getUnitInfo(eUnit).getBuilds(iI))
    12359: break;
    12361: case UNITAI_ATTACK_SEA:
    12365: break;
    12367: case UNITAI_RESERVE_SEA:
    12370: break;
    12372: case UNITAI_ESCORT_SEA:
    12376: if (GC.getUnitInfo(eUnit).getNumSeeInvisibleTypes() > 0)
    12386: if (GC.getUnitInfo(eUnit).getInvisibleType() != NO_INVISIBLE)
    12393: break;
    12395: case UNITAI_EXPLORE_SEA:
    12398: if (pArea != NULL)
    12400: if (pArea->isWater())
    12402: if (pArea->getUnitsPerPlayer(BARBARIAN_PLAYER) > 0)
    12409: if (GC.getUnitInfo(eUnit).isAlwaysHostile())
    12415: break;
    12417: case UNITAI_ASSAULT_SEA:
    12418: case UNITAI_SETTLER_SEA:
    12419: case UNITAI_MISSIONARY_SEA:
    12420: case UNITAI_SPY_SEA:
    12439: break;
    12441: case UNITAI_CARRIER_SEA:
    12445: break;
    12447: case UNITAI_MISSILE_CARRIER_SEA:
    12450: break;
    12452: case UNITAI_PIRATE_SEA:
    12455: break;
    12457: case UNITAI_ATTACK_AIR:
    12462: break;
    12464: case UNITAI_DEFENSE_AIR:
    12468: break;
    12470: case UNITAI_CARRIER_AIR:
    12474: break;
    12476: case UNITAI_MISSILE_AIR:
    12480: break;
    12482: case UNITAI_ATTACK_CITY_LEMMING:
    12484: break;
    12486: default:
    12488: break;
    12491: if ((iCombatValue > 0) && ((eUnitAI == UNITAI_ATTACK) || (eUnitAI == UNITAI_ATTACK_CITY)))
    12493: if (pArea != NULL)
    12496: if (eAreaAI == AREAAI_ASSAULT || eAreaAI == AREAAI_ASSAULT_MASSING)
    12498: for (int iI = 0; iI < GC.getNumPromotionInfos(); iI++)
    12500: if (GC.getUnitInfo(eUnit).getFreePromotions(iI))
    12502: if (GC.getPromotionInfo((PromotionTypes)iI).isAmphib())
    12506: break;
    12518: if (iCombatValue > 0 && m_iAIAgenda != NO_AI_AGENDA)
    12523: return std::max(0, iValue);
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getDomainType() const; CvPlayerAI::AI_unitAIDomainType(UnitAITypes) const; CvUnitInfo::getNotUnitAIType(int) const; CvUnitInfo::getUnitAIType(int) const; CvUnitInfo::isAnimal() const; CvUnitInfo::isFound() const; CvGlobals::getNumBuildInfos(); CvUnitInfo::getBuilds(int) const; CvUnitInfo::getCombat() const; CvUnitInfo::isOnlyDefensive() const; CvUnitInfo::isNoCapture() const; CvUnitInfo::getCollateralDamage() const; CvUnitInfo::getInterceptionProbability() const; CvGlobals::getNumUnitClassInfos(); CvUnitInfo::getUnitClassAttackModifier(int) const; CvUnitInfo::getTargetUnitClass(int) const; CvGlobals::getNumUnitCombatInfos(); CvUnitInfo::getUnitCombatModifier(int) const; CvUnitInfo::getTargetUnitCombat(int) const; CvGlobals::getNumUnitInfos(); CvUnitInfo::getUnitClassType() const; CvUnitInfo::getDefenderUnitClass(int) const; CvUnitInfo::getUnitCombatType() const; CvUnitInfo::getDefenderUnitCombat(int) const; CvUnitInfo::isNoDefensiveBonus() const; CvUnitInfo::getCityDefenseModifier() const; CvUnitInfo::getUnitClassDefenseModifier(int) const; CvUnitInfo::getDropRange() const; CvUnitInfo::isNoRevealMap() const; CvPlayerAI::AI_unitImpassableCount(UnitTypes) const; CvGlobals::getNumReligionInfos(); CvUnitInfo::getReligionSpreads(int) const; CvPlayerAI::AI_neededMissionaries(CvArea*, ReligionTypes) const; CvPlayer::countReligionSpreadUnits(CvArea*, ReligionTypes, bool) const; CvGlobals::getNumCorporationInfos(); CvUnitInfo::getCorporationSpreads(int) const; CvPlayerAI::AI_neededExecutives(CvArea*, CorporationTypes) const; CvPlayer::countCorporationSpreadUnits(CvArea*, CorporationTypes, bool) const; CvUnitInfo::getNukeRange() const; CvUnitInfo::getCargoSpace() const; CvUnitInfo::getInvisibleType() const; CvUnitInfo::isInvisible() const; CvUnitInfo::getSpecialCargo() const; CvGlobals::getSpecialUnitInfo(SpecialUnitTypes); CvSpecialUnitInfo::isCarrierUnitAIType(int) const; CvUnitInfo::isHiddenNationality() const; CvUnitInfo::isAlwaysHostile() const; CvUnitInfo::getAirCombat() const; CvUnitInfo::isSuicide() const; CvGameAI::AI_combatValue(UnitTypes); CvGlobals::getGameINLINE(); CvUnitInfo::getAIWeight() const; CvUnitInfo::getMoves() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInfoTypeForString(char const*, bool) const; CvPlayerAI::AI_isDoStrategy(int) const; CvUnitInfo::getWithdrawalProbability() const; CvUnitInfo::getCombatLimit() const; CvUnitInfo::isFirstStrikeImmune() const; CvUnitInfo::getCityAttackModifier() const; CvUnitInfo::getCollateralDamageMaxUnits() const; CvUnitInfo::getBombardRate() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvPlayer::getUnitClassCount(UnitClassTypes) const; CvUnitInfo::isIgnoreBuildingDefense() const; CvUnitInfo::getBombRate() const; CvUnitInfo::getUnitCombatCollateralImmune(int) const; CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvUnitInfo::getCollateralDamageLimit() const; CvPlayerAI::AI_getUnitCombatWeight(UnitCombatTypes) const; CvPlayerAI::AI_getUnitClassWeight(UnitClassTypes) const; CvPlayer::getTeam() const; CvTeamAI::AI_getRivalAirPower() const; CvTeamAI::getTeam(TeamTypes); CvUnitInfo::isNoBadGoodies() const; CvPlayer::getStateReligion() const; CvPlayer::hasHolyCity(ReligionTypes) const; CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvPlayer::getHasReligionCount(ReligionTypes) const; CvPlayer::getNumCities() const; CvPlayer::hasHeadquarters(CorporationTypes) const; CvArea::countHasCorporation(CorporationTypes, PlayerTypes) const; CvPlayer::getID() const; CvUnitInfo::isSabotage() const; CvUnitInfo::isDestroy() const; CvUnitInfo::isCounterSpy() const; CvUnitInfo::getAirRange() const; CvUnitInfo::getEvasionProbability() const; CvUnitInfo::getNumSeeInvisibleTypes() const; CvArea::isWater() const; CvArea::getUnitsPerPlayer(PlayerTypes) const; CvArea::getAreaAIType(TeamTypes) const; CvGlobals::getNumPromotionInfos(); CvUnitInfo::getFreePromotions(int) const; CvGlobals::getPromotionInfo(PromotionTypes); CvPromotionInfo::isAmphib() const; CvPlayerAI::AI_getMilitaryRoleWeight(UnitAITypes) const

## CvPlayerAI::AI_unitAIDomainType(UnitAITypes) const [7957] CvPlayerAI.cpp:2100-2165 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    2101: switch (eUnitAI)
    2103: case UNITAI_UNKNOWN:
    2104: return NO_DOMAIN;
    2105: break;
    2107: case UNITAI_ANIMAL:
    2108: case UNITAI_SETTLE:
    2109: case UNITAI_WORKER:
    2110: case UNITAI_ATTACK:
    2111: case UNITAI_ATTACK_CITY:
    2112: case UNITAI_COLLATERAL:
    2113: case UNITAI_PILLAGE:
    2114: case UNITAI_RESERVE:
    2115: case UNITAI_COUNTER:
    2116: case UNITAI_PARADROP:
    2117: case UNITAI_CITY_DEFENSE:
    2118: case UNITAI_CITY_COUNTER:
    2119: case UNITAI_CITY_SPECIAL:
    2120: case UNITAI_EXPLORE:
    2121: case UNITAI_MISSIONARY:
    2122: case UNITAI_PROPHET:
    2123: case UNITAI_ARTIST:
    2124: case UNITAI_SCIENTIST:
    2125: case UNITAI_GENERAL:
    2126: case UNITAI_MERCHANT:
    2127: case UNITAI_ENGINEER:
    2128: case UNITAI_SPY:
    2129: case UNITAI_ATTACK_CITY_LEMMING:
    2130: return DOMAIN_LAND;
    2131: break;
    2133: case UNITAI_ICBM:
    2134: return DOMAIN_IMMOBILE;
    2135: break;
    2137: case UNITAI_WORKER_SEA:
    2138: case UNITAI_ATTACK_SEA:
    2139: case UNITAI_RESERVE_SEA:
    2140: case UNITAI_ESCORT_SEA:
    2141: case UNITAI_EXPLORE_SEA:
    2142: case UNITAI_ASSAULT_SEA:
    2143: case UNITAI_SETTLER_SEA:
    2144: case UNITAI_MISSIONARY_SEA:
    2145: case UNITAI_SPY_SEA:
    2146: case UNITAI_CARRIER_SEA:
    2147: case UNITAI_MISSILE_CARRIER_SEA:
    2148: case UNITAI_PIRATE_SEA:
    2149: return DOMAIN_SEA;
    2150: break;
    2152: case UNITAI_ATTACK_AIR:
    2153: case UNITAI_DEFENSE_AIR:
    2154: case UNITAI_CARRIER_AIR:
    2155: case UNITAI_MISSILE_AIR:
    2156: return DOMAIN_AIR;
    2157: break;
    2159: default:
    2161: break;
    2164: return NO_DOMAIN;

## CvPlayerAI::AI_unitImpassableCount(UnitTypes) const [7829] CvPlayerAI.cpp:11388-11415 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    11390: for (int iI = 0; iI < GC.getNumTerrainInfos(); iI++)
    11392: if (GC.getUnitInfo(eUnit).getTerrainImpassable(iI))
    11395: if (NO_TECH == eTech || !GET_TEAM(getTeam()).isHasTech(eTech))
    11402: for (int iI = 0; iI < GC.getNumFeatureInfos(); iI++)
    11404: if (GC.getUnitInfo(eUnit).getFeatureImpassable(iI))
    11407: if (NO_TECH == eTech || !GET_TEAM(getTeam()).isHasTech(eTech))
    11414: return iCount;
    calls: CvGlobals::getNumTerrainInfos(); CvGlobals::getInstance(); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getTerrainImpassable(int) const; CvUnitInfo::getTerrainPassableTech(int) const; CvPlayer::getTeam() const; CvTeam::isHasTech(TechTypes) const; CvTeamAI::getTeam(TeamTypes); CvGlobals::getNumFeatureInfos(); CvUnitInfo::getFeatureImpassable(int) const; CvUnitInfo::getFeaturePassableTech(int) const

## CvPlayerAI::AI_neededMissionaries(CvArea*, ReligionTypes) const [7837] CvPlayerAI.cpp:12683-12733 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    12704: if (bCultureVictory || bState || bHoly)
    12707: if (iCount > 0)
    12709: if (!bCultureVictory)
    12711: iCount = std::max(1, iCount / (bHoly ? 2 : 4));
    12713: return iCount;
    12718: if ((bHoly && bState) || (bHoly && !bHolyState && (getStateReligion() != NO_RELIGION)))
    12725: if (AI_isPrimaryArea(pArea))
    12732: return iCount;
    calls: CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvPlayer::hasHolyCity(ReligionTypes) const; CvPlayer::getStateReligion() const; CvArea::countHasReligion(ReligionTypes, PlayerTypes) const; CvArea::getCitiesPerPlayer(PlayerTypes) const; CvPlayer::getID() const; CvArea::getNumCities() const; CvPlayerAI::AI_isPrimaryArea(CvArea*) const

## CvPlayer::countReligionSpreadUnits(CvArea*, ReligionTypes, bool) const [7596] CvPlayer.cpp:4638-4676 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    4647: for (pLoopUnit = firstUnit(&iLoop); pLoopUnit != NULL; pLoopUnit = nextUnit(&iLoop))
    4649: if (pLoopUnit->getArea() == pArea->getID())
    4651: if (pLoopUnit->getUnitInfo().getReligionSpreads(eReligion) > 0)
    4658: if( bIncludeTraining )
    4661: for( pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop) )
    4665: if( eUnit != NO_UNIT )
    4667: if(GC.getUnitInfo(eUnit).getReligionSpreads(eReligion) > 0)
    4675: return iCount;
    calls: CvPlayer::firstUnit(int*, bool) const; CvPlayer::nextUnit(int*, bool) const; CvArea::getID() const; CvUnit::getArea() const; CvUnitInfo::getReligionSpreads(int) const; CvUnit::getUnitInfo() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::getProductionUnit() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance()

## CvPlayerAI::AI_neededExecutives(CvArea*, CorporationTypes) const [7838] CvPlayerAI.cpp:12737-12754 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    12738: if (!hasHeadquarters(eCorporation))
    12740: return 0;
    12748: if (AI_isPrimaryArea(pArea))
    12753: return iCount;
    calls: CvPlayer::hasHeadquarters(CorporationTypes) const; CvArea::countHasCorporation(CorporationTypes, PlayerTypes) const; CvArea::getCitiesPerPlayer(PlayerTypes) const; CvPlayer::getID() const; CvArea::getNumCities() const; CvPlayerAI::AI_isPrimaryArea(CvArea*) const

## CvPlayer::countCorporationSpreadUnits(CvArea*, CorporationTypes, bool) const [7597] CvPlayer.cpp:4679-4713 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    4684: for (CvUnit* pLoopUnit = firstUnit(&iLoop); NULL != pLoopUnit; pLoopUnit = nextUnit(&iLoop))
    4686: if (pLoopUnit->area() == pArea)
    4688: if (pLoopUnit->getUnitInfo().getCorporationSpreads(eCorporation) > 0)
    4695: if( bIncludeTraining )
    4698: for( pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop) )
    4702: if( eUnit != NO_UNIT )
    4704: if(GC.getUnitInfo(eUnit).getCorporationSpreads(eCorporation) > 0)
    4712: return iCount;
    calls: CvPlayer::firstUnit(int*, bool) const; CvPlayer::nextUnit(int*, bool) const; CvUnit::area() const; CvUnitInfo::getCorporationSpreads(int) const; CvUnit::getUnitInfo() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::getProductionUnit() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance()

## CvGameAI::AI_combatValue(UnitTypes) [2590] CvGameAI.cpp:76-96 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    81: if (GC.getUnitInfo(eUnit).getDomainType() == DOMAIN_AIR)
    85: else
    95: return iValue;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getDomainType() const; CvUnitInfo::getAirCombat() const; CvUnitInfo::getCombat() const; CvGlobals::getDefineINT(char const*) const; CvUnitInfo::getFirstStrikes() const; CvUnitInfo::getChanceFirstStrikes() const; CvGame::getBestLandUnitCombat() const

## CvGlobals::getInfoTypeForString(char const*, bool) const [3535] CvGlobals.cpp:4077-4094 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    4080: if (it!=m_infosMap.end())
    4082: return it->second;
    4085: if(!hideAssert)
    4093: return -1;
    calls: CvString::CvString(); CvGlobals::getCurrentXMLFile(); CvGlobals::getInstance(); CvString::GetCString() const; CvString::Format(char const*, ...); CvDLLUtilityIFaceBase::logMsg(…); CvGlobals::getDLLIFace(); CvString::operator char const *() const; CvString::~CvString()

## CvPlayerAI::AI_isDoStrategy(int) const [7976] CvPlayerAI.cpp:22335-22347 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    22336: if (isHuman())
    22338: return false;
    22341: if( isBarbarian() || isMinorCiv() || !isAlive() )
    22343: return false;
    22346: return (iStrategy & AI_getStrategyHash());
    calls: CvPlayer::isHuman() const; CvPlayer::isMinorCiv() const; CvPlayer::isAlive() const; CvPlayer::isBarbarian() const; CvPlayerAI::AI_getStrategyHash() const

## CvTeamAI::AI_getRivalAirPower() const [9616] CvTeamAI.cpp:2604-2646 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    2609: for (int iI = 0; iI < GC.getNumUnitInfos(); iI++)
    2613: if( kUnitInfo.getDomainType() == DOMAIN_AIR )
    2615: if( kUnitInfo.getAirCombat() > 0 )
    2617: for( int iTeam = 0; iTeam < MAX_CIV_TEAMS; iTeam++ )
    2619: if( iTeam != getID() )
    2621: if( GET_TEAM((TeamTypes)iTeam).isAlive() && isHasMet((TeamTypes)iTeam) )
    2625: if( iUnitPower > 0 )
    2629: if( AI_getWarPlan((TeamTypes)iTeam) == NO_WARPLAN )
    2633: else
    2645: return (iEnemyAirPower + (iRivalAirPower / std::max(1,getHasMetCivCount(true))));
    calls: CvGlobals::getNumUnitInfos(); CvGlobals::getInstance(); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getDomainType() const; CvUnitInfo::getAirCombat() const; CvTeam::getID() const; CvTeam::isAlive() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnitInfo::getUnitClassType() const; CvTeam::getUnitClassCount(UnitClassTypes) const; CvUnitInfo::getPowerValue() const; CvTeamAI::AI_getWarPlan(TeamTypes) const; CvTeam::getHasMetCivCount(bool) const

## CvPlayer::hasHolyCity(ReligionTypes) const [7697] CvPlayer.cpp:9103-9116 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    9110: if (pHolyCity != NULL)
    9112: return (pHolyCity->getOwnerINLINE() == getID());
    9115: return false;
    calls: CvGame::getHolyCity(ReligionTypes); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvCity::getOwnerINLINE() const; CvPlayer::getID() const

## CvPlayerAI::AI_isDoVictoryStrategy(int) const [7969] CvPlayerAI.cpp:22097-22104 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    22098: if( isBarbarian() || isMinorCiv() || !isAlive() )
    22100: return false;
    22103: return (iVictoryStrategy & AI_getVictoryStrategyHash());
    calls: CvPlayer::isMinorCiv() const; CvPlayer::isAlive() const; CvPlayer::isBarbarian() const; CvPlayerAI::AI_getVictoryStrategyHash() const

## CvPlayer::hasHeadquarters(CorporationTypes) const [7703] CvPlayer.cpp:9312-9323 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    9317: if (pHeadquarters != NULL)
    9319: return (pHeadquarters->getOwnerINLINE() == getID());
    9322: return false;
    calls: CvGame::getHeadquarters(CorporationTypes); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvCity::getOwnerINLINE() const; CvPlayer::getID() const

## CvArea::countHasCorporation(CorporationTypes, PlayerTypes) const [134] CvArea.cpp:324-349 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    327: for (int iI = 0; iI < MAX_PLAYERS; ++iI)
    329: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    331: if ((eOwner == NO_PLAYER) || (iI == eOwner))
    334: for (CvCity* pLoopCity = GET_PLAYER((PlayerTypes)iI).firstCity(&iLoop); NULL != pLoopCity; pLoopCity = GET_PLAYER((PlayerTypes)iI).nextCity(&iLoop))
    336: if (pLoopCity->area()->getID() == getID())
    338: if (pLoopCity->isHasCorporation(eCorporation))
    348: return iCount;
    calls: CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvArea::getID() const; CvCity::area() const; CvCity::isHasCorporation(CorporationTypes) const

## CvPlayerAI::AI_getMilitaryRoleWeight(UnitAITypes) const [8059] CvPlayerAI.cpp:3503-3549 (depth 1, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    3504: if (m_iAIAgenda == AI_AGENDA_SURVIVE)
    3506: if (eUnitAI == UNITAI_CITY_DEFENSE || eUnitAI == UNITAI_CITY_COUNTER || eUnitAI == UNITAI_DEFENSE_AIR)
    3508: return 135;
    3509: if (eUnitAI == UNITAI_COUNTER || eUnitAI == UNITAI_RESERVE)
    3510: return 125;
    3511: if (eUnitAI == UNITAI_ATTACK_CITY || eUnitAI == UNITAI_PILLAGE)
    3512: return 80;
    3514: else if (m_iAIAgenda == AI_AGENDA_POWER_SPIKE)
    3516: if (eUnitAI == UNITAI_ATTACK || eUnitAI == UNITAI_ATTACK_CITY || eUnitAI == UNITAI_COLLATERAL)
    3518: return 125;
    3519: if (eUnitAI == UNITAI_COUNTER)
    3520: return 120;
    3522: else if (m_iAIAgenda == AI_AGENDA_EXPAND_MARITIME)
    3524: if (eUnitAI == UNITAI_SETTLER_SEA)
    3525: return 140;
    3526: if (eUnitAI == UNITAI_EXPLORE_SEA)
    3527: return 130;
    3528: if (eUnitAI == UNITAI_ESCORT_SEA || eUnitAI == UNITAI_RESERVE_SEA)
    3529: return 120;
    3530: if (eUnitAI == UNITAI_ASSAULT_SEA || eUnitAI == UNITAI_ATTACK_SEA)
    3531: return 115;
    3533: else if (m_iAIAgenda == AI_AGENDA_CONQUEST)
    3535: if (eUnitAI == UNITAI_ATTACK_CITY)
    3536: return 140;
    3537: if (eUnitAI == UNITAI_COLLATERAL || eUnitAI == UNITAI_ASSAULT_SEA)
    3538: return 130;
    3539: if (eUnitAI == UNITAI_ESCORT_SEA || eUnitAI == UNITAI_RESERVE_SEA)
    3540: return 125;
    3541: if (eUnitAI == UNITAI_ATTACK || eUnitAI == UNITAI_ATTACK_AIR || eUnitAI == UNITAI_ATTACK_SEA)
    3542: return 120;
    3543: if (eUnitAI == UNITAI_PILLAGE)
    3544: return 115;
    3545: if (eUnitAI == UNITAI_CITY_DEFENSE)
    3546: return 85;
    3548: return 100;

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvGlobals::getUnitInfo(UnitTypes) [3185] CvGlobals.cpp:1673-1677 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)
    CvUnitInfo::getDomainType() const [5833] CvInfos.cpp:4466-4468 (depth 1)
    CvUnitInfo::getNotUnitAIType(int) const [5937] CvInfos.cpp:5065-5069 (depth 1)
    CvUnitInfo::getUnitAIType(int) const [5936] CvInfos.cpp:5058-5062 (depth 1)
    CvUnitInfo::isAnimal() const [5858] CvInfos.cpp:4596-4598 (depth 1)
    CvUnitInfo::isFound() const [5875] CvInfos.cpp:4681-4683 (depth 1)
    CvGlobals::getNumBuildInfos() [3253] CvGlobals.cpp:2082-2084 (depth 1)
    CvUnitInfo::getBuilds(int) const [5938] CvInfos.cpp:5072-5076 (depth 1)
    CvUnitInfo::getCombat() const [5796] CvInfos.cpp:4296-4298 (depth 1)
    CvUnitInfo::isOnlyDefensive() const [5861] CvInfos.cpp:4611-4613 (depth 1)
    CvUnitInfo::isNoCapture() const [5862] CvInfos.cpp:4616-4618 (depth 1)
    CvUnitInfo::getCollateralDamage() const [5809] CvInfos.cpp:4356-4358 (depth 1)
    CvUnitInfo::getInterceptionProbability() const [5806] CvInfos.cpp:4341-4343 (depth 1)
    CvGlobals::getNumUnitClassInfos() [3283] CvGlobals.cpp:2252-2254 (depth 1)
    CvUnitInfo::getUnitClassAttackModifier(int) const [5923] CvInfos.cpp:4967-4971 (depth 1)
    CvUnitInfo::getTargetUnitClass(int) const [5931] CvInfos.cpp:5023-5027 (depth 1)
    CvGlobals::getNumUnitCombatInfos() [3216] CvGlobals.cpp:1860-1862 (depth 1)
    CvUnitInfo::getUnitCombatModifier(int) const [5925] CvInfos.cpp:4981-4985 (depth 1)
    CvUnitInfo::getTargetUnitCombat(int) const [5932] CvInfos.cpp:5030-5034 (depth 1)
    CvGlobals::getNumUnitInfos() [3183] CvGlobals.cpp:1663-1665 (depth 1)
    CvUnitInfo::getUnitClassType() const [5829] CvInfos.cpp:4446-4448 (depth 1)
    CvUnitInfo::getDefenderUnitClass(int) const [5933] CvInfos.cpp:5037-5041 (depth 1)
    CvUnitInfo::getUnitCombatType() const [5832] CvInfos.cpp:4461-4463 (depth 1)
    CvUnitInfo::getDefenderUnitCombat(int) const [5934] CvInfos.cpp:5044-5048 (depth 1)
    CvUnitInfo::isNoDefensiveBonus() const [5881] CvInfos.cpp:4706-4708 (depth 1)
    CvUnitInfo::getCityDefenseModifier() const [5813] CvInfos.cpp:4376-4378 (depth 1)
    CvUnitInfo::getUnitClassDefenseModifier(int) const [5924] CvInfos.cpp:4974-4978 (depth 1)
    CvUnitInfo::getDropRange() const [5784] CvInfos.cpp:4241-4243 (depth 1)
    CvUnitInfo::isNoRevealMap() const [5897] CvInfos.cpp:4786-4788 (depth 1)
    CvGlobals::getNumReligionInfos() [3304] CvGlobals.cpp:2374-2376 (depth 1)
    CvUnitInfo::getReligionSpreads(int) const [5939] CvInfos.cpp:5079-5083 (depth 1)
    CvGlobals::getNumCorporationInfos() [3307] CvGlobals.cpp:2391-2393 (depth 1)
    CvUnitInfo::getCorporationSpreads(int) const [5940] CvInfos.cpp:5086-5090 (depth 1)
    CvUnitInfo::getNukeRange() const [5785] CvInfos.cpp:4246-4248 (depth 1)
    CvUnitInfo::getCargoSpace() const [5822] CvInfos.cpp:4416-4418 (depth 1)
    CvUnitInfo::getInvisibleType() const [5835] CvInfos.cpp:4476-4478 (depth 1)
    CvUnitInfo::isInvisible() const [5878] CvInfos.cpp:4691-4693 (depth 1)
    CvUnitInfo::getSpecialCargo() const [5820] CvInfos.cpp:4406-4408 (depth 1)
    CvGlobals::getSpecialUnitInfo(SpecialUnitTypes) [3188] CvGlobals.cpp:1690-1694 (depth 1)
    CvSpecialUnitInfo::isCarrierUnitAIType(int) const [5992] CvInfos.cpp:7099-7103 (depth 1)
    CvUnitInfo::isHiddenNationality() const [5895] CvInfos.cpp:4776-4778 (depth 1)
    CvUnitInfo::isAlwaysHostile() const [5896] CvInfos.cpp:4781-4783 (depth 1)
    CvUnitInfo::getAirCombat() const [5799] CvInfos.cpp:4311-4313 (depth 1)
    CvUnitInfo::isSuicide() const [5893] CvInfos.cpp:4766-4768 (depth 1)
    CvGlobals::getGameINLINE() [3827] CvGlobals.h:177-177 (depth 1)
    CvUnitInfo::getAIWeight() const [5775] CvInfos.cpp:4196-4198 (depth 1)
    CvUnitInfo::getMoves() const [5781] CvInfos.cpp:4226-4228 (depth 1)
    CvGlobals::getDefineINT(char const*) const [3395] CvGlobals.cpp:3110-3114 (depth 1)
    CvUnitInfo::getWithdrawalProbability() const [5808] CvInfos.cpp:4351-4353 (depth 1)
    CvUnitInfo::getCombatLimit() const [5798] CvInfos.cpp:4306-4308 (depth 1)
    CvUnitInfo::isFirstStrikeImmune() const [5880] CvInfos.cpp:4701-4703 (depth 1)
    CvUnitInfo::getCityAttackModifier() const [5812] CvInfos.cpp:4371-4373 (depth 1)
    CvUnitInfo::getCollateralDamageMaxUnits() const [5811] CvInfos.cpp:4366-4368 (depth 1)
    CvUnitInfo::getBombardRate() const [5819] CvInfos.cpp:4401-4403 (depth 1)
    CvGlobals::getCivilizationInfo(CivilizationTypes) [3152] CvGlobals.cpp:1483-1487 (depth 1)
    CvCivilizationInfo::getCivilizationUnits(int) const [4146] CvInfos.cpp:12876-12880 (depth 1)
    CvPlayer::getCivilizationType() const [7169] CvPlayer.cpp:12615-12617 (depth 1)
    CvPlayer::getUnitClassCount(UnitClassTypes) const [7243] CvPlayer.cpp:13701-13705 (depth 1)
    CvUnitInfo::isIgnoreBuildingDefense() const [5882] CvInfos.cpp:4711-4713 (depth 1)
    CvUnitInfo::getBombRate() const [5818] CvInfos.cpp:4396-4398 (depth 1)
    CvUnitInfo::getUnitCombatCollateralImmune(int) const [5926] CvInfos.cpp:4988-4992 (depth 1)
    CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const [7831] CvPlayerAI.cpp:12528-12530 (depth 1)
    CvUnitInfo::getCollateralDamageLimit() const [5810] CvInfos.cpp:4361-4363 (depth 1)
    CvPlayerAI::AI_getUnitCombatWeight(UnitCombatTypes) const [8029] CvPlayerAI.cpp:25757-25759 (depth 1)
    CvPlayerAI::AI_getUnitClassWeight(UnitClassTypes) const [8028] CvPlayerAI.cpp:25752-25754 (depth 1)
    CvPlayer::getTeam() const [7181] CvPlayer.cpp:12846-12848 (depth 1)
    CvTeamAI::getTeam(TeamTypes) [9716] CvTeamAI.h:21-25 (depth 1)
    CvUnitInfo::isNoBadGoodies() const [5860] CvInfos.cpp:4606-4608 (depth 1)
    CvPlayer::getStateReligion() const [7176] CvPlayer.cpp:12725-12727 (depth 1)
    CvPlayer::getHasReligionCount(ReligionTypes) const [7268] CvPlayer.cpp:13949-13953 (depth 1)
    CvPlayer::getNumCities() const [7324] CvPlayer.cpp:14825-14827 (depth 1)
    CvPlayer::getID() const [7167] CvPlayer.cpp:12603-12605 (depth 1)
    CvUnitInfo::isSabotage() const [5870] CvInfos.cpp:4656-4658 (depth 1)
    CvUnitInfo::isDestroy() const [5871] CvInfos.cpp:4661-4663 (depth 1)
    CvUnitInfo::isCounterSpy() const [5874] CvInfos.cpp:4676-4678 (depth 1)
    CvUnitInfo::getAirRange() const [5782] CvInfos.cpp:4231-4233 (depth 1)
    CvUnitInfo::getEvasionProbability() const [5807] CvInfos.cpp:4346-4348 (depth 1)
    CvUnitInfo::getNumSeeInvisibleTypes() const [5837] CvInfos.cpp:4488-4490 (depth 1)
    CvArea::isWater() const [148] CvArea.cpp:449-451 (depth 1)
    CvArea::getUnitsPerPlayer(PlayerTypes) const [149] CvArea.cpp:455-459 (depth 1)
    CvArea::getAreaAIType(TeamTypes) const [179] CvArea.cpp:746-750 (depth 1)
    CvGlobals::getNumPromotionInfos() [3298] CvGlobals.cpp:2340-2342 (depth 1)
    CvUnitInfo::getFreePromotions(int) const [5950] CvInfos.cpp:5156-5160 (depth 1)
    CvGlobals::getPromotionInfo(PromotionTypes) [3300] CvGlobals.cpp:2350-2354 (depth 1)
    CvPromotionInfo::isAmphib() const [5218] CvInfos.cpp:2505-2507 (depth 1)