# Query: what makes a building class a world wonder

From isWorldWonderClass(BuildingClassTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): isWorldWonderClass(BuildingClassTypes) [2769] (3 below)

## isWorldWonderClass(BuildingClassTypes) [2769] CvGameCoreUtils.cpp:633-635 (depth 0)
    634: return (GC.getBuildingClassInfo(eBuildingClass).getMaxGlobalInstances() != -1);
    calls: CvGlobals::getBuildingClassInfo(BuildingClassTypes); CvGlobals::getInstance(); CvBuildingClassInfo::getMaxGlobalInstances() const
