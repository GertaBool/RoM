# Query: where AI_totalWaterAreaUnitAIs reads through its area argument

From CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const; callees to depth 2. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 34 functions.

Not expanded (calls below depth 2): FFreeListArrayBase<CvCityAI>::endIter(int*) const [13565] (5 below); FFreeListArrayBase<CvCityAI>::nextIter(int*) const [13558] (4 below); FFreeListArrayBase<CvCityAI>::prevIter(int*) const [13572] (3 below); CvPlot::waterArea(bool) const [8299] (56 below); CvMap::plotSorenINLINE(int, int) const [6670] (2 below); CvPlot::headUnitNode() const [8480] (1 below); getUnit(IDInfo) [2677] (29 below); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const [8478] (1 below); CvUnit::getTeam() const [9923] (3 below); CvCity::headOrderQueueNode() const [493] (1 below); CvCity::nextOrderQueueNode(CLLNode<OrderData>*) const [492] (1 below)

## CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const [7833] CvPlayerAI.cpp:12540-12569 (depth 0)
    12548: for (iI = 0; iI < MAX_PLAYERS; iI++)
    12550: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    12552: for (pLoopCity = GET_PLAYER((PlayerTypes)iI).firstCity(&iLoop); pLoopCity != NULL; pLoopCity = GET_PLAYER((PlayerTypes)iI).nextCity(&iLoop))
    12554: if (pLoopCity->waterArea() == pArea)
    12558: if (pLoopCity->getOwnerINLINE() == getID())
    12568: return iCount;
    calls: CvPlayerAI::AI_totalAreaUnitAIs(CvArea*, UnitAITypes) const; CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::waterArea(bool) const; CvCity::plot() const; PUF_isUnitAIType(CvUnit const*, int, int); CvPlayer::getID() const; CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvCity::getOwnerINLINE() const; CvCity::getNumTrainUnitAI(UnitAITypes) const

## CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const [8246] CvPlot.cpp:3499-3529 (depth 1, from CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const)
    3508: while (pUnitNode != NULL)
    3513: if ((eOwner == NO_PLAYER) || (pLoopUnit->getOwnerINLINE() == eOwner))
    3515: if ((eTeam == NO_TEAM) || (pLoopUnit->getTeam() == eTeam))
    3517: if ((funcA == NULL) || funcA(pLoopUnit, iData1A, iData2A))
    3519: if ((funcB == NULL) || funcB(pLoopUnit, iData1B, iData2B))
    3528: return iCount;
    calls: CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::getOwnerINLINE() const; CvUnit::getTeam() const

## CvCity::getNumTrainUnitAI(UnitAITypes) const [608] CvCity.cpp:3365-3384 (depth 1, from CvPlayerAI::AI_totalWaterAreaUnitAIs(CvArea*, UnitAITypes) const)
    3370: while (pOrderNode != NULL)
    3372: if (pOrderNode->m_data.eOrderType == ORDER_TRAIN)
    3374: if (pOrderNode->m_data.iData2 == eUnitAI)
    3383: return iCount;
    calls: CvCity::headOrderQueueNode() const; CvCity::nextOrderQueueNode(CLLNode<OrderData>*) const

## FFreeListArrayBase<CvCityAI>::nextIter(int*) const [13558] FFreeListArrayBase.h:104-115 (depth 2, from CvPlayer::nextCity(int*, bool) const)
    105: for( ; (*pIterIdx)<getIndexAfterLast(); (*pIterIdx)++)
    108: if (pObj)
    111: return pObj;
    114: return NULL;
    calls: FFreeListArrayBase<CvCityAI>::getIndexAfterLast() const; FFreeListArrayBase<CvCityAI>::getAt(…); FFreeListTrashArray<CvCityAI>::getAt(int) const

## FFreeListArrayBase<CvCityAI>::prevIter(int*) const [13572] FFreeListArrayBase.h:128-139 (depth 2, from CvPlayer::nextCity(int*, bool) const)
    129: for( ; (*pIterIdx)>=0; (*pIterIdx)--)
    132: if (pObj)
    135: return pObj;
    138: return NULL;
    calls: FFreeListArrayBase<CvCityAI>::getAt(…); FFreeListTrashArray<CvCityAI>::getAt(int) const

## CvPlot::waterArea(bool) const [8299] CvPlot.cpp:4326-4372 (depth 2, from CvCity::waterArea(bool) const)
    4333: if (isWater())
    4335: return area();
    4341: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    4345: if (pAdjacentPlot != NULL)
    4355: if (pAdjacentPlot->isWater() && (!bNoImpassable || !(pAdjacentPlot->isImpassable())))
    4362: if (iValue > iBestValue)
    4371: return pBestArea;
    calls: CvPlot::isWater() const; CvPlot::area() const; plotDirection(int, int, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::isImpassable() const; CvArea::getNumTiles() const

## CvMap::plotSorenINLINE(int, int) const [6670] CvMap.h:239-245 (depth 2, from CvCity::plot() const)
    240: if ((iX == INVALID_PLOT_COORD) || (iY == INVALID_PLOT_COORD))
    242: return NULL;
    244: return &(m_pMapPlots[plotNumINLINE(iX, iY)]);
    calls: CvMap::plotNumINLINE(int, int) const

## getUnit(IDInfo) [2677] CvGameCoreUtils.cpp:212-219 (depth 2, from CvPlot::plotCount(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const)
    213: if ((unit.eOwner >= 0) && unit.eOwner < MAX_PLAYERS)
    215: return (GET_PLAYER((PlayerTypes)unit.eOwner).getUnit(unit.iID));
    218: return NULL;
    calls: CvPlayer::getUnit(int) const; CvPlayerAI::getPlayer(PlayerTypes)

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvPlayerAI::AI_totalAreaUnitAIs(CvArea*, UnitAITypes) const [7832] CvPlayerAI.cpp:12534-12536 (depth 1)
    CvPlayer::isAlive() const [7147] CvPlayer.cpp:11806-11808 (depth 1)
    CvPlayerAI::getPlayer(PlayerTypes) [8150] CvPlayerAI.h:129-133 (depth 1)
    CvPlayer::firstCity(int*, bool) const [7322] CvPlayer.cpp:14813-14815 (depth 1)
    CvPlayer::nextCity(int*, bool) const [7323] CvPlayer.cpp:14819-14821 (depth 1)
    CvCity::waterArea(bool) const [745] CvCity.cpp:5903-5905 (depth 1)
    CvCity::plot() const [739] CvCity.cpp:5864-5866 (depth 1)
    PUF_isUnitAIType(CvUnit const*, int, int) [2656] CvGameCoreUtils.cpp:1560-1563 (depth 1)
    CvPlayer::getID() const [7167] CvPlayer.cpp:12603-12605 (depth 1)
    CvCity::getOwnerINLINE() const [1122] CvCity.h:705-707 (depth 1)
    CvArea::getNumTrainAIUnits(PlayerTypes, UnitAITypes) const [185] CvArea.cpp:824-830 (depth 2)
    CvArea::getNumAIUnits(PlayerTypes, UnitAITypes) const [187] CvArea.cpp:845-851 (depth 2)
    FFreeListArrayBase<CvCityAI>::endIter(int*) const [13565] FFreeListArrayBase.h:120-123 (depth 2)
    FFreeListArrayBase<CvCityAI>::beginIter(int*) const [13670] FFreeListArrayBase.h:96-99 (depth 2)
    CvCity::getX_INLINE() const [1120] CvCity.h:323-325 (depth 2)
    CvCity::getY_INLINE() const [1121] CvCity.h:330-332 (depth 2)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 2)
    CvGlobals::getMapINLINE() [3826] CvGlobals.h:176-176 (depth 2)
    CvUnit::AI_getUnitAIType(…) [10315] not in the DLL (depth 2)
    CvUnitAI::AI_getUnitAIType() const [10343] CvUnitAI.cpp:1256-1258 (depth 2)
    CvPlot::headUnitNode() const [8480] CvPlot.cpp:8742-8744 (depth 2)
    CvPlot::nextUnitNode(CLLNode<IDInfo>*) const [8478] CvPlot.cpp:8730-8732 (depth 2)
    CvUnit::getOwnerINLINE() const [10302] CvUnit.h:688-690 (depth 2)
    CvUnit::getTeam() const [9923] CvUnit.cpp:12271-12273 (depth 2)
    CvCity::headOrderQueueNode() const [493] CvCity.cpp:13442-13444 (depth 2)
    CvCity::nextOrderQueueNode(CLLNode<OrderData>*) const [492] CvCity.cpp:13436-13438 (depth 2)