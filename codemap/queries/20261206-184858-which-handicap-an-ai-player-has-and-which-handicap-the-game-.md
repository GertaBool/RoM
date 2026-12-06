# Query: Which handicap an AI player has and which handicap the game has, and so which HandicapInfo values each player's costs use

From CvInitCore::resetPlayer(PlayerTypes), CvInitCore::resetPlayer(PlayerTypes, CvInitCore*, bool, bool), CvTeam::getHandicapType() const, CvPlayer::getHandicapType() const, CvGame::getHandicapType() const, CvInitCore::setHandicap(PlayerTypes, HandicapTypes); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 6 functions.

Not expanded (calls below depth 0): CvInitCore::resetPlayer(PlayerTypes) [6503] (21 below); CvInitCore::resetPlayer(PlayerTypes, CvInitCore*, bool, bool) [6504] (82 below); CvTeam::getHandicapType() const [9360] (13 below); CvPlayer::getHandicapType() const [7168] (5 below); CvInitCore::setHandicap(PlayerTypes, HandicapTypes) [6445] (1 below)

## CvInitCore::resetPlayer(PlayerTypes) [6503] CvInitCore.cpp:733-780 (depth 0)
    736: if ( checkBounds(eID, 0, MAX_PLAYERS) )
    774: if(CvPlayerAI::areStaticsInitialized())
    calls: CvInitCore::checkBounds(int, int, int) const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance(); CvPlayerAI::areStaticsInitialized(); CvPlayer::updateTeamType(); CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::updateHuman()

## CvInitCore::resetPlayer(PlayerTypes, CvInitCore*, bool, bool) [6504] CvInitCore.cpp:783-829 (depth 0)
    789: if ( checkBounds(eID, 0, MAX_PLAYERS) )
    791: if (bClear || !pSource)
    795: if (pSource)
    819: if (!bSaveSlotInfo)
    calls: CvInitCore::checkBounds(int, int, int) const; CvInitCore::resetPlayer(PlayerTypes); CvInitCore::getCivDescription(PlayerTypes, unsigned int) const; CvInitCore::setCivDescription(PlayerTypes, CvWString const&); CvInitCore::getCivShortDesc(PlayerTypes, unsigned int) const; CvInitCore::setCivShortDesc(PlayerTypes, CvWString const&); CvInitCore::getCivAdjective(PlayerTypes, unsigned int) const; CvInitCore::setCivAdjective(PlayerTypes, CvWString const&); CvInitCore::getCivPassword(PlayerTypes) const; CvInitCore::setCivPassword(PlayerTypes, CvWString const&, bool); CvInitCore::getEmail(PlayerTypes) const; CvInitCore::setEmail(PlayerTypes, CvString const&); CvInitCore::getSmtpHost(PlayerTypes) const; CvInitCore::setSmtpHost(PlayerTypes, CvString const&); CvInitCore::getFlagDecal(PlayerTypes) const; CvInitCore::setFlagDecal(PlayerTypes, CvWString const&); CvInitCore::getWhiteFlag(PlayerTypes) const; CvInitCore::setWhiteFlag(PlayerTypes, bool); CvInitCore::getHandicap(PlayerTypes) const; CvInitCore::setHandicap(PlayerTypes, HandicapTypes); CvInitCore::getCiv(PlayerTypes) const; CvInitCore::setCiv(PlayerTypes, CivilizationTypes); CvInitCore::getTeam(PlayerTypes) const; CvInitCore::setTeam(PlayerTypes, TeamTypes); CvInitCore::getLeader(PlayerTypes) const; CvInitCore::setLeader(PlayerTypes, LeaderHeadTypes); CvInitCore::getColor(PlayerTypes) const; CvInitCore::setColor(PlayerTypes, PlayerColorTypes); CvInitCore::getArtStyle(PlayerTypes) const; CvInitCore::setArtStyle(PlayerTypes, ArtStyleTypes); CvInitCore::getPlayableCiv(PlayerTypes) const; CvInitCore::setPlayableCiv(PlayerTypes, bool); CvInitCore::getMinorNationCiv(PlayerTypes) const; CvInitCore::setMinorNationCiv(PlayerTypes, bool); CvInitCore::getLeaderName(PlayerTypes, unsigned int) const; CvInitCore::setLeaderName(PlayerTypes, CvWString const&); CvInitCore::getSlotStatus(PlayerTypes) const; CvInitCore::setSlotStatus(PlayerTypes, SlotStatus); CvInitCore::getSlotClaim(PlayerTypes) const; CvInitCore::setSlotClaim(PlayerTypes, SlotClaim)

## CvTeam::getHandicapType() const [9360] CvTeam.cpp:3698-3727 (depth 0)
    3706: for (iI = 0; iI < MAX_PLAYERS; iI++)
    3708: if (GET_PLAYER((PlayerTypes)iI).isAlive())
    3710: if (GET_PLAYER((PlayerTypes)iI).getTeam() == getID())
    3718: if (iCount > 0)
    3721: return ((HandicapTypes)(iGameHandicap / iCount));
    3723: else
    3725: return ((HandicapTypes)(GC.getDefineINT("STANDARD_HANDICAP")));
    calls: CvPlayer::isAlive() const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::getTeam() const; CvTeam::getID() const; CvPlayer::getHandicapType() const; CvGlobals::getDefineINT(char const*) const; CvGlobals::getInstance()

## CvPlayer::getHandicapType() const [7168] CvPlayer.cpp:12609-12611 (depth 0)
    12610: return GC.getInitCore().getHandicap(getID());
    calls: CvGlobals::getInitCore(); CvGlobals::getInstance(); CvInitCore::getHandicap(PlayerTypes) const; CvPlayer::getID() const

## CvGame::getHandicapType() const [2429] CvGame.cpp:5914-5916 (depth 0)
    5915: return m_eHandicap;

## CvInitCore::setHandicap(PlayerTypes, HandicapTypes) [6445] CvInitCore.cpp:1692-1698 (depth 0)
    1694: if ( checkBounds(eID, 0, MAX_PLAYERS) )
    calls: CvInitCore::checkBounds(int, int, int) const
