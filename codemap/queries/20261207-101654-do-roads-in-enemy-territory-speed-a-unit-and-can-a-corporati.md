# Query: Do roads in enemy territory speed a unit, and can a corporation be founded only once?

From CvPlot::isValidRoute(CvUnit const*) const, CvGame::isCorporationFounded(CorporationTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvPlot::isValidRoute(CvUnit const*) const [8280] (65 below); CvGame::isCorporationFounded(CorporationTypes) [2491] (1 below)

## CvPlot::isValidRoute(CvUnit const*) const [8280] CvPlot.cpp:3974-3984 (depth 0)
    3975: if (isRoute())
    3977: if (!pUnit->isEnemy(getTeam(), this) || pUnit->isEnemyRoute())
    3979: return true;
    3983: return false;
    calls: CvPlot::isRoute() const; CvPlot::getTeam() const; CvUnit::isEnemyRoute() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const

## CvGame::isCorporationFounded(CorporationTypes) [2491] CvGame.cpp:6611-6613 (depth 0)
    6612: return (getCorporationGameTurnFounded(eIndex) != -1);
    calls: CvGame::getCorporationGameTurnFounded(CorporationTypes)
