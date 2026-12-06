# Query: which bonus count a city's unit and building resource requirements test: the city's own (hasBonus) or the player's through the capital

From CvPlot::canTrain(UnitTypes, bool, bool) const, CvCity::getNumBonuses(BonusTypes) const, CvCity::hasBonus(BonusTypes) const, CvPlayer::getNumAvailableBonuses(BonusTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvPlot::canTrain(UnitTypes, bool, bool) const [8154] (109 below); CvCity::getNumBonuses(BonusTypes) const [398] (2 below); CvPlayer::getNumAvailableBonuses(BonusTypes) const [7616] (43 below)

## CvPlot::canTrain(UnitTypes, bool, bool) const [8154] CvPlot.cpp:10293-10475 (depth 0)
    10303: if (kUnit.isPrereqReligion())
    10305: if (NULL == pCity || pCity->getReligionCount() > 0)
    10307: return false;
    10311: if (kUnit.getPrereqReligion() != NO_RELIGION)
    10313: if (NULL == pCity || !pCity->isHasReligion((ReligionTypes)(kUnit.getPrereqReligion())))
    10315: return false;
    10319: if (kUnit.getPrereqCorporation() != NO_CORPORATION)
    10321: if (NULL == pCity || !pCity->isActiveCorporation((CorporationTypes)(kUnit.getPrereqCorporation())))
    10323: return false;
    10327: if (kUnit.isPrereqBonuses())
    10329: if (kUnit.getDomainType() == DOMAIN_SEA)
    10333: for (iI = 0; iI < NUM_DIRECTION_TYPES; ++iI)
    10337: if (pLoopPlot != NULL)
    10339: if (pLoopPlot->isWater())
    10341: if (pLoopPlot->area()->getNumTotalBonuses() > 0)
    10344: break;
    10350: if (!bValid)
    10352: return false;
    10355: else
    10357: if (area()->getNumTotalBonuses() > 0)
    10359: return false;
    10364: if (isCity())
    10366: if (kUnit.getDomainType() == DOMAIN_SEA)
    10368: if (!isWater() && !isCoastalLand(kUnit.getMinAreaSize()))
    10370: return false;
    10373: else
    10375: if (area()->getNumTiles() < kUnit.getMinAreaSize())
    10377: return false;
    10381: else
    10383: if (area()->getNumTiles() < kUnit.getMinAreaSize())
    10385: return false;
    10388: if (kUnit.getDomainType() == DOMAIN_SEA)
    10390: if (!isWater())
    10392: return false;
    10395: else if (kUnit.getDomainType() == DOMAIN_LAND)
    10397: if (isWater())
    10399: return false;
    10402: else
    10404: return false;
    10408: if (!bTestVisible)
    10410: if (kUnit.getHolyCity() != NO_RELIGION)
    10412: if (NULL == pCity || !pCity->isHolyCity(((ReligionTypes)(kUnit.getHolyCity()))))
    10414: return false;
    10418: if (kUnit.getPrereqAndBonus() != NO_BONUS)
    10420: if (NULL == pCity)
    10422: if (!isPlotGroupConnectedBonus(getOwnerINLINE(), (BonusTypes)kUnit.getPrereqAndBonus()))
    10424: return false;
    10427: else
    10429: if (!pCity->hasBonus((BonusTypes)kUnit.getPrereqAndBonus()))
    10431: return false;
    10439: for (iI = 0; iI < GC.getNUM_UNIT_PREREQ_OR_BONUSES(); ++iI)
    10441: if (kUnit.getPrereqOrBonuses(iI) != NO_BONUS)
    10445: if (NULL == pCity)
    10447: if (isPlotGroupConnectedBonus(getOwnerINLINE(), (BonusTypes)kUnit.getPrereqOrBonuses(iI)))
    10450: break;
    10453: else
    10455: if (pCity->hasBonus((BonusTypes)kUnit.getPrereqOrBonuses(iI)))
    10461: break;
    10467: if (bRequiresBonus && bNeedsBonus)
    10469: return false;
    10474: return true;
    calls: CvPlot::getPlotCity() const; CvGlobals::getUnitInfo(UnitTypes); CvGlobals::getInstance(); CvUnitInfo::isPrereqReligion() const; CvCity::getReligionCount() const; CvUnitInfo::getPrereqReligion() const; CvCity::isHasReligion(ReligionTypes) const; CvUnitInfo::getPrereqCorporation() const; CvCity::isActiveCorporation(CorporationTypes) const; CvUnitInfo::isPrereqBonuses() const; CvUnitInfo::getDomainType() const; plotDirection(int, int, DirectionTypes); CvPlot::getX_INLINE() const; CvPlot::getY_INLINE() const; CvPlot::isWater() const; CvArea::getNumTotalBonuses() const; CvPlot::area() const; CvPlot::isCity(bool, TeamTypes) const; CvUnitInfo::getMinAreaSize() const; CvPlot::isCoastalLand(int) const; CvArea::getNumTiles() const; CvUnitInfo::getHolyCity() const; CvCity::isHolyCity(ReligionTypes) const; CvUnitInfo::getPrereqAndBonus() const; CvPlot::isPlotGroupConnectedBonus(PlayerTypes, BonusTypes) const; CvPlot::getOwnerINLINE() const; CvCity::hasBonus(BonusTypes) const; CvGlobals::getNUM_UNIT_PREREQ_OR_BONUSES(); CvUnitInfo::getPrereqOrBonuses(int) const

## CvCity::getNumBonuses(BonusTypes) const [398] CvCity.cpp:11126-11136 (depth 0)
    11130: if (isNoBonus(eIndex))
    11132: return 0;
    11135: return m_paiNumBonuses[eIndex] + m_paiNumCorpProducedBonuses[eIndex];
    calls: CvCity::isNoBonus(BonusTypes) const

## CvCity::hasBonus(BonusTypes) const [399] CvCity.cpp:11140-11142 (depth 0)
    11141: return (getNumBonuses(eIndex) > 0);
    calls: CvCity::getNumBonuses(BonusTypes) const

## CvPlayer::getNumAvailableBonuses(BonusTypes) const [7616] CvPlayer.cpp:5823-5834 (depth 0)
    5826: pPlotGroup = ((getCapitalCity() != NULL) ? getCapitalCity()->plot()->getOwnerPlotGroup() : NULL);
    5828: if (pPlotGroup != NULL)
    5830: return pPlotGroup->getNumBonuses(eBonus);
    5833: return 0;
    calls: CvCity::plot() const; CvPlayer::getCapitalCity() const; CvPlot::getOwnerPlotGroup() const; CvPlotGroup::getNumBonuses(BonusTypes) const
