# Query: When does a plot count as a river plot (isRiver): which river edges of the plot and of its neighbours make a river crossing?

From CvPlot::isRiver() const, CvPlot::updateRiverCrossing(DirectionTypes), CvPlot::updateRiverCrossing(); callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 13 functions.

Not expanded (calls below depth 1): plotDirection(int, int, DirectionTypes) [2794] (12 below); CvPlot::isWater() const [8351] (1 below); operator new[](unsigned int) [2595] (3 below)

## CvPlot::isRiver() const [8198] CvPlot.cpp:1712-1714 (depth 0)
    1713: return (getRiverCrossingCount() > 0);
    calls: CvPlot::getRiverCrossingCount() const

## CvPlot::updateRiverCrossing(DirectionTypes) [8436] CvPlot.cpp:7534-7674 (depth 0)
    7550: if ((NULL == pPlot || !pPlot->isWater()) && !isWater())
    7552: switch (eIndex)
    7554: case DIRECTION_NORTH:
    7555: if (pPlot != NULL)
    7559: break;
    7561: case DIRECTION_NORTHEAST:
    7563: break;
    7565: case DIRECTION_EAST:
    7567: break;
    7569: case DIRECTION_SOUTHEAST:
    7571: break;
    7573: case DIRECTION_SOUTH:
    7575: break;
    7577: case DIRECTION_SOUTHWEST:
    7579: break;
    7581: case DIRECTION_WEST:
    7582: if (pPlot != NULL)
    7586: break;
    7588: case DIRECTION_NORTHWEST:
    7590: break;
    7592: default:
    7594: break;
    7597: if (pCornerPlot != NULL)
    7604: if (pSouthWestPlot && pNorthWestPlot && pSouthEastPlot && pNorthEastPlot)
    7606: if (pSouthWestPlot->isWOfRiver() && pNorthWestPlot->isWOfRiver())
    7610: else if (pNorthEastPlot->isNOfRiver() && pNorthWestPlot->isNOfRiver())
    7614: else if ((eIndex == DIRECTION_NORTHEAST) || (eIndex == DIRECTION_SOUTHWEST))
    7616: if (pNorthEastPlot->isNOfRiver() && (pNorthWestPlot->isWOfRiver() || pNorthWestPlot->isWater()))
    7620: else if ((pNorthEastPlot->isNOfRiver() || pSouthEastPlot->isWater()) && pNorthWestPlot->isWOfRiver())
    7624: else if (pSouthWestPlot->isWOfRiver() && (pNorthWestPlot->isNOfRiver() || pNorthWestPlot->isWater()))
    7628: else if ((pSouthWestPlot->isWOfRiver() || pSouthEastPlot->isWater()) && pNorthWestPlot->isNOfRiver())
    7633: else
    7637: if (pNorthWestPlot->isNOfRiver() && (pNorthWestPlot->isWOfRiver() || pNorthEastPlot->isWater()))
    7641: else if ((pNorthWestPlot->isNOfRiver() || pSouthWestPlot->isWater()) && pNorthWestPlot->isWOfRiver())
    7645: else if (pNorthEastPlot->isNOfRiver() && (pSouthWestPlot->isWOfRiver() || pSouthWestPlot->isWater()))
    7649: else if ((pNorthEastPlot->isNOfRiver() || pNorthEastPlot->isWater()) && pSouthWestPlot->isWOfRiver())
    7659: if (isRiverCrossing(eIndex) != bValid)
    7661: if (NULL == m_abRiverCrossing)
    7664: for (int iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    7672: changeRiverCrossingCount((isRiverCrossing(eIndex)) ? 1 : -1);
    calls: plotDirection(int, int, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::isWater() const; CvPlot::isNOfRiver() const; CvPlot::isWOfRiver() const; CvPlot::isRiverCrossing(DirectionTypes) const; operator new[](unsigned int); CvPlot::changeRiverCrossingCount(int)

## CvPlot::updateRiverCrossing() [8437] CvPlot.cpp:7678-7685 (depth 0)
    7681: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    calls: CvPlot::updateRiverCrossing(DirectionTypes)

## plotDirection(int, int, DirectionTypes) [2794] CvGameCoreUtils.h:176-185 (depth 1, from CvPlot::updateRiverCrossing(DirectionTypes))
    177: if(eDirection == NO_DIRECTION)
    179: return GC.getMapINLINE().plotINLINE(iX, iY);
    181: else
    183: return GC.getMapINLINE().plotINLINE((iX + GC.getPlotDirectionX()[eDirection]), (iY + GC.getPlotDirectionY()[eDirection]));
    calls: CvGlobals::getInstance(); CvGlobals::getMapINLINE(); CvMap::plotINLINE(int, int) const; CvGlobals::getPlotDirectionX(); CvGlobals::getPlotDirectionY()

## CvPlot::isRiverCrossing(DirectionTypes) const [8435] CvPlot.cpp:7516-7530 (depth 1, from CvPlot::updateRiverCrossing(DirectionTypes))
    7519: if (eIndex == NO_DIRECTION)
    7521: return false;
    7524: if (NULL == m_abRiverCrossing)
    7526: return false;
    7529: return m_abRiverCrossing[eIndex];

## operator new[](unsigned int) [2595] CvGameCoreDLL.cpp:36-40 (depth 1, from CvPlot::updateRiverCrossing(DirectionTypes))
    37: if (gDLL)
    38: return gDLL->newMemArray(size, __FILE__, __LINE__);
    39: return malloc(size);
    calls: CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvDLLUtilityIFaceBase::newMemArray(…)

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvPlot::getRiverCrossingCount() const [8391] CvPlot.cpp:6266-6268 (depth 1)
    CvPlot::getX_INLINE() const [8510] CvPlot.h:263-265 (depth 1)
    CvPlot::getY_INLINE() const [8511] CvPlot.h:270-272 (depth 1)
    CvPlot::isWater() const [8351] CvPlot.cpp:5275-5277 (depth 1)
    CvPlot::isNOfRiver() const [8327] CvPlot.cpp:4610-4612 (depth 1)
    CvPlot::isWOfRiver() const [8329] CvPlot.cpp:4657-4659 (depth 1)
    CvPlot::changeRiverCrossingCount(int) [8392] CvPlot.cpp:6272-6275 (depth 1)