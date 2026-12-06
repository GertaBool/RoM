# Query: Under the no tech brokering option, can a tech that was received be traded on to a third player?

From CvTeam::setResearchProgress(TechTypes, int, PlayerTypes), CvPlayer::canTradeItem(PlayerTypes, TradeData, bool) const; callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 2 functions.

Not expanded (calls below depth 0): CvTeam::setResearchProgress(TechTypes, int, PlayerTypes) [9493] (5006 below); CvPlayer::canTradeItem(PlayerTypes, TradeData, bool) const [7613] (1478 below)

## CvTeam::setResearchProgress(TechTypes, int, PlayerTypes) [9493] CvTeam.cpp:5595-5623 (depth 0)
    5601: if (getResearchProgress(eIndex) != iNewValue)
    5606: if (getID() == GC.getGameINLINE().getActiveTeam())
    5612: if (getResearchProgress(eIndex) >= getResearchCost(eIndex))
    5617: if (!GC.getGameINLINE().isMPOption(MPOPTION_SIMULTANEOUS_TURNS) && !GC.getGameINLINE().isOption(GAMEOPTION_NO_TECH_BROKERING))
    calls: CvTeam::getResearchProgress(TechTypes) const; CvGame::getActiveTeam() const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvTeam::getID() const; CvDLLInterfaceIFaceBase::setDirty(…); CvDLLUtilityIFaceBase::getInterfaceIFace(…); CvGlobals::getDLLIFace(); CvTeam::getResearchCost(TechTypes) const; CvPlayer::calculateResearchModifier(TechTypes) const; CvPlayerAI::getPlayer(PlayerTypes); CvPlayer::changeOverflowResearch(int); CvTeam::setHasTech(TechTypes, bool, PlayerTypes, bool, bool); CvGame::isOption(GameOptionTypes) const; CvGame::isMPOption(MultiplayerOptionTypes) const; CvTeam::setNoTradeTech(TechTypes, bool)

## CvPlayer::canTradeItem(PlayerTypes, TradeData, bool) const [7613] CvPlayer.cpp:5411-5723 (depth 0)
    5417: if (bTestDenial)
    5419: return canTradeItem(eWhoTo, item, false) && getTradeDenial(eWhoTo, item) == NO_DENIAL;
    5422: switch (item.m_eItemType)
    5424: case TRADE_TECHNOLOGIES:
    5425: if (!(GC.getGameINLINE().isOption(GAMEOPTION_NO_TECH_TRADING)))
    5427: if (GC.getTechInfo((TechTypes)(item.m_iData)).isTrade())
    5429: if (GET_TEAM(getTeam()).isHasTech((TechTypes)(item.m_iData)) && !(GET_TEAM(getTeam()).isNoTradeTech((TechTypes)(item.m_iData))))
    5431: if (!GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isHasTech((TechTypes)(item.m_iData)))
    5435: if (GET_TEAM(getTeam()).isTechTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isTechTrading())
    5439: if (GET_PLAYER(eWhoTo).canResearch(((TechTypes)item.m_iData), true))
    5441: return true;
    5449: break;
    5451: case TRADE_RESOURCES:
    5454: if (canTradeNetworkWith(eWhoTo))
    5456: if (!GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isBonusObsolete((BonusTypes) item.m_iData) && !GET_TEAM(getTeam()).isBonusObsolete((BonusTypes) item.m_iData))
    5459: if (getNumTradeableBonuses((BonusTypes) item.m_iData) > (bCanTradeAll ? 0 : 1))
    5463: return true;
    5468: break;
    5470: case TRADE_CITIES:
    5474: if (NULL != pCityTraded && pCityTraded->getLiberationPlayer(false) == eWhoTo)
    5476: return true;
    5479: if (GET_PLAYER(eWhoTo).canReceiveTradeCity())
    5481: if (0 == GC.getGameINLINE().getMaxCityElimination())
    5483: if (!GET_TEAM(getTeam()).isAVassal() && !GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isVassal(getTeam()))
    5486: if (pOurCapitalCity != NULL)
    5488: if (pOurCapitalCity->getID() != item.m_iData)
    5490: return true;
    5497: break;
    5499: case TRADE_GOLD:
    5500: if (GET_TEAM(getTeam()).isGoldTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isGoldTrading())
    5502: if (getGold() >= item.m_iData)
    5504: return true;
    5507: break;
    5509: case TRADE_GOLD_PER_TURN:
    5510: if (GET_TEAM(getTeam()).isGoldTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isGoldTrading())
    5512: return true;
    5514: break;
    5516: case TRADE_MAPS:
    5517: if (getTeam() != GET_PLAYER(eWhoTo).getTeam())
    5519: if (GET_TEAM(getTeam()).isMapTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isMapTrading())
    5521: return true;
    5524: break;
    5526: case TRADE_VASSAL:
    5527: case TRADE_SURRENDER:
    5533: if (!isHuman() || GET_PLAYER(eWhoTo).isHuman() || (GC.getBBAI_HUMAN_AS_VASSAL_OPTION()))
    5540: if (kMasterTeam.isVassalStateTrading())
    5542: if (!kVassalTeam.isAVassal() && !kMasterTeam.isAVassal() && getTeam() != GET_PLAYER(eWhoTo).getTeam())
    5544: if ((kMasterTeam.isAtWar(getTeam()) || item.m_iData == 1) && item.m_eItemType == TRADE_SURRENDER)
    5546: return true;
    5549: if (!kMasterTeam.isAtWar(getTeam()) && item.m_eItemType == TRADE_VASSAL)
    5551: return true;
    5556: break;
    5558: case TRADE_PEACE:
    5559: if (!(GET_TEAM(getTeam()).isHuman()))
    5561: if (!(GET_TEAM(getTeam()).isAVassal()))
    5563: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)(item.m_iData)) && GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isHasMet((TeamTypes)(item.m_iData)))
    5565: if (atWar(getTeam(), ((TeamTypes)(item.m_iData))))
    5567: return true;
    5572: break;
    5574: case TRADE_WAR:
    5575: if (!(GET_TEAM(getTeam()).isHuman()))
    5577: if (!(GET_TEAM(getTeam()).isAVassal()))
    5579: if (!GET_TEAM((TeamTypes)item.m_iData).isAVassal())
    5581: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)(item.m_iData)) && GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isHasMet((TeamTypes)(item.m_iData)))
    5583: if (GET_TEAM(getTeam()).canDeclareWar((TeamTypes)(item.m_iData)))
    5585: return true;
    5591: break;
    5593: case TRADE_EMBARGO:
    5594: if (!(GET_TEAM(getTeam()).isHuman()))
    5596: if (GET_TEAM(getTeam()).isHasMet((TeamTypes)(item.m_iData)) && GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isHasMet((TeamTypes)(item.m_iData)))
    5598: if (canStopTradingWithTeam((TeamTypes)(item.m_iData)))
    5600: return true;
    5604: break;
    5606: case TRADE_CIVIC:
    5615: if (!(GET_TEAM(getTeam()).isHuman()) || (getTeam() == GET_PLAYER(eWhoTo).getTeam()))
    5620: if (GET_PLAYER(eWhoTo).isCivic((CivicTypes)(item.m_iData)))
    5622: if (canDoCivics((CivicTypes)(item.m_iData)) && !isCivic((CivicTypes)(item.m_iData)))
    5624: if (canRevolution(NULL))
    5626: return true;
    5631: break;
    5633: case TRADE_RELIGION:
    5642: if (!(GET_TEAM(getTeam()).isHuman()) || (getTeam() == GET_PLAYER(eWhoTo).getTeam()))
    5647: if (GET_PLAYER(eWhoTo).getStateReligion() == ((ReligionTypes)(item.m_iData)))
    5649: if (canConvert((ReligionTypes)(item.m_iData)))
    5651: return true;
    5655: break;
    5657: case TRADE_OPEN_BORDERS:
    5658: if (getTeam() != GET_PLAYER(eWhoTo).getTeam())
    5660: if (!atWar(getTeam(), GET_PLAYER(eWhoTo).getTeam()))
    5662: if (!(GET_TEAM(getTeam()).isOpenBorders(GET_PLAYER(eWhoTo).getTeam())))
    5664: if (GET_TEAM(getTeam()).isOpenBordersTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isOpenBordersTrading())
    5666: return true;
    5671: break;
    5673: case TRADE_DEFENSIVE_PACT:
    5674: if (!(GET_TEAM(getTeam()).isAVassal()) && !(GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isAVassal()))
    5676: if (getTeam() != GET_PLAYER(eWhoTo).getTeam() && !GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isVassal(getTeam()))
    5678: if (!atWar(getTeam(), GET_PLAYER(eWhoTo).getTeam()))
    5680: if (!(GET_TEAM(getTeam()).isDefensivePact(GET_PLAYER(eWhoTo).getTeam())))
    5682: if (GET_TEAM(getTeam()).isDefensivePactTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isDefensivePactTrading())
    5684: if ((GET_TEAM(getTeam()).getAtWarCount(true) == 0) && (GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).getAtWarCount(true) == 0))
    5686: if (GET_TEAM(getTeam()).canSignDefensivePact(GET_PLAYER(eWhoTo).getTeam()))
    5688: return true;
    5696: break;
    5698: case TRADE_PERMANENT_ALLIANCE:
    5699: if (!(GET_TEAM(getTeam()).isAVassal()) && !(GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isAVassal()))
    5701: if (getTeam() != GET_PLAYER(eWhoTo).getTeam() && !GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isVassal(getTeam()))
    5703: if (!atWar(getTeam(), GET_PLAYER(eWhoTo).getTeam()))
    5705: if (GET_TEAM(getTeam()).isPermanentAllianceTrading() || GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).isPermanentAllianceTrading())
    5707: if ((GET_TEAM(getTeam()).getNumMembers() == 1) && (GET_TEAM(GET_PLAYER(eWhoTo).getTeam()).getNumMembers() == 1))
    5709: return true;
    5715: break;
    5717: case TRADE_PEACE_TREATY:
    5718: return true;
    5719: break;
    5722: return false;
    calls: CvPlayer::canTradeItem(PlayerTypes, TradeData, bool) const; CvPlayer::getTradeDenial(PlayerTypes, TradeData) const; CvGame::isOption(GameOptionTypes) const; CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvGlobals::getTechInfo(TechTypes); CvTechInfo::isTrade() const; CvPlayer::getTeam() const; CvTeam::isHasTech(TechTypes) const; CvTeam::isNoTradeTech(TechTypes) const; CvTeamAI::getTeam(TeamTypes); CvPlayerAI::getPlayer(PlayerTypes); CvTeam::isTechTrading() const; CvPlayer::canResearch(TechTypes, bool) const; CvPlayer::canTradeNetworkWith(PlayerTypes) const; CvTeam::isBonusObsolete(BonusTypes) const; CvPlayer::isHuman() const; CvTeam::isVassal(TeamTypes) const; CvPlayer::getNumTradeableBonuses(BonusTypes) const; CvPlayer::getCity(int) const; CvCity::getLiberationPlayer(bool) const; CvPlayer::canReceiveTradeCity() const; CvGame::getMaxCityElimination() const; CvTeam::isAVassal() const; CvPlayer::getCapitalCity() const; CvCity::getID() const; CvTeam::isGoldTrading() const; CvPlayer::getGold() const; CvTeam::isMapTrading() const; CvGlobals::getBBAI_HUMAN_AS_VASSAL_OPTION(); CvTeam::isVassalStateTrading() const; CvTeam::isAtWar(TeamTypes) const; CvTeam::isHuman() const; CvTeam::isHasMet(TeamTypes) const; atWar(TeamTypes, TeamTypes); CvTeam::canDeclareWar(TeamTypes) const; CvPlayer::canStopTradingWithTeam(TeamTypes, bool) const; CvPlayer::isCivic(CivicTypes) const; CvPlayer::canDoCivics(CivicTypes) const; CvPlayer::canRevolution(CivicTypes*) const; CvPlayer::getStateReligion() const; CvPlayer::canConvert(ReligionTypes) const; CvTeam::isOpenBorders(TeamTypes) const; CvTeam::isOpenBordersTrading() const; CvTeam::isDefensivePact(TeamTypes) const; CvTeam::isDefensivePactTrading() const; CvTeam::getAtWarCount(bool, bool) const; CvTeam::canSignDefensivePact(TeamTypes); CvTeam::isPermanentAllianceTrading() const; CvTeam::getNumMembers() const
