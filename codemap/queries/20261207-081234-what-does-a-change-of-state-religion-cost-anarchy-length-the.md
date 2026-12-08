# Query: What does a change of state religion cost: anarchy length, the cap, and the timer before the next change?

From CvPlayer::getReligionAnarchyLength() const, CvPlayer::convert(ReligionTypes), CvPlayer::getMaxAnarchyTurns() const, CvPlayer::canConvert(ReligionTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvPlayer::getReligionAnarchyLength() const [7708] (26 below); CvPlayer::convert(ReligionTypes) [7696] (5006 below); CvPlayer::canConvert(ReligionTypes) const [7695] (16 below)

## CvPlayer::getReligionAnarchyLength() const [7708] CvPlayer.cpp:9479-9510 (depth 0)
    9482: if (getMaxAnarchyTurns() == 0)
    9484: return 0;
    9487: if (isGoldenAge())
    9489: return 0;
    9498: if (iAnarchyLength == 0)
    9500: return 0;
    9509: return range(iAnarchyLength, 1, getMaxAnarchyTurns());
    calls: CvPlayer::getMaxAnarchyTurns() const; CvPlayer::isGoldenAge() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvGlobals::getWorldInfo(WorldSizeTypes); CvGlobals::getMapINLINE(); CvWorldInfo::getNumCitiesAnarchyPercent() const; CvMap::getWorldSize(); CvPlayer::getNumCities() const; CvPlayer::getAnarchyModifier() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGlobals::getGameINLINE(); CvGameSpeedInfo::getAnarchyPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getAnarchyPercent() const; range(int, int, int)

## CvPlayer::convert(ReligionTypes) [7696] CvPlayer.cpp:9084-9099 (depth 0)
    9087: if (!canConvert(eReligion))
    9089: return;
    calls: CvPlayer::canConvert(ReligionTypes) const; CvPlayer::getReligionAnarchyLength() const; CvPlayer::changeAnarchyTurns(int); CvPlayer::setLastStateReligion(ReligionTypes); CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayer::getAnarchyModifier() const; CvPlayer::setConversionTimer(int)

## CvPlayer::getMaxAnarchyTurns() const [6956] CvPlayer.cpp:10046-10048 (depth 0)
    10047: return m_iMaxAnarchyTurns;

## CvPlayer::canConvert(ReligionTypes) const [7695] CvPlayer.cpp:9045-9080 (depth 0)
    9046: if (isBarbarian())
    9048: return false;
    9051: if (isAnarchy())
    9053: return false;
    9056: if (getConversionTimer() > 0)
    9058: return false;
    9061: if (!isStateReligion())
    9063: return false;
    9066: if (getLastStateReligion() == eReligion)
    9068: return false;
    9071: if (eReligion != NO_RELIGION)
    9073: if (!canDoReligion(eReligion))
    9075: return false;
    9079: return true;
    calls: CvPlayer::isBarbarian() const; CvPlayer::isAnarchy() const; CvPlayer::getConversionTimer() const; CvPlayer::isStateReligion() const; CvPlayer::getLastStateReligion() const; CvPlayer::canDoReligion(ReligionTypes) const
