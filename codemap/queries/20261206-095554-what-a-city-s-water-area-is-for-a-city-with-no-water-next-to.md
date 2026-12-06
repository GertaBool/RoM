# Query: what a city's water area is for a city with no water next to it, as Python reads it

From CyCity::waterArea(); callees to depth 3. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 22 functions.

Not expanded (calls below depth 3): CvMap::plotSorenINLINE(int, int) const [6670] (2 below); CvPlot::isWater() const [8351] (1 below); CvPlot::area() const [8298] (31 below); plotDirection(int, int, DirectionTypes) [2794] (12 below); CvPlot::isImpassable() const [8289] (9 below)

## CyCity::waterArea() [11509] CyCity.cpp:937-939 (depth 0)
    938: return m_pCity ? new CyArea(m_pCity->waterArea()) : NULL;
    calls: CvCity::waterArea(bool) const; operator new(unsigned int); CyArea::CyArea(CvArea*); operator delete(void*)

## operator new(unsigned int) [2593] CvGameCoreDLL.cpp:15-21 (depth 1, from CyCity::waterArea())
    16: if (gDLL)
    18: return gDLL->newMem(size, __FILE__, __LINE__);
    20: return malloc(size);
    calls: CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvDLLUtilityIFaceBase::newMem(…)

## operator delete(void*) [2594] CvGameCoreDLL.cpp:24-33 (depth 1, from CyCity::waterArea())
    25: if (gDLL)
    29: else
    calls: CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvDLLUtilityIFaceBase::delMem(…)

## CvPlot::waterArea(bool) const [8299] CvPlot.cpp:4326-4372 (depth 2, from CvCity::waterArea(bool) const)
    4333: if (isWater())
    4335: return area();
    4341: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    4345: if (pAdjacentPlot != NULL)
    4355: if (pAdjacentPlot->isWater() && (!bNoImpassable || !(pAdjacentPlot->isImpassable())))
    4362: if (iValue > iBestValue)
    4371: return pBestArea;
    calls: CvPlot::isWater() const; CvPlot::area() const; plotDirection(int, int, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::isImpassable() const; CvArea::getNumTiles() const

## CvMap::plotSorenINLINE(int, int) const [6670] CvMap.h:239-245 (depth 3, from CvCity::plot() const)
    240: if ((iX == INVALID_PLOT_COORD) || (iY == INVALID_PLOT_COORD))
    242: return NULL;
    244: return &(m_pMapPlots[plotNumINLINE(iX, iY)]);
    calls: CvMap::plotNumINLINE(int, int) const

## CvPlot::area() const [8298] CvPlot.cpp:4306-4313 (depth 3, from CvPlot::waterArea(bool) const)
    4307: if(m_pPlotArea == NULL)
    4312: return m_pPlotArea;
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::getArea(int); CvPlot::getArea() const

## plotDirection(int, int, DirectionTypes) [2794] CvGameCoreUtils.h:176-185 (depth 3, from CvPlot::waterArea(bool) const)
    177: if(eDirection == NO_DIRECTION)
    179: return GC.getMapINLINE().plotINLINE(iX, iY);
    181: else
    183: return GC.getMapINLINE().plotINLINE((iX + GC.getPlotDirectionX()[eDirection]), (iY + GC.getPlotDirectionY()[eDirection]));
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::plotINLINE(int, int) const; CvGlobals::getPlotDirectionX(); CvGlobals::getPlotDirectionY()

## CvPlot::isImpassable() const [8289] CvPlot.cpp:4206-4218 (depth 3, from CvPlot::waterArea(bool) const)
    4207: if (isPeak())
    4209: return true;
    4212: if (getTerrainType() == NO_TERRAIN)
    4214: return false;
    4217: return ((getFeatureType() == NO_FEATURE) ? GC.getTerrainInfo(getTerrainType()).isImpassable() : GC.getFeatureInfo(getFeatureType()).isImpassable());
    calls: CvPlot::isPeak() const; CvPlot::getTerrainType() const; CvGlobals::getTerrainInfo(TerrainTypes); CvGlobals::getFeatureInfo(FeatureTypes); CvGlobals::getInstance(); CvFeatureInfo::isImpassable() const; CvTerrainInfo::isImpassable() const; CvPlot::getFeatureType() const

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvCity::waterArea(bool) const [745] CvCity.cpp:5903-5905 (depth 1)
    CyArea::CyArea(CvArea*) [10961] CyArea.cpp:14-15 (depth 1)
    CvCity::plot() const [739] CvCity.cpp:5864-5866 (depth 2)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 2)
    CvGlobals::getDLLIFace() [3828] CvGlobals.h:937-937 (depth 2)
    CvDLLUtilityIFaceBase::newMem(…) [1680] not in the DLL (depth 2)
    CvDLLUtilityIFaceBase::delMem(…) [1679] not in the DLL (depth 2)
    CvCity::getX_INLINE() const [1120] CvCity.h:323-325 (depth 3)
    CvCity::getY_INLINE() const [1121] CvCity.h:330-332 (depth 3)
    CvGlobals::getMapINLINE() [3826] CvGlobals.h:176-176 (depth 3)
    CvPlot::isWater() const [8351] CvPlot.cpp:5275-5277 (depth 3)
    CvPlot::getX_INLINE() const [8510] CvPlot.h:263-265 (depth 3)
    CvPlot::getY_INLINE() const [8511] CvPlot.h:270-272 (depth 3)
    CvArea::getNumTiles() const [135] CvArea.cpp:353-355 (depth 3)