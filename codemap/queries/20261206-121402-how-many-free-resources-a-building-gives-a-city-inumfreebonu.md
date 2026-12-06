# Query: how many free resources a building gives a city (iNumFreeBonuses -1)

From CvGame::getNumFreeBonuses(BuildingTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvGame::getNumFreeBonuses(BuildingTypes) [2305] (9 below)

## CvGame::getNumFreeBonuses(BuildingTypes) [2305] CvGame.cpp:4257-4266 (depth 0)
    4258: if (GC.getBuildingInfo(eBuilding).getNumFreeBonuses() == -1)
    4260: return GC.getWorldInfo(GC.getMapINLINE().getWorldSize()).getNumFreeBuildingBonuses();
    4262: else
    4264: return GC.getBuildingInfo(eBuilding).getNumFreeBonuses();
    calls: CvGlobals::getBuildingInfo(BuildingTypes); CvGlobals::getInstance(); CvBuildingInfo::getNumFreeBonuses() const; CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getNumFreeBuildingBonuses() const; CvMap::getWorldSize()
