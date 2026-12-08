# Query: Can a corporation be founded only once?

From CvPlayer::foundCorporation(CorporationTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvPlayer::foundCorporation(CorporationTypes) [7706] (5006 below)

## CvPlayer::foundCorporation(CorporationTypes) [7706] CvPlayer.cpp:9360-9411 (depth 0)
    9368: if (GC.getGameINLINE().isCorporationFounded(eCorporation))
    9370: return;
    9378: for (pLoopCity = firstCity(&iLoop); pLoopCity != NULL; pLoopCity = nextCity(&iLoop))
    9380: if (!bStarting || !(pLoopCity->isHeadquarters()))
    9385: for (int i = 0; i < GC.getNUM_CORPORATION_PREREQ_BONUSES(); ++i)
    9387: if (NO_BONUS != GC.getCorporationInfo(eCorporation).getPrereqBonus(i))
    9399: if (iValue > iBestValue)
    9407: if (pBestCity != NULL)
    calls: CvGame::isCorporationFounded(CorporationTypes); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGame::getStartEra() const; CvGlobals::getTechInfo(TechTypes); CvGlobals::getCorporationInfo(CorporationTypes); CvTechInfo::getEra() const; CvCorporationInfo::getTechPrereq() const; CvPlayer::firstCity(int*, bool) const; CvPlayer::nextCity(int*, bool) const; CvCity::isHeadquarters() const; CvCity::getPopulation() const; CvGlobals::getNUM_CORPORATION_PREREQ_BONUSES(); CvCorporationInfo::getPrereqBonus(int) const; CvCity::getNumBonuses(BonusTypes) const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getDefineINT(char const*) const; CvCity::getCorporationCount() const; CvCity::setHeadquarters(CorporationTypes)
