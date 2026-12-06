# Query: what getDefineINT returns for a define not loaded

From CvGlobals::getDefineINT(char const*) const; callees to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

## CvGlobals::getDefineINT(char const*) const [3395] CvGlobals.cpp:3110-3114 (depth 0)
    3113: return iReturn;
    calls: CvGlobals::getDefinesVarSystem(); CvGlobals::getInstance(); FVariableSystem::GetValue(char const*, int&) const

## FVariableSystem::GetValue(char const*, int&) const [13898] FVariableSystem.inl:316-328 (depth 1, from CvGlobals::getDefineINT(char const*) const)
    320: if ( iIterator == m_mapVariableMap.end())
    322: return false;
    327: return true;

## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)
    CvGlobals::getDefinesVarSystem() [3391] CvGlobals.cpp:2885-2887 (depth 1)
    CvGlobals::getInstance() [3825] CvGlobals.h:1571-1573 (depth 1)