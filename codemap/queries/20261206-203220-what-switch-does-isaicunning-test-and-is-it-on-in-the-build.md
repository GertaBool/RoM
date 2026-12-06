# Query: What switch does isAICunning test, and is it on in the build?

From isAICunning(int); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): isAICunning(int) [2763] (4 below)

## isAICunning(int) [2763] CvGameCoreUtils.cpp:6-8 (depth 0)
    7: return (GC.getDefineINT("AI_CUNNING_FLAGS") & iFlag) != 0;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance()
