# Query: what links plots of a plot group: rivers, network terrain, impassable trade terrain, and how a blockade is set

From CvPlot::isRiverNetwork(TeamTypes) const, CvPlot::isNetworkTerrain(TeamTypes) const, CvPlot::isTradeNetworkImpassable(TeamTypes) const, CvTeam::isTerrainTrade(TerrainTypes) const, CvTeam::isRiverTrade() const, CvUnit::updatePlunder(int, bool), CvPlot::isConnectedToCapital(PlayerTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 7 functions.

Not expanded (calls below depth 0): CvPlot::isRiverNetwork(TeamTypes) const [8282] (10 below); CvPlot::isNetworkTerrain(TeamTypes) const [8283] (11 below); CvPlot::isTradeNetworkImpassable(TeamTypes) const [8281] (21 below); CvTeam::isTerrainTrade(TerrainTypes) const [9499] (1 below); CvTeam::isRiverTrade() const [9502] (1 below); CvUnit::updatePlunder(int, bool) [10140] (487 below); CvPlot::isConnectedToCapital(PlayerTypes) const [8177] (44 below)

## CvPlot::isRiverNetwork(TeamTypes) const [8282] CvPlot.cpp:3993-4010 (depth 0)
    3994: if (!isRiver())
    3996: return false;
    3999: if (GET_TEAM(eTeam).isRiverTrade())
    4001: return true;
    4004: if (getTeam() == eTeam)
    4006: return true;
    4009: return false;
    calls: CvPlot::isRiver() const; CvTeam::isRiverTrade() const; CvTeamAI::getTeam(TeamTypes); CvPlot::getTeam() const

## CvPlot::isNetworkTerrain(TeamTypes) const [8283] CvPlot.cpp:4013-4031 (depth 0)
    4017: if (GET_TEAM(eTeam).isTerrainTrade(getTerrainType()))
    4019: return true;
    4022: if (isWater())
    4024: if (getTeam() == eTeam)
    4026: return true;
    4030: return false;
    calls: CvPlot::getTerrainType() const; CvTeam::isTerrainTrade(TerrainTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlot::isWater() const; CvPlot::getTeam() const

## CvPlot::isTradeNetworkImpassable(TeamTypes) const [8281] CvPlot.cpp:3988-3990 (depth 0)
    3989: return (isImpassable() && !isRiverNetwork(eTeam));
    calls: CvPlot::isRiverNetwork(TeamTypes) const; CvPlot::isImpassable() const

## CvTeam::isTerrainTrade(TerrainTypes) const [9499] CvTeam.cpp:5702-5704 (depth 0)
    5703: return (getTerrainTradeCount(eIndex) > 0);
    calls: CvTeam::getTerrainTradeCount(TerrainTypes) const

## CvTeam::isRiverTrade() const [9502] CvTeam.cpp:5740-5742 (depth 0)
    5741: return (getRiverTradeCount() > 0);
    calls: CvTeam::getRiverTradeCount() const

## CvUnit::updatePlunder(int, bool) [10140] CvUnit.cpp:5650-5731 (depth 0)
    5663: for (int i = -iBlockadeRange; i <= iBlockadeRange; ++i)
    5665: for (int j = -iBlockadeRange; j <= iBlockadeRange; ++j)
    5669: if (NULL != pLoopPlot && pLoopPlot->isWater() && pLoopPlot->area() == area())
    5686: if( (iPathDist >= 0) && (iPathDist <= iBlockadeRange + 2) )
    5688: for (int iTeam = 0; iTeam < MAX_TEAMS; ++iTeam)
    5690: if (isEnemy((TeamTypes)iTeam))
    5693: if( !bValid && (iChange == -1 && pLoopPlot->getBlockadedCount((TeamTypes)iTeam) > 0) )
    5698: if( bValid )
    5700: if (!bChanged)
    5707: if (!bChanged)
    5719: if (bChanged)
    5723: if (bUpdatePlotGroups)
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); plotXY(int, int, int, int); CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvPlot::area() const; CvPlot::isWater() const; CvUnit::area() const; CvGlobals::getMapINLINE(); CvMap::calculatePathDistance(CvPlot*, CvPlot*); CvUnit::plot() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvPlot::getBlockadedCount(TeamTypes) const; CvPlot::isTradeNetwork(TeamTypes) const; CvPlot::changeBlockadedCount(TeamTypes, int); CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvGame::updatePlotGroups(); CvGlobals::getGameINLINE()

## CvPlot::isConnectedToCapital(PlayerTypes) const [8177] CvPlot.cpp:1202-1221 (depth 0)
    1205: if (ePlayer == NO_PLAYER)
    1210: if (ePlayer != NO_PLAYER)
    1214: if (pCapitalCity != NULL)
    1216: return isConnectedTo(pCapitalCity);
    1220: return false;
    calls: CvPlot::getOwnerINLINE() const; CvPlayer::getCapitalCity() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::isConnectedTo(CvCity const*) const
