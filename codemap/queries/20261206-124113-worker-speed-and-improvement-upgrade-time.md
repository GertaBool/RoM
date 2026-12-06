# Query: worker speed and improvement upgrade time

From CvGame::getImprovementUpgradeTime(ImprovementTypes) const, AICivicPolicy::scaledWorkRate(int, int, int, bool), AICivicPolicy::improvementUpgradeStep(int, int, int), AICivicPolicy::improvementUpgradeTurnsLeft(int, int, int, int); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 4 functions.

Not expanded (calls below depth 0): CvGame::getImprovementUpgradeTime(ImprovementTypes) const [2313] (12 below)

## CvGame::getImprovementUpgradeTime(ImprovementTypes) const [2313] CvGame.cpp:4391-4403 (depth 0)
    4402: return iTime;
    calls: CvGlobals::getImprovementInfo(ImprovementTypes); CvGlobals::getInstance(); CvImprovementInfo::getUpgradeTime() const; CvGame::getGameSpeedType() const; CvGlobals::getGameSpeedInfo(GameSpeedTypes); CvGameSpeedInfo::getImprovementPercent() const; CvGame::getStartEra() const; CvGlobals::getEraInfo(EraTypes); CvEraInfo::getImprovementPercent() const

## AICivicPolicy::scaledWorkRate(int, int, int, bool) [22] AICivicPolicy.h:146-157 (depth 0)
    147: if (iBaseRate <= 0)
    149: return 0;
    152: if (bApplyAIModifier)
    156: return std::max(1, iRate);

## AICivicPolicy::improvementUpgradeStep(int, int, int) [28] AICivicPolicy.h:90-108 (depth 0)
    92: if (iRate100 <= 0)
    94: return 0;
    96: if (iRate100 >= 100)
    98: const long long iProg = iCurrentProgress > 0 ? (long long)iCurrentProgress : 0LL;
    102: return iStep < 1LL ? 1 : (iStep > INT_MAX ? INT_MAX : (int)iStep);
    104: const long long iTurn = iGameTurn > 0 ? (long long)iGameTurn : 0LL;
    107: return (int)(iNext - iPrev);

## AICivicPolicy::improvementUpgradeTurnsLeft(int, int, int, int) [21] AICivicPolicy.h:114-140 (depth 0)
    115: const long long iProg = iCurrentProgress > 0 ? (long long)iCurrentProgress : 0LL;
    116: const long long iTarget = iUpgradeTime > 0 ? (long long)iUpgradeTime : 0LL;
    117: if (iProg >= iTarget)
    119: return 1;
    122: if (iRate100 <= 0)
    125: return iRem < 1LL ? 1 : (iRem > INT_MAX ? INT_MAX : (int)iRem);
    127: if (iRate100 >= 100)
    132: return iTurns < 1LL ? 1 : (iTurns > INT_MAX ? INT_MAX : (int)iTurns);
    135: const long long iTurn = iGameTurn > 0 ? (long long)iGameTurn : 0LL;
    139: return iTurns < 1LL ? 1 : (iTurns > INT_MAX ? INT_MAX : (int)iTurns);
