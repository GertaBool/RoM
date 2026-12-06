# Query: which plots are impassable for the trade network

From CvPlot::isImpassable() const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlot::isImpassable() const [8289] (9 below)

## CvPlot::isImpassable() const [8289] CvPlot.cpp:4206-4218 (depth 0)
    4207: if (isPeak())
    4209: return true;
    4212: if (getTerrainType() == NO_TERRAIN)
    4214: return false;
    4217: return ((getFeatureType() == NO_FEATURE) ? GC.getTerrainInfo(getTerrainType()).isImpassable() : GC.getFeatureInfo(getFeatureType()).isImpassable());
    calls: CvPlot::isPeak() const; CvPlot::getTerrainType() const; CvGlobals::getTerrainInfo(TerrainTypes); CvGlobals::getFeatureInfo(FeatureTypes); CvGlobals::getInstance(); CvFeatureInfo::isImpassable() const; CvTerrainInfo::isImpassable() const; CvPlot::getFeatureType() const
