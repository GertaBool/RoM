# Query: how allUpgradesAvailable decides that a unit's upgrades are all available (recursion through upgrade classes)

From CvCity::allUpgradesAvailable(UnitTypes, int) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvCity::allUpgradesAvailable(UnitTypes, int) const [574] (216 below)

## CvCity::allUpgradesAvailable(UnitTypes, int) const [574] CvCity.cpp:2060-2139 (depth 0)
    2078: if (iUpgradeCount > GC.getNumUnitClassInfos())
    2080: return NO_UNIT;
    2089: for (iI = 0; iI < GC.getNumUnitClassInfos(); iI++)
    2091: if (kUnit.getUpgradeUnitClass(iI))
    2098: if (eLoopUnit != NO_UNIT)
    2104: if (eTempUnit != NO_UNIT)
    2109: else
    2117: if (iUpgradeCount > 0)
    2119: if (bUpgradeFound && bUpgradeAvailable)
    2122: return eUpgradeUnit;
    2125: if (canTrain(eUnit, false, false, false, true))
    2127: return eUnit;
    2130: else
    2132: if (bUpgradeFound && !bUpgradeUnavailable)
    2134: return eUpgradeUnit;
    2138: return NO_UNIT;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvCity::getCivilizationType() const; CvGlobals::getCivilizationInfo(CivilizationTypes); CvGlobals::getNumUnitClassInfos(); CvUnitInfo::getUpgradeUnitClass(int) const; CvCivilizationInfo::getCivilizationUnits(int) const; CvCity::allUpgradesAvailable(UnitTypes, int) const; CvCity::canTrain(UnitTypes, bool, bool, bool, bool) const
