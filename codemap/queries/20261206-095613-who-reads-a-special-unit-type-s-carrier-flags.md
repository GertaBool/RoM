# Query: who reads a special unit type's carrier flags

From CvSpecialUnitInfo::isCarrierUnitAIType(int) const; callees to depth 0, callers to depth 2. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 25 functions.

## CvSpecialUnitInfo::isCarrierUnitAIType(int) const [5992] CvInfos.cpp:7099-7103 (depth 0)
    7102: return m_pbCarrierUnitAITypes ? m_pbCarrierUnitAITypes[i] : -1;

## CvSpecialUnitInfo::copyNonDefaults(CvSpecialUnitInfo*) [5995] CvInfos.cpp:7134-7163 (caller, 1 up, from CvSpecialUnitInfo::isCarrierUnitAIType(int) const)
    7145: if (isValid() == bDefault) m_bValid = pClassInfo->isValid();
    7146: if (isCityLoad() == bDefault) m_bCityLoad = pClassInfo->isCityLoad();
    7148: for ( int i = 0; i < NUM_UNITAI_TYPES; i++ )
    7150: if ( m_pbCarrierUnitAITypes[i] == bDefault )
    7156: for ( int i = 0; i < GC.getNumTraitInfos(); i++ )
    7158: if ( m_piProductionTraits[i] == iDefault )
    calls: CvString::CvString(char const*); CvString::~CvString(); CvString::GetCString() const; CvString::format(char const*, ...); CvWString::CvWString(unsigned short const*); CvWString::~CvWString(); CvWString::format(unsigned short const*, ...); CvWString::GetCString() const; CvInfoBase::copyNonDefaults(CvInfoBase*); CvSpecialUnitInfo::isValid() const; CvSpecialUnitInfo::isCityLoad() const; CvSpecialUnitInfo::isCarrierUnitAIType(int) const; CvGlobals::getNumTraitInfos(); CvGlobals::getInstance(); CvSpecialUnitInfo::getProductionTraits(int) const

## CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const [7830] CvPlayerAI.cpp:11419-12524 (caller, 1 up, from CvSpecialUnitInfo::isCarrierUnitAIType(int) const)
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

## CvXMLLoadUtility::SetGlobalClassInfo<class CvSpecialUnitInfo>(std::vector<CvSpecialUnitInfo*, std::allocator<CvSpecialUnitInfo*>>&, char const*, bool) [10687] CvXMLLoadUtilitySet.cpp:1531-1900 (caller, 2 up, from CvSpecialUnitInfo::copyNonDefaults(CvSpecialUnitInfo*))
    1538: if (gDLL->getXMLIFace()->LocateNode(m_pFXml, szTagName))
    1541: do
    1548: if (NULL == pClassInfo)
    1550: break;
    1570: if ( !GC.isAnyDependency() )
    1575: if (!bSuccess)
    1582: break;
    1585: else
    1588: if (NULL != pClassInfo->getType())
    1594: if ( GC.getTypeDependency() && (-1 == iTypeIndex))
    1602: continue;
    1607: if ( GC.getOrNumDependencyTypes() > 0 )
    1617: for ( int iI = 0; iI < GC.getOrNumDependencyTypes(); iI++ )
    1620: if ( iTypeIndex == -1 )
    1626: else
    1638: if (!(GC.getAndNumDependencyTypes() > 0 ))
    1648: if (GC.getAndNumDependencyTypes() > 0)
    1651: for ( int iI = 0; iI < GC.getAndNumDependencyTypes(); iI++ )
    1654: if ( iTypeIndex == -1 )
    1663: else
    1671: if (bAllAndDepsFound)
    1680: if ( GC.getTypeDependency() )
    1688: continue;
    1690: else
    1698: if (!bSuccess)
    1701: break;
    1710: if (NULL != pClassInfo->getType())
    1715: if (-1 == iIndex)
    1718: if (NULL != pClassInfo->getType())
    1723: else
    1757: } while (gDLL->getXMLIFace()->NextSibling(m_pFXml));
    1759: if (bTwoPass)
    1787: if (gDLL->getXMLIFace()->LocateNode(m_pFXml, szTagName))
    1790: do
    1810: if ( !GC.isAnyDependency() )
    1814: else
    1817: if (NULL != pClassInfo->getType())
    1823: if ( GC.getTypeDependency() && -1 == iTypeIndex)
    1827: continue;
    1832: if ( GC.getOrNumDependencyTypes() > 0 )
    1839: for ( int iI = 0; iI < GC.getOrNumDependencyTypes(); iI++ )
    1842: if ( !(iTypeIndex == -1) )
    1850: for ( int iI = 0; iI < GC.getAndNumDependencyTypes(); iI++ )
    1853: if ( iTypeIndex == -1 )
    1861: if ( GC.getTypeDependency() )
    1866: continue;
    1868: else
    1873: if (!bSuccess)
    1876: break;
    1885: if (NULL != pClassInfo->getType())
    1893: } while (gDLL->getXMLIFace()->NextSibling(m_pFXml));
    calls: CvXMLLoadUtility::logMsg(char*, ...); CvDLLUtilityIFaceBase::getXMLIFace(…); CvDLLXmlIFaceBase::LocateNode(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvXMLLoadUtility::SkipToNextVal(); operator new(unsigned int); CvSpecialUnitInfo::CvSpecialUnitInfo(); CvInfoBase::read(CvXMLLoadUtility*); CvGlobals::isAnyDependency(); CvString::CvString(); CvGlobals::getModDir(); CvInfoBase::getType() const; CvString::Format(char const*, ...); CvXMLLoadUtility::logXmlDependencyTypes(char*, ...); CvString::~CvString(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvGlobals::getTypeDependency(); CvGlobals::resetDependencies(); CvGlobals::setTypeDependency(bool); CvGlobals::getOrNumDependencyTypes() const; CvGlobals::getOrDependencyTypes(int) const; CvString::operator char const *() const; CvGlobals::getAndNumDependencyTypes() const; CvGlobals::getAndDependencyTypes(int) const; CvGlobals::setInfoTypeFromString(char const*, int, bool); CvSpecialUnitInfo::copyNonDefaults(CvSpecialUnitInfo*); CvDLLXmlIFaceBase::NextSibling(…); CvInfoBase::readPass2(CvXMLLoadUtility*); CvInfoBase::copyNonDefaultsReadPass2(CvInfoBase*); operator delete(void*); CvWaterPlaneInfo::read(CvXMLLoadUtility*); CvTerrainPlaneInfo::read(CvXMLLoadUtility*); CvCameraOverlayInfo::read(CvXMLLoadUtility*); CvBuildingInfo::read(CvXMLLoadUtility*); CvSpecialBuildingInfo::read(CvXMLLoadUtility*); CvBuildingClassInfo::read(CvXMLLoadUtility*); CvRiverModelInfo::read(CvXMLLoadUtility*); CvSpecialistInfo::read(CvXMLLoadUtility*); CvRouteModelInfo::read(CvXMLLoadUtility*); CvCivilizationInfo::read(CvXMLLoadUtility*); CvVictoryInfo::read(CvXMLLoadUtility*); CvHurryInfo::read(CvXMLLoadUtility*); CvHandicapInfo::read(CvXMLLoadUtility*); CvGameSpeedInfo::read(CvXMLLoadUtility*); CvTurnTimerInfo::read(CvXMLLoadUtility*); CvBuildInfo::read(CvXMLLoadUtility*); CvGoodyInfo::read(CvXMLLoadUtility*); CvRouteInfo::read(CvXMLLoadUtility*); CvImprovementInfo::read(CvXMLLoadUtility*); CvBonusClassInfo::read(CvXMLLoadUtility*); CvBonusInfo::read(CvXMLLoadUtility*); CvFeatureInfo::read(CvXMLLoadUtility*); CvCommerceInfo::read(CvXMLLoadUtility*); CvYieldInfo::read(CvXMLLoadUtility*); CvTerrainInfo::read(CvXMLLoadUtility*); CvInterfaceModeInfo::read(CvXMLLoadUtility*); CvAdvisorInfo::read(CvXMLLoadUtility*); CvTechInfo::read(CvXMLLoadUtility*); CvLeaderHeadInfo::read(CvXMLLoadUtility*); CvWorldInfo::read(CvXMLLoadUtility*); CvClimateInfo::read(CvXMLLoadUtility*); CvSeaLevelInfo::read(CvXMLLoadUtility*); CvProcessInfo::read(CvXMLLoadUtility*); CvVoteInfo::read(CvXMLLoadUtility*); CvProjectInfo::read(CvXMLLoadUtility*); CvReligionInfo::read(CvXMLLoadUtility*); CvCorporationInfo::read(CvXMLLoadUtility*); CvTraitInfo::read(CvXMLLoadUtility*); CvCursorInfo::read(CvXMLLoadUtility*); CvThroneRoomCamera::read(CvXMLLoadUtility*); CvThroneRoomInfo::read(CvXMLLoadUtility*); CvThroneRoomStyleInfo::read(CvXMLLoadUtility*); CvSlideShowInfo::read(CvXMLLoadUtility*); CvSlideShowRandomInfo::read(CvXMLLoadUtility*); CvWorldPickerInfo::read(CvXMLLoadUtility*); CvSpaceShipInfo::read(CvXMLLoadUtility*); CvAnimationPathInfo::read(CvXMLLoadUtility*); CvAnimationCategoryInfo::read(CvXMLLoadUtility*); CvEntityEventInfo::read(CvXMLLoadUtility*); CvAssetInfoBase::read(CvXMLLoadUtility*); CvArtInfoAsset::read(CvXMLLoadUtility*); CvArtInfoBonus::read(CvXMLLoadUtility*); CvArtInfoUnit::read(CvXMLLoadUtility*); CvArtInfoBuilding::read(CvXMLLoadUtility*); CvArtInfoCivilization::read(CvXMLLoadUtility*); CvArtInfoLeaderhead::read(CvXMLLoadUtility*); CvArtInfoScalableAsset::read(CvXMLLoadUtility*); CvArtInfoImprovement::read(CvXMLLoadUtility*); CvArtInfoTerrain::read(CvXMLLoadUtility*); CvArtInfoFeature::read(CvXMLLoadUtility*); CvEmphasizeInfo::read(CvXMLLoadUtility*); CvUpkeepInfo::read(CvXMLLoadUtility*); CvCultureLevelInfo::read(CvXMLLoadUtility*); CvEraInfo::read(CvXMLLoadUtility*); CvColorInfo::read(CvXMLLoadUtility*); CvPlayerColorInfo::read(CvXMLLoadUtility*); CvLandscapeInfo::read(CvXMLLoadUtility*); CvGameText::read(CvXMLLoadUtility*); CvDiplomacyTextInfo::read(CvXMLLoadUtility*); CvEffectInfo::read(CvXMLLoadUtility*); CvAttachableInfo::read(CvXMLLoadUtility*); CvCameraInfo::read(CvXMLLoadUtility*); CvQuestInfo::read(CvXMLLoadUtility*); CvTutorialInfo::read(CvXMLLoadUtility*); CvGameOptionInfo::read(CvXMLLoadUtility*); CvMPOptionInfo::read(CvXMLLoadUtility*); CvForceControlInfo::read(CvXMLLoadUtility*); CvPlayerOptionInfo::read(CvXMLLoadUtility*); CvGraphicOptionInfo::read(CvXMLLoadUtility*); CvPromotionInfo::read(CvXMLLoadUtility*); CvEventTriggerInfo::read(CvXMLLoadUtility*); CvEventInfo::read(CvXMLLoadUtility*); CvEspionageMissionInfo::read(CvXMLLoadUtility*); CvUnitArtStyleTypeInfo::read(CvXMLLoadUtility*); CvMissionInfo::read(CvXMLLoadUtility*); CvVoteSourceInfo::read(CvXMLLoadUtility*); CvMainMenuInfo::read(CvXMLLoadUtility*); CvPythonModulesInfo::read(CvXMLLoadUtility*); CvControlInfo::read(CvXMLLoadUtility*); CvCommandInfo::read(CvXMLLoadUtility*); CvAutomateInfo::read(CvXMLLoadUtility*); CvHotkeyInfo::read(CvXMLLoadUtility*); CvUnitInfo::read(CvXMLLoadUtility*); CvUnitFormationInfo::read(CvXMLLoadUtility*); CvSpecialUnitInfo::read(CvXMLLoadUtility*); CvCivicOptionInfo::read(CvXMLLoadUtility*); CvCivicInfo::read(CvXMLLoadUtility*); CvDiplomacyInfo::read(CvXMLLoadUtility*); CvUnitClassInfo::read(CvXMLLoadUtility*); CvCivilizationInfo::readPass2(CvXMLLoadUtility*); CvImprovementInfo::readPass2(CvXMLLoadUtility*); CvTechInfo::readPass2(CvXMLLoadUtility*); CvProjectInfo::readPass2(CvXMLLoadUtility*); CvPromotionInfo::readPass2(CvXMLLoadUtility*); CvEventInfo::readPass2(CvXMLLoadUtility*)

## CvCity::doCheckProduction() [501] CvCity.cpp:13650-13785 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    13660: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    13662: if (getUnitProduction((UnitTypes)iI) > 0)
    13664: if (GET_PLAYER(getOwnerINLINE()).isProductionMaxedUnitClass((UnitClassTypes)(GC.getUnitInfo((UnitTypes)iI).getUnitClassType())))
    13668: if (iProductionGold > 0)
    13681: for (iI = 0; iI < GC.getNumBuildingInfos(); iI++)
    13683: if (getBuildingProduction((BuildingTypes)iI) > 0)
    13685: if (GET_PLAYER(getOwnerINLINE()).isProductionMaxedBuildingClass((BuildingClassTypes)(GC.getBuildingInfo((BuildingTypes)iI).getBuildingClassType())))
    13689: if (iProductionGold > 0)
    13702: for (iI = 0; iI < GC.getNumProjectInfos(); iI++)
    13704: if (getProjectProduction((ProjectTypes)iI) > 0)
    13706: if (GET_PLAYER(getOwnerINLINE()).isProductionMaxedProject((ProjectTypes)iI))
    13710: if (iProductionGold > 0)
    13723: if (!isProduction() && !isDisorder() && isHuman() && !isProductionAutomated())
    13726: return bOK;
    13729: for (iI = 0; iI < GC.getNumUnitInfos(); iI++)
    13731: if (getFirstUnitOrder((UnitTypes)iI) != -1)
    13735: if (eUpgradeUnit != NO_UNIT)
    13744: while (pOrderNode != NULL)
    13746: if (pOrderNode->m_data.eOrderType == ORDER_TRAIN)
    13748: if (pOrderNode->m_data.iData1 == iI)
    13752: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eUpgradeUnit, ((UnitAITypes)(pOrderNode->m_data.iData2)), area()) == 0)
    13770: for (iI = (getOrderQueueLength() - 1); iI >= 0; iI--)
    13774: if (pOrder != NULL)
    13776: if (!canContinueProduction(*pOrder))
    13784: return bOK;
    calls: CvWString::CvWString(); CvGlobals::getNumUnitInfos(); CvGlobals::getInstance(); CvCity::getUnitProduction(UnitTypes) const; CvCity::getOwnerINLINE() const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getUnitClassType() const; CvPlayer::isProductionMaxedUnitClass(UnitClassTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvGlobals::getDefineINT(char const*) const; CvPlayer::changeGold(int); CvCity::getNameKey() const; CvDLLUtilityIFaceBase::getText(…); CvGlobals::getDLLIFace(); CvInfoBase::getTextKeyWide() const; CvWString::CvWString(char const*); CvWString::~CvWString(); CvWString::operator=(CvWString const&); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getCommerceInfo(CommerceTypes); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvInfoBase::getButton() const; CvWString::CvWString(CvWString const&); CvCity::setUnitProduction(UnitTypes, int); CvGlobals::getNumBuildingInfos(); CvCity::getBuildingProduction(BuildingTypes) const; CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getBuildingClassType() const; CvPlayer::isProductionMaxedBuildingClass(BuildingClassTypes, bool) const; CvCity::setBuildingProduction(BuildingTypes, int); CvGlobals::getNumProjectInfos(); CvCity::getProjectProduction(ProjectTypes) const; CvPlayer::isProductionMaxedProject(ProjectTypes) const; CvGlobals::getProjectInfo(ProjectTypes); CvCity::setProjectProduction(ProjectTypes, int); CvCity::isProduction() const; CvCity::isHuman() const; CvCity::isDisorder() const; CvCity::isProductionAutomated() const; CvCity::chooseProduction(UnitTypes, BuildingTypes, ProjectTypes, bool, bool); CvCity::getFirstUnitOrder(UnitTypes) const; CvCity::allUpgradesAvailable(UnitTypes, int) const; CvCity::headOrderQueueNode() const; CvPlayer::changeUnitClassMaking(UnitClassTypes, int); CvCity::area() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvArea::changeNumTrainAIUnits(PlayerTypes, UnitAITypes, int); CvPlayerAI::AI_changeNumTrainAIUnits(UnitAITypes, int); CvUnitInfo::getDefaultUnitAIType() const; CvCity::nextOrderQueueNode(CLLNode<OrderData>*) const; CvCity::getOrderQueueLength(); CvCity::getOrderFromQueue(int); CvCity::canContinueProduction(OrderData); CvCity::popOrder(int, bool, bool)

## CvCity::emergencyConscript() [556] CvCity.cpp:16280-16338 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    16286: if (GC.getDefineINT("IDW_EMERGENCY_DRAFT_MIN_POPULATION"))
    16289: if (getPopulation() < iEmergencyDraftMinPopulation)
    16291: return;
    16294: if (getConscriptUnit() == NO_UNIT)
    16296: return;
    16302: if (GC.getDefineFLOAT("IDW_EMERGENCY_DRAFT_ANGER_MULTIPLIER"))
    16309: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_CITY_DEFENSE, area()) > 0)
    16313: else if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_CITY_COUNTER, area()) > 0)
    16317: else if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_CITY_SPECIAL, area()) > 0)
    16321: else
    16334: if (GC.getDefineFLOAT("IDW_EMERGENCY_DRAFT_STRENGTH"))
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvCity::getPopulation() const; CvCity::getConscriptUnit() const; CvCity::changePopulation(int); CvGlobals::getDefineFLOAT(char const*) const; CvCity::flatConscriptAngerLength() const; CvCity::changeConscriptAngerTimer(int); CvCity::area() const; CvCity::getOwnerINLINE() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; CvPlayer::initUnit(UnitTypes, int, int, UnitAITypes, DirectionTypes); CvCity::addProductionExperience(CvUnit*, bool); CvUnit::setMoves(int); CvUnit::setDamage(int, PlayerTypes, bool); CvUnit::maxHitPoints() const

## CvCity::initConscriptedUnit() [644] CvCity.cpp:4210-4251 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    4214: if (NO_UNIT == eConscriptUnit)
    4216: return NULL;
    4219: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_ATTACK, area()) > 0)
    4223: else if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_CITY_DEFENSE, area()) > 0)
    4227: else if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_CITY_COUNTER, area()) > 0)
    4231: else if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(eConscriptUnit, UNITAI_CITY_SPECIAL, area()) > 0)
    4235: else
    4243: if (NULL != pUnit)
    4250: return pUnit;
    calls: CvCity::getConscriptUnit() const; CvCity::area() const; CvCity::getOwnerINLINE() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; CvPlayer::initUnit(UnitTypes, int, int, UnitAITypes, DirectionTypes); CvCity::addProductionExperience(CvUnit*, bool); CvUnit::setMoves(int)

## CvCityAI::AI_bestUnitAI(UnitAITypes, bool, AdvisorTypes) [1179] CvCityAI.cpp:3807-4021 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    3821: if (foodDifference() > 0)
    3824: if (GET_PLAYER(getOwnerINLINE()).getNumCities() <= 2)
    3828: else
    3833: if (!bGrowMore && (getPopulation() < 6) && (AI_countGoodTiles(true, false, 80) >= getPopulation()))
    3835: if ((getFood() - (getFoodKept() / 2)) >= (growthThreshold() / 2))
    3837: if ((angryPopulation(1) == 0) && (healthRate(false, 1) == 0))
    3849: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    3853: if (eLoopUnit != NO_UNIT)
    3855: if ((eIgnoreAdvisor == NO_ADVISOR) || (GC.getUnitInfo(eLoopUnit).getAdvisorType() != eIgnoreAdvisor))
    3857: if (!isHuman() || (GC.getUnitInfo(eLoopUnit).getDefaultUnitAIType() == eUnitAI))
    3860: if (!(bGrowMore && isFoodProduction(eLoopUnit)))
    3862: if (canTrain(eLoopUnit))
    3867: if (iOriginalValue > iBestOriginalValue)
    3881: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    3885: if (eLoopUnit != NO_UNIT)
    3887: if ((eIgnoreAdvisor == NO_ADVISOR) || (GC.getUnitInfo(eLoopUnit).getAdvisorType() != eIgnoreAdvisor))
    3889: if (!isHuman() || (GC.getUnitInfo(eLoopUnit).getDefaultUnitAIType() == eUnitAI))
    3892: if (!(bGrowMore && isFoodProduction(eLoopUnit)))
    3894: if (aiOriginalValue[iI] >= 0)
    3898: if ((iValue > ((iBestOriginalValue * 2) / 3)) && ((eUnitAI != UNITAI_EXPLORE) || (iValue >= iBestOriginalValue)))
    3907: for (iJ = 0; iJ < GC.getNumPromotionInfos(); iJ++)
    3909: if (isFreePromotion((PromotionTypes)iJ) && !GC.getUnitInfo(eLoopUnit).getFreePromotions((PromotionTypes)iJ))
    3911: if ((GC.getUnitInfo(eLoopUnit).getUnitCombatType() != NO_UNITCOMBAT) && GC.getPromotionInfo((PromotionTypes)iJ).getUnitCombat(GC.getUnitInfo(eLoopUnit).getUnitCombatType()))
    3914: break;
    3920: for (iJ = 0; iJ < GC.getNumPromotionInfos(); iJ++)
    3922: if (GC.getUnitInfo(eLoopUnit).getFreePromotions(iJ))
    3925: break;
    3930: for (iJ = 0; iJ < GC.getNumTraitInfos(); iJ++)
    3932: if (hasTrait((TraitTypes)iJ))
    3934: for (iK = 0; iK < GC.getNumPromotionInfos(); iK++)
    3936: if (GC.getTraitInfo((TraitTypes) iJ).isFreePromotion(iK))
    3938: if ((GC.getUnitInfo(eLoopUnit).getUnitCombatType() != NO_UNITCOMBAT) && GC.getTraitInfo((TraitTypes) iJ).isFreePromotionUnitCombat(GC.getUnitInfo(eLoopUnit).getUnitCombatType()))
    3941: break;
    3951: if (bAsync)
    3956: else
    3964: for (int iHurry = 0; iHurry < GC.getNumHurryInfos(); ++iHurry)
    3966: if (canHurryUnit((HurryTypes)iHurry, eLoopUnit, true))
    3969: if (iHappy > iBestHappy)
    3976: if (0 == iBestHappy)
    3989: if (bIsSuicide)
    3995: if (0 == iBestHappy)
    3997: iValue /= std::max(1, (getProductionTurnsLeft(eLoopUnit, 0) + (GC.getUnitInfo(eLoopUnit).isSuicide() ? 1 : 4)));
    3999: else
    4007: if (iValue > iBestValue)
    4020: return eBestUnit;
    calls: CvCity::foodDifference(bool) const; CvCity::getOwnerINLINE() const; CvPlayer::getNumCities() const; CvPlayerAI::getPlayer(PlayerTypes); CvCity::getPopulation() const; CvCityAI::AI_countGoodTiles(bool, bool, int, bool); CvCity::growthThreshold() const; CvCity::getFood() const; CvCity::getFoodKept() const; CvCity::angryPopulation(int) const; CvCity::healthRate(bool, int) const; CvGlobals::getNumUnitClassInfos(); CvGlobals::getInstance(); CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getAdvisorType() const; CvCity::isHuman() const; CvUnitInfo::getDefaultUnitAIType() const; CvCity::isFoodProduction(UnitTypes) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvCity::area() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvCity::getProductionExperience(UnitTypes); CvGlobals::getNumPromotionInfos(); CvCity::isFreePromotion(PromotionTypes) const; CvUnitInfo::getFreePromotions(int) const; CvGlobals::getPromotionInfo(PromotionTypes); CvPromotionInfo::getUnitCombat(int) const; CvUnitInfo::getUnitCombatType() const; CvGlobals::getNumTraitInfos(); CvCity::hasTrait(TraitTypes) const; CvGlobals::getTraitInfo(TraitTypes); CvTraitInfo::isFreePromotion(int) const; CvTraitInfo::isFreePromotionUnitCombat(int) const; CvGlobals::getASyncRand(); CvRandom::get(unsigned short, char const*); CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvGlobals::getNumHurryInfos(); CvCity::canHurryUnit(HurryTypes, UnitTypes, bool) const; CvCityAI::AI_getHappyFromHurry(HurryTypes, UnitTypes, bool); CvCity::getUnitProduction(UnitTypes) const; CvPlayer::getUnitClassCountPlusMaking(UnitClassTypes) const; CvUnitInfo::isSuicide() const; CvCity::getProductionTurnsLeft(UnitTypes, int) const

## CvCityAI::AI_chooseProduction() [1225] CvCityAI.cpp:726-3493 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    759: if (kPlayer.isAnarchy())
    765: return;
    768: if (isProduction())
    770: if (getProduction() > 0)
    773: if ((getProductionUnitAI() == UNITAI_SETTLE) && kPlayer.AI_isFinancialTrouble())
    778: else if (!bDanger && isFoodProduction())
    780: if ((area()->getAreaAIType(getTeam()) != AREAAI_DEFENSIVE))
    782: return;
    786: else if (getProductionTurnsLeft() <= 3)
    788: return;
    794: if (eProductionUnit != NO_UNIT)
    796: if (plot()->getNumDefenders(getOwnerINLINE()) == 0)
    798: if (GC.getUnitInfo(eProductionUnit).getCombat() > 0)
    800: return;
    807: if (!bDanger && eProductionBuilding != NO_BUILDING && isLimitedWonderClass((BuildingClassTypes) GC.getBuildingInfo(eProductionBuilding).getBuildingClassType()))
    810: return;
    832: if (lResult == 1 && isProduction())
    834: return;
    837: if (isHuman() && isProductionAutomated())
    840: if (isProduction())
    842: return;
    844: if (!isProduction() && bRestorePreviousOrder)
    848: return;
    862: if (pWaterArea != NULL)
    865: if (!GET_TEAM(getTeam()).AI_isWaterAreaRelevant(pWaterArea))
    892: if( bLandWar && iWarSuccessRatio < 30 )
    897: if( !bLandWar && !bAssault && GET_TEAM(getTeam()).isAVassal() )
    901: if( !bLandWar )
    918: if (kPlayer.AI_getAgenda() != NO_AI_AGENDA)
    923: if (m_iGovernorType == AICityGovernorPolicy::GOVERNOR_CASTELLAN)
    927: else if (m_iGovernorType == AICityGovernorPolicy::GOVERNOR_AGRICULTURALIST || m_iGovernorType == AICityGovernorPolicy::GOVERNOR_SCHOLAR)
    935: if (bLandWar && !bDanger && iWarSuccessRatio >= 0 && iEnemyPowerPerc <= 110 && kPlayer.getNumCities() < 6)
    944: for (int iTerrain = 0; iTerrain < GC.getNumTerrainInfos(); ++iTerrain)
    946: if (GC.getTerrainInfo((TerrainTypes)iTerrain).isWater() && GET_TEAM(getTeam()).isTerrainTrade((TerrainTypes)iTerrain))
    950: break;
    953: if (!bDanger && GET_TEAM(getTeam()).getAtWarCount(true) == 0 && getOwnerINLINE() != BARBARIAN_PLAYER && kPlayer.getCurrentEra() == 0)
    956: if (kPlayer.countNumCoastalCities() > 0 && !bHasWaterTrade)
    960: else if (!GET_TEAM(getTeam()).isTechTrading())
    970: int iNeededSeaWorkers = (bMaybeWaterArea) ? AI_neededSeaWorkers() : 0;
    971: int iExistingSeaWorkers = (waterArea(true) != NULL) ? kPlayer.AI_totalWaterAreaUnitAIs(waterArea(true), UNITAI_WORKER_SEA) : 0;
    982: if( pWaterSettlerArea == NULL )
    986: if( GET_PLAYER(getOwnerINLINE()).AI_totalWaterAreaUnitAIs(pWaterSettlerArea, UNITAI_SETTLER_SEA) == 0 )
    991: int iNumWaterAreaCitySites = (pWaterSettlerArea == NULL) ? 0 : kPlayer.AI_getNumAdjacentAreaCitySites(pWaterSettlerArea->getID(), getArea(), iWaterAreaBestFoundValue, plot());
    997: if (kPlayer.getCapitalCity() != NULL)
    1000: if (getArea() == kPlayer.getCapitalCity()->getArea())
    1007: if (!bFinancialTrouble)
    1022: if ((bLandWar || bAssault) && (iWarSuccessRatio < 0 || iEnemyPowerPerc > 110))
    1026: if (kPlayer.getNumCities() < 4 && (iNumAreaCitySites + iNumWaterAreaCitySites) > 0)
    1038: if (bFinancialTrouble && kPlayer.getNumCities() < 4 && kPlayer.calculateGoldRate() >= 0 && (iNumAreaCitySites + iNumWaterAreaCitySites) > 0)
    1051: if (bSpecGov)
    1055: else
    1064: if (AI_isEmphasizeGreatPeople())
    1068: if (!GC.getGameINLINE().isOption(GAMEOPTION_NO_ESPIONAGE) && !bSpecGov)
    1072: switch (m_iGovernorType)
    1074: case AICityGovernorPolicy::GOVERNOR_AGRICULTURALIST:
    1076: break;
    1077: case AICityGovernorPolicy::GOVERNOR_HARBORMASTER:
    1079: break;
    1080: case AICityGovernorPolicy::GOVERNOR_MERCHANT:
    1081: case AICityGovernorPolicy::GOVERNOR_COLONIAL:
    1083: break;
    1084: case AICityGovernorPolicy::GOVERNOR_INDUSTRIALIST:
    1086: break;
    1087: case AICityGovernorPolicy::GOVERNOR_SCHOLAR:
    1089: break;
    1090: case AICityGovernorPolicy::GOVERNOR_CURATOR:
    1092: break;
    1093: case AICityGovernorPolicy::GOVERNOR_CASTELLAN:
    1095: break;
    1096: default:
    1097: break;
    1100: if (iNumCitiesInArea > 2)
    1102: if (kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2))
    1104: if (iCultureRateRank <= iCulturalVictoryNumCultureCities + 1)
    1109: if (iCultureRateRank > 1 || (kPlayer.getNumCities() > (iCulturalVictoryNumCultureCities + 1)))
    1111: if ((((iNumAreaCitySites + iNumWaterAreaCitySites) > 0) && (kPlayer.getNumCities() < 6)) && (GC.getGameINLINE().getSorenRandNum(2, "AI Less Culture More Expand") == 0))
    1115: else
    1131: if (bWasFoodProduction)
    1138: if( gCityLogLevel >= 3 ) logBBAI(" City %S pop %d considering new production: iProdRank %d, iBuildUnitProb %d", getName().GetCString(), getPopulation(), iProductionRank, iBuildUnitProb);
    1145: if (isBarbarian())
    1147: if (!AI_isDefended(plot()->plotCount(PUF_isUnitAIType, UNITAI_ATTACK, -1, getOwnerINLINE())))
    1149: if (AI_chooseDefender())
    1151: return;
    1154: if (AI_chooseUnit(UNITAI_ATTACK))
    1156: return;
    1160: if (!bDanger && (2*iExistingWorkers < iNeededWorkers) && (AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    1162: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    1164: if (AI_chooseUnit(UNITAI_WORKER))
    1166: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose worker 1", getName().GetCString());
    1167: return;
    1172: if (!bDanger && !bWaterDanger && (iNeededSeaWorkers > 0))
    1174: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    1176: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose worker sea 1", getName().GetCString());
    1177: return;
    1184: if( area()->getNumCities() > area()->getCitiesPerPlayer(BARBARIAN_PLAYER) + 2 )
    1186: if( area()->getCitiesPerPlayer(BARBARIAN_PLAYER) > area()->getNumCities()/3 )
    1195: if (!bDanger && GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") > iBuildUnitProb)
    1199: if( getPopulation() < 4 ) iBarbarianFlags |= BUILDINGFOCUS_FOOD;
    1202: if( getPopulation() > 3 ) iBarbarianFlags |= BUILDINGFOCUS_DEFENSE;
    1204: if (AI_chooseBuilding(iBarbarianFlags, 15))
    1206: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb AI_chooseBuilding with flags and iBuildUnitProb = %d", getName().GetCString(), iBuildUnitProb);
    1207: return;
    1210: if( GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") > iBuildUnitProb)
    1212: if (AI_chooseBuilding())
    1214: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb AI_chooseBuilding without flags and iBuildUnitProb = %d", getName().GetCString(), iBuildUnitProb);
    1215: return;
    1220: if (plot()->plotCount(PUF_isUnitAIType, UNITAI_ASSAULT_SEA, -1, getOwnerINLINE()) > 0)
    1222: if (AI_chooseUnit(UNITAI_ATTACK_CITY))
    1224: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose attack city for transports", getName().GetCString());
    1225: return;
    1229: if (!bDanger && (pWaterArea != NULL) && (iWaterPercent > 30))
    1231: if (GC.getGameINLINE().getSorenRandNum(3, "AI Coast Raiders!") == 0)
    1233: if (kPlayer.AI_totalUnitAIs(UNITAI_ASSAULT_SEA) <= (1 + kPlayer.getNumCities() / 2))
    1235: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    1237: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose transport", getName().GetCString());
    1238: return;
    1242: if (GC.getGameINLINE().getSorenRandNum(110, "AI arrrr!") < (iWaterPercent + 10))
    1244: if (kPlayer.AI_totalUnitAIs(UNITAI_PIRATE_SEA) <= kPlayer.getNumCities())
    1246: if (AI_chooseUnit(UNITAI_PIRATE_SEA))
    1248: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose pirate", getName().GetCString());
    1249: return;
    1253: if (kPlayer.AI_totalAreaUnitAIs(pWaterArea, UNITAI_ATTACK_SEA) < iNumCitiesInArea)
    1255: if (AI_chooseUnit(UNITAI_ATTACK_SEA))
    1257: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose attack sea", getName().GetCString());
    1258: return;
    1264: if (GC.getGameINLINE().getSorenRandNum(2, "Barb worker") == 0)
    1266: if (!bDanger && (iExistingWorkers < iNeededWorkers) && (AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    1268: if( getPopulation() > 1 )
    1270: if (AI_chooseUnit(UNITAI_WORKER))
    1272: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses barb choose worker 2", getName().GetCString());
    1273: return;
    1281: barbarianTypes.push_back(std::make_pair(UNITAI_ATTACK_CITY, (bRepelColonists ? 100 : 50)));
    1285: if (AI_chooseLeastRepresentedUnit(barbarianTypes))
    1287: return;
    1290: if (AI_chooseUnit())
    1292: return;
    1295: return;
    1299: if ((iTargetCulturePerTurn > 0) && (getCultureLevel() <= (CultureLevelTypes) 1))
    1301: if (AI_chooseProcess(COMMERCE_CULTURE))
    1303: return;
    1312: if( kPlayer.isRebel() )
    1325: if( isOccupation() )
    1329: if( bLandWar || bDanger )
    1331: if (AI_chooseLeastRepresentedUnit(rebelOffenseTypes))
    1333: return;
    1337: else
    1340: if (plot()->plotCount(PUF_isUnitAIType, UNITAI_CITY_DEFENSE, -1, getOwnerINLINE()) < (AI_minDefenders()))
    1342: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    1344: return;
    1347: if (AI_chooseDefender())
    1349: return;
    1357: if (iTotalFloatingDefenders < ((iNeededFloatingDefenders + 1) / (2)))
    1359: if (AI_chooseLeastRepresentedUnit(rebelDefenseTypes))
    1361: return;
    1366: if( bDanger || (GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") < iBuildUnitProb) )
    1368: if( !bDanger && (getYieldRate(YIELD_PRODUCTION) > 5) )
    1373: if( iBestDefenseValue > 0 )
    1385: if ((iAircraftHave * 2 < iAircraftNeed) && (GC.getGame().getSorenRandNum(2, "AI train escort sea") == 0))
    1387: if (AI_chooseLeastRepresentedUnit(airUnitTypes))
    1389: return;
    1395: if( bLandWar || bDanger )
    1397: if (AI_chooseLeastRepresentedUnit(rebelOffenseTypes))
    1399: return;
    1403: if( bAssault )
    1405: if( pWaterArea != NULL )
    1410: if (eBestAssaultUnit != NO_UNIT)
    1415: if( iBestSeaAssaultCapacity > 0 )
    1429: if ((iEscorts < ((1 + 2 * iTransports) / 3)) && (GC.getGame().getSorenRandNum(2, "AI train escort sea") == 0))
    1431: if (AI_chooseUnit(UNITAI_ESCORT_SEA))
    1434: return;
    1439: if (iUnitsToTransport > (iTransports * iBestSeaAssaultCapacity))
    1441: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    1444: return;
    1449: if( iUnitsToTransport < ((iLocalTransports + (bPrimaryArea ? iTransportsAtSea/2 : 0))*iBestSeaAssaultCapacity) )
    1451: if (AI_chooseLeastRepresentedUnit(rebelOffenseTypes))
    1453: return;
    1460: if (AI_chooseUnit())
    1462: return;
    1468: if ((getPopulation() > 3) && (getCommerceRate(COMMERCE_CULTURE) == 0))
    1470: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30))
    1472: return;
    1476: if( getPopulation() < 8 )
    1478: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD))
    1480: return;
    1492: if (AI_chooseBuilding(iRebelFlags))
    1494: return;
    1498: if (AI_chooseBuilding(iEconomyFlags, 10, 25))
    1500: return;
    1509: if (isOccupation())
    1512: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD))
    1514: return;
    1518: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION))
    1520: return;
    1524: if (AI_chooseBuilding())
    1526: return;
    1535: if (isAICunning(AI_CUNNING_STAGED_THREAT) && !isHuman())
    1540: for (int iDX = -2; iDX <= 2; ++iDX)
    1542: for (int iDY = -2; iDY <= 2; ++iDY)
    1544: if (iDX == 0 && iDY == 0) continue;
    1546: if (pLoopPlot == NULL || !pLoopPlot->isVisible(eMyTeam, false)) continue;
    1548: while (pUnitNode != NULL)
    1552: if (pUnit == NULL || pUnit->getTeam() == eMyTeam || pUnit->isBarbarian()) continue;
    1553: if (pUnit->isInvisible(eMyTeam, false)) continue;
    1555: if (kMyTeam.isAtWar(eOtherTeam) || kMyTeam.isVassal(eOtherTeam) || GET_TEAM(eOtherTeam).isVassal(eMyTeam)) continue;
    1556: if (kPlayer.AI_getAttitude(pUnit->getOwnerINLINE()) >= ATTITUDE_FRIENDLY) continue;
    1557: if (pUnit->getDomainType() == DOMAIN_LAND && pUnit->canAttack())
    1567: if (AIDecisionPolicy::developBeforeReinforcing(iImmediateAttack, iPresentDefense))
    1569: if (!bWaterDanger && iNeededSeaWorkers > iExistingSeaWorkers && AI_chooseUnit(UNITAI_WORKER_SEA))
    1572: if (gCityLogLevel >= 2) logBBAI(" City %S satisfies foundation work-boat contract", getName().GetCString());
    1573: return;
    1575: if (iExistingWorkers < iNeededWorkers && AI_totalBestBuildValue(area()) > 0 && !bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1578: if (gCityLogLevel >= 2) logBBAI(" City %S satisfies foundation worker contract", getName().GetCString());
    1579: return;
    1584: if (plot()->getNumDefenders(getOwnerINLINE()) == 0)
    1586: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses no defenders", getName().GetCString());
    1588: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    1590: return;
    1593: if (AI_chooseUnit(UNITAI_CITY_COUNTER))
    1595: return;
    1598: if (AI_chooseUnit(UNITAI_CITY_SPECIAL))
    1600: return;
    1603: if (AI_chooseUnit(UNITAI_ATTACK))
    1605: return;
    1609: if( kPlayer.isStrike() )
    1616: if(AI_chooseBuilding(iStrikeFlags))
    1618: return;
    1622: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION))
    1624: return;
    1628: if (AI_chooseBuilding())
    1630: return;
    1635: int iPlotSettlerCount = (iNumSettlers == 0) ? 0 : plot()->plotCount(PUF_isUnitAIType, UNITAI_SETTLE, -1, getOwnerINLINE());
    1645: if (iPlotCityDefenderCount < iPlotAnyDefenderCount && kPlayer.AI_bestCityUnitAIValue(UNITAI_CITY_DEFENSE, this) == 0)
    1653: if (iPlotAnyDefenderCount == 0 || (iPlotSettlerCount > 0 && iPlotCityDefenderCount <= iPlotSettlerCount))
    1656: if( gCityLogLevel >= 2 ) logBBAI(" City %S needs escort for existing settler", getName().GetCString());
    1657: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    1660: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses escort existing settler 1 defense", getName().GetCString());
    1661: return;
    1664: if (AI_chooseUnit(UNITAI_ATTACK))
    1666: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses escort existing settler 1 attack", getName().GetCString());
    1667: return;
    1673: if (iPlotSettlerCount > 0 && !bDanger && pWaterArea != NULL && kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) == 0 && kPlayer.AI_countSeaOnlySettlementSites(plot()) > 0)
    1677: if (AI_chooseUnit(UNITAI_SETTLER_SEA))
    1679: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses transport for waiting settler", getName().GetCString());
    1680: return;
    1688: if (!bDanger && !bFinancialTrouble && (iNeededWorkers == 0 || iExistingWorkers > 0))
    1691: if (getDomainFreeExperience(DOMAIN_LAND) == 0)
    1695: if (iFieldArmy < 2) iFieldArmy += kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_COUNTER);
    1696: if (iFieldArmy < 2) iFieldArmy += kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_COLLATERAL);
    1697: if (iFieldArmy >= 2 && AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, 15))
    1700: if (gCityLogLevel >= 2) logBBAI(" City %S builds training capacity before more troops", getName().GetCString());
    1701: return;
    1705: if (getYieldRate(YIELD_PRODUCTION) >= 4 && AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 20, 10, 18))
    1708: if (gCityLogLevel >= 2) logBBAI(" City %S invests in compounding production", getName().GetCString());
    1709: return;
    1713: if (((iTargetCulturePerTurn > 0) || (getPopulation() > 5)) && (getCommerceRate(COMMERCE_CULTURE) == 0))
    1715: if( !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    1717: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30))
    1719: return;
    1725: if( isCapital() && (GC.getGame().getElapsedGameTurns() < ((30 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent()) / 100)))
    1727: if( !bDanger && !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    1729: if (!bWaterDanger && (getPopulation() < 3) && (iNeededSeaWorkers > 0))
    1731: if (iExistingSeaWorkers == 0)
    1734: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    1736: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 1a", getName().GetCString());
    1737: return;
    1743: if( iExistingWorkers == 0 && AI_totalBestBuildValue(area()) > 0 )
    1745: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1747: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 1a", getName().GetCString());
    1748: return;
    1755: if( !(bDefenseWar && iWarSuccessRatio < -50) && !bDanger )
    1757: if ((iExistingWorkers == 0))
    1760: if ((iLandBonuses > 1) || (getPopulation() > 3 && iNeededWorkers > 0))
    1762: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1764: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 1", getName().GetCString());
    1765: return;
    1770: if (!bWaterDanger && (iNeededSeaWorkers > iExistingSeaWorkers) && (getPopulation() < 3))
    1772: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    1774: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 1", getName().GetCString());
    1775: return;
    1779: if (iLandBonuses >= 1 && getPopulation() > 1)
    1781: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1783: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 2", getName().GetCString());
    1784: return;
    1791: if ( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_DOMINATION3) )
    1793: if ((goodHealth() - badHealth(true, 0)) < 1)
    1795: if ( AI_chooseBuilding(BUILDINGFOCUS_HEALTHY, 20, 0, (kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_DOMINATION4) ? 50 : 20)) )
    1797: return;
    1802: if( GET_TEAM(getTeam()).isAVassal() && GET_TEAM(getTeam()).isCapitulated() )
    1804: if( !bLandWar )
    1806: if ((goodHealth() - badHealth(true, 0)) < 1)
    1808: if (AI_chooseBuilding(BUILDINGFOCUS_HEALTHY, 30, 0, 3*getPopulation()))
    1810: return;
    1814: if ((getPopulation() > 3) && (getCommerceRate(COMMERCE_CULTURE) < 5))
    1816: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30, 0 + 3*iWarTroubleThreshold, 3*getPopulation()))
    1818: return;
    1827: if (bDanger)
    1832: if( kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_ATTACK) < iAttackNeeded)
    1834: if (AI_chooseUnit(UNITAI_ATTACK))
    1836: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses danger minimal attack", getName().GetCString());
    1837: return;
    1842: if (bMaybeWaterArea)
    1848: if (pWaterArea != NULL && !bDanger)
    1860: if (iMobileLandUnits >= 3 && iExistingTransports < iDesiredTransports)
    1862: if (!bFinancialTrouble && AI_chooseUnit(UNITAI_ASSAULT_SEA, (iExistingTransports == 0) ? -1 : 60))
    1865: if( gCityLogLevel >= 2 ) logBBAI(" City %S fills naval logistics deficit %d/%d", getName().GetCString(), iExistingTransports, iDesiredTransports);
    1867: return;
    1871: if (iExistingTransports == 0 && AI_chooseBuilding(BUILDINGFOCUS_DOMAINSEA, 40))
    1873: return;
    1880: if (pWaterArea != NULL && !bDanger && !bFinancialTrouble && kPlayer.AI_getNavalPriority() >= 600)
    1887: if (iWarships < iDesiredWarships && AI_chooseUnit(UNITAI_ATTACK_SEA, 55))
    1889: if (gCityLogLevel >= 2) logBBAI(" City %S maintains naval contract %d/%d", getName().GetCString(), iWarships, iDesiredWarships);
    1891: return;
    1895: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger && !bFinancialTrouble )
    1897: if (kPlayer.AI_getNumTrainAIUnits(UNITAI_ATTACK_SEA) + kPlayer.AI_getNumTrainAIUnits(UNITAI_PIRATE_SEA) + kPlayer.AI_getNumTrainAIUnits(UNITAI_RESERVE_SEA) < std::min(3,kPlayer.getNumCities()))
    1899: if ((bMaybeWaterArea && bWaterDanger) || (pWaterArea != NULL && bPrimaryArea && kPlayer.AI_countNumAreaHostileUnits(pWaterArea, true, false, false, false) > 0))
    1902: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses minimal naval", getName().GetCString());
    1904: if (AI_chooseUnit(UNITAI_ATTACK_SEA))
    1906: return;
    1908: if (AI_chooseUnit(UNITAI_PIRATE_SEA))
    1910: return;
    1912: if (AI_chooseUnit(UNITAI_RESERVE_SEA))
    1914: return;
    1919: if (NULL != pWaterArea)
    1922: if (iAreaBestFoundValue == 0 || iWaterAreaBestFoundValue > iAreaBestFoundValue)
    1926: else if (iWaterPercent > 60)
    1931: if( iOdds >= 0 )
    1933: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_EXPLORE_SEA) == 0)
    1935: if (AI_chooseUnit(UNITAI_EXPLORE_SEA, iOdds))
    1937: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses early sea explore", getName().GetCString());
    1938: return;
    1944: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) == 0)
    1946: if (AI_chooseUnit(UNITAI_SETTLER_SEA, iOdds))
    1948: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses early settler sea", getName().GetCString());
    1949: return;
    1960: if (!bPrimaryArea && !bLandWar)
    1962: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD, 60, 10 + 2*iWarTroubleThreshold, 50))
    1964: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_FOOD 1", getName().GetCString());
    1965: return;
    1970: if (!bDanger && ((kPlayer.getCurrentEra() > (GC.getGame().getStartEra() + iProductionRank / 2)) || (kPlayer.getCurrentEra() > (GC.getNumEraInfos() / 2))))
    1972: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 20 - iWarTroubleThreshold, 15, ((bLandWar || bAssault) ? 25 : -1)))
    1974: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_PRODUCTION 1", getName().GetCString());
    1975: return;
    1978: if( !(bDefenseWar && iWarSuccessRatio < -30) )
    1980: if ((iExistingWorkers < ((iNeededWorkers + 1) / 2)))
    1982: if( getPopulation() > 3 || (iProductionRank < (kPlayer.getNumCities() + 1) / 2) )
    1984: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    1986: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 3", getName().GetCString());
    1987: return;
    1996: int iNeededFloatingDefenders = (isBarbarian() || bCrushStrategy) ? 0 : kPlayer.AI_getTotalFloatingDefendersNeeded(pArea);
    1997: int iTotalFloatingDefenders = (isBarbarian() ? 0 : kPlayer.AI_getTotalFloatingDefenders(pArea));
    2006: if (iTotalFloatingDefenders < ((iNeededFloatingDefenders + 1) / (bGetBetterUnits ? 3 : 2)))
    2008: if (AI_chooseLeastRepresentedUnit(floatingDefenderTypes))
    2010: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose floating defender 1", getName().GetCString());
    2011: return;
    2016: if( bLandWar && (iWarSuccessRatio < -30 || iEnemyPowerPerc > 150) )
    2023: if ( bDanger || (iTotalFloatingDefenders < (5*iNeededFloatingDefenders)/(bGetBetterUnits ? 6 : 4)))
    2030: if( iWarSuccessRatio < -50 )
    2034: if( bDanger )
    2039: if (AI_chooseLeastRepresentedUnit(defensiveTypes, iOdds))
    2041: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose losing extra defense with odds %d", getName().GetCString(), iOdds);
    2042: return;
    2046: if( !(bDefenseWar && iWarSuccessRatio < -50) )
    2048: if (!(iExistingWorkers == 0))
    2050: if (!bDanger && (iExistingWorkers < ((iNeededWorkers + 1) / 2)))
    2052: if( getPopulation() > 3 || (iProductionRank < (kPlayer.getNumCities() + 1) / 2) )
    2054: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2056: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 4", getName().GetCString());
    2057: return;
    2072: const int iOpeningPopulation = bDelayedOpening ? 3 : 5;
    2077: if (gCityLogLevel >= 2 && bExpansionProducer && kPlayer.getNumCities() <= 4)
    2086: if (!bDanger && !bWarBlocksExpansion && bExpansionAffordable && bExpansionProducer && kPlayer.getNumCities() <= 4 && getPopulation() >= iOpeningPopulation && iPlotSettlerCount == 0 && iNumSettlers < iMaxSettlers && iAreaBestFoundValue >= kPlayer.AI_getMinFoundValue() && (iExistingWorkers > 0 || AI_totalBestBuildValue(area()) == 0))
    2092: if (AI_chooseUnit(UNITAI_SETTLE))
    2094: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses early expansion settler", getName().GetCString());
    2095: return;
    2101: if (bDanger && (iExistingWorkers == 0) && (isCapital() || (iNeededWorkers > 0) || (iNeededSeaWorkers > iExistingSeaWorkers)))
    2103: if( !(bDefenseWar && iWarSuccessRatio < -30) && !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    2105: if ((AI_countNumBonuses(NO_BONUS, true, true, -1, true, false) > 0) || (isCapital() && (getPopulation() > 3) && iNumCitiesInArea > 1))
    2108: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2110: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 5", getName().GetCString());
    2111: return;
    2116: if (iNeededSeaWorkers > iExistingSeaWorkers)
    2118: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    2120: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 2", getName().GetCString());
    2121: return;
    2127: if( !(bDefenseWar && iWarSuccessRatio < -30) )
    2129: if (!bWaterDanger && iNeededSeaWorkers > iExistingSeaWorkers)
    2131: if (AI_chooseUnit(UNITAI_WORKER_SEA))
    2133: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker sea 3", getName().GetCString());
    2134: return;
    2139: if (!bLandWar && !bAssault && (iTargetCulturePerTurn > getCommerceRate(COMMERCE_CULTURE)))
    2141: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, bAggressiveAI ? 10 : 20, 0, bAggressiveAI ? 33 : 50))
    2143: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses minimal culture rate", getName().GetCString());
    2144: return;
    2149: if (bDanger)
    2156: if (!bGetBetterUnits && (bIsCapitalArea) && (iAreaBestFoundValue < (iMinFoundValue * 2)))
    2160: if ((getDomainFreeExperience(DOMAIN_LAND) == 0) && (getYieldRate(YIELD_PRODUCTION) > 4))
    2162: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, (kPlayer.getCurrentEra() > 1) ? 0 : 7, 33))
    2164: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses special BUILDINGFOCUS_EXPERIENCE 1a", getName().GetCString());
    2165: return;
    2170: if (pArea->getCitiesPerPlayer(BARBARIAN_PLAYER) > 0)
    2174: if ((pArea->getNumCities() - iNumCitiesInArea) > 0)
    2179: if( iStartAttackStackRand > 0 )
    2184: if( (iAttackCount) == 0 )
    2186: if( !bFinancialTrouble )
    2188: if (AI_chooseUnit(UNITAI_ATTACK, iStartAttackStackRand))
    2190: return;
    2194: else
    2196: if( (iAttackCount > 1) && (iAttackCityCount == 0) )
    2198: if (AI_chooseUnit(UNITAI_ATTACK_CITY))
    2200: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose start city attack stack", getName().GetCString());
    2201: return;
    2204: else if (iAttackCount < (3 + iBuildUnitProb / 10))
    2206: if (AI_chooseUnit(UNITAI_ATTACK))
    2208: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose add to city attack stack", getName().GetCString());
    2209: return;
    2217: if (!bDanger && (!hasActiveWorldWonder()) && (kPlayer.getNumCities() <= 3))
    2220: if( !bLandWar || (iWarSuccessRatio > 30) )
    2225: if (AI_chooseBuilding(BUILDINGFOCUS_WORLDWONDER, iWonderTime))
    2227: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses oppurtunistic wonder build 1", getName().GetCString());
    2228: return;
    2233: if (!bDanger && !bIsCapitalArea && area()->getCitiesPerPlayer(getOwnerINLINE()) > iNumCapitalAreaCities)
    2237: if( !bLandWar || (iWarSuccessRatio > -30) )
    2239: if( kPlayer.getCapitalCity() == NULL || area()->getPopulationPerPlayer(getOwnerINLINE()) > kPlayer.getCapitalCity()->area()->getPopulationPerPlayer(getOwnerINLINE()) )
    2241: if (AI_chooseBuilding(BUILDINGFOCUS_CAPITAL, 15))
    2243: return;
    2249: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD, isCapital() ? 5 : 30, 30))
    2251: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_FOOD 2", getName().GetCString());
    2252: return;
    2257: if( bLandWar )
    2266: if( !bDanger && !(kPlayer.AI_isDoStrategy(AI_STRATEGY_TURTLE)) )
    2269: iSpreadUnitRoll += bLandWar ? 0 : 10;
    2271: if (AI_bestSpreadUnit(true, true, iSpreadUnitRoll, &eBestSpreadUnit, &iBestSpreadUnitValue))
    2273: if (iBestSpreadUnitValue > iSpreadUnitThreshold)
    2275: if (AI_chooseUnit(eBestSpreadUnit, UNITAI_MISSIONARY))
    2277: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose missionary 1", getName().GetCString());
    2278: return;
    2289: if (AI_trainInquisitor())
    2291: return;
    2297: if( !(bLandWar && iWarSuccessRatio < 30) )
    2299: if (!bDanger && (iProductionRank <= ((kPlayer.getNumCities() / 5) + 1)))
    2304: if (AI_chooseProject())
    2306: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose project 1", getName().GetCString());
    2307: return;
    2314: if (iPlotCityDefenderCount < (AI_minDefenders() + iPlotSettlerCount))
    2316: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    2318: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose min defender", getName().GetCString());
    2319: return;
    2322: if (AI_chooseUnit(UNITAI_ATTACK))
    2324: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose min defender (attack ai)", getName().GetCString());
    2325: return;
    2330: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger )
    2333: if (bFinancialTrouble && (iExistingWorkers < ((3*iNeededWorkers) + 2)/4))
    2335: if ((AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    2337: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    2339: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2341: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 6a", getName().GetCString());
    2342: return;
    2350: if( !(bDefenseWar && iWarSuccessRatio < -50) )
    2352: if ((iAreaBestFoundValue > iMinFoundValue) || (iWaterAreaBestFoundValue > iMinFoundValue))
    2355: if (pWaterArea != NULL)
    2359: if (kPlayer.getCapitalCity() != NULL)
    2364: while (iOverSeasColonies >= iLoop)
    2371: if (bAssault)
    2376: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) < iSettlerSeaNeeded)
    2378: if (AI_chooseUnit(UNITAI_SETTLER_SEA))
    2380: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses main settler sea", getName().GetCString());
    2381: return;
    2386: if (iPlotSettlerCount == 0)
    2388: if ((iNumSettlers < iMaxSettlers))
    2390: if (AI_chooseUnit(UNITAI_SETTLE, bLandWar ? 50 : -1))
    2392: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build settler 1", getName().GetCString());
    2394: if (kPlayer.getNumMilitaryUnits() <= kPlayer.getNumCities() + 1)
    2396: if (AI_chooseUnit(UNITAI_CITY_DEFENSE))
    2398: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build settler 1 extra quick defense", getName().GetCString());
    2399: return;
    2403: return;
    2411: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger )
    2414: if ( (bFinancialTrouble && (iExistingWorkers < (((8*iNeededWorkers) + 5)/10))) || (iExistingWorkers < ((4*iNeededWorkers) + 3)/6) || ((iExistingWorkers < ((3*iNeededWorkers) + 2)/4) && (((happyLevel() - unhappyLevel() + getEspionageHappinessCounter()) == 0) && (foodDifference(false) > 0))))
    2418: if ((AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    2420: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    2422: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2424: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 6b", getName().GetCString());
    2425: return;
    2436: if (bImportantCity && (iCultureRateRank <= iCulturalVictoryNumCultureCities))
    2438: if (iCultureRateRank == iCulturalVictoryNumCultureCities)
    2440: if (AI_chooseBuilding(BUILDINGFOCUS_BIGCULTURE | BUILDINGFOCUS_CULTURE | BUILDINGFOCUS_WONDEROK, 40))
    2442: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses cultural victory 1", getName().GetCString());
    2443: return;
    2446: else if (GC.getGameINLINE().getSorenRandNum(((iCultureRateRank == 1) ? 4 : 1) + iCulturalVictoryNumCultureCities * 2 + (bLandWar ? 5 : 0), "AI Build up Culture") < iCultureRateRank)
    2448: if (AI_chooseBuilding(BUILDINGFOCUS_BIGCULTURE | BUILDINGFOCUS_CULTURE | BUILDINGFOCUS_WONDEROK, (bLandWar ? 20 : 40)))
    2450: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses cultural victory 2", getName().GetCString());
    2451: return;
    2457: if (!bImportantCity || bLandWar || bAssault)
    2459: if (bPrimaryArea)
    2461: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_ATTACK) == 0)
    2463: if (AI_chooseUnit(UNITAI_ATTACK))
    2465: return;
    2470: if (!bLandWar && !bDanger && !bFinancialTrouble)
    2473: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_EXPLORE) < kPlayer.AI_neededExplorers(pArea))
    2475: if (AI_chooseUnit(UNITAI_EXPLORE))
    2477: return;
    2482: if( bDefenseWar || (bLandWar && (iWarSuccessRatio < -30)) )
    2490: if (AI_chooseLeastRepresentedUnit(panicDefenderTypes, (bGetBetterUnits ? 40 : 60) - iWarSuccessRatio/3))
    2492: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose panic defender", getName().GetCString());
    2493: return;
    2498: if (AI_chooseBuilding(BUILDINGFOCUS_FOOD, 60, 10, (bLandWar ? 30 : -1)))
    2500: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_FOOD 3", getName().GetCString());
    2501: return;
    2505: if (!bDanger && (!hasActiveWorldWonder() || (kPlayer.getNumCities() > 3)))
    2508: if( !bLandWar || (iWarSuccessRatio > -30) )
    2513: if (AI_chooseBuilding(BUILDINGFOCUS_WORLDWONDER, iWonderTime))
    2515: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses oppurtunistic wonder build 2", getName().GetCString());
    2516: return;
    2521: if( !(bLandWar && iWarSuccessRatio < -30) && !bDanger )
    2523: if (iExistingWorkers < iNeededWorkers )
    2525: if ((AI_getWorkersNeeded() > 0) && (AI_getWorkersHave() == 0))
    2527: if( getPopulation() > 1 || (GC.getGameINLINE().getGameTurn() - getGameTurnAcquired() > (15 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getTrainPercent())/100) )
    2529: if (!bChooseWorker && AI_chooseUnit(UNITAI_WORKER))
    2531: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose worker 6", getName().GetCString());
    2532: return;
    2541: if (AI_chooseBuilding(iEconomyFlags, 10, 25 + iWarTroubleThreshold, (bLandWar ? 50 : -1)))
    2543: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose iEconomyFlags 1", getName().GetCString());
    2544: return;
    2547: if( !bDanger )
    2549: if (iBestSpreadUnitValue > ((iSpreadUnitThreshold * (bLandWar ? 80 : 60)) / 100))
    2551: if (AI_chooseUnit(eBestSpreadUnit, UNITAI_MISSIONARY))
    2553: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose missionary 2", getName().GetCString());
    2554: return;
    2560: if ((getDomainFreeExperience(DOMAIN_LAND) == 0) && (getYieldRate(YIELD_PRODUCTION) > 4))
    2562: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, (kPlayer.getCurrentEra() > 1) ? 0 : 7, 33))
    2564: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses special BUILDINGFOCUS_EXPERIENCE 1", getName().GetCString());
    2565: return;
    2569: int iMaxUnitSpending = (bAggressiveAI ? 6 : 3) + iBuildUnitProb / 3;
    2571: if( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST4) )
    2575: else if( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST3) || kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_DOMINATION3) )
    2579: else if( kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CONQUEST1) )
    2584: if (bAlwaysPeace)
    2588: else if (kPlayer.AI_isDoStrategy(AI_STRATEGY_FINAL_WAR))
    2592: else
    2594: iMaxUnitSpending += bDefenseWar ? 4 : 0;
    2595: switch (pArea->getAreaAIType(getTeam()))
    2597: case AREAAI_OFFENSIVE:
    2599: break;
    2601: case AREAAI_DEFENSIVE:
    2603: break;
    2605: case AREAAI_MASSING:
    2607: break;
    2609: case AREAAI_ASSAULT:
    2611: break;
    2613: case AREAAI_ASSAULT_MASSING:
    2615: break;
    2617: case AREAAI_ASSAULT_ASSIST:
    2619: break;
    2621: case AREAAI_NEUTRAL:
    2622: break;
    2623: default:
    2631: if (iUnitCostPercentage < (iMaxUnitSpending + 10))
    2635: if (NULL != pWaterArea)
    2642: if( (pAssaultWaterArea != NULL) && !bBuildAssault )
    2644: if( (GET_TEAM(getTeam()).getAnyWarPlanCount(true) > 0) )
    2646: if( (pArea->getAreaAIType(getTeam()) != AREAAI_DEFENSIVE) )
    2649: if( !(plot()->isHasPathToEnemyCity(getTeam())) )
    2658: if( bBuildAssault )
    2660: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build assault", getName().GetCString());
    2663: if (NULL != pAssaultWaterArea)
    2667: else
    2673: if (eBestAssaultUnit != NO_UNIT)
    2686: if (NULL != pAssaultWaterArea)
    2690: else
    2701: int iTransports = iLocalTransports + (bPrimaryArea ? iTransportsAtSea : iTransportsAtSea/4);
    2704: if (NULL != pAssaultWaterArea)
    2712: if( iTransportViability > 95 )
    2718: if ((iEscorts < iDesiredEscorts))
    2720: if (AI_chooseUnit(UNITAI_ESCORT_SEA, (iEscorts < iDesiredEscorts/3) ? -1 : 50))
    2723: return;
    2729: if (eBestAttackSeaUnit != NO_UNIT)
    2732: if (GC.getUnitInfo(eBestAttackSeaUnit).getBombardRate() == 0)
    2740: if ((iAttackSea < ((1 + 2 * iTransports) / iDivisor)))
    2742: if (AI_chooseUnit(UNITAI_ATTACK_SEA, bFinancialTrouble ? 20 : 50))
    2745: return;
    2750: if (iUnitsToTransport > iTransportCapacity)
    2752: if ((iUnitCostPercentage < iMaxUnitSpending + 5) || (2*iUnitsToTransport > 3*iTransportCapacity))
    2754: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    2757: return;
    2763: if (iUnitCostPercentage < iMaxUnitSpending)
    2765: if (NULL != pAssaultWaterArea)
    2767: if (!bFinancialTrouble && iCarriers < (kPlayer.AI_totalUnitAIs(UNITAI_ASSAULT_SEA) / 4))
    2770: if (AI_chooseUnit(UNITAI_CARRIER_SEA, (iProductionRank <= ((kPlayer.getNumCities() / 3) + 1)) ? -1 : 30))
    2773: return;
    2782: iTrainInvaderChance += (bAggressiveAI ? 15 : 0);
    2783: iTrainInvaderChance /= (bAssaultAssist ? 2 : 1);
    2784: iTrainInvaderChance /= (bImportantCity ? 2 : 1);
    2785: iTrainInvaderChance /= (bGetBetterUnits ? 2 : 1);
    2790: if( (iUnitsToTransport > iTransportCapacity) && (iUnitsToTransport > (bAssaultAssist ? 2 : 4)*iBestSeaAssaultCapacity) )
    2795: else if( iUnitsToTransport < (iLocalTransports*iBestSeaAssaultCapacity) )
    2800: if( getPopulation() < 4 )
    2810: if( kPlayer.AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ) )
    2815: if (AI_chooseLeastRepresentedUnit(invaderTypes, iTrainInvaderChance))
    2817: if( !bImportantCity && (iUnitsToTransport >= (iLocalTransports*iBestSeaAssaultCapacity)) )
    2822: return;
    2825: if (iUnitCostPercentage < (iMaxUnitSpending))
    2829: if (!bFinancialTrouble && iMissileCarriers > 0 && !bImportantCity)
    2831: if( (iProductionRank <= ((kPlayer.getNumCities() / 2) + 1)) )
    2835: if (eBestMissileCarrierUnit != NO_UNIT)
    2841: if ((kPlayer.AI_totalUnitAIs(UNITAI_MISSILE_AIR) < iMissileCarrierAirNeeded) || (bPrimaryArea && (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_MISSILE_CARRIER_SEA) * GC.getUnitInfo(eBestMissileCarrierUnit).getCargoSpace() < kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_MISSILE_AIR))))
    2845: if (AI_chooseUnit(UNITAI_MISSILE_AIR, (kPlayer.AI_totalUnitAIs(UNITAI_MISSILE_AIR) < iMissileCarrierAirNeeded/2) ? 50 : 20))
    2847: return;
    2864: if (iUnitCostPercentage < (iMaxUnitSpending + 4) && (!bImportantCity || bDefenseWar) )
    2866: if( bLandWar || bAssault || (iFreeAirExperience > 0) || (GC.getGame().getSorenRandNum(3, "AI train air") == 0) )
    2870: if ((iBestAirValue + iBestMissileValue) > 0)
    2873: if (NO_UNIT != eBestAttackAircraft)
    2877: if ((iBestDefenseValue > 0) && (iBestAirValue > iBestDefenseValue))
    2883: if (iBestMissileValue > 0)
    2890: if (bAirBlitz)
    2895: else if (bLandBlitz)
    2901: airUnitTypes.push_back(std::make_pair(UNITAI_ATTACK_AIR, bAirBlitz ? 125 : 80));
    2902: airUnitTypes.push_back(std::make_pair(UNITAI_DEFENSE_AIR, bLandBlitz ? 100 : 100));
    2903: if (iBestMissileValue > 0)
    2905: airUnitTypes.push_back(std::make_pair(UNITAI_MISSILE_AIR, bAssault ? 60 : 40));
    2910: if (iAircraftHave * 2 < iAircraftNeed)
    2912: if (AI_chooseLeastRepresentedUnit(airUnitTypes))
    2914: return;
    2920: if( 3*iFightersHave < iAircraftNeed )
    2922: if (AI_chooseUnit(UNITAI_DEFENSE_AIR))
    2924: return;
    2932: if ( (bLandWar || bAssault) && iUnitCostPercentage < (iMaxUnitSpending))
    2934: if (iCarriers > 0 && !bImportantCity)
    2938: if (eBestCarrierUnit != NO_UNIT)
    2945: if (kPlayer.AI_totalUnitAIs(UNITAI_CARRIER_AIR) < iCarrierAirNeeded)
    2947: if (AI_chooseUnit(UNITAI_CARRIER_AIR, (iFreeAirExperience > 0) ? -1 : 35))
    2949: return;
    2956: if (!bAlwaysPeace && !(bLandWar || bAssault) && (kPlayer.AI_isDoStrategy(AI_STRATEGY_OWABWNW) || (GC.getGame().getSorenRandNum(12, "AI consider Nuke") == 0)))
    2958: if( !bFinancialTrouble )
    2962: if ((iTotalNukes < iNukesWanted) && (GC.getGame().getSorenRandNum(100, "AI train nuke MWAHAHAH") < (90 - (80 * iTotalNukes) / iNukesWanted)))
    2964: if ((pWaterArea != NULL))
    2966: if (AI_chooseUnit(UNITAI_MISSILE_CARRIER_SEA, 50))
    2968: return;
    2972: if (AI_chooseUnit(UNITAI_ICBM))
    2974: return;
    2981: if (!bAssault && (!bImportantCity || bDefenseWar) && (iUnitCostPercentage < iMaxUnitSpending))
    2983: if (!bFinancialTrouble && (bLandWar || (kPlayer.AI_isDoStrategy(AI_STRATEGY_DAGGER) && !bGetBetterUnits)))
    2987: if (bAggressiveAI)
    2992: if( bGetBetterUnits )
    2996: else if ((pArea->getAreaAIType(getTeam()) == AREAAI_MASSING) || (pArea->getAreaAIType(getTeam()) == AREAAI_ASSAULT_MASSING))
    2998: iTrainInvaderChance = (100 - ((100 - iTrainInvaderChance) / (bCrushStrategy ? 6 : 3)));
    3001: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, bDefenseWar ? 10 : 30))
    3003: return;
    3010: invaderTypes.push_back(std::make_pair(UNITAI_PARADROP, (kPlayer.AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ) ? 30 : 20) / (bAssault ? 2 : 1)));
    3011: if (isAICunning(16))
    3015: if (!bAssault)
    3017: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_PILLAGE) <= ((iNumCitiesInArea + 1) / 2))
    3023: if (AI_chooseLeastRepresentedUnit(invaderTypes, iTrainInvaderChance))
    3025: return;
    3030: if ((pWaterArea != NULL) && !bDefenseWar && !bAssault)
    3032: if( !bFinancialTrouble )
    3035: if( kPlayer.AI_totalUnitAIs(UNITAI_ASSAULT_SEA) < (kPlayer.getNumCities() - iNumCapitalAreaCities)/3 )
    3037: if (AI_chooseUnit(UNITAI_ASSAULT_SEA))
    3039: return;
    3043: if (kPlayer.AI_calculateUnitAIViability(UNITAI_SETTLER_SEA, DOMAIN_SEA) < 61)
    3046: if( kPlayer.AI_totalUnitAIs(UNITAI_SETTLER_SEA) > kPlayer.AI_getNumAIUnits(UNITAI_RESERVE_SEA) )
    3048: if (AI_chooseUnit(UNITAI_RESERVE_SEA))
    3050: return;
    3058: if ((pWaterArea != NULL) && !bLandWar && !bAssault && !bFinancialTrouble)
    3065: if (kPlayer.isNoForeignTrade())
    3070: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_PIRATE_SEA) < iNeededPirates)
    3072: if (kPlayer.AI_calculateUnitAIViability(UNITAI_PIRATE_SEA, DOMAIN_SEA) > 49)
    3074: if (AI_chooseUnit(UNITAI_PIRATE_SEA, iWaterPercent / (1 + iPirateCount)))
    3076: return;
    3082: if (!bLandWar && !bFinancialTrouble)
    3084: if ((pWaterArea != NULL) && (iWaterPercent > 40))
    3086: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_SPY) > 0)
    3088: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SPY_SEA) == 0)
    3090: if (AI_chooseUnit(UNITAI_SPY_SEA))
    3092: return;
    3099: if (iBestSpreadUnitValue > ((iSpreadUnitThreshold * 40) / 100))
    3101: if (AI_chooseUnit(eBestSpreadUnit, UNITAI_MISSIONARY))
    3103: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose missionary 3", getName().GetCString());
    3104: return;
    3109: if (iTotalFloatingDefenders < iNeededFloatingDefenders && (!bFinancialTrouble || bLandWar))
    3111: if (AI_chooseLeastRepresentedUnit(floatingDefenderTypes, 50))
    3113: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose floating defender 2", getName().GetCString());
    3114: return;
    3120: iNeededSpies += isCapital() ? 1 : 0;
    3121: if (iNumSpies < iNeededSpies)
    3123: if (AI_chooseUnit(UNITAI_SPY, 5 + 50 / (1 + iNumSpies)))
    3125: return;
    3129: if (bLandWar && !bDanger)
    3131: if (iNumSettlers < iMaxSettlers)
    3133: if (!bFinancialTrouble)
    3135: if (iAreaBestFoundValue > iMinFoundValue)
    3137: if (AI_chooseUnit(UNITAI_SETTLE))
    3139: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses build settler 2", getName().GetCString());
    3140: return;
    3147: if ((iProductionRank <= ((kPlayer.getNumCities() > 8) ? 3 : 2)) && (getPopulation() > 3))
    3153: if (GC.getGameINLINE().getElapsedGameTurns() < (100 * GC.getGameSpeedInfo(GC.getGameINLINE().getGameSpeedType()).getConstructPercent() / 100) && iNumCitiesInArea > 1)
    3158: else if (iNumCitiesInArea >= 3)
    3163: else
    3169: if (bAggressiveAI)
    3177: if (iProductionRank == 1)
    3182: if (iWonderRoll < iWonderRand)
    3185: if (bLandWar)
    3190: if (AI_chooseBuilding(BUILDINGFOCUS_WORLDWONDER, iWonderMaxTurns))
    3192: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses oppurtunistic wonder build 3", getName().GetCString());
    3193: return;
    3198: if (iUnitCostPercentage < iMaxUnitSpending + 4 && !bFinancialTrouble)
    3200: if ((iAircraftHave * 2 >= iAircraftNeed) && (iAircraftHave < iAircraftNeed))
    3204: if( iFreeAirExperience > 0 || (iProductionRank <= (1 + kPlayer.getNumCities()/2)) )
    3209: if (AI_chooseLeastRepresentedUnit(airUnitTypes, iOdds))
    3211: return;
    3216: if (!bLandWar)
    3218: if ((iCulturePressure > 90) || kPlayer.AI_isDoVictoryStrategy(AI_VICTORY_CULTURE2))
    3220: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 20))
    3222: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses cultural pressure/cultural victory 3", getName().GetCString());
    3223: return;
    3227: if (pWaterArea != NULL && bFinancialTrouble)
    3229: if (kPlayer.AI_totalAreaUnitAIs(pArea, UNITAI_MISSIONARY) > 0)
    3231: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_MISSIONARY_SEA) == 0)
    3233: if (AI_chooseUnit(UNITAI_MISSIONARY_SEA))
    3235: return;
    3243: if (getCommerceRateTimes100(COMMERCE_CULTURE) == 0)
    3245: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 30))
    3247: return;
    3251: if (!bAlwaysPeace )
    3253: if (!bDanger)
    3255: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, 3*getPopulation()))
    3257: return;
    3261: if (AI_chooseBuilding(BUILDINGFOCUS_DEFENSE, 20, 0, bDanger ? -1 : 3*getPopulation()))
    3263: return;
    3266: if (bDanger)
    3268: if (AI_chooseBuilding(BUILDINGFOCUS_EXPERIENCE, 20, 0, 2*getPopulation()))
    3270: return;
    3275: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 20, 4))
    3277: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_PRODUCTION 2", getName().GetCString());
    3278: return;
    3282: if (AI_chooseBuilding(iEconomyFlags, 15, 20))
    3284: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose iEconomyFlags 2", getName().GetCString());
    3285: return;
    3289: if (!bLandWar)
    3291: if (AI_chooseBuilding(iEconomyFlags, 40, 8))
    3293: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose iEconomyFlags 3", getName().GetCString());
    3294: return;
    3297: if (iCulturePressure > 50)
    3299: if (AI_chooseBuilding(BUILDINGFOCUS_CULTURE, 60))
    3301: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose cultural pressure 2", getName().GetCString());
    3302: return;
    3306: if (pWaterArea != NULL)
    3308: if (bPrimaryArea)
    3310: if (kPlayer.AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_EXPLORE_SEA) < std::min(1, kPlayer.AI_neededExplorers(pWaterArea)))
    3312: if (AI_chooseUnit(UNITAI_EXPLORE_SEA))
    3314: return;
    3320: if (getBaseYieldRate(YIELD_PRODUCTION) >= 8)
    3322: if (AI_chooseBuilding(BUILDINGFOCUS_PRODUCTION, 80))
    3324: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose BUILDINGFOCUS_PRODUCTION 3", getName().GetCString());
    3325: return;
    3330: if (plot()->plotCheck(PUF_isUnitAIType, UNITAI_CITY_COUNTER, -1, getOwnerINLINE()) == NULL)
    3332: if (AI_chooseUnit(UNITAI_CITY_COUNTER))
    3334: return;
    3339: if (!bLandWar && bFinancialTrouble)
    3341: if (AI_chooseBuilding(BUILDINGFOCUS_GOLD))
    3343: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose financial trouble gold", getName().GetCString());
    3344: return;
    3349: if (iUnitCostPercentage < iMaxUnitSpending + 5)
    3351: if ((bLandWar) || ((kPlayer.getNumCities() <= 3) && (GC.getGameINLINE().getElapsedGameTurns() < 60)) || (GC.getGameINLINE().getSorenRandNum(100, "AI Build Unit Production") < iBuildUnitProb) || (isHuman() && (getGameTurnFounded() == GC.getGameINLINE().getGameTurn())))
    3356: if (AI_chooseUnit())
    3358: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose unit by probability", getName().GetCString());
    3359: return;
    3370: if ((iProductionRank <= ((kPlayer.getNumCities() > 8) ? 3 : 2)) && (getPopulation() > 3))
    3373: if (AI_chooseProject())
    3375: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose project 2", getName().GetCString());
    3376: return;
    3381: if (AI_chooseBuilding())
    3383: if( gCityLogLevel >= 2 ) logBBAI(" City %S uses choose building by probability", getName().GetCString());
    3384: return;
    3387: if (!bChooseUnit && !bFinancialTrouble && kPlayer.AI_isDoStrategy(AI_STRATEGY_FINAL_WAR))
    3389: if (AI_chooseUnit())
    3391: return;
    3395: if (AI_chooseProcess())
    3397: return;
    3409: if (!bRestorePreviousOrder)
    3413: for (int iBuildingClass = 0; iBuildingClass < GC.getNumBuildingClassInfos(); ++iBuildingClass)
    3416: if (eBuilding == NO_BUILDING || !canConstruct(eBuilding) || isLimitedWonderClass((BuildingClassTypes)iBuildingClass))
    3419: continue;
    3425: if (iScore > iBestRescueScore)
    3431: if (eRescueBuilding != NO_BUILDING)
    3434: if (gCityLogLevel >= 1) logBBAI(" City %S rescues empty production with valued building %S", getName().GetCString(), GC.getBuildingInfo(eRescueBuilding).getDescription());
    3436: return;
    3442: for (int iUnitClass = 0; iUnitClass < GC.getNumUnitClassInfos(); ++iUnitClass)
    3445: if (eUnit == NO_UNIT || !canTrain(eUnit) || GC.getUnitInfo(eUnit).getCombat() <= 0)
    3447: continue;
    3450: if (eUnitAI == NO_UNITAI)
    3452: continue;
    3459: if (iScore > iBestRescueScore)
    3466: if (eRescueUnit != NO_UNIT)
    3469: if (gCityLogLevel >= 1) logBBAI(" City %S rescues empty production with valued combat unit %S", getName().GetCString(), GC.getUnitInfo(eRescueUnit).getDescription());
    3471: return;
    3480: if (bRestorePreviousOrder)
    3484: return;
    3492: if (gCityLogLevel >= 1) logBBAI(" City %S found no legal production; retry remains dirty", getName().GetCString());
    calls: CvCityAI::AI_isDanger(); CvCity::getOwnerINLINE() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isAnarchy() const; CvCityAI::AI_setChooseProductionDirty(bool); CvCity::isProduction() const; CvCity::getProduction() const; CvCity::getProductionUnitAI() const; CvPlayerAI::AI_isFinancialTrouble() const; CvCity::isFoodProduction() const; CvArea::getAreaAIType(TeamTypes) const; CvCity::area() const; CvCity::getTeam() const; CvCity::getProductionTurnsLeft() const; CvCity::getProductionUnit() const; CvCity::plot() const; CvPlot::getNumDefenders(PlayerTypes) const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getCombat() const; CvCity::getProductionBuilding() const; isLimitedWonderClass(BuildingClassTypes); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getBuildingClassType() const; CvCity::getOrderData(int) const; CvCity::canContinueProduction(OrderData); CvCity::clearOrderQueue(); operator new(unsigned int); CyCity::CyCity(CvCity*); CyArgsList::CyArgsList(); CvDLLPythonIFaceBase::makePythonObject<class CyCity>(CyCity*); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getDLLIFace(); CyArgsList::add(void*); CvDLLPythonIFaceBase::callFunction(…); CyArgsList::makeFunctionArgs(); operator delete(void*); CvCity::isHuman() const; CvCity::isProductionAutomated() const; CvCityAI::AI_buildGovernorChooseProduction(); CvCity::pushOrder(OrderTypes, int, int, bool, bool, bool, bool); CvCity::waterArea(bool) const; CvTeamAI::AI_isWaterAreaRelevant(CvArea*); CvTeamAI::getTeam(TeamTypes); CvPlayerAI::AI_getWaterDanger(CvPlot*, int, bool) const; CvTeam::hasMetHuman() const; CvPlayerAI::AI_isPrimaryArea(CvArea*) const; CvCityAI::AI_calculateCulturePressure(bool); CvArea::getCitiesPerPlayer(PlayerTypes) const; CvCity::findCommerceRateRank(CommerceTypes) const; CvGame::culturalVictoryNumCultureCities(); CvGlobals::getGameINLINE(); CvTeamAI::AI_getWarSuccessCapitulationRatio() const; CvTeamAI::AI_getEnemyPowerPercent(bool) const; CvTeam::isAVassal() const; CvTeam::isMasterPlanningLandWar(CvArea*); CvTeam::isMasterPlanningSeaWar(CvArea*); CvPlayerAI::AI_isDoStrategy(int) const; CvGame::isOption(GameOptionTypes) const; CvPlayer::calculateUnitCost() const; CvPlayer::calculatePreInflatedCosts() const; CvCityAI::AI_calculateWaterWorldPercent(); CvCityAI::AI_buildUnitProb(); CvPlayerAI::AI_getAgenda() const; CvPlayerAI::AI_getAgendaBudget(AIAgendaBudgetTypes) const; range(int, int, int); CvPlayer::getNumCities() const; CvGlobals::getNumTerrainInfos(); CvGlobals::getTerrainInfo(TerrainTypes); CvTerrainInfo::isWater() const; CvTeam::isTerrainTrade(TerrainTypes) const; CvTeam::getAtWarCount(bool, bool) const; CvPlayer::getCurrentEra() const; CvPlayer::countNumCoastalCities() const; CvTeam::isTechTrading() const; CvPlayerAI::AI_totalAreaUnitAIs(CvArea*, UnitAITypes) const; CvPlayerAI::AI_neededWorkers(CvArea*) const; CvCityAI::AI_neededSeaWorkers(); CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const; CvCityAI::AI_calculateTargetCulturePerTurn(); CvCity::getArea() const; CvPlayerAI::AI_getNumAreaCitySites(int, int&, CvPlot const*) const; CvGlobals::getMap(); CvMap::findBiggestArea(bool); CvArea::getID() const; CvPlayerAI::AI_getNumAdjacentAreaCitySites(int, int, int&, CvPlot const*) const; CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvPlayer::getCapitalCity() const; CvPlayer::calculateGoldRate() const; isAIEconomy(int); CvCityAI::AI_isEmphasizeGreatPeople(); CvPlayerAI::AI_isDoVictoryStrategy(int) const; CvGame::getSorenRandNum(int, char const*); CvCity::getDomainFreeExperience(DomainTypes) const; CvCity::getSpecialistFreeExperience() const; CvCityAI::AI_assignWorkingPlots(); CvCity::findYieldRateRank(YieldTypes) const; logBBAI(char*, ...); CvCity::getName(unsigned int) const; CvCity::getPopulation() const; CvWString::~CvWString(); CvWString::GetCString() const; CvCity::isBarbarian() const; CvCityAI::AI_isDefended(int); PUF_isUnitAIType(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvCityAI::AI_chooseDefender(); CvCityAI::AI_chooseUnit(UnitAITypes, int); CvCityAI::AI_getWorkersHave(); CvCityAI::AI_getWorkersNeeded(); CvCity::getGameTurnAcquired() const; CvGame::getGameTurn(); CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getTrainPercent() const; CvArea::getNumCities() const; CvCityAI::AI_chooseBuilding(int, int, int, int); CvCityAI::AI_chooseLeastRepresentedUnit(std::vector<std::pair<UnitAITypes, int>, std::allocator<std::pair<UnitAITypes, int>>>&, int); CvCity::getCultureLevel() const; CvCityAI::AI_chooseProcess(CommerceTypes); CvPlayer::isRebel() const; CvCity::isOccupation() const; CvCityAI::AI_minDefenders(); CvPlayerAI::AI_getTotalFloatingDefendersNeeded(CvArea*) const; CvPlayerAI::AI_getTotalFloatingDefenders(CvArea*) const; CvCity::getYieldRate(YieldTypes) const; CvPlayerAI::AI_bestCityUnitAIValue(UnitAITypes, CvCity*, UnitTypes*) const; CvPlayerAI::AI_getNumAIUnits(UnitAITypes) const; CvGame::getBestLandUnitCombat() const; CvGlobals::getGame(); CvUnitInfo::getAirCombat() const; CvUnitInfo::getCargoSpace() const; CvCity::getCommerceRate(CommerceTypes) const; CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; isAICunning(int); CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; plotXY(int, int, int, int); CvPlot::isVisible(TeamTypes, bool) const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getTeam() const; CvUnit::isBarbarian() const; CvUnit::isInvisible(TeamTypes, bool, bool) const; CvTeam::isAtWar(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; CvPlayerAI::AI_getAttitude(PlayerTypes, bool) const; CvUnit::getOwnerINLINE() const; CvUnit::getDomainType() const; CvUnit::canAttack() const; CvUnit::currCombatStr(CvPlot const*, CvUnit const*, CombatDetails*) const; CvPlayerAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool) const; AIDecisionPolicy::developBeforeReinforcing(int, int); CvCityAI::AI_totalBestBuildValue(CvArea*); CvPlayer::isStrike() const; PUF_canDefend(CvUnit const*, int, int); PUF_isDomainType(CvUnit const*, int, int); CvPlayerAI::AI_countSeaOnlySettlementSites(CvPlot const*) const; CvCity::isCapital() const; CvGame::getElapsedGameTurns() const; CvCityAI::AI_countNumImprovableBonuses(bool, TechTypes, bool, bool); CvPlayer::getCurrentResearch() const; CvCity::goodHealth() const; CvCity::badHealth(bool, int) const; CvTeam::isCapitulated() const; CvCityAI::AI_neededDefenders(); AIHierarchyPolicy::transportCapacityDivisor(int); CvPlayerAI::AI_getNavalPriority() const; CvPlayer::countNumCoastalCitiesByArea(CvArea*) const; CvPlayerAI::AI_getNumTrainAIUnits(UnitAITypes) const; CvPlayerAI::AI_countNumAreaHostileUnits(CvArea*, bool, bool, bool, bool) const; CvGame::getStartEra() const; CvGlobals::getNumEraInfos(); AIDecisionPolicy::scaledTurns(int, int); CvPlayerAI::AI_getMinFoundValue() const; CvCityAI::AI_countNumBonuses(BonusTypes, bool, bool, int, bool, bool); CvCity::hasActiveWorldWonder() const; CvCity::getPersonalityType() const; CvGlobals::getLeaderHeadInfo(LeaderHeadTypes); CvLeaderHeadInfo::getWonderConstructRand() const; CvArea::getPopulationPerPlayer(PlayerTypes) const; CvCityAI::AI_bestSpreadUnit(bool, bool, int, UnitTypes*, int*); CvCityAI::AI_chooseUnit(UnitTypes, UnitAITypes); CvCityAI::AI_trainInquisitor(); CvCityAI::AI_chooseProject(); CvPlayer::getNumMilitaryUnits() const; CvCity::unhappyLevel(int) const; CvCity::happyLevel() const; CvCity::foodDifference(bool) const; CvCity::getEspionageHappinessCounter() const; CvPlayerAI::AI_neededExplorers(CvArea*) const; CvTeam::getAnyWarPlanCount(bool) const; CvPlot::isHasPathToEnemyCity(TeamTypes, bool); CvPlayerAI::AI_calculateUnitAIViability(UnitAITypes, DomainTypes) const; CvUnitInfo::getBombardRate() const; CvGame::getNumCities() const; CvArea::getNumTiles() const; CvPlayer::isNoForeignTrade() const; CvGameSpeedInfo::getConstructPercent() const; CvCity::getCommerceRateTimes100(CommerceTypes) const; CvCity::getBaseYieldRate(YieldTypes) const; CvPlot::plotCheck(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvCity::getGameTurnFounded() const; CvGlobals::getNumBuildingClassInfos(); CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationBuildings(int) const; CvCity::canConstruct(BuildingTypes, bool, bool, bool) const; CvCityAI::AI_buildingValueThreshold(BuildingTypes, int, int); CvCity::getProductionTurnsLeft(BuildingTypes, int) const; CvInfoBase::getDescription(unsigned int) const; CvGlobals::getNumUnitClassInfos(); CvCivilizationInfo::getCivilizationUnits(int) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvUnitInfo::getDefaultUnitAIType() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvCity::getProductionTurnsLeft(UnitTypes, int) const

## CvGameTextMgr::setPlotHelp(CvWStringBuffer&, CvPlot*) [3026] CvGameTextMgr.cpp:4095-5598 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    4116: if (bCtrl && (gDLL->getChtLvl() > 0))
    4118: if (bShift && pPlot->headUnitNode() != NULL)
    4120: return;
    4123: if (pPlot->getOwnerINLINE() != NO_PLAYER)
    4126: if (iPlotDanger > 0)
    4133: if (pPlotCity != NULL)
    4168: for (int iI = 0; iI < MAX_PLAYERS; ++iI)
    4172: if ((eLoopPlayer != ePlayer) && kLoopPlayer.isAlive())
    4202: if( pPlotCity->isCapital() )
    4204: if( true )
    4209: if( GET_TEAM(kPlayer.getTeam()).isHasMet(kLoopPlayer.getTeam()) || iPlayerCloseness != 0 )
    4211: if (bFirst)
    4220: if (kPlayer.getTeam() != kLoopPlayer.getTeam())
    4223: if( GET_TEAM(kPlayer.getTeam()).isHasMet(kLoopPlayer.getTeam()) && GET_TEAM(kPlayer.getTeam()).AI_getAttitude(kLoopPlayer.getTeam()) != ATTITUDE_FRIENDLY )
    4227: if( GET_TEAM(kPlayer.getTeam()).isAtWar(kLoopPlayer.getTeam()) )
    4231: else if( GET_TEAM(kPlayer.getTeam()).AI_getWarPlan(kLoopPlayer.getTeam()) != NO_WARPLAN )
    4235: else if( !GET_TEAM(kPlayer.getTeam()).canDeclareWar(kLoopPlayer.getTeam()) )
    4239: else
    4244: if( iStartWarVal > 1200 )
    4248: else if( iStartWarVal > 600 )
    4252: else
    4264: else
    4271: else
    4275: if (iCloseness != 0)
    4277: if (bFirst)
    4286: if (kPlayer.getTeam() != kLoopPlayer.getTeam())
    4290: else
    4313: int iNumOtherCitySites = (pPlot->waterArea() == NULL) ? 0 : kPlayer.AI_getNumAdjacentAreaCitySites(pPlot->waterArea()->getID(), pPlot->getArea(), iOtherSiteBestValue);
    4320: else if (pPlot->getOwner() != NO_PLAYER)
    4333: if( bShift && !bAlt)
    4343: for (int iI = 0; iI < GC.getNumBonusClassInfos(); iI++)
    4350: for (int iI = 0; iI < GC.getNumBonusInfos(); iI++)
    4354: if (eRevealTech != NO_TECH)
    4356: if ((GET_TEAM(pPlot->getTeam()).isHasTech(eRevealTech)))
    4360: else
    4365: if (GET_PLAYER(pPlot->getOwner()).getNumAvailableBonuses((BonusTypes)iI) > 0)
    4369: else if (GET_PLAYER(pPlot->getOwner()).countOwnedBonuses((BonusTypes)iI) > 0)
    4378: for (int iI = 0; iI < GC.getNumTechInfos(); iI++)
    4382: if( iPathLength <= 3 && !GET_TEAM(pPlot->getTeam()).isHasTech((TechTypes)iI) )
    4390: else if( bAlt && !bShift )
    4392: if( pPlot->isHasPathToEnemyCity(pPlot->getTeam()) )
    4396: else
    4400: for (int iI = 0; iI < MAX_PLAYERS; ++iI)
    4402: if( GET_PLAYER((PlayerTypes)iI).isAlive() )
    4404: if( pPlot->isHasPathToPlayerCity(pPlot->getTeam(),(PlayerTypes)iI) )
    4408: else
    4413: if( GET_TEAM(pPlot->getTeam()).isAtWar(GET_PLAYER((PlayerTypes)iI).getTeam()) )
    4422: else if( bShift && bAlt )
    4424: for (int iI = 0; iI < GC.getNumCivicInfos(); iI++)
    4429: else if( pPlot->headUnitNode() == NULL )
    4433: if( pPlot->getFeatureType() != NO_FEATURE )
    4440: else
    4450: if( pCloseCity != NULL )
    4452: for( uint iI = 0; iI < vecUnitAIs.size(); iI++ )
    4457: for( int iJ = 0; iJ < GC.getNumUnitClassInfos(); iJ++ )
    4460: if( eUnit != NO_UNIT && pCloseCity->canTrain(eUnit) )
    4463: if( iValue > 0 )
    4476: return;
    4478: else if (bShift && !bAlt && (gDLL->getChtLvl() > 0))
    4483: for (iI = 0; iI < GC.getNumBonusInfos(); ++iI)
    4485: if (pPlot->isPlotGroupConnectedBonus(GC.getGameINLINE().getActivePlayer(), ((BonusTypes)iI)))
    4493: if (pPlot->getPlotGroup(GC.getGameINLINE().getActivePlayer()) != NULL)
    4497: else
    4518: if(pPlot->getRiverNSDirection() == CARDINALDIRECTION_NORTH)
    4522: else if(pPlot->getRiverNSDirection() == CARDINALDIRECTION_SOUTH)
    4530: if(pPlot->getRiverWEDirection() == CARDINALDIRECTION_WEST)
    4534: else if(pPlot->getRiverWEDirection() == CARDINALDIRECTION_EAST)
    4541: if(pPlot->getRouteType() != NO_ROUTE)
    4547: if(pPlot->getRouteSymbol() != NULL)
    4553: for (iI = 0; iI < MAX_PLAYERS; ++iI)
    4555: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    4557: if (pPlot->getCulture((PlayerTypes)iI) > 0)
    4574: if (NULL != pWorkingCity)
    4599: if (NO_BUILD != eBestBuild)
    4602: if( GC.getBuildInfo(eBestBuild).getImprovement() != NO_IMPROVEMENT && eImprovement != NO_IMPROVEMENT && eImprovement != GC.getBuildInfo(eBestBuild).getImprovement() )
    4606: else
    4617: for (iI = 0; iI < GC.getNumImprovementInfos(); iI++)
    4619: if( pPlot->canHaveImprovement((ImprovementTypes)iI, pWorkingCity->getTeam()) )
    4632: for (iI = 0; iI < GC.getNumImprovementInfos(); iI++)
    4635: if( iOtherBuildValue > 0 )
    4660: if (pPlot->getPlotCity() != NULL)
    4666: for (iI = 0; iI < GC.getNumUnitClassInfos(); ++iI)
    4668: if (kPlayer.AI_getUnitClassWeight((UnitClassTypes)iI) != 0)
    4674: for (iI = 0; iI < GC.getNumUnitCombatInfos(); ++iI)
    4676: if (kPlayer.AI_getUnitCombatWeight((UnitCombatTypes)iI) != 0)
    4683: else if (!bShift && bAlt && (gDLL->getChtLvl() > 0))
    4685: if (pPlot->isOwned())
    4689: for (int iI = 0; iI < GC.getNumReligionInfos(); ++iI)
    4692: if (iNeededMissionaries > 0)
    4701: if (iEnemyOffense > 0)
    4708: if (pCity != NULL)
    4749: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_DAGGER))
    4754: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_CRUSH))
    4759: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_ALERT1))
    4764: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_ALERT2))
    4769: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_TURTLE))
    4774: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_LAST_STAND))
    4779: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_FINAL_WAR))
    4784: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_GET_BETTER_UNITS))
    4789: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_FASTMOVERS))
    4794: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_LAND_BLITZ))
    4799: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_AIR_BLITZ))
    4804: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_OWABWNW))
    4809: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_PRODUCTION))
    4814: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_MISSIONARY))
    4819: if (GET_PLAYER(pPlot->getOwner()).AI_isDoStrategy(AI_STRATEGY_BIG_ESPIONAGE))
    4826: if (pPlot->area()->getAreaAIType(pPlot->getTeam()) == AREAAI_OFFENSIVE)
    4830: else if (pPlot->area()->getAreaAIType(pPlot->getTeam()) == AREAAI_DEFENSIVE)
    4834: else if (pPlot->area()->getAreaAIType(pPlot->getTeam()) == AREAAI_MASSING)
    4838: else if (pPlot->area()->getAreaAIType(pPlot->getTeam()) == AREAAI_ASSAULT)
    4842: else if (pPlot->area()->getAreaAIType(pPlot->getTeam()) == AREAAI_ASSAULT_MASSING)
    4846: else if (pPlot->area()->getAreaAIType(pPlot->getTeam()) == AREAAI_NEUTRAL)
    4854: for (int iK = 0; iK < MAX_TEAMS; ++iK)
    4858: if( GET_TEAM(eTeam).isAlive() || GET_TEAM(eTeam).isBarbarian() )
    4860: if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_ATTACKED )
    4864: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_ATTACKED_RECENT )
    4868: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_PREPARING_LIMITED )
    4872: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_PREPARING_TOTAL )
    4876: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_LIMITED )
    4880: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_TOTAL )
    4884: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == WARPLAN_DOGPILE )
    4888: else if( GET_TEAM(pPlot->getTeam()).AI_getWarPlan(eTeam) == NO_WARPLAN )
    4890: if( GET_TEAM(pPlot->getTeam()).isAtWar(eTeam) )
    4897: if( GET_TEAM(pPlot->getTeam()).isMinorCiv() || GET_TEAM(pPlot->getTeam()).isBarbarian() )
    4899: if( pPlot->getTeam() != eTeam && !GET_TEAM(pPlot->getTeam()).isAtWar(eTeam) )
    4907: if( pTargetCity )
    4911: else
    4921: for (iI = 0; iI < MAX_PLAYERS; ++iI)
    4926: if (kPlayer.isAlive())
    4935: if ((iActualFoundValue > 0 || iCalcFoundValue > 0 || iStartingFoundValue > 0) || ((pPlot->getOwner() == iI) && (iBestAreaFoundValue > 0)))
    4938: if (bFirst)
    4948: szString.append(CvWString::format(SETCOLR, TEXT_COLOR(bIsRevealed ? (((iActualFoundValue > 0) && (iActualFoundValue == iBestAreaFoundValue)) ? "COLOR_UNIT_TEXT" : "COLOR_ALT_HIGHLIGHT_TEXT") : "COLOR_HIGHLIGHT_TEXT")));
    4950: if (!bIsRevealed)
    4957: if (!bIsRevealed)
    4964: if (iCalcFoundValue > 0 || iStartingFoundValue > 0)
    4971: if (iDeadlockCount > 0)
    4977: if (kPlayer.AI_isPlotCitySite(pPlot))
    4983: if ((iBestAreaFoundValue > 0) || (iNumAreaCitySites > 0))
    4994: else if (bShift && bAlt && (gDLL->getChtLvl() > 0))
    4997: if (pCity != NULL)
    5006: if (pPlot->getPlotCity() != NULL)
    5010: if (bAvoidGrowth || bIgnoreGrowth)
    5015: if (bAvoidGrowth)
    5019: if (bIgnoreGrowth)
    5023: if (bIgnoreGrowth)
    5071: for (int iI = 0; iI < GC.getNumSpecialistInfos(); ++iI)
    5079: if (iMaxThisSpecialist > 0 || bIsDefaultSpecialist)
    5082: if (pCity->getForceSpecialistCount((SpecialistTypes) iI) > 0)
    5084: else if (bUsingSpecialist)
    5086: else
    5123: for (int iI = 0; iI < NUM_COMMERCE_TYPES; ++iI)
    5136: for (int iI = 0; iI < NUM_COMMERCE_TYPES; ++iI)
    5146: if (GET_PLAYER(pCity->getOwnerINLINE()).AI_isFinancialTrouble())
    5153: else
    5157: if (bWorkingPlot)
    5159: else
    5173: if (GC.getGameINLINE().isDebugMode())
    5177: else
    5181: if (eBonus != NO_BONUS)
    5185: for (int iPlayerIndex = 0; iPlayerIndex < MAX_PLAYERS; iPlayerIndex++)
    5188: if (kLoopPlayer.isAlive())
    5199: if( eNonObsBonus != NO_BONUS )
    5203: else
    5214: else
    5218: if (eRevealOwner != NO_PLAYER)
    5220: if (pPlot->isActiveVisible(true))
    5226: for (int iPlayer = 0; iPlayer < MAX_PLAYERS; ++iPlayer)
    5228: if (iPlayer != eRevealOwner)
    5231: if (kPlayer.isAlive() && pPlot->getCulture((PlayerTypes)iPlayer) > 0)
    5241: else
    5249: iDefenseModifier = pPlot->defenseModifier((eRevealOwner != NO_PLAYER ? GET_PLAYER(eRevealOwner).getTeam() : NO_TEAM), true, true);
    5251: if (iDefenseModifier != 0)
    5257: if (pPlot->getTerrainType() != NO_TERRAIN)
    5259: if (pPlot->isPeak())
    5263: else
    5265: if (pPlot->isWater())
    5271: if (pPlot->isHills())
    5276: if (pPlot->getFeatureType() != NO_FEATURE)
    5284: if (pPlot->isWater())
    5291: if (pPlot->hasYield())
    5293: for (iI = 0; iI < NUM_YIELD_TYPES; ++iI)
    5297: if (iYield != 0)
    5305: if (pPlot->isFreshWater())
    5311: if (pPlot->isLake())
    5317: if (pPlot->isImpassable())
    5323: if (GC.getGameINLINE().isDebugMode())
    5327: else
    5332: if (eBonus != NO_BONUS)
    5338: if (GC.getBonusInfo(eBonus).getHealth() != 0)
    5340: szTempBuffer.Format(L", +%d%c", abs(GC.getBonusInfo(eBonus).getHealth()), ((GC.getBonusInfo(eBonus).getHealth() > 0) ? gDLL->getSymbolID(HEALTHY_CHAR): gDLL->getSymbolID(UNHEALTHY_CHAR)));
    5344: if (GC.getBonusInfo(eBonus).getHappiness() != 0)
    5346: szTempBuffer.Format(L", +%d%c", abs(GC.getBonusInfo(eBonus).getHappiness()), ((GC.getBonusInfo(eBonus).getHappiness() > 0) ? gDLL->getSymbolID(HAPPY_CHAR): gDLL->getSymbolID(UNHAPPY_CHAR)));
    5350: if ((pPlot->getImprovementType() == NO_IMPROVEMENT) || !(GC.getImprovementInfo(pPlot->getImprovementType()).isImprovementBonusTrade(eBonus)))
    5352: if (!(GET_TEAM(GC.getGameINLINE().getActiveTeam()).isHasTech((TechTypes)GC.getBonusInfo(eBonus).getTechCityTrade())))
    5357: if (!pPlot->isCity())
    5359: for (iI = 0; iI < GC.getNumBuildInfos(); ++iI)
    5361: if (GC.getBuildInfo((BuildTypes) iI).getImprovement() != NO_IMPROVEMENT)
    5364: if (kImprovementInfo.isImprovementBonusTrade(eBonus))
    5366: if (pPlot->canHaveImprovement(((ImprovementTypes)(GC.getBuildInfo((BuildTypes) iI).getImprovement())), GC.getGameINLINE().getActiveTeam(), true))
    5368: if (GET_TEAM(GC.getGameINLINE().getActiveTeam()).isHasTech((TechTypes)GC.getBuildInfo((BuildTypes) iI).getTechPrereq()))
    5372: else if (GC.getBonusInfo(eBonus).getTechCityTrade() != GC.getBuildInfo((BuildTypes) iI).getTechPrereq())
    5379: for (int k = 0; k < NUM_YIELD_TYPES; k++)
    5382: if (iYieldChange != 0)
    5384: if (iYieldChange > 0)
    5388: else
    5397: if (!bFirst)
    5402: break;
    5409: else if (!(pPlot->isBonusNetwork(GC.getGameINLINE().getActiveTeam())))
    5414: if (!CvWString(GC.getBonusInfo(eBonus).getHelp()).empty())
    5423: if (eImprovement != NO_IMPROVEMENT)
    5430: for (iI = 0; iI < NUM_YIELD_TYPES; ++iI)
    5432: if (GC.getImprovementInfo(eImprovement).getIrrigatedYieldChange(iI) != 0)
    5435: break;
    5439: if (bFound)
    5441: if (pPlot->isIrrigationAvailable())
    5445: else
    5451: if (GC.getImprovementInfo(eImprovement).getImprovementUpgrade() != NO_IMPROVEMENT)
    5453: if ((pPlot->getUpgradeProgress() > 0) || pPlot->isBeingWorked())
    5459: else
    5466: if (pPlot->getRevealedRouteType(GC.getGameINLINE().getActiveTeam(), true) != NO_ROUTE)
    5473: if (GET_TEAM(GC.getGameINLINE().getActiveTeam()).isMapCentering() && getBugOptionBOOL("MiscHover__LatLongCoords", true, "BUG_PLOT_HOVER_LAT_LONG"))
    5478: if (iLong < 0)
    5487: if (bWest)
    5491: else
    5499: if (iLat < 0)
    5508: if (bSouth)
    5512: else
    5520: if (pPlot->hasAnyBuildProgress() && getBugOptionBOOL("MiscHover__PartialBuilds", true, "BUG_PLOT_HOVER_PARTIAL_BUILDS"))
    5524: for (int iI = 0; iI < GC.getNumBuildInfos(); iI++)
    5526: if (pPlot->getBuildProgress((BuildTypes)iI) > 0 && pPlot->canBuild((BuildTypes)iI, ePlayer))
    5530: if (iTurns > 0 && iTurns < MAX_INT)
    5551: if( GC.getGameINLINE().isDebugMode() )
    5554: for (int iK = 0; iK < MAX_TEAMS; ++iK)
    5557: if( pPlot->getBlockadedCount(eTeam) > 0 && GET_TEAM(eTeam).isAlive() )
    5559: if( bFirst )
    5573: else if (pPlot->getBlockadedCount(GC.getGameINLINE().getActiveTeam()) > 0)
    5586: if (pPlot->getFeatureType() != NO_FEATURE)
    5590: if (iDamage > 0)
    calls: CvWString::CvWString(); CvDLLUtilityIFaceBase::shiftKey(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvDLLUtilityIFaceBase::altKey(…); CvDLLUtilityIFaceBase::ctrlKey(…); CvDLLUtilityIFaceBase::getChtLvl(…); CvPlot::headUnitNode() const; CvWString::~CvWString(); CvPlot::getOwnerINLINE() const; CvPlayerAI::AI_getPlotDanger(CvPlot*, int, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvWStringBuffer::append(CvWString const&); CvWString::format(unsigned short const*, ...); CvPlot::getPlotCity() const; CvCity::getRevolutionIndex() const; CvCity::getRevIndexAverage() const; CvCity::getLocalRevIndex() const; CvCity::getReinforcementCounter() const; CvCity::getRevIndexPercentAnger(int) const; CvCity::getRevRequestPercentAnger(int) const; CvCity::getRevSuccessHappiness() const; PUF_canDefendGroupHead(CvUnit const*, int, int); PUF_isCityAIType(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; PUF_isUnitAIType(CvUnit const*, int, int); CvCity::AI_neededDefenders(…); CvCity::area() const; CvPlayerAI::AI_getTotalFloatingDefendersNeeded(CvArea*) const; CvPlayerAI::AI_getTotalFloatingDefenders(CvArea*) const; CvCity::plot() const; CvCity::AI_neededAirDefenders(…); CvCity::getOwnerINLINE() const; PUF_canAirDefend(CvUnit const*, int, int); PUF_isDomainType(CvUnit const*, int, int); CvCity::AI_cityThreat(…); CvPlayerAI::AI_getTotalAreaCityThreat(CvArea*) const; CvPlayer::isAlive() const; CvCity::isCapital() const; CvCity::AI_playerCloseness(…); CvPlayerAI::AI_playerCloseness(PlayerTypes, int) const; CvPlayer::getTeam() const; CvTeam::isHasMet(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvTeam::getAtWarCount(bool, bool) const; CvPlayer::getName(unsigned int) const; CvTeamAI::AI_teamCloseness(TeamTypes, int) const; CvTeamAI::AI_getAttitude(TeamTypes, bool) const; CvTeamAI::AI_startWarVal(TeamTypes) const; CvTeam::isAtWar(TeamTypes) const; CvTeamAI::AI_getWarPlan(TeamTypes) const; CvTeam::canDeclareWar(TeamTypes) const; CvGlobals::getColorInfo(ColorTypes); CvGlobals::getInfoTypeForString(char const*, bool) const; CvColorInfo::getColor() const; CvTeamAI::AI_calculatePlotWarValue(TeamTypes) const; CvTeamAI::AI_calculateBonusWarValue(TeamTypes) const; CvTeamAI::AI_calculateCapitalProximity(TeamTypes) const; CvGlobals::getAttitudeInfo(AttitudeTypes); CvInfoBase::getDescription(unsigned int) const; CvTeamAI::AI_noWarAttitudeProb(AttitudeTypes) const; CvCity::AI_getWorkersHave(…); CvCity::AI_getWorkersNeeded(…); CvCity::AI_neededSeaWorkers(…); CvPlayerAI::AI_getNumAreaCitySites(int, int&, CvPlot const*) const; CvPlot::getArea() const; CvArea::getID() const; CvPlayerAI::AI_getNumAdjacentAreaCitySites(int, int, int&, CvPlot const*) const; CvPlot::waterArea(bool) const; CvPlot::getOwner() const; operator new[](unsigned int); CvGlobals::getNumBonusClassInfos(); CvGlobals::getNumBonusInfos(); CvGlobals::getBonusInfo(BonusTypes); CvBonusInfo::getTechReveal() const; CvBonusInfo::getBonusClassType() const; CvPlot::getTeam() const; CvTeam::isHasTech(TechTypes) const; CvPlayer::getNumAvailableBonuses(BonusTypes) const; CvPlayer::countOwnedBonuses(BonusTypes) const; CvGlobals::getNumTechInfos(); CvPlayer::findPathLength(TechTypes, bool) const; CvGlobals::getTechInfo(TechTypes); CvPlayerAI::AI_techValue(TechTypes, int, bool, bool, int*, int*, int*) const; CvPlayerAI::AI_techBuildingValue(TechTypes, int, bool&) const; CvPlayerAI::AI_techUnitValue(TechTypes, int, bool&) const; CvPlot::isHasPathToEnemyCity(TeamTypes, bool); CvPlot::isHasPathToPlayerCity(TeamTypes, PlayerTypes); CvGlobals::getNumCivicInfos(); CvGlobals::getCivicInfo(CivicTypes); CvPlayerAI::AI_civicValue(CivicTypes) const; CvPlot::getFeatureType() const; CvGlobals::getMapINLINE(); CvMap::findCity(int, int, PlayerTypes, TeamTypes, bool, bool, TeamTypes, DirectionTypes, CvCity*); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; getUnitAIString(CvWString&, UnitAITypes); CvWString::GetCString() const; CvGlobals::getNumUnitClassInfos(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvPlot::area() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getTerrainInfo(TerrainTypes); CvPlot::getTerrainType() const; CvWStringBuffer::append(unsigned short const*); CvGame::getActivePlayer() const; CvGlobals::getGameINLINE(); CvPlot::isPlotGroupConnectedBonus(PlayerTypes, BonusTypes) const; CvPlayerAI::AI_bonusVal(BonusTypes, int) const; CvPlot::getPlotGroup(PlayerTypes) const; CvPlotGroup::getID() const; CvWString::Format(unsigned short const*, ...); CvPlot::getLatitude() const; CvPlot::getRiverNSDirection() const; CvPlot::getRiverWEDirection() const; CvPlot::getRouteType() const; CvGlobals::getRouteInfo(RouteTypes); CvPlot::getRouteSymbol() const; CvDLLRouteIFaceBase::getConnectionMask(…); CvDLLUtilityIFaceBase::getRouteIFace(…); CvPlot::getCulture(PlayerTypes) const; CvPlot::getFoundValue(PlayerTypes); CvPlayerAI::AI_foundValue(int, int, int, bool) const; CvPlot::getWorkingCity() const; CvCity::getCityPlotIndex(CvPlot const*) const; CvCity::AI_getBestBuildValue(…); CvCity::AI_getBestBuild(…); CvCity::AI_getYieldMultipliers(…); CvCity::getName(unsigned int) const; CvCity::AI_getTargetSize(…); CvCity::AI_getGoodTileCount(…); CvPlot::getImprovementType() const; CvGlobals::getBuildInfo(BuildTypes); CvBuildInfo::getImprovement() const; CvGlobals::getImprovementInfo(ImprovementTypes); CvGlobals::getNumImprovementInfos(); CvCity::getTeam() const; CvPlot::canHaveImprovement(ImprovementTypes, TeamTypes, bool) const; CvCity::AI_getImprovementValue(…); CvPlot::AI_sumStrength(PlayerTypes, PlayerTypes, DomainTypes, bool, bool, bool) const; CvPlayerAI::AI_getUnitClassWeight(UnitClassTypes) const; CvGlobals::getUnitClassInfo(UnitClassTypes); CvGlobals::getNumUnitCombatInfos(); CvPlayerAI::AI_getUnitCombatWeight(UnitCombatTypes) const; CvGlobals::getUnitCombatInfo(UnitCombatTypes); CvPlot::isOwned() const; CvArea::getCitiesPerPlayer(PlayerTypes) const; CvGlobals::getNumReligionInfos(); CvPlayerAI::AI_neededMissionaries(CvArea*, ReligionTypes) const; CvGlobals::getReligionInfo(ReligionTypes); CvReligionInfo::getChar() const; CvPlayerAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool) const; CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; CvCity::AI_calculateCulturePressure(…); CvCity::AI_calculateWaterWorldPercent(…); CvPlayer::calculateUnitCost() const; CvPlayer::calculatePreInflatedCosts() const; CvPlayerAI::AI_goldToUpgradeAllUnits(int) const; CvCity::findPopulationRank() const; CvCity::findBaseYieldRateRank(YieldTypes) const; CvCity::findYieldRateRank(YieldTypes) const; CvCity::findCommerceRateRank(CommerceTypes) const; CvPlayer::getStabilityIndex() const; CvPlayer::getStabilityIndexAverage() const; CvPlayerAI::AI_isDoStrategy(int) const; CvArea::getAreaAIType(TeamTypes) const; CvTeam::isBarbarian() const; CvTeam::isAlive() const; CvTeam::getName() const; CvTeam::isMinorCiv() const; CvArea::getTargetCity(PlayerTypes) const; CvArea::getBestFoundValue(PlayerTypes) const; CvPlot::isRevealed(TeamTypes, bool) const; CvPlayerAI::AI_countDeadlockedBonuses(CvPlot*) const; CvPlayerAI::AI_isPlotCitySite(CvPlot*) const; CvPlayer::findBestFoundValue() const; CvCity::AI_avoidGrowth(…); CvCityAI::AI_ignoreGrowth(); CvGameTextMgr::setCityPlotYieldValueString(CvWStringBuffer&, CvCity*, int, bool, bool, bool); CvGlobals::getNumSpecialistInfos(); CvCity::getMaxSpecialistCount(SpecialistTypes) const; CvCity::getSpecialistCount(SpecialistTypes) const; CvGlobals::getDefineINT(char const*) const; CvCity::getForceSpecialistCount(SpecialistTypes) const; CvGlobals::getSpecialistInfo(SpecialistTypes); CvCityAI::AI_specialistValue(SpecialistTypes, bool, bool); CvGameTextMgr::setYieldValueString(CvWStringBuffer&, int, bool, bool); CvPlayerAI::AI_averageYieldMultiplier(YieldTypes) const; CvCity::AI_yieldMultiplier(…); CvCityAI::AI_specialYieldMultiplier(YieldTypes); CvPlayerAI::AI_averageCommerceExchange(CommerceTypes) const; CvGlobals::getCommerceInfo(CommerceTypes); CvCommerceInfo::getChar() const; CvPlayerAI::AI_averageCommerceMultiplier(CommerceTypes) const; CvPlayerAI::AI_isFinancialTrouble() const; CvCity::isWorkingPlot(CvPlot const*) const; CvCityAI::AI_plotValue(CvPlot*, bool, bool, bool, bool, bool); CvCity::healthRate(bool, int) const; CvCityAI::AI_getPlotMagicValue(CvPlot*, bool, bool); CvGame::isDebugMode() const; CvPlot::getBonusType(TeamTypes) const; CvGame::getActiveTeam() const; CvPlot::getNonObsoleteBonusType(TeamTypes) const; CvPlot::getRevealedOwner(TeamTypes, bool) const; CvPlot::isActiveVisible(bool) const; CvPlayer::getPlayerTextColorR() const; CvPlayer::getPlayerTextColorG() const; CvPlayer::getPlayerTextColorB() const; CvPlayer::getPlayerTextColorA() const; CvPlayer::getCivilizationAdjective(unsigned int) const; CvPlot::calculateCulturePercent(PlayerTypes) const; CvPlayer::getCivilizationDescription(unsigned int) const; CvPlot::defenseModifier(TeamTypes, bool, bool) const; CvDLLUtilityIFaceBase::getText(…); CvWString::CvWString(char const*); CvPlot::isPeak() const; CvPlot::isWater() const; CvPlot::isHills() const; CvGlobals::getFeatureInfo(FeatureTypes); CvPlot::hasYield() const; CvPlot::calculateYield(YieldTypes, bool) const; CvGlobals::getYieldInfo(YieldTypes); CvYieldInfo::getChar() const; CvPlot::isFreshWater() const; CvPlot::isLake() const; CvPlot::isImpassable() const; CvBonusInfo::getChar() const; CvBonusInfo::getHealth() const; CvDLLUtilityIFaceBase::getSymbolID(…); CvBonusInfo::getHappiness() const; CvImprovementInfo::isImprovementBonusTrade(int) const; CvBonusInfo::getTechCityTrade() const; CvInfoBase::getTextKeyWide() const; CvPlot::isCity(bool, TeamTypes) const; CvGlobals::getNumBuildInfos(); CvBuildInfo::getTechPrereq() const; CvImprovementInfo::getYieldChange(int) const; CvImprovementInfo::getImprovementBonusYield(int, int) const; setListHelp(CvWStringBuffer&, unsigned short const*, unsigned short const*, unsigned short const*, bool); CvWString::operator unsigned short const *() const; CvPlot::isBonusNetwork(TeamTypes) const; CvInfoBase::getHelp() const; CvWString::CvWString(unsigned short const*); CvPlot::getRevealedImprovementType(TeamTypes, bool) const; CvImprovementInfo::getIrrigatedYieldChange(int) const; CvPlot::isIrrigationAvailable(bool) const; CvImprovementInfo::getImprovementUpgrade() const; CvPlot::isBeingWorked() const; CvPlot::getUpgradeProgress() const; CvPlot::getUpgradeTimeLeft(ImprovementTypes, PlayerTypes) const; CvPlot::getRevealedRouteType(TeamTypes, bool) const; getBugOptionBOOL(char const*, bool, char const*); CvTeam::isMapCentering() const; CvPlot::getLongitudeMinutes() const; CvPlot::getLatitudeMinutes() const; CvPlot::hasAnyBuildProgress() const; CvPlot::canBuild(BuildTypes, PlayerTypes, bool) const; CvPlot::getBuildProgress(BuildTypes) const; CvGlobals::getGame(); CvPlot::getBuildTurnsLeft(BuildTypes, PlayerTypes) const; CvPlot::getBlockadedCount(TeamTypes) const; CvFeatureInfo::getTurnDamage() const; CvCityAI::AI_neededDefenders(); CvCityAI::AI_neededAirDefenders(); CvCityAI::AI_cityThreat(bool); CvCityAI::AI_playerCloseness(PlayerTypes, int); CvCityAI::AI_getWorkersHave(); CvCityAI::AI_getWorkersNeeded(); CvCityAI::AI_neededSeaWorkers(); CvCityAI::AI_getBestBuildValue(int); CvCityAI::AI_getBestBuild(int); CvCityAI::AI_getYieldMultipliers(int&, int&, int&, int&); CvCityAI::AI_getTargetSize(); CvCityAI::AI_getGoodTileCount(); CvCityAI::AI_getImprovementValue(CvPlot*, ImprovementTypes, int, int, int, int, bool); CvCityAI::AI_calculateCulturePressure(bool); CvCityAI::AI_calculateWaterWorldPercent(); CvCityAI::AI_avoidGrowth(); CvCityAI::AI_yieldMultiplier(YieldTypes)

## CvGameTextMgr::setUnitHelp(CvWStringBuffer&, UnitTypes, bool, bool, bool, CvCity*) [3051] CvGameTextMgr.cpp:9844-10326 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    9853: if (NO_UNIT == eUnit)
    9855: return;
    9858: if (pCity != NULL)
    9862: else
    9867: if (!bCivilopediaText)
    9872: if (GC.getUnitInfo(eUnit).getUnitCombatType() != NO_UNITCOMBAT)
    9883: if (NO_UNIT != eDefaultUnit && eDefaultUnit != eUnit)
    9885: for (iI = 0; iI < GC.getNumCivilizationInfos(); ++iI)
    9888: if (eUniqueUnit == eUnit)
    9899: if (isWorldUnitClass(eUnitClass))
    9901: if (pCity == NULL)
    9906: else
    9908: szBuffer.append(gDLL->getText("TXT_KEY_UNIT_WORLD_UNIT_LEFT", (GC.getUnitClassInfo(eUnitClass).getMaxGlobalInstances() - (ePlayer != NO_PLAYER ? GC.getGameINLINE().getUnitClassCreatedCount(eUnitClass) + GET_TEAM(GET_PLAYER(ePlayer).getTeam()).getUnitClassMaking(eUnitClass) : 0))));
    9912: if (isTeamUnitClass(eUnitClass))
    9914: if (pCity == NULL)
    9919: else
    9921: szBuffer.append(gDLL->getText("TXT_KEY_UNIT_TEAM_UNIT_LEFT", (GC.getUnitClassInfo(eUnitClass).getMaxTeamInstances() - (ePlayer != NO_PLAYER ? GET_TEAM(GET_PLAYER(ePlayer).getTeam()).getUnitClassCountPlusMaking(eUnitClass) : 0))));
    9925: if (isNationalUnitClass(eUnitClass))
    9927: if (pCity == NULL)
    9932: else
    9934: szBuffer.append(gDLL->getText("TXT_KEY_UNIT_NATIONAL_UNIT_LEFT", (GC.getUnitClassInfo(eUnitClass).getMaxPlayerInstances() - (ePlayer != NO_PLAYER ? GET_PLAYER(ePlayer).getUnitClassCountPlusMaking(eUnitClass) : 0))));
    9938: if (0 != GC.getUnitClassInfo(eUnitClass).getInstanceCostModifier())
    9948: if ((pCity == NULL) || !(pCity->canTrain(eUnit)))
    9950: if (pCity != NULL)
    9952: if (GC.getGameINLINE().isNoNukes())
    9954: if (GC.getUnitInfo(eUnit).getNukeRange() != -1)
    9962: if (GC.getUnitInfo(eUnit).getHolyCity() != NO_RELIGION)
    9964: if ((pCity == NULL) || !(pCity->isHolyCity((ReligionTypes)(GC.getUnitInfo(eUnit).getHolyCity()))))
    9973: if (GC.getUnitInfo(eUnit).getSpecialUnitType() != NO_SPECIALUNIT)
    9975: if ((pCity == NULL) || !(GC.getGameINLINE().isSpecialUnitValid((SpecialUnitTypes)(GC.getUnitInfo(eUnit).getSpecialUnitType()))))
    9977: for (iI = 0; iI < GC.getNumProjectInfos(); ++iI)
    9979: if (GC.getProjectInfo((ProjectTypes)iI).getEveryoneSpecialUnit() == GC.getUnitInfo(eUnit).getSpecialUnitType())
    9991: if (!bFirst)
    9998: if (GC.getUnitInfo(eUnit).getNukeRange() != -1)
    10000: if (NULL == pCity || !GC.getGameINLINE().isNukesValid())
    10002: for (iI = 0; iI < GC.getNumProjectInfos(); ++iI)
    10004: if (GC.getProjectInfo((ProjectTypes)iI).isAllowsNukes())
    10014: for (iI = 0; iI < GC.getNumBuildingInfos(); ++iI)
    10016: if (GC.getBuildingInfo((BuildingTypes)iI).isAllowsNukes())
    10028: if (!bFirst)
    10033: if (!bCivilopediaText)
    10035: if (GC.getUnitInfo(eUnit).getPrereqBuilding() != NO_BUILDING)
    10037: if ((pCity == NULL) || (pCity->getNumBuilding((BuildingTypes)(GC.getUnitInfo(eUnit).getPrereqBuilding())) <= 0))
    10044: if (!bTechChooserText)
    10046: if (GC.getUnitInfo(eUnit).getPrereqAndTech() != NO_TECH)
    10048: if (GC.getGameINLINE().getActivePlayer() == NO_PLAYER || !(GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isHasTech((TechTypes)(GC.getUnitInfo(eUnit).getPrereqAndTech()))))
    10058: for (iI = 0; iI < GC.getNUM_UNIT_AND_TECH_PREREQS(); ++iI)
    10060: if (GC.getUnitInfo(eUnit).getPrereqAndTechs(iI) != NO_TECH)
    10062: if (bTechChooserText || GC.getGameINLINE().getActivePlayer() == NO_PLAYER || !(GET_TEAM(GET_PLAYER(ePlayer).getTeam()).isHasTech((TechTypes)(GC.getUnitInfo(eUnit).getPrereqAndTechs(iI)))))
    10071: if (!bFirst)
    10076: if (GC.getUnitInfo(eUnit).getPrereqAndBonus() != NO_BONUS)
    10078: if ((pCity == NULL) || !(pCity->hasBonus((BonusTypes)GC.getUnitInfo(eUnit).getPrereqAndBonus())))
    10087: for (iI = 0; iI < GC.getNUM_UNIT_PREREQ_OR_BONUSES(); ++iI)
    10089: if (GC.getUnitInfo(eUnit).getPrereqOrBonuses(iI) != NO_BONUS)
    10091: if ((pCity == NULL) || !(pCity->hasBonus((BonusTypes)GC.getUnitInfo(eUnit).getPrereqOrBonuses(iI))))
    10105: for (iI = 0; iI < GC.getNumCivicInfos(); ++iI)
    10107: if (GC.getUnitInfo(eUnit).isPrereqOrCivics(CivicTypes(iI)))
    10109: if(pCity != NULL)
    10111: if(!(GET_PLAYER(pCity->getOwnerINLINE()).isCivic((CivicTypes(iI)))))
    10117: }else
    10119: if ((GC.getGameINLINE().getActivePlayer() == NO_PLAYER )|| !(GET_PLAYER(GC.getGameINLINE().getActivePlayer()).isCivic((CivicTypes(iI)))))
    10129: for (iI = 0; iI < GC.getNumBuildingClassInfos(); iI++)
    10131: if (GC.getUnitInfo(eUnit).isPrereqBuildingClass(iI))
    10135: if (!pCity)
    10137: if (ePlayer != NO_PLAYER)
    10139: if(kPlayer.isBuildingClassRequiredToTrain(BuildingClassTypes(iI), eUnit))
    10144: else
    10150: else
    10153: if(kPlayer.isBuildingClassRequiredToTrain(BuildingClassTypes(iI), eUnit))
    10156: if(pCity->getNumBuilding(eRequiredBuilding))
    10162: if (eRequiredBuilding != NO_BUILDING)
    10170: if (GC.getUnitInfo(eUnit).isStateReligion())
    10172: if ((pCity == NULL) || GET_PLAYER(ePlayer).getStateReligion() == NO_RELIGION || !pCity->isHasReligion(GET_PLAYER(ePlayer).getStateReligion()))
    10179: if (GC.getUnitInfo(eUnit).isInquisitor())
    10181: if ((pCity == NULL) || !GET_PLAYER(ePlayer).isInquisitionConditions())
    10191: if (!bFirst)
    10198: if (!bCivilopediaText && GC.getGameINLINE().getActivePlayer() != NO_PLAYER)
    10200: if (pCity == NULL)
    10205: else
    10208: szBuffer.append(gDLL->getText("TXT_KEY_UNIT_TURNS", pCity->getProductionTurnsLeft(eUnit, ((gDLL->ctrlKey() || !(gDLL->shiftKey())) ? 0 : pCity->getOrderQueueLength())), pCity->getProductionNeeded(eUnit), GC.getYieldInfo(YIELD_PRODUCTION).getChar()));
    10212: if (iProduction > 0)
    10218: if (getBugOptionBOOL("CityScreen__ProductionDecayHover", true, "BUG_PRODUCTION_DECAY_HOVER"))
    10224: else
    10232: for (iI = 0; iI < GC.getNumBonusInfos(); ++iI)
    10234: if (GC.getUnitInfo(eUnit).getBonusProductionModifier(iI) != 0)
    10236: if (pCity != NULL)
    10238: if (pCity->hasBonus((BonusTypes)iI))
    10242: else
    10247: if (!bCivilopediaText)
    10251: else
    10256: if (GC.getUnitInfo(eUnit).getBonusProductionModifier(iI) == 100)
    10260: else
    10264: if (!bCivilopediaText)
    10268: if (pCity != NULL)
    10275: if (bStrategyText)
    10277: if (!CvWString(GC.getUnitInfo(eUnit).getStrategy()).empty())
    10279: if ((ePlayer == NO_PLAYER) || GET_PLAYER(ePlayer).isOption(PLAYEROPTION_ADVISOR_HELP))
    10291: if (bCivilopediaText)
    10293: if (eDefaultUnit == eUnit)
    10295: for (iI = 0; iI < GC.getNumUnitInfos(); ++iI)
    10297: if (iI != eUnit)
    10299: if (eUnitClass == GC.getUnitInfo((UnitTypes)iI).getUnitClassType())
    10309: if (pCity != NULL)
    10311: if ((gDLL->getChtLvl() > 0) && gDLL->ctrlKey())
    10314: for (int iUnitAI = 0; iUnitAI < NUM_UNITAI_TYPES; iUnitAI++)
    10317: if (iTempValue != 0)
    calls: CvWString::CvWString(); CvWString::~CvWString(); CvCity::getOwnerINLINE() const; CvGame::getActivePlayer() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGlobals::getColorInfo(ColorTypes); CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInfoTypeForString(char const*, bool) const; CvInfoBase::getDescription(unsigned int) const; CvColorInfo::getColor() const; CvWString::Format(unsigned short const*, ...); CvWStringBuffer::append(CvWString const&); CvUnitInfo::getUnitCombatType() const; CvGlobals::getUnitCombatInfo(UnitCombatTypes); CvUnitInfo::getUnitClassType() const; CvGlobals::getUnitClassInfo(UnitClassTypes); CvUnitClassInfo::getDefaultUnitIndex() const; CvGlobals::getNumCivilizationInfos(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvWStringBuffer::append(unsigned short const*); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getDLLIFace(); CvInfoBase::getTextKeyWide() const; CvWString::CvWString(char const*); isWorldUnitClass(UnitClassTypes); CvUnitClassInfo::getMaxGlobalInstances() const; CvGame::getUnitClassCreatedCount(UnitClassTypes); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::getUnitClassMaking(UnitClassTypes) const; CvTeamAI::getTeam(TeamTypes); isTeamUnitClass(UnitClassTypes); CvUnitClassInfo::getMaxTeamInstances() const; CvTeam::getUnitClassCountPlusMaking(UnitClassTypes) const; isNationalUnitClass(UnitClassTypes); CvUnitClassInfo::getMaxPlayerInstances() const; CvPlayer::getUnitClassCountPlusMaking(UnitClassTypes) const; CvUnitClassInfo::getInstanceCostModifier() const; CvGameTextMgr::setBasicUnitHelpWithCity(CvWStringBuffer&, UnitTypes, bool, CvCity*, bool); CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvGame::isNoNukes() const; CvUnitInfo::getNukeRange() const; CvUnitInfo::getHolyCity() const; CvCity::isHolyCity(ReligionTypes) const; CvGlobals::getReligionInfo(ReligionTypes); CvReligionInfo::getChar() const; CvUnitInfo::getSpecialUnitType() const; CvGame::isSpecialUnitValid(SpecialUnitTypes); CvGlobals::getNumProjectInfos(); CvGlobals::getProjectInfo(ProjectTypes); CvProjectInfo::getEveryoneSpecialUnit() const; setListHelp(CvWStringBuffer&, unsigned short const*, unsigned short const*, unsigned short const*, bool); CvWString::operator unsigned short const *() const; CvGame::isNukesValid() const; CvProjectInfo::isAllowsNukes() const; CvGlobals::getNumBuildingInfos(); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::isAllowsNukes() const; CvUnitInfo::getPrereqBuilding() const; CvCity::getNumBuilding(BuildingTypes) const; CvUnitInfo::getPrereqAndTech() const; CvTeam::isHasTech(TechTypes) const; CvGlobals::getTechInfo(TechTypes); CvGlobals::getNUM_UNIT_AND_TECH_PREREQS(); CvUnitInfo::getPrereqAndTechs(int) const; CvUnitInfo::getPrereqAndBonus() const; CvCity::hasBonus(BonusTypes) const; CvGlobals::getBonusInfo(BonusTypes); CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES(); CvUnitInfo::getPrereqOrBonuses(int) const; CvGlobals::getNumCivicInfos(); CvUnitInfo::isPrereqOrCivics(int) const; CvPlayer::isCivic(CivicTypes) const; CvGlobals::getCivicInfo(CivicTypes); CvGlobals::getNumBuildingClassInfos(); CvUnitInfo::isPrereqBuildingClass(int) const; CvPlayer::isBuildingClassRequiredToTrain(BuildingClassTypes, UnitTypes) const; CvCivilizationInfo::getCivilizationBuildings(int) const; CvPlayer::getCivilizationType() const; CvGlobals::getBuildingClassInfo(BuildingClassTypes); CvBuildingClassInfo::getDefaultBuildingIndex() const; CvCity::getCivilizationType() const; CvUnitInfo::isStateReligion() const; CvCity::isHasReligion(ReligionTypes) const; CvPlayer::getStateReligion() const; CvUnitInfo::isInquisitor() const; CvPlayer::isInquisitionConditions() const; CvGlobals::getYieldInfo(YieldTypes); CvYieldInfo::getChar() const; CvPlayer::getProductionNeeded(UnitTypes) const; CvCity::getOrderQueueLength(); CvCity::getProductionNeeded(UnitTypes) const; CvCity::getProductionTurnsLeft(UnitTypes, int) const; CvDLLUtilityIFaceBase::shiftKey(…); CvDLLUtilityIFaceBase::ctrlKey(…); CvCity::getUnitProduction(UnitTypes) const; getBugOptionBOOL(char const*, bool, char const*); getBugOptionINT(char const*, int, char const*); CvCity::getUnitProductionDecay(UnitTypes) const; CvCity::getUnitProductionDecayTurns(UnitTypes) const; CvCity::getProductionUnit() const; CvGameTextMgr::setProductionDecayHelp(CvWStringBuffer&, int, int, int, bool); CvGlobals::getNumBonusInfos(); CvUnitInfo::getBonusProductionModifier(int) const; CvDLLUtilityIFaceBase::getSymbolID(…); CvInfoBase::getStrategy() const; CvWString::CvWString(unsigned short const*); CvPlayer::isOption(PlayerOptionTypes) const; CvWStringBuffer::append(unsigned short); CvGlobals::getNumUnitInfos(); CvDLLUtilityIFaceBase::getChtLvl(…); CvCity::area() const; CvCity::getOwner() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; getUnitAIString(CvWString&, UnitAITypes); CvWString::format(unsigned short const*, ...); CvWString::GetCString() const

## CvPlayerAI::AI_goldToUpgradeAllUnits(int) const [7984] CvPlayerAI.cpp:23556-23664 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    23557: if (m_iUpgradeUnitsCacheTurn == GC.getGameINLINE().getGameTurn() && m_iUpgradeUnitsCachedExpThreshold == iExpThreshold)
    23559: return m_iUpgradeUnitsCachedGold;
    23570: for (CvUnit* pLoopUnit = firstUnit(&iLoop); pLoopUnit != NULL; pLoopUnit = nextUnit(&iLoop))
    23573: if (pLoopUnit->getExperience() < iExpThreshold)
    23575: continue;
    23582: if (iCachedUnitGold != 0)
    23585: if (iCachedUnitGold > 0)
    23591: continue;
    23601: for (int iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    23606: if (NO_UNIT != eUpgradeUnitType)
    23610: if (iUpgradeValue > iUnitValue)
    23613: if (pLoopUnit->upgradeAvailable(eUnitType, eUpgradeUnitClassType))
    23618: if (pCapitalCity != NULL && pCapitalCity->canTrain(eUpgradeUnitType))
    23622: else
    23625: if (pCloseCity != NULL && pCloseCity->canTrain(eUpgradeUnitType))
    23631: if (bCanUpgrade)
    23642: if (iUnitUpgradePossibilities > 0)
    23652: else
    23663: return iTotalGold;
    calls: CvGame::getGameTurn(); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvPlayer::getCivilizationType() const; CvGlobals::getNumUnitInfos(); CvPlayer::firstUnit(int*, bool) const; CvPlayer::nextUnit(int*, bool) const; CvUnit::getExperience() const; CvUnit::getUnitType() const; CvUnit::AI_getUnitAIType(…); CvUnit::area() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvGlobals::getNumUnitClassInfos(); CvCivilizationInfo::getCivilizationUnits(int) const; CvUnit::upgradeAvailable(UnitTypes, UnitClassTypes, int) const; CvPlayer::getCapitalCity() const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvGlobals::getMapINLINE(); CvMap::findCity(int, int, PlayerTypes, TeamTypes, bool, bool, TeamTypes, DirectionTypes, CvCity*); CvPlayer::getID() const; CvUnit::getDomainType() const; CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvUnit::upgradePrice(UnitTypes) const; CvUnitAI::AI_getUnitAIType() const

## CvPlayerAI::AI_bestAdvancedStartUnitAI(CvPlot*, UnitAITypes) const [7999] CvPlayerAI.cpp:24118-24221 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    24130: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    24134: if (eLoopUnit != NO_UNIT)
    24139: if (iUnitCost >= 0)
    24143: if (iValue > 0)
    24150: for (iJ = 0; iJ < GC.getNumPromotionInfos(); iJ++)
    24152: if (GC.getUnitInfo(eLoopUnit).getFreePromotions(iJ))
    24155: break;
    24159: for (iK = 0; iK < GC.getNumPromotionInfos(); iK++)
    24161: if (isFreePromotion((UnitCombatTypes)GC.getUnitInfo(eLoopUnit).getUnitCombatType(), (PromotionTypes)iK))
    24164: break;
    24167: if (isFreePromotion((UnitClassTypes)GC.getUnitInfo(eLoopUnit).getUnitClassType(), (PromotionTypes)iK))
    24170: break;
    24175: for (iJ = 0; iJ < GC.getNumTraitInfos(); iJ++)
    24177: if (hasTrait((TraitTypes)iJ))
    24179: for (iK = 0; iK < GC.getNumPromotionInfos(); iK++)
    24181: if (GC.getTraitInfo((TraitTypes) iJ).isFreePromotion(iK))
    24183: if ((GC.getUnitInfo(eLoopUnit).getUnitCombatType() != NO_UNITCOMBAT) && GC.getTraitInfo((TraitTypes) iJ).isFreePromotionUnitCombat(GC.getUnitInfo(eLoopUnit).getUnitCombatType()))
    24186: break;
    24209: if (iValue > iBestValue)
    24220: return eBestUnit;
    calls: CvGlobals::getNumUnitClassInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvPlayer::getAdvancedStartUnitCost(UnitTypes, bool, CvPlot*) const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvPlot::area() const; CvGlobals::getNumPromotionInfos(); CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getFreePromotions(int) const; CvUnitInfo::getUnitCombatType() const; CvPlayer::isFreePromotion(UnitCombatTypes, PromotionTypes) const; CvUnitInfo::getUnitClassType() const; CvPlayer::isFreePromotion(UnitClassTypes, PromotionTypes) const; CvGlobals::getNumTraitInfos(); CvPlayer::hasTrait(TraitTypes) const; CvGlobals::getTraitInfo(TraitTypes); CvTraitInfo::isFreePromotion(int) const; CvTraitInfo::isFreePromotionUnitCombat(int) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvPlayer::getNumCities() const; CvPlayer::getUnitClassCountPlusMaking(UnitClassTypes) const

## CvPlayerAI::AI_bestCityUnitAIValue(UnitAITypes, CvCity*, UnitTypes*) const [8024] CvPlayerAI.cpp:25656-25691 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    25666: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    25670: if (eLoopUnit != NO_UNIT)
    25672: if (!isHuman() || (GC.getUnitInfo(eLoopUnit).getDefaultUnitAIType() == eUnitAI))
    25674: if (NULL == pCity ? canTrain(eLoopUnit) : pCity->canTrain(eLoopUnit))
    25676: iValue = AI_unitValue(eLoopUnit, eUnitAI, (pCity == NULL) ? NULL : pCity->area());
    25677: if (iValue > iBestValue)
    25680: if (peBestUnitType != NULL)
    25690: return iBestValue;
    calls: CvGlobals::getNumUnitClassInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getDefaultUnitAIType() const; CvPlayer::isHuman() const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const; CvPlayer::canTrain(UnitTypes, bool, bool, bool) const; CvCity::area() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const

## CvSelectionGroup::mergeIntoGroup(CvSelectionGroup*) [8803] CvSelectionGroup.cpp:5776-5821 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    5784: do
    5791: while (pUnitNode != NULL && !bChangedUnitAI)
    5796: if (pLoopUnit != NULL)
    5804: if (pNewHeadUnit!= NULL && eUnitAI != eNewHeadUnitAI && pLoopUnit->AI_groupFirstVal() > pNewHeadUnit->AI_groupFirstVal())
    5807: if (kPlayer.AI_unitValue(pLoopUnit->getUnitType(), eNewHeadUnitAI, NULL) > 0)
    5820: while (bChangedUnitAI);
    calls: CvPlayerAI::getPlayer(PlayerTypes); CvSelectionGroup::getOwnerINLINE() const; CvSelectionGroup::headUnitNode() const; getUnit(IDInfo); CvSelectionGroup::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::AI_getUnitAIType(…); CvSelectionGroup::getHeadUnit() const; CvSelectionGroup::getHeadUnitAI() const; CvUnit::AI_groupFirstVal(…); CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::getUnitType() const; CvUnit::AI_setUnitAIType(…); CvUnit::joinGroup(CvSelectionGroup*, bool, bool); CvUnitAI::AI_getUnitAIType() const; CvUnitAI::AI_groupFirstVal(); CvUnitAI::AI_setUnitAIType(UnitAITypes)

## CvUnit::getUpgradeCity(bool) const [10212] CvUnit.cpp:8274-8309 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    8284: for (int iI = 0; iI < GC.getNumUnitInfos(); iI++)
    8287: if (iNewValue > iCurrentValue)
    8291: if (pUpgradeCity != NULL)
    8294: if (!bSearch || iSearchValue < 16)
    8296: return pUpgradeCity;
    8299: if (iSearchValue < iBestSearchValue)
    8308: return pBestUpgradeCity;
    calls: CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::AI_getUnitAIType(…); CvUnit::area() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::getUnitType() const; CvGlobals::getNumUnitInfos(); CvGlobals::getInstance(); CvUnit::getUpgradeCity(UnitTypes, bool, int*) const; CvUnitAI::AI_getUnitAIType() const

## CvUnitAI::AI_upgrade() [10503] CvUnitAI.cpp:617-691 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    626: if (!isReadyForUpgrade())
    628: return;
    645: for (int iPass = 0; iPass < 2; iPass++)
    650: for (int iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    655: if(eLoopUnit != NO_UNIT && upgradeAvailable(getUnitType(), (UnitClassTypes)iI))
    659: if(!kUnit.getNotUnitAIType(AI_getUnitAIType()))
    661: if ((iPass > 0) || kUnit.getUnitAIType(AI_getUnitAIType()))
    664: if ((iPass == 0 || iNewValue > 0) && iNewValue > iCurrentValue)
    669: if ((eBestUnit == NO_UNIT || iNewValue > iBestValue || (iNewValue == iBestValue && GC.getGameINLINE().getSorenRandNum(2, "AI Upgrade tie") == 0)) && canUpgrade(eLoopUnit))
    684: if (eBestUnit != NO_UNIT)
    688: return;
    calls: CvUnit::isReadyForUpgrade() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnitAI::AI_getUnitAIType() const; CvUnit::area() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvGlobals::getInstance(); CvPlayer::getCivilizationType() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::getUnitType() const; CvGlobals::getNumUnitClassInfos(); CvCivilizationInfo::getCivilizationUnits(int) const; CvUnit::upgradeAvailable(UnitTypes, UnitClassTypes, int) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getNotUnitAIType(int) const; CvUnitInfo::getUnitAIType(int) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvUnit::canUpgrade(UnitTypes, bool) const; CvUnit::upgrade(UnitTypes); CvUnit::doDelayedDeath()

## CvUnitAI::AI_escortSeaMove() [10506] CvUnitAI.cpp:6734-6965 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    6768: if (plot()->isCity(true))
    6773: if( getDamage() > 0 )
    6778: if( iEnemyOffense > iOurDefense/4 || iOurDefense == 0)
    6780: if (AI_anyAttack(1, 60))
    6782: return;
    6785: if (AI_group(UNITAI_ASSAULT_SEA, -1, 1, -1, true, false, false, getMoves()))
    6787: return;
    6790: if (AI_retreatToCity())
    6792: return;
    6795: if (AI_safety())
    6797: return;
    6805: if (AI_heal(30, 1))
    6807: return;
    6810: if (AI_anyAttack(1, 55))
    6812: return;
    6822: if (!isHuman() && !isBarbarian())
    6824: if( getCargo() > 0 && (GC.getUnitInfo(getUnitType()).getSpecialCargo() == NO_SPECIALUNIT) )
    6830: if (iValue < iBestValue)
    6832: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_ASSAULT_SEA, area()) > 0)
    6835: return;
    6838: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_SETTLER_SEA, area()) > 0)
    6841: return;
    6852: if (AI_group(UNITAI_CARRIER_SEA, -1, 0, -1, true))
    6854: return;
    6857: if (AI_group(UNITAI_ASSAULT_SEA, -1, 0, -1, true, false, false, 3))
    6859: return;
    6862: if (AI_heal(50, 3))
    6864: return;
    6867: if (AI_pillageRange(2))
    6869: return;
    6872: if (AI_group(UNITAI_MISSILE_CARRIER_SEA, 1, 1, -1, true))
    6874: return;
    6877: if (AI_group(UNITAI_ASSAULT_SEA, 1, 0, -1, true))
    6879: return;
    6882: if (AI_group(UNITAI_ASSAULT_SEA, -1, 2, -1, true))
    6884: return;
    6887: if (AI_group(UNITAI_CARRIER_SEA, -1, 2, -1, true))
    6889: return;
    6903: if (AI_group(UNITAI_ASSAULT_SEA, -1, 4, 3, true))
    6905: return;
    6908: if (AI_shadow(UNITAI_SETTLER_SEA, 2, -1, false, true, 4))
    6910: return;
    6916: if (AI_heal())
    6918: return;
    6921: if (AI_travelToUpgradeCity())
    6923: return;
    6933: if (AI_group(UNITAI_ASSAULT_SEA, -1, 4, 3, false, false, false, 4, false, true))
    6935: return;
    6938: if (AI_group(UNITAI_ASSAULT_SEA, -1, 2, -1, false, false, false, 1, false, true))
    6940: return;
    6945: if (AI_retreatToCity(true,false,6))
    6947: return;
    6953: if (AI_retreatToCity())
    6955: return;
    6958: if (AI_safety())
    6960: return;
    6964: return;
    calls: CvPlot::isCity(bool, TeamTypes) const; CvUnit::plot() const; CvTeamAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool, bool); CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::getDamage() const; CvUnitAI::AI_anyAttack(int, int, int, bool, bool); CvUnit::getMoves() const; CvUnitAI::AI_group(UnitAITypes, int, int, int, bool, bool, bool, int, bool, bool, bool, MissionAITypes); CvUnitAI::AI_retreatToCity(bool, bool, int); CvUnitAI::AI_safety(); CvUnitAI::AI_heal(int, int); CvUnit::isBarbarian() const; CvUnit::isHuman() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::getSpecialCargo() const; CvUnit::getCargo() const; CvUnit::getUnitType() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::area() const; CvUnitAI::AI_getUnitAIType() const; CvPlayerAI::AI_bestAreaUnitAIValue(UnitAITypes, CvArea*, UnitTypes*) const; CvUnitAI::AI_setUnitAIType(UnitAITypes); CvUnit::scrap(); CvUnitAI::AI_pillageRange(int, int); CvUnitAI::AI_shadow(UnitAITypes, int, int, bool, bool, int); CvUnitAI::AI_travelToUpgradeCity(); CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvUnit::getGroup() const

## CvUnitAI::AI_exploreSeaMove() [10508] CvUnitAI.cpp:6969-7143 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    6977: if (plot()->isCity(true))
    6982: if( getDamage() > 0 )
    6987: if( iEnemyOffense > iOurDefense/4 || iOurDefense == 0 )
    6989: if (!isHuman())
    6991: if (AI_anyAttack(1, 60))
    6993: return;
    6997: if (AI_retreatToCity())
    6999: return;
    7002: if (AI_safety())
    7004: return;
    7014: if (!isHuman())
    7016: if (AI_anyAttack(1, 60))
    7018: return;
    7022: if (!isHuman() && !isBarbarian())
    7028: if (iValue < iBestValue)
    7031: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_WORKER_SEA, area()) > 0)
    7034: return;
    7037: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_PIRATE_SEA, area()) > 0)
    7040: return;
    7043: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_MISSIONARY_SEA, area()) > 0)
    7046: return;
    7049: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_RESERVE_SEA, area()) > 0)
    7052: return;
    7058: if (getDamage() > 0)
    7060: if ((plot()->getFeatureType() == NO_FEATURE) || (GC.getFeatureInfo(plot()->getFeatureType()).getTurnDamage() == 0))
    7063: return;
    7067: if (!isHuman())
    7069: if (AI_pillageRange(1))
    7071: return;
    7075: if (AI_exploreRange(4))
    7077: return;
    7080: if (!isHuman())
    7082: if (AI_pillageRange(4))
    7084: return;
    7088: if (AI_explore())
    7090: return;
    7093: if (!isHuman())
    7095: if (AI_pillage())
    7097: return;
    7101: if (!isHuman())
    7103: if (AI_travelToUpgradeCity())
    7105: return;
    7109: if (!(isHuman()) && (AI_getUnitAIType() == UNITAI_EXPLORE_SEA))
    7113: if (pWaterArea != NULL)
    7115: if (GET_PLAYER(getOwnerINLINE()).AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_EXPLORE_SEA) > GET_PLAYER(getOwnerINLINE()).AI_neededExplorers(pWaterArea))
    7117: if (GET_PLAYER(getOwnerINLINE()).calculateUnitCost() > 0)
    7120: return;
    7126: if (AI_patrol())
    7128: return;
    7131: if (AI_retreatToCity())
    7133: return;
    7136: if (AI_safety())
    7138: return;
    7142: return;
    calls: CvPlot::isCity(bool, TeamTypes) const; CvUnit::plot() const; CvTeamAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool, bool); CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::getDamage() const; CvUnit::isHuman() const; CvUnitAI::AI_anyAttack(int, int, int, bool, bool); CvUnitAI::AI_retreatToCity(bool, bool, int); CvUnitAI::AI_safety(); CvPlot::waterArea(bool) const; CvUnit::isBarbarian() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::area() const; CvUnit::getUnitType() const; CvUnitAI::AI_getUnitAIType() const; CvPlayerAI::AI_bestAreaUnitAIValue(UnitAITypes, CvArea*, UnitTypes*) const; CvUnitAI::AI_setUnitAIType(UnitAITypes); CvUnit::scrap(); CvGlobals::getFeatureInfo(FeatureTypes); CvGlobals::getInstance(); CvFeatureInfo::getTurnDamage() const; CvPlot::getFeatureType() const; CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvUnit::getGroup() const; CvUnitAI::AI_pillageRange(int, int); CvUnitAI::AI_exploreRange(int); CvUnitAI::AI_explore(); CvUnitAI::AI_pillage(int); CvUnitAI::AI_travelToUpgradeCity(); CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const; CvPlayerAI::AI_neededExplorers(CvArea*) const; CvPlayer::calculateUnitCost() const; CvUnitAI::AI_patrol()

## CvUnitAI::AI_settlerSeaMove() [10515] CvUnitAI.cpp:7902-8246 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    7913: if (plot()->isCity(true))
    7918: if( getDamage() > 0 )
    7923: if( iEnemyOffense > 0 && iEnemyOffense > iOurDefense/4 )
    7925: if( bEmpty )
    7927: if (AI_anyAttack(1, 65))
    7929: return;
    7934: if (AI_retreatToCity(true))
    7936: return;
    7939: if (AI_retreatToCity())
    7941: return;
    7944: if (AI_safety())
    7946: return;
    7956: if (getUnitAICargo(UNITAI_SETTLE) > 0 && AI_settlerSeaTransport()) return;
    7958: if (bEmpty)
    7960: if (AI_anyAttack(1, 65))
    7962: return;
    7964: if (AI_anyAttack(1, 40))
    7966: return;
    7977: if( hasCargo() && (iWorkerCount == 0))
    7980: if( plot()->isCity() && plot()->getOwnerINLINE() == getOwnerINLINE() )
    7984: return;
    7986: else
    7988: if( !(isFull()) )
    7990: if(AI_pickupStranded(NO_UNITAI, 1))
    7992: return;
    7996: if (AI_retreatToCity(true))
    7998: return;
    8001: if (AI_retreatToCity())
    8003: return;
    8016: if ((getTeam() != plot()->getTeam()) && bEmpty)
    8018: if (AI_pillageRange(3))
    8020: return;
    8029: if (plot()->isCity() && plot()->getOwnerINLINE() == getOwnerINLINE() && !hasCargo())
    8035: if ((eAreaAI == AREAAI_ASSAULT) || (eAreaAI == AREAAI_ASSAULT_MASSING))
    8039: if (pWaterArea != NULL)
    8041: if (GET_PLAYER(getOwnerINLINE()).AI_totalWaterAreaUnitAIs(pWaterArea, UNITAI_SETTLER_SEA) > 1)
    8043: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_ASSAULT_SEA, pWaterArea) > 0)
    8047: return;
    8054: if ((iWorkerCount > 0) && GET_PLAYER(getOwnerINLINE()).AI_unitTargetMissionAIs(this, MISSIONAI_LOAD_SETTLER) == 0)
    8057: if (AI_settlerSeaFerry()) return;
    8071: if( !(getGroup()->hasCargo()) )
    8073: if(AI_pickupStranded(UNITAI_SETTLE))
    8075: return;
    8079: if( !(getGroup()->isFull()) )
    8081: if( GET_PLAYER(getOwnerINLINE()).AI_unitTargetMissionAIs(this, MISSIONAI_LOAD_SETTLER) > 0 )
    8085: return;
    8088: if( cargoSpace() - 2 >= getCargo() + iWorkerCount )
    8090: if (AI_pickup(UNITAI_SETTLE, true))
    8092: return;
    8100: if ((GC.getGame().getGameTurn() - getGameTurnCreated()) < 8)
    8102: if ((plot()->getPlotCity() == NULL) || GET_PLAYER(getOwnerINLINE()).AI_totalAreaUnitAIs(plot()->area(), UNITAI_SETTLE) == 0)
    8104: if (AI_explore())
    8106: return;
    8121: if( !getGroup()->hasCargo() )
    8124: if(AI_pickupStranded())
    8126: return;
    8130: if( cargoSpace() - 2 < getCargo() + iWorkerCount )
    8133: if( (plot()->plotCount(PUF_isAvailableUnitAITypeGroupie, UNITAI_SETTLE, -1, getOwnerINLINE(), NO_TEAM, PUF_isFiniteRange) > 0) )
    8137: if (AI_pickup(UNITAI_SETTLE, true))
    8139: return;
    8142: return;
    8146: if( !(getGroup()->isFull()) )
    8148: if (AI_pickup(UNITAI_WORKER))
    8150: return;
    8156: if( plot()->isCity() && plot()->getOwnerINLINE() == getOwnerINLINE() )
    8162: if( eBestSettlerTransport != NO_UNIT )
    8164: if( eBestSettlerTransport != getUnitType() && GET_PLAYER(getOwnerINLINE()).AI_unitImpassableCount(eBestSettlerTransport) == 0 )
    8167: if( !upgradeAvailable(getUnitType(), ePotentialUpgradeClass) )
    8171: if( GET_PLAYER(getOwnerINLINE()).AI_unitImpassableCount(getUnitType()) > 0 )
    8174: return;
    8176: else
    8180: if (pWaterArea != NULL)
    8182: if( GET_PLAYER(getOwnerINLINE()).AI_totalUnitAIs(UNITAI_EXPLORE_SEA) == 0 )
    8184: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_EXPLORE_SEA, pWaterArea) > 0)
    8188: return;
    8192: if( GET_PLAYER(getOwnerINLINE()).AI_totalUnitAIs(UNITAI_SPY_SEA) == 0 )
    8194: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_SPY_SEA, area()) > 0)
    8198: return;
    8202: if( GET_PLAYER(getOwnerINLINE()).AI_totalUnitAIs(UNITAI_MISSIONARY_SEA) == 0 )
    8204: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_MISSIONARY_SEA, area()) > 0)
    8208: return;
    8212: if (GET_PLAYER(getOwnerINLINE()).AI_unitValue(getUnitType(), UNITAI_ATTACK_SEA, pWaterArea) > 0)
    8216: return;
    8229: if (AI_retreatToCity(true))
    8231: return;
    8234: if (AI_retreatToCity())
    8236: return;
    8239: if (AI_safety())
    8241: return;
    8245: return;
    calls: CvUnitAI::AI_separateSettlerTransports(); CvSelectionGroup::hasCargo(); CvUnit::getGroup() const; CvPlot::isCity(bool, TeamTypes) const; CvUnit::plot() const; CvTeamAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool, bool); CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::getDamage() const; CvUnitAI::AI_anyAttack(int, int, int, bool, bool); CvUnitAI::AI_retreatToCity(bool, bool, int); CvUnitAI::AI_safety(); CvUnit::getUnitAICargo(UnitAITypes) const; CvUnitAI::AI_settlerSeaTransport(); CvUnit::hasCargo() const; CvPlot::getOwnerINLINE() const; CvSelectionGroup::unloadAll(); CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvUnit::isFull() const; CvUnitAI::AI_pickupStranded(UnitAITypes, int); CvPlot::getTeam() const; CvUnitAI::AI_pillageRange(int, int); CvArea::getAreaAIType(TeamTypes) const; CvUnit::area() const; CvPlot::waterArea(bool) const; CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::getUnitType() const; CvUnitAI::AI_setUnitAIType(UnitAITypes); CvUnitAI::AI_assaultSeaMove(); CvPlayerAI::AI_unitTargetMissionAIs(CvUnit*, MissionAITypes, CvSelectionGroup*) const; CvUnitAI::AI_settlerSeaFerry(); CvSelectionGroup::isFull(); CvUnit::cargoSpace() const; CvUnit::getCargo() const; CvUnitAI::AI_pickup(UnitAITypes, bool, int); CvGame::getGameTurn(); CvGlobals::getGame(); CvGlobals::getInstance(); CvUnit::getGameTurnCreated() const; CvPlayerAI::AI_totalAreaUnitAIs(CvArea*, UnitAITypes) const; CvPlot::area() const; CvPlot::getPlotCity() const; CvUnitAI::AI_explore(); PUF_isFiniteRange(CvUnit const*, int, int); PUF_isAvailableUnitAITypeGroupie(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvPlayerAI::AI_bestCityUnitAIValue(UnitAITypes, CvCity*, UnitTypes*) const; CvUnitAI::AI_getUnitAIType() const; CvPlayerAI::AI_unitImpassableCount(UnitTypes) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getUnitClassType() const; CvUnit::upgradeAvailable(UnitTypes, UnitClassTypes, int) const; CvUnit::scrap(); CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvUnitAI::AI_exploreSeaMove(); CvUnitAI::AI_spySeaMove(); CvUnitAI::AI_missionarySeaMove(); CvUnitAI::AI_attackSeaMove()

## CvUnitAI::AI_attackAirMove() [10521] CvUnitAI.cpp:8690-9030 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    8708: if( plot()->isCoastalLand(GC.getMIN_WATER_SIZE_FOR_OCEAN()) )
    8713: if( pCity != NULL )
    8715: if( pCity->getDefenseModifier(true) < 40 )
    8720: if( pCity->getOccupationTimer() > 1 )
    8726: if( iAttackAirCount > iDefenders )
    8728: if (AI_airOffensiveCity())
    8730: return;
    8735: if (plot()->isCity(true))
    8740: if (iEnemyOffense > iOurDefense || iOurDefense == 0)
    8743: if (AI_airOffensiveCity())
    8745: return;
    8748: if( canAirDefend() )
    8750: if (AI_airDefensiveCity())
    8752: return;
    8756: else if( iEnemyOffense > iOurDefense/3 )
    8758: if( getDamage() == 0 )
    8760: if( collateralDamage() == 0 && canAirDefend() )
    8762: if (pCity != NULL)
    8765: if( !(pCity->AI_isAirDefended(true,-1)) )
    8768: return;
    8774: if (AI_defendBaseAirStrike())
    8776: return;
    8779: if (AI_defensiveAirStrike())
    8781: return;
    8784: if (AI_airStrike())
    8786: return;
    8790: if (AI_airOffensiveCity())
    8792: return;
    8795: if( canAirDefend() )
    8797: if (AI_airDefensiveCity())
    8799: return;
    8804: if( healTurns(plot()) > 1 )
    8807: if (AI_airOffensiveCity())
    8809: return;
    8812: if( canAirDefend() )
    8814: if (AI_airDefensiveCity())
    8816: return;
    8824: if( getDamage() > 0 )
    8826: if (((100*currHitPoints()) / maxHitPoints()) < 40)
    8829: return;
    8831: else
    8835: for (iDX = -(iSearchRange); iDX <= iSearchRange; iDX++)
    8837: if (!bSkiesClear) break;
    8838: for (iDY = -(iSearchRange); iDY <= iSearchRange; iDY++)
    8842: if (pLoopPlot != NULL)
    8844: if (bestInterceptor(pLoopPlot) != NULL)
    8847: break;
    8853: if (!bSkiesClear)
    8856: return;
    8868: if (iCarrierValue > 0)
    8871: if (iCarriers > 0)
    8875: if (eBestCarrierUnit != NO_UNIT)
    8878: if (kPlayer.AI_totalUnitAIs(UNITAI_CARRIER_AIR) < iCarrierAirNeeded)
    8882: return;
    8889: if (iDefenseValue > iAttackValue)
    8891: if (kPlayer.AI_bestAreaUnitAIValue(UNITAI_ATTACK_AIR, pArea) > iAttackValue)
    8895: return;
    8946: if( pArea != NULL )
    8951: if (GC.getGameINLINE().getSorenRandNum(bDefensive ? 3 : 6, "AI Air Attack Move") == 0)
    8953: if( AI_defensiveAirStrike() )
    8955: return;
    8959: if (GC.getGameINLINE().getSorenRandNum(4, "AI Air Attack Move") == 0)
    8962: if (AI_travelToUpgradeCity())
    8964: return;
    8969: if (AI_airBombDefenses())
    8971: return;
    8974: if (GC.getGameINLINE().getSorenRandNum(bDefensive ? 6 : 4, "AI Air Attack Move") == 0)
    8976: if (AI_airBombPlots())
    8978: return;
    8982: if (AI_airStrike())
    8984: return;
    8987: if (canAirAttack())
    8989: if (AI_airOffensiveCity())
    8991: return;
    8994: else
    8996: if( canAirDefend() )
    8998: if (AI_airDefensiveCity())
    9000: return;
    9007: if (canAirDefend())
    9009: if( bDefensive || GC.getGameINLINE().getSorenRandNum(2, "AI Air Attack Move") == 0 )
    9012: return;
    9016: if (canRecon(plot()))
    9018: if (AI_exploreAir())
    9020: return;
    9029: return;
    calls: CvPlot::getPlotCity() const; CvUnit::plot() const; PUF_canDefend(CvUnit const*, int, int); CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvPlot::getOwner() const; PUF_canAirAttack(CvUnit const*, int, int); CvUnit::getTeam() const; PUF_isUnitAIType(CvUnit const*, int, int); CvGlobals::getMIN_WATER_SIZE_FOR_OCEAN(); CvGlobals::getInstance(); CvPlot::isCoastalLand(int) const; CvCity::getDefenseModifier(bool) const; CvCity::getOccupationTimer() const; CvUnitAI::AI_airOffensiveCity(); CvPlot::isCity(bool, TeamTypes) const; CvTeamAI::AI_getOurPlotStrength(CvPlot*, int, bool, bool, bool); CvTeamAI::getTeam(TeamTypes); CvPlayerAI::AI_getEnemyPlotStrength(CvPlot*, int, bool, bool) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::canAirDefend(CvPlot const*) const; CvUnitAI::AI_airDefensiveCity(); CvUnit::getDamage() const; CvUnit::collateralDamage() const; CvCity::AI_isAirDefended(…); CvSelectionGroup::pushMission(MissionTypes, int, int, int, bool, bool, MissionAITypes, CvPlot*, CvUnit*); CvUnit::getGroup() const; CvUnitAI::AI_defendBaseAirStrike(); CvUnitAI::AI_defensiveAirStrike(); CvUnitAI::AI_airStrike(); CvUnit::healTurns(CvPlot const*) const; CvUnit::maxHitPoints() const; CvUnit::currHitPoints() const; CvUnit::airRange() const; plotXY(int, int, int, int); CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvUnit::bestInterceptor(CvPlot const*) const; CvUnit::area() const; CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const; CvUnit::getUnitType() const; CvPlayerAI::AI_totalUnitAIs(UnitAITypes) const; CvPlayerAI::AI_bestAreaUnitAIValue(UnitAITypes, CvArea*, UnitTypes*) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getCargoSpace() const; CvUnitAI::AI_setUnitAIType(UnitAITypes); CvArea::getAreaAIType(TeamTypes) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getGameINLINE(); CvUnitAI::AI_travelToUpgradeCity(); CvUnitAI::AI_airBombDefenses(); CvUnitAI::AI_airBombPlots(); CvUnit::canAirAttack() const; CvUnit::canRecon(CvPlot const*) const; CvUnitAI::AI_exploreAir(); CvCityAI::AI_isAirDefended(bool, int)

## CvPlayer::addFreeUnitAI(UnitAITypes, int) [7428] CvPlayer.cpp:1943-1998 (caller, 2 up, from CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const)
    1954: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    1958: if (eLoopUnit != NO_UNIT)
    1960: if (canTrain(eLoopUnit))
    1964: if (GC.getUnitInfo(eLoopUnit).getPrereqAndBonus() != NO_BONUS)
    1969: for (iJ = 0; iJ < GC.getNUM_UNIT_PREREQ_OR_BONUSES(); iJ++)
    1971: if (GC.getUnitInfo(eLoopUnit).getPrereqOrBonuses(iJ) != NO_BONUS)
    1977: if (bValid)
    1981: if (iValue > iBestValue)
    1991: if (eBestUnit != NO_UNIT)
    1993: for (iI = 0; iI < iCount; iI++)
    calls: CvGlobals::getNumUnitClassInfos(); CvGlobals::getInstance(); CvGlobals::getCivilizationInfo(CivilizationTypes); CvCivilizationInfo::getCivilizationUnits(int) const; CvPlayer::getCivilizationType() const; CvPlayer::canTrain(UnitTypes, bool, bool, bool) const; CvGlobals::getUnitInfo(UnitTypes); CvUnitInfo::getPrereqAndBonus() const; CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES(); CvUnitInfo::getPrereqOrBonuses(int) const; CvPlayer::AI_unitValue(…); CvPlayer::addFreeUnit(UnitTypes, UnitAITypes); CvPlayerAI::AI_unitValue(UnitTypes, UnitAITypes, CvArea*) const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CyInfoPythonInterface1() [12154] CyInfoInterface1.cpp:10-729 (caller, 1 up)
    CyPlayer::AI_unitValue(int, int, CyArea*) [12508] CyPlayer.cpp:2315-2317 (caller, 2 up)
    DLLPublishToPython() [1541] CvDLLPython.cpp:50-99 (caller, 2 up)