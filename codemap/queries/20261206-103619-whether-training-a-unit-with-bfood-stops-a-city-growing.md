# Query: whether training a unit with bFood stops a city growing

From CvCity::isFoodProduction() const, CvCity::isFoodProduction(UnitTypes) const, CvCity::foodDifference(bool) const, CvCity::getCurrentProductionDifference(bool, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvCity::isFoodProduction() const [603] (11 below); CvCity::isFoodProduction(UnitTypes) const [604] (8 below); CvCity::foodDifference(bool) const [703] (225 below); CvCity::getCurrentProductionDifference(bool, bool) const [627] (331 below)

## CvCity::isFoodProduction() const [603] CvCity.cpp:3244-3267 (depth 0)
    3247: if (pOrderNode != NULL)
    3249: switch (pOrderNode->m_data.eOrderType)
    3251: case ORDER_TRAIN:
    3252: return isFoodProduction((UnitTypes)(pOrderNode->m_data.iData1));
    3253: break;
    3255: case ORDER_CONSTRUCT:
    3256: case ORDER_CREATE:
    3257: case ORDER_MAINTAIN:
    3258: break;
    3260: default:
    3262: break;
    3266: return false;
    calls: CvCity::headOrderQueueNode() const; CvCity::isFoodProduction(UnitTypes) const

## CvCity::isFoodProduction(UnitTypes) const [604] CvCity.cpp:3271-3286 (depth 0)
    3272: if (GC.getUnitInfo(eUnit).isFoodProduction())
    3274: return true;
    3277: if (GET_PLAYER(getOwnerINLINE()).isMilitaryFoodProduction())
    3279: if (GC.getUnitInfo(eUnit).isMilitaryProduction())
    3281: return true;
    3285: return false;
    calls: CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::isFoodProduction() const; CvCity::getOwnerINLINE() const; CvPlayer::isMilitaryFoodProduction() const; CvPlayerAI::getPlayer(PlayerTypes); CvUnitInfo::isMilitaryProduction() const

## CvCity::foodDifference(bool) const [703] CvCity.cpp:5403-5429 (depth 0)
    5406: if (isDisorder())
    5408: return 0;
    5411: if (isFoodProduction())
    5415: else
    5420: if (bBottom)
    5422: if ((getPopulation() == 1) && (getFood() == 0))
    5428: return iDifference;
    calls: CvCity::isDisorder() const; CvCity::isFoodProduction() const; CvCity::foodConsumption(bool, int) const; CvCity::getYieldRate(YieldTypes) const; CvCity::getPopulation() const; CvCity::getFood() const

## CvCity::getCurrentProductionDifference(bool, bool) const [627] CvCity.cpp:3815-3817 (depth 0)
    3816: return getProductionDifference(getProductionNeeded(), getProduction(), getProductionModifier(), (!bIgnoreFood && isFoodProduction()), bOverflow);
    calls: CvCity::isFoodProduction() const; CvCity::getProduction() const; CvCity::getProductionNeeded() const; CvCity::getProductionModifier() const; CvCity::getProductionDifference(int, int, int, bool, bool) const
