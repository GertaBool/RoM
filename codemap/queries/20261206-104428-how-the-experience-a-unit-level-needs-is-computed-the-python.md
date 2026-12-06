# Query: how the experience a unit level needs is computed (the Python getExperienceNeeded call)

From calculateExperience(int, PlayerTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): calculateExperience(int, PlayerTypes) [2716] (9 below)

## calculateExperience(int, PlayerTypes) [2716] CvGameCoreUtils.cpp:3305-3318 (depth 0)
    3317: return (int)lExperienceNeeded;
    calls: CyArgsList::CyArgsList(); CyArgsList::add(int); CvDLLPythonIFaceBase::callFunction(…); CvDLLUtilityIFaceBase::getPythonIFace(…); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CyArgsList::makeFunctionArgs()
