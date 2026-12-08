# Query: Which deals does the war log record: the body of the deal writer

From warLogDeal(PlayerTypes, PlayerTypes, CLinkList<TradeData>*, CLinkList<TradeData>*); callees to depth 0. Source: /root/src/rom/Assets/CvGameCoreDLL at ede81881b7de (the map's commit). 1 functions.

Not expanded (calls below depth 0): warLogDeal(PlayerTypes, PlayerTypes, CLinkList<TradeData>*, CLinkList<TradeData>*) [2745] (64 below)

## warLogDeal(PlayerTypes, PlayerTypes, CLinkList<TradeData>*, CLinkList<TradeData>*) [2745] CvGameCoreUtils.cpp:3745-3762 (depth 0)
    3746: if (!warLogOn() || eFirst == NO_PLAYER || eSecond == NO_PLAYER) return;
    3747: if (!GET_PLAYER(eFirst).isHuman() && !GET_PLAYER(eSecond).isHuman()) return;
    3749: for (int iSide = 0; iSide < 2; iSide++)
    3751: CLinkList<TradeData>* pList = (iSide == 0) ? pFirstList : pSecondList;
    3752: szItems += (iSide == 0) ? "" : "\t";
    3753: if (pList == NULL) continue;
    3754: for (CLLNode<TradeData>* pNode = pList->head(); pNode != NULL; pNode = pList->next(pNode))
    calls: warLogOn(); CvPlayer::isHuman() const; CvPlayerAI::getPlayer(PlayerTypes); CvString::CvString(); CLinkList<TradeData>::next(CLLNode<TradeData>*) const; CLinkList<TradeData>::head() const; CvString::~CvString(); CvString::format(char const*, ...); CvGame::getGameTurn(); CvGlobals::getInstance(); CvGlobals::getGameINLINE(); CvString::Format(char const*, ...); warLogLine(CvString const&)
