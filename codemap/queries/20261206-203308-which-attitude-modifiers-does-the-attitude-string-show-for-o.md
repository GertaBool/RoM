# Query: Which attitude modifiers does the attitude string show for one player toward another, and which reveal trade or war between third parties?

From CvGameTextMgr::getAttitudeString(CvWStringBuffer&, PlayerTypes, PlayerTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): CvGameTextMgr::getAttitudeString(CvWStringBuffer&, PlayerTypes, PlayerTypes) [2937] (485 below)

## CvGameTextMgr::getAttitudeString(CvWStringBuffer&, PlayerTypes, PlayerTypes) [2937] CvGameTextMgr.cpp:15173-15426 (depth 0)
    15184: for (int iTeam = 0; iTeam < MAX_TEAMS; iTeam++)
    15187: if (kLoopTeam.isAlive())
    15189: if (NO_PLAYER != eTargetPlayer)
    15192: if (kTargetTeam.isHasMet((TeamTypes)iTeam))
    15194: if (kTeam.isVassal((TeamTypes)iTeam))
    15201: else if (kLoopTeam.isVassal(kTeam.getID()))
    15211: for (iPass = 0; iPass < 2; iPass++)
    15214: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15216: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_LAND_TARGET", iAttitudeChange).GetCString());
    15222: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15224: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_WAR", iAttitudeChange).GetCString());
    15230: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15232: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_PEACE", iAttitudeChange).GetCString());
    15238: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15240: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_SAME_RELIGION", iAttitudeChange).GetCString());
    15246: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15248: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_DIFFERENT_RELIGION", iAttitudeChange).GetCString());
    15254: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15256: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_BONUS_TRADE", iAttitudeChange).GetCString());
    15262: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15264: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_OPEN_BORDERS", iAttitudeChange).GetCString());
    15270: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15272: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_DEFENSIVE_PACT", iAttitudeChange).GetCString());
    15278: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15280: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_RIVAL_DEFENSIVE_PACT", iAttitudeChange).GetCString());
    15286: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15288: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_RIVAL_VASSAL", iAttitudeChange).GetCString());
    15294: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15296: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_SHARE_WAR", iAttitudeChange).GetCString());
    15302: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15304: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_FAVORITE_CIVIC", iAttitudeChange).GetCString());
    15310: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15312: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_TRADE", iAttitudeChange).GetCString());
    15318: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15320: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_RIVAL_TRADE", iAttitudeChange).GetCString());
    15326: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15328: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_FREEDOM", iAttitudeChange).GetCString());
    15334: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15336: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText(((iAttitudeChange > 0) ? "TXT_KEY_MISC_ATTITUDE_EXTRA_GOOD" : "TXT_KEY_MISC_ATTITUDE_EXTRA_BAD"), iAttitudeChange).GetCString());
    15346: if (GC.getDefineINT("SHOW_HIDDEN_ATTITUDE"))
    15349: if (getBugOptionBOOL("MiscHover__LeaderheadHiddenAttitude", true, "BUG_LEADERHEAD_HOVER_HIDDEN_ATTITUDE"))
    15352: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15354: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_BETTER_RANK", iAttitudeChange).GetCString());
    15360: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15362: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_WORSE_RANK", iAttitudeChange).GetCString());
    15368: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15370: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_LOW_RANK", iAttitudeChange).GetCString());
    15376: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15378: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_LOST_WAR", iAttitudeChange).GetCString());
    15384: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15386: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_TEAM_SIZE", iAttitudeChange).GetCString());
    15392: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15394: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_FIRST_IMPRESSION", iAttitudeChange).GetCString());
    15404: for (iI = 0; iI < NUM_MEMORY_TYPES; ++iI)
    15407: if ((iPass == 0) ? (iAttitudeChange > 0) : (iAttitudeChange < 0))
    15409: szTempBuffer.Format(SETCOLR L"%s" ENDCOLR, TEXT_COLOR((iAttitudeChange > 0) ? "COLOR_POSITIVE_TEXT" : "COLOR_NEGATIVE_TEXT"), gDLL->getText("TXT_KEY_MISC_ATTITUDE_MEMORY", iAttitudeChange, GC.getMemoryInfo((MemoryTypes)iI).getDescription()).GetCString());
    15416: if (NO_PLAYER != eTargetPlayer)
    15419: if (iWarWeariness / 10000 > 0)
    calls: CvWString::CvWString(); CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeamAI::getTeam(TeamTypes); CvDLLUtilityIFaceBase::getText(…); CvGlobals::getAttitudeInfo(AttitudeTypes); CvGlobals::getInstance(); CvGlobals::getDLLIFace(); CvInfoBase::getTextKeyWide() const; CvPlayer::getNameKey() const; CvPlayerAI::AI_getAttitude(PlayerTypes, bool) const; CvWStringBuffer::append(CvWString const&); CvWString::CvWString(char const*); CvWString::~CvWString(); CvTeam::isAlive() const; CvTeam::isHasMet(TeamTypes) const; CvTeam::isVassal(TeamTypes) const; CvWStringBuffer::append(unsigned short const*); CvWString::GetCString() const; CvTeam::getName() const; CvGameTextMgr::setVassalRevoltHelp(CvWStringBuffer&, TeamTypes, TeamTypes); CvTeam::getID() const; CvPlayerAI::AI_getCloseBordersAttitude(PlayerTypes) const; CvGlobals::getColorInfo(ColorTypes); CvGlobals::getInfoTypeForString(char const*, bool) const; CvColorInfo::getColor() const; CvWString::Format(unsigned short const*, ...); CvPlayerAI::AI_getWarAttitude(PlayerTypes) const; CvPlayerAI::AI_getPeaceAttitude(PlayerTypes) const; CvPlayerAI::AI_getSameReligionAttitude(PlayerTypes) const; CvPlayerAI::AI_getDifferentReligionAttitude(PlayerTypes) const; CvPlayerAI::AI_getBonusTradeAttitude(PlayerTypes) const; CvPlayerAI::AI_getOpenBordersAttitude(PlayerTypes) const; CvPlayerAI::AI_getDefensivePactAttitude(PlayerTypes) const; CvPlayerAI::AI_getRivalDefensivePactAttitude(PlayerTypes) const; CvPlayerAI::AI_getRivalVassalAttitude(PlayerTypes) const; CvPlayerAI::AI_getShareWarAttitude(PlayerTypes) const; CvPlayerAI::AI_getFavoriteCivicAttitude(PlayerTypes) const; CvPlayerAI::AI_getTradeAttitude(PlayerTypes) const; CvPlayerAI::AI_getRivalTradeAttitude(PlayerTypes) const; CvPlayerAI::AI_getColonyAttitude(PlayerTypes) const; CvPlayerAI::AI_getAttitudeExtra(PlayerTypes) const; CvGlobals::getDefineINT(char const*) const; getBugOptionBOOL(char const*, bool, char const*); CvPlayerAI::AI_getBetterRankDifferenceAttitude(PlayerTypes) const; CvPlayerAI::AI_getWorseRankDifferenceAttitude(PlayerTypes) const; CvPlayerAI::AI_getLowRankAttitude(PlayerTypes) const; CvPlayerAI::AI_getLostWarAttitude(PlayerTypes) const; CvPlayerAI::AI_getTeamSizeAttitude(PlayerTypes) const; CvPlayerAI::AI_getFirstImpressionAttitude(PlayerTypes) const; CvPlayerAI::AI_getMemoryAttitude(PlayerTypes, MemoryTypes) const; CvGlobals::getMemoryInfo(MemoryTypes); CvInfoBase::getDescription(unsigned int) const; CvPlayer::getModifiedWarWearinessPercentAnger(int) const; CvTeam::getEnemyWarWearinessModifier() const; CvTeam::getWarWeariness(TeamTypes) const
