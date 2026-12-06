# Query: who sets a unit's promotion-ready flag, and when after a scenario sets its experience

From CvUnit::testPromotionReady(); callees to depth 0, callers to depth 1. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 7 functions.

Not expanded (calls below depth 0): CvUnit::testPromotionReady() [9910] (809 below)

## CvUnit::testPromotionReady() [9910] CvUnit.cpp:12124-12126 (depth 0)
    calls: CvUnit::getExperience() const; CvUnit::setPromotionReady(bool); CvUnit::canAcquirePromotionAny() const; CvUnit::experienceNeeded() const

## CvCity::addProductionExperience(CvUnit*, bool) [594] CvCity.cpp:2979-2999 (caller, 1 up, from CvUnit::testPromotionReady())
    2982: if (pUnit->canAcquirePromotionAny())
    2984: pUnit->changeExperience(getProductionExperience(pUnit->getUnitType()) / ((bConscript) ? 2 : 1));
    2987: for (iI = 0; iI < GC.getNumPromotionInfos(); iI++)
    2989: if (isFreePromotion((PromotionTypes)iI))
    2991: if ((pUnit->getUnitCombatType() != NO_UNITCOMBAT) && GC.getPromotionInfo((PromotionTypes)iI).getUnitCombat(pUnit->getUnitCombatType()))
    calls: CvUnit::canAcquirePromotionAny() const; CvCity::getProductionExperience(UnitTypes); CvUnit::changeExperience(int, int, bool, bool, bool); CvUnit::getUnitType() const; CvGlobals::getNumPromotionInfos(); CvGlobals::getInstance(); CvCity::isFreePromotion(PromotionTypes) const; CvGlobals::getPromotionInfo(PromotionTypes); CvPromotionInfo::getUnitCombat(int) const; CvUnit::getUnitCombatType() const; CvUnit::setHasPromotion(PromotionTypes, bool); CvUnit::testPromotionReady()

## CvUnit::awardSpyExperience(TeamTypes, int) [10184] CvUnit.cpp:7283-7302 (caller, 1 up, from CvUnit::testPromotionReady())
    7284: if (GC.getDefineINT("SS_ENABLED"))
    7287: if (iDifficulty < 1)
    7289: else if (iDifficulty < 10)
    7291: else if (iDifficulty < 25)
    7293: else if (iDifficulty < 50)
    7295: else if (iDifficulty < 75)
    7297: else if (iDifficulty >= 75)
    7300: return true;
    7301: } else return false;
    calls: CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvUnit::getSpyInterceptPercent(TeamTypes) const; CvUnit::changeExperience(int, int, bool, bool, bool); CvUnit::testPromotionReady()

## CvUnit::testSpyIntercepted(PlayerTypes, int) [10188] CvUnit.cpp:7506-7612 (caller, 1 up, from CvUnit::testPromotionReady())
    7509: if (kTargetPlayer.isBarbarian())
    7511: return false;
    7514: if (GC.getGameINLINE().getSorenRandNum(10000, "Spy Interception") >= getSpyInterceptPercent(kTargetPlayer.getTeam()) * (100 + iModifier))
    7516: return false;
    7522: if (GET_TEAM(kTargetPlayer.getTeam()).getCounterespionageModAgainstTeam(getTeam()) > 0)
    7527: else if (plot()->isEspionageCounterSpy(kTargetPlayer.getTeam()))
    7532: else
    7540: if (pClosestCity != NULL)
    7550: if (GC.getGameINLINE().getSorenRandNum(100, "Spy Reveal identity") < GC.getDefineINT("ESPIONAGE_SPY_REVEAL_IDENTITY_PERCENT") && !isAlwaysHeal())
    7552: if (!isEnemy(kTargetPlayer.getTeam()))
    7559: else
    7565: if (plot()->isActiveVisible(false))
    7575: if(NULL != pCounterUnit)
    7584: if(GC.getGameINLINE().getSorenRandNum(100, "Spy Reveal identity") < withdrawalProbability())
    7591: if (NULL != pCapital)
    7605: return true;
    7611: return true;
    calls: CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::isBarbarian() const; CvGame::getSorenRandNum(int, char const*); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvPlayer::getTeam() const; CvUnit::getSpyInterceptPercent(TeamTypes) const; CvString::CvString(); CvTeam::getCounterespionageModAgainstTeam(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvString::operator=(char const*); CvPlot::isEspionageCounterSpy(TeamTypes) const; CvUnit::plot() const; CvPlayer::getCivilizationShortDescription(unsigned int) const; CvWString::CvWString(unsigned short const*); CvGlobals::getMapINLINE(); CvMap::findCity(int, int, PlayerTypes, TeamTypes, bool, bool, TeamTypes, DirectionTypes, CvCity*); CvUnit::getX_INLINE() const; CvUnit::getY_INLINE() const; CvCity::getName(unsigned int) const; CvWString::~CvWString(); CvWString::operator=(CvWString const&); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getDLLIFace(); CvPlayer::getCivilizationAdjectiveKey() const; CvString::GetCString() const; CvWString::CvWString(char const*); CvWString::GetCString() const; CvUnit::getNameKey() const; CvUnit::getOwnerINLINE() const; CvDLLInterfaceIFaceBase::addMessage(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getEVENT_MESSAGE_TIME(); CvGlobals::getInfoTypeForString(char const*, bool) const; CvWString::CvWString(CvWString const&); CvUnit::getButton() const; CvGlobals::getDefineINT(char const*) const; CvUnit::isAlwaysHeal() const; CvUnit::isEnemy(TeamTypes, CvPlot const*) const; CvPlayerAI::AI_changeMemoryCount(PlayerTypes, MemoryTypes, int); CvPlot::isActiveVisible(bool) const; CvUnit::NotifyEntity(MissionTypes); PUF_isCounterSpy(CvUnit const*, int, int); CvPlot::plotCheck(bool (__cdecl*)(CvUnit const*, int, int), int, int, PlayerTypes, TeamTypes, bool (__cdecl*)(CvUnit const*, int, int), int, int) const; CvUnit::changeExperience(int, int, bool, bool, bool); CvUnit::testPromotionReady(); CvUnit::withdrawalProbability() const; CvUnit::setFortifyTurns(int); CvUnit::setMadeAttack(bool); CvUnit::finishMoves(); CvPlayer::getCapitalCity() const; CvCity::getX_INLINE() const; CvCity::getY_INLINE() const; CvUnit::setXY(int, int, bool, bool, bool, bool); CvString::~CvString(); CvUnit::kill(bool, PlayerTypes)

## CvUnit::promote(PromotionTypes, int) [10196] CvUnit.cpp:7837-7886 (caller, 1 up, from CvUnit::testPromotionReady())
    7838: if (!canPromote(ePromotion, iLeaderUnitId))
    7840: return;
    7843: if (iLeaderUnitId >= 0)
    7846: if (pWarlord)
    7849: if (!pWarlord->getNameNoDesc().empty())
    7860: if (!GC.getPromotionInfo(ePromotion).isLeader())
    7870: if (IsSelected())
    7880: else
    calls: CvUnit::canPromote(PromotionTypes, int) const; CvPlayer::getUnit(int) const; CvPlayerAI::getPlayer(PlayerTypes); CvUnit::getOwnerINLINE() const; CvUnit::giveExperience(); CvUnit::getNameNoDesc() const; CvWString::CvWString(unsigned short const*); CvUnit::getNameKey() const; CvUnit::setName(CvWString); CvUnit::getUnitType() const; CvUnit::reloadEntity(); CvGlobals::getPromotionInfo(PromotionTypes); CvGlobals::getInstance(); CvPromotionInfo::isLeader() const; CvUnit::changeLevel(int); CvUnit::getDamage() const; CvUnit::changeDamage(int, PlayerTypes); CvUnit::setHasPromotion(PromotionTypes, bool); CvUnit::testPromotionReady(); CvDLLEntity::IsSelected() const; CvDLLInterfaceIFaceBase::playGeneralSound(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); NiPoint3::NiPoint3(float, float, float); CvGlobals::getDLLIFace(); CvPromotionInfo::getSound() const; CvDLLInterfaceIFaceBase::setDirty(…); CvUnit::setInfoBarDirty(bool); CvEventReporter::getInstance(); CvEventReporter::unitPromoted(CvUnit*, PromotionTypes)

## CvUnit::giveExperience() [10200] CvUnit.cpp:7997-8031 (caller, 1 up, from CvUnit::testPromotionReady())
    8000: if (pPlot)
    8003: if (iNumUnits > 0)
    8012: while(pUnitNode != NULL)
    8017: if (pUnit && pUnit != this && pUnit->getOwnerINLINE() == getOwnerINLINE() && pUnit->canAcquirePromotionAny())
    8019: pUnit->changeExperience(i < iRemainder ? iMinExperiencePerUnit+1 : iMinExperiencePerUnit);
    8026: return true;
    8030: return false;
    calls: CvUnit::plot() const; CvUnit::canGiveExperience(CvPlot const*) const; CvUnit::getStackExperienceToGive(int) const; CvPlot::headUnitNode() const; getUnit(IDInfo); CvPlot::nextUnitNode(CLLNode<IDInfo>*) const; CvUnit::canAcquirePromotionAny() const; CvUnit::getOwnerINLINE() const; CvUnit::changeExperience(int, int, bool, bool, bool); CvUnit::testPromotionReady()

## CvUnit::doTurn() [10207] CvUnit.cpp:818-887 (caller, 1 up, from CvUnit::testPromotionReady())
    826: if (isBlockading())
    831: if (isSpy() && isIntruding() && !isCargo())
    834: if (NO_TEAM != eTeam)
    836: if (GET_TEAM(getTeam()).isOpenBorders(eTeam))
    840: else
    847: if (baseCombatStr() > 0)
    850: if (NO_FEATURE != eFeature)
    852: if (0 != GC.getFeatureInfo(eFeature).getTurnDamage())
    859: if (hasMoved())
    861: if (isAlwaysHeal())
    866: else
    868: if (isHurt())
    873: if (!isCargo())
    calls: CvUnit::testPromotionReady(); CvUnit::isBlockading() const; CvUnit::collectBlockadeGold(); CvUnit::isCargo() const; CvUnit::isIntruding() const; CvUnit::isSpy() const; CvPlot::getTeam() const; CvUnit::plot() const; CvTeam::isOpenBorders(TeamTypes) const; CvTeamAI::getTeam(TeamTypes); CvUnit::getTeam() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlot::getOwnerINLINE() const; CvUnit::testSpyIntercepted(PlayerTypes, int); CvUnit::baseCombatStr() const; CvPlot::getFeatureType() const; CvGlobals::getFeatureInfo(FeatureTypes); CvFeatureInfo::getTurnDamage() const; CvUnit::changeDamage(int, PlayerTypes); CvUnit::hasMoved() const; CvUnit::isAlwaysHeal() const; CvUnit::doHeal(); CvUnit::isHurt() const; CvUnit::changeFortifyTurns(int); CvUnit::changeImmobileTimer(int); CvUnit::setMadeAttack(bool); CvUnit::setMadeInterception(bool); CvUnit::setReconPlot(CvPlot*); CvUnit::setMoves(int)
