# Query: which define the doubled cannot spread religion getter reads

From CvGlobals::cacheGlobals(), CvGlobals::getUSE_USE_CANNOT_SPREAD_RELIGION_CALLBACK(); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvGlobals::cacheGlobals() [3392] (9 below)

## CvGlobals::cacheGlobals() [3392] CvGlobals.cpp:2890-3072 (depth 0)
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getDefineFLOAT(char const*) const; CvGlobals::getDefineINT(char const*, int) const

## CvGlobals::getUSE_USE_CANNOT_SPREAD_RELIGION_CALLBACK() [3468] CvGlobals.cpp:3484-3486 (depth 0)
    3485: return m_iUSE_USE_CANNOT_SPREAD_RELIGION_CALLBACK;
