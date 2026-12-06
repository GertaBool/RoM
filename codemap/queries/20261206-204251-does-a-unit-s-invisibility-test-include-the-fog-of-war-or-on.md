# Query: Does a unit's invisibility test include the fog of war or only invisibility types?

From CvUnit::isInvisible(TeamTypes, bool, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvUnit::isInvisible(TeamTypes, bool, bool) const [9730] (51 below)

## CvUnit::isInvisible(TeamTypes, bool, bool) const [9730] CvUnit.cpp:10071-10098 (depth 0)
    10072: if (bDebug && GC.getGameINLINE().isDebugMode())
    10074: return false;
    10077: if (getTeam() == eTeam)
    10079: return false;
    10082: if (alwaysInvisible())
    10084: return true;
    10087: if (bCheckCargo && isCargo())
    10089: return true;
    10092: if (getInvisibleType() == NO_INVISIBLE)
    10094: return false;
    10097: return !(plot()->isInvisibleVisible(eTeam, getInvisibleType()));
    calls: CvGame::isDebugMode() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvUnit::getTeam() const; CvUnit::alwaysInvisible() const; CvUnit::isCargo() const; CvUnit::getInvisibleType() const; CvPlot::isInvisibleVisible(TeamTypes, InvisibleTypes) const; CvUnit::plot() const
