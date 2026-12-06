# Query: How the AI values starting a war against a team: which factors (power, distance, cities, attitude, the leader of the game) enter

From CvTeamAI::AI_startWarVal(TeamTypes) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvTeamAI::AI_startWarVal(TeamTypes) const [9594] (725 below)

## CvTeamAI::AI_startWarVal(TeamTypes) const [9594] CvTeamAI.cpp:1235-1379 (depth 0)
    1243: iValue += (3 * iCapitalProximity) / ((iValue > 0) ? 2 : 3);
    1261: if (iClosenessValue == 0)
    1263: iValue /= (GC.getGameINLINE().isOption(GAMEOPTION_AGGRESSIVE_AI) ? 4 : 2);
    1275: if( GET_TEAM(eTeam).AI_isAnyMemberDoVictoryStrategyLevel3() )
    1283: if( bConq4 || bAggressive )
    1289: if( GET_TEAM(eTeam).AI_isAnyMemberDoVictoryStrategyLevel4() )
    1291: if( GET_TEAM(eTeam).AI_getLowestVictoryCountdown() >= 0 )
    1298: if( bConq4 || bAggressive )
    1302: else if( AI_isAnyMemberDoVictoryStrategyLevel3() )
    1311: if( AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_DOMINATION3) )
    1313: iValue *= (GC.getGameINLINE().isOption(GAMEOPTION_AGGRESSIVE_AI) ? 3 : 2);
    1317: if( getAnyWarPlanCount(true) > 0 || (AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_CONQUEST2) && !(AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_CONQUEST3))) )
    1329: switch (AI_getAttitude(eTeam))
    1331: case ATTITUDE_FURIOUS:
    1333: break;
    1335: case ATTITUDE_ANNOYED:
    1337: break;
    1339: case ATTITUDE_CAUTIOUS:
    1341: break;
    1343: case ATTITUDE_PLEASED:
    1345: break;
    1347: case ATTITUDE_FRIENDLY:
    1349: break;
    1351: default:
    1353: break;
    1362: if ( AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_CULTURE4))
    1366: else if ( AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_SPACE4))
    1370: else if ( AI_isAnyMemberDoVictoryStrategy(AI_VICTORY_CULTURE3))
    1378: return iValue;
    calls: CvTeamAI::AI_calculatePlotWarValue(TeamTypes) const; CvTeamAI::AI_calculateCapitalProximity(TeamTypes) const; CvTeamAI::AI_teamCloseness(TeamTypes, int) const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeamAI::AI_calculateBonusWarValue(TeamTypes) const; CvTeamAI::AI_isAnyMemberDoVictoryStrategyLevel3() const; CvTeamAI::getTeam(TeamTypes); CvTeamAI::AI_isAnyMemberDoVictoryStrategy(int) const; CvTeamAI::AI_isAnyMemberDoVictoryStrategyLevel4() const; CvTeamAI::AI_getLowestVictoryCountdown() const; CvTeam::getAnyWarPlanCount(bool) const; AIDiplomacyPolicy::scaleByRatio64(__int64, __int64, __int64); CvTeam::getPower(bool) const; CvTeam::getDefensivePower() const; range(int, int, int); CvTeamAI::AI_getAttitude(TeamTypes, bool) const
