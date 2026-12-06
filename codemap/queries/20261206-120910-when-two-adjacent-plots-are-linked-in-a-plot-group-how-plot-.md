# Query: when two adjacent plots are linked in a plot group, how plot groups are rebuilt, and which tech fields give river and terrain trade

From CvPlot::isTradeNetworkConnected(CvPlot const*, TeamTypes) const, CvPlot::isRiverConnection(DirectionTypes) const, CvPlot::updatePlotGroup(PlayerTypes, bool), CvTeam::processTech(TechTypes, int); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvPlot::isTradeNetworkConnected(CvPlot const*, TeamTypes) const [8286] (87 below); CvPlot::isRiverConnection(DirectionTypes) const [8199] (1 below); CvPlot::updatePlotGroup(PlayerTypes, bool) [8421] (407 below); CvTeam::processTech(TechTypes, int) [9524] (5006 below)

## CvPlot::isTradeNetworkConnected(CvPlot const*, TeamTypes) const [8286] CvPlot.cpp:4087-4165 (depth 0)
    4090: if (atWar(eTeam, getTeam()) || atWar(eTeam, pPlot->getTeam()))
    4092: return false;
    4095: if (isTradeNetworkImpassable(eTeam) || pPlot->isTradeNetworkImpassable(eTeam))
    4097: return false;
    4100: if (!isOwned())
    4102: if (!isRevealed(eTeam, false) || !(pPlot->isRevealed(eTeam, false)))
    4104: return false;
    4108: if (isRoute())
    4110: if (pPlot->isRoute())
    4112: return true;
    4116: if (isCity(true, eTeam))
    4118: if (pPlot->isNetworkTerrain(eTeam))
    4120: return true;
    4124: if (isNetworkTerrain(eTeam))
    4126: if (pPlot->isCity(true, eTeam))
    4128: return true;
    4131: if (pPlot->isNetworkTerrain(eTeam))
    4133: return true;
    4136: if (pPlot->isRiverNetwork(eTeam))
    4138: if (pPlot->isRiverConnection(directionXY(pPlot, this)))
    4140: return true;
    4145: if (isRiverNetwork(eTeam))
    4147: if (pPlot->isNetworkTerrain(eTeam))
    4149: if (isRiverConnection(directionXY(this, pPlot)))
    4151: return true;
    4155: if (isRiverConnection(directionXY(this, pPlot)) || pPlot->isRiverConnection(directionXY(pPlot, this)))
    4157: if (pPlot->isRiverNetwork(eTeam))
    4159: return true;
    4164: return false;
    calls: atWar(TeamTypes, TeamTypes); CvPlot::getTeam() const; CvPlot::isTradeNetworkImpassable(TeamTypes) const; CvPlot::isOwned() const; CvPlot::isRevealed(TeamTypes, bool) const; CvPlot::isRoute() const; CvPlot::isCity(bool, TeamTypes) const; CvPlot::isNetworkTerrain(TeamTypes) const; CvPlot::isRiverNetwork(TeamTypes) const; directionXY(CvPlot const*, CvPlot const*); CvPlot::isRiverConnection(DirectionTypes) const

## CvPlot::isRiverConnection(DirectionTypes) const [8199] CvPlot.cpp:1718-1764 (depth 0)
    1719: if (eDirection == NO_DIRECTION)
    1721: return false;
    1724: switch (eDirection)
    1726: case DIRECTION_NORTH:
    1727: return (isRiverCrossing(DIRECTION_EAST) || isRiverCrossing(DIRECTION_WEST));
    1728: break;
    1730: case DIRECTION_NORTHEAST:
    1731: return (isRiverCrossing(DIRECTION_NORTH) || isRiverCrossing(DIRECTION_EAST));
    1732: break;
    1734: case DIRECTION_EAST:
    1735: return (isRiverCrossing(DIRECTION_NORTH) || isRiverCrossing(DIRECTION_SOUTH));
    1736: break;
    1738: case DIRECTION_SOUTHEAST:
    1739: return (isRiverCrossing(DIRECTION_SOUTH) || isRiverCrossing(DIRECTION_EAST));
    1740: break;
    1742: case DIRECTION_SOUTH:
    1743: return (isRiverCrossing(DIRECTION_EAST) || isRiverCrossing(DIRECTION_WEST));
    1744: break;
    1746: case DIRECTION_SOUTHWEST:
    1747: return (isRiverCrossing(DIRECTION_SOUTH) || isRiverCrossing(DIRECTION_WEST));
    1748: break;
    1750: case DIRECTION_WEST:
    1751: return (isRiverCrossing(DIRECTION_NORTH) || isRiverCrossing(DIRECTION_SOUTH));
    1752: break;
    1754: case DIRECTION_NORTHWEST:
    1755: return (isRiverCrossing(DIRECTION_NORTH) || isRiverCrossing(DIRECTION_WEST));
    1756: break;
    1758: default:
    1760: break;
    1763: return false;
    calls: CvPlot::isRiverCrossing(DirectionTypes) const

## CvPlot::updatePlotGroup(PlayerTypes, bool) [8421] CvPlot.cpp:7079-7178 (depth 0)
    7089: if (!(GC.getGameINLINE().isFinalInitialized()))
    7091: return;
    7096: if (pPlotGroup != NULL)
    7098: if (bRecalculate)
    7102: if (isTradeNetwork(GET_PLAYER(ePlayer).getTeam()))
    7106: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    7110: if (pAdjacentPlot != NULL)
    7112: if (pAdjacentPlot->getPlotGroup(ePlayer) == pPlotGroup)
    7114: if (!isTradeNetworkConnected(pAdjacentPlot, GET_PLAYER(ePlayer).getTeam()))
    7117: break;
    7124: if (!bConnected)
    7131: if (!bEmpty)
    7141: if (isTradeNetwork(GET_PLAYER(ePlayer).getTeam()))
    7143: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    7147: if (pAdjacentPlot != NULL)
    7151: if ((pAdjacentPlotGroup != NULL) && (pAdjacentPlotGroup != pPlotGroup))
    7153: if (isTradeNetworkConnected(pAdjacentPlot, GET_PLAYER(ePlayer).getTeam()))
    7155: if (pPlotGroup == NULL)
    7161: else
    7173: if (pPlotGroup == NULL)
    calls: CvGame::isFinalInitialized() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlot::getPlotGroup(PlayerTypes) const; CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlot::isTradeNetwork(TeamTypes) const; plotDirection(int, int, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::isTradeNetworkConnected(CvPlot const*, TeamTypes) const; CvPlotGroup::getLengthPlots(); CvPlotGroup::removePlot(CvPlot*); CvPlotGroup::recalculatePlots(); CvPlotGroup::addPlot(CvPlot*); CvGlobals::getMapINLINE(); CvMap::combinePlotGroups(PlayerTypes, CvPlotGroup*, CvPlotGroup*); CvPlayer::initPlotGroup(CvPlot*)

## CvTeam::processTech(TechTypes, int) [9524] CvTeam.cpp:6792-6986 (depth 0)
    6800: if (GC.getTechInfo(eTech).isExtraWaterSeeFrom())
    6805: if (GC.getTechInfo(eTech).isMapCentering())
    6807: if (iChange > 0)
    6813: if (GC.getTechInfo(eTech).isMapTrading())
    6818: if (GC.getTechInfo(eTech).isTechTrading())
    6823: if (GC.getTechInfo(eTech).isGoldTrading())
    6828: if (GC.getTechInfo(eTech).isOpenBordersTrading())
    6833: if (GC.getTechInfo(eTech).isDefensivePactTrading())
    6838: if (GC.getTechInfo(eTech).isPermanentAllianceTrading())
    6843: if (GC.getTechInfo(eTech).isVassalStateTrading())
    6848: if (GC.getTechInfo(eTech).isBridgeBuilding())
    6853: if (GC.getTechInfo(eTech).isIrrigation())
    6858: if (GC.getTechInfo(eTech).isIgnoreIrrigation())
    6863: if (GC.getTechInfo(eTech).isWaterWork())
    6868: for (iI = 0; iI < GC.getNumRouteInfos(); iI++)
    6873: for (iI = 0; iI < NUM_DOMAIN_TYPES; iI++)
    6878: for (iI = 0; iI < NUM_COMMERCE_TYPES; iI++)
    6880: if (GC.getTechInfo(eTech).isCommerceFlexible(iI))
    6886: for (iI = 0; iI < GC.getNumTerrainInfos(); iI++)
    6888: if (GC.getTechInfo(eTech).isTerrainTrade(iI))
    6894: if (GC.getTechInfo(eTech).isRiverTrade())
    6899: for (iI = 0; iI < GC.getNumBuildingInfos(); iI++)
    6901: if (GC.getBuildingInfo((BuildingTypes) iI).getObsoleteTech() == eTech)
    6906: if (GC.getBuildingInfo((BuildingTypes) iI).getSpecialBuildingType() != NO_SPECIALBUILDING)
    6908: if (GC.getSpecialBuildingInfo((SpecialBuildingTypes) GC.getBuildingInfo((BuildingTypes) iI).getSpecialBuildingType()).getObsoleteTech() == eTech)
    6915: for (iI = 0; iI < GC.getNumImprovementInfos(); iI++)
    6917: for (iJ = 0; iJ < NUM_YIELD_TYPES; iJ++)
    6923: for (iI = 0; iI < MAX_PLAYERS; iI++)
    6925: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    6939: for (iI = 0; iI < GC.getMapINLINE().numPlotsINLINE(); iI++)
    6945: if (eBonus != NO_BONUS)
    6947: if (GC.getBonusInfo(eBonus).getTechReveal() == eTech)
    6955: for (iI = 0; iI < GC.getNumBuildInfos(); iI++)
    6957: if (GC.getBuildInfo((BuildTypes) iI).getTechPrereq() == eTech)
    6959: if (GC.getBuildInfo((BuildTypes) iI).getRoute() != NO_ROUTE)
    6961: for (iI = 0; iI < GC.getMapINLINE().numPlotsINLINE(); iI++)
    6967: if (pCity != NULL)
    6969: if (pCity->getTeam() == getID())
    6979: for (iI = 0; iI < MAX_PLAYERS; iI++)
    6981: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    calls: CvGlobals::getTechInfo(TechTypes); CvGlobals::getInstance(); CvTechInfo::isExtraWaterSeeFrom() const; CvTeam::changeExtraWaterSeeFromCount(int); CvTechInfo::isMapCentering() const; CvTeam::setMapCentering(bool); CvTechInfo::isMapTrading() const; CvTeam::changeMapTradingCount(int); CvTechInfo::isTechTrading() const; CvTeam::changeTechTradingCount(int); CvTechInfo::isGoldTrading() const; CvTeam::changeGoldTradingCount(int); CvTechInfo::isOpenBordersTrading() const; CvTeam::changeOpenBordersTradingCount(int); CvTechInfo::isDefensivePactTrading() const; CvTeam::changeDefensivePactTradingCount(int); CvTechInfo::isPermanentAllianceTrading() const; CvTeam::changePermanentAllianceTradingCount(int); CvTechInfo::isVassalStateTrading() const; CvTeam::changeVassalTradingCount(int); CvTechInfo::isBridgeBuilding() const; CvTeam::changeBridgeBuildingCount(int); CvTechInfo::isIrrigation() const; CvTeam::changeIrrigationCount(int); CvTechInfo::isIgnoreIrrigation() const; CvTeam::changeIgnoreIrrigationCount(int); CvTechInfo::isWaterWork() const; CvTeam::changeWaterWorkCount(int); CvGlobals::getNumRouteInfos(); CvGlobals::getRouteInfo(RouteTypes); CvRouteInfo::getTechMovementChange(int) const; CvTeam::changeRouteChange(RouteTypes, int); CvTechInfo::getDomainExtraMoves(int) const; CvTeam::changeExtraMoves(DomainTypes, int); CvTechInfo::isCommerceFlexible(int) const; CvTeam::changeCommerceFlexibleCount(CommerceTypes, int); CvGlobals::getNumTerrainInfos(); CvTechInfo::isTerrainTrade(int) const; CvTeam::changeTerrainTradeCount(TerrainTypes, int); CvTechInfo::isRiverTrade() const; CvTeam::changeRiverTradeCount(int); CvGlobals::getNumBuildingInfos(); CvGlobals::getBuildingInfo(BuildingTypes); CvBuildingInfo::getObsoleteTech() const; CvTeam::changeObsoleteBuildingCount(BuildingTypes, int); CvBuildingInfo::getSpecialBuildingType() const; CvGlobals::getSpecialBuildingInfo(SpecialBuildingTypes); CvSpecialBuildingInfo::getObsoleteTech() const; CvGlobals::getNumImprovementInfos(); CvGlobals::getImprovementInfo(ImprovementTypes); CvImprovementInfo::getTechYieldChanges(int, int) const; CvTeam::changeImprovementYieldChange(ImprovementTypes, YieldTypes, int); CvPlayer::getTeam() const; CvPlayerAI::getPlayer(PlayerTypes); CvTeam::getID() const; CvTechInfo::getFeatureProductionModifier() const; CvPlayer::changeFeatureProductionModifier(int); CvTechInfo::getWorkerSpeedModifier() const; CvPlayer::changeWorkerSpeedModifier(int); CvTechInfo::getTradeRoutes() const; CvPlayer::changeTradeRoutes(int); CvTechInfo::getHealth() const; CvPlayer::changeExtraHealth(int); CvTechInfo::getHappiness() const; CvPlayer::changeExtraHappiness(int); CvTechInfo::getAssetValue() const; CvPlayer::changeAssets(int); CvTechInfo::getPowerValue() const; CvPlayer::changePower(int); getTechScore(TechTypes); CvPlayer::changeTechScore(int); CvGlobals::getMapINLINE(); CvMap::numPlotsINLINE() const; CvMap::plotByIndexINLINE(int) const; CvPlot::getBonusType(TeamTypes) const; CvGlobals::getBonusInfo(BonusTypes); CvBonusInfo::getTechReveal() const; CvPlot::updateYield(); CvPlot::setLayoutDirty(bool); CvGlobals::getNumBuildInfos(); CvGlobals::getBuildInfo(BuildTypes); CvBuildInfo::getTechPrereq() const; CvBuildInfo::getRoute() const; CvPlot::getPlotCity() const; CvCity::getTeam() const; CvPlot::updateCityRoute(bool); CvPlayer::updateCorporation()
