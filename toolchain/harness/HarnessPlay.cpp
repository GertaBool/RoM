// Harness-only: one seat played turn by turn from outside, as the human (the "play seat").
//
// With HARNESS_PLAY=<player> the seat is made human (its init-core slot taken), so the game's own human
// rules apply: no AI research, civics, slider, production, hurry, draft, upgrades or diplomacy for it; the
// city governor works its tiles as it does for a human; units move only on orders, or when automated.
// On each of its turns main.cpp asks HH_playReady, writes HH_playView to HARNESS_PLAY_DIR, waits for an
// order file and passes each line to HH_playCommand; "end" ends the turn (HH_playEndTurn).
//
// The view holds only what the seat's team knows: its own cities and units, revealed plots, foreign units
// on plots it sees, revealed foreign cities (their size only while seen), the players it has met with war
// state, attitude and score, and the events of its units and wars since the last view.
// Orders go through the game's own functions: CvSelectionGroup::pushMission, CvUnit::doCommand,
// CvSelectionGroup::setAutomateType, CvCity::pushOrder, CvPlayer::pushResearch, setCommercePercent,
// revolution, CvTeam::declareWar, and deals the other side accepts by AI_considerOffer, then implementDeal.
// Nothing here acts without HARNESS_PLAY.
#include "CvGameCoreDLL.h"
#include "CvGameAI.h"
#include "CvMap.h"
#include "CvPlot.h"
#include "CvPlayerAI.h"
#include "CvTeamAI.h"
#include "CvUnit.h"
#include "CvCity.h"
#include "CvSelectionGroup.h"
#include "CvInfos.h"
#include "AICivicPolicy.h"
#include "CvInitCore.h"
#include "CvDLLFAStarIFaceBase.h"
#include "FAStarNode.h"
#include "CvGameCoreUtils.h"
#include "HarnessPeek.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <algorithm>
#include <set>
#include <string>
#include <vector>
#include <sstream>

namespace
{
	int g_iSeat = -1;
	std::string g_events;           // events since the last view
	std::string g_lastEvents;       // the events the last view showed: the state, written after the view, carries them
	bool g_bAlert = false;          // something a player must look at (auto stops)
	std::set<int> g_seenForeign;    // foreign military units near the seat at the last interrupt check
	bool g_bMapShown = false;

	CvPlayerAI& seat() { return GET_PLAYER((PlayerTypes)g_iSeat); }
	std::string combatCheckJson();   // HarnessPlay.cpp below: the order combatcheck
	TeamTypes seatTeam() { return seat().getTeam(); }
	int seatTechCount() { int n = 0; for (int t = 0; t < GC.getNumTechInfos(); ++t) if (GET_TEAM(seatTeam()).isHasTech((TechTypes)t)) ++n; return n; }

	const char* typeName(int iInfo, const char* kind)
	{
		if (iInfo < 0) return "NONE";
		if (strcmp(kind, "unit") == 0) return GC.getUnitInfo((UnitTypes)iInfo).getType();
		if (strcmp(kind, "building") == 0) return GC.getBuildingInfo((BuildingTypes)iInfo).getType();
		if (strcmp(kind, "project") == 0) return GC.getProjectInfo((ProjectTypes)iInfo).getType();
		if (strcmp(kind, "process") == 0) return GC.getProcessInfo((ProcessTypes)iInfo).getType();
		if (strcmp(kind, "tech") == 0) return GC.getTechInfo((TechTypes)iInfo).getType();
		if (strcmp(kind, "civic") == 0) return GC.getCivicInfo((CivicTypes)iInfo).getType();
		if (strcmp(kind, "terrain") == 0) return GC.getTerrainInfo((TerrainTypes)iInfo).getType();
		if (strcmp(kind, "feature") == 0) return GC.getFeatureInfo((FeatureTypes)iInfo).getType();
		if (strcmp(kind, "bonus") == 0) return GC.getBonusInfo((BonusTypes)iInfo).getType();
		if (strcmp(kind, "improvement") == 0) return GC.getImprovementInfo((ImprovementTypes)iInfo).getType();
		if (strcmp(kind, "promotion") == 0) return GC.getPromotionInfo((PromotionTypes)iInfo).getType();
		if (strcmp(kind, "civ") == 0) return GC.getCivilizationInfo((CivilizationTypes)iInfo).getType();
		if (strcmp(kind, "hurry") == 0) return GC.getHurryInfo((HurryTypes)iInfo).getType();
		if (strcmp(kind, "specialist") == 0) return GC.getSpecialistInfo((SpecialistTypes)iInfo).getType();
		return "?";
	}

	// The type without its prefix: UNIT_WARRIOR -> WARRIOR
	std::string shortName(const char* sz)
	{
		const char* p = strchr(sz, '_');
		return p != NULL ? std::string(p + 1) : std::string(sz);
	}

	std::string orderText(const OrderData& o)
	{
		switch (o.eOrderType)
		{
		case ORDER_TRAIN: return shortName(typeName(o.iData1, "unit"));
		case ORDER_CONSTRUCT: return shortName(typeName(o.iData1, "building"));
		case ORDER_CREATE: return shortName(typeName(o.iData1, "project"));
		case ORDER_MAINTAIN: return shortName(typeName(o.iData1, "process"));
		default: return "?";
		}
	}

	bool isMilitary(const CvUnit* pUnit)
	{
		return pUnit->canAttack() || pUnit->canDefend();
	}

	std::string unitLine(CvUnit* pUnit)
	{
		std::ostringstream s;
		CvSelectionGroup* pGroup = pUnit->getGroup();
		s << pUnit->getID() << " " << shortName(GC.getUnitInfo(pUnit->getUnitType()).getType())
		  << " (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ")"
		  << " hp" << (100 * (pUnit->maxHitPoints() - pUnit->getDamage()) / std::max(1, pUnit->maxHitPoints()))
		  << " mv" << pUnit->movesLeft() / GC.getMOVE_DENOMINATOR() << "/" << pUnit->maxMoves() / GC.getMOVE_DENOMINATOR()
		  << " str" << pUnit->baseCombatStr() << " xp" << pUnit->getExperience();
		if (pUnit->isPromotionReady())
		{
			s << " PROMOTE(";
			for (int i = 0; i < GC.getNumPromotionInfos(); ++i) if (pUnit->canPromote((PromotionTypes)i, -1)) s << " " << shortName(typeName(i, "promotion"));
			s << ")";
		}
		if (pGroup != NULL)
		{
			if (pGroup->getNumUnits() > 1) s << " grp" << pGroup->getID() << (pGroup->getHeadUnit() == pUnit ? "*" : "");
			if (pGroup->isAutomated()) s << " auto";
			CLLNode<MissionData>* pNode = pGroup->headMissionQueueNode();
			if (pNode != NULL)
			{
				s << " mission " << shortName(GC.getMissionInfo(pNode->m_data.eMissionType).getType());
				if (pNode->m_data.eMissionType == MISSION_MOVE_TO) s << "(" << pNode->m_data.iData1 << "," << pNode->m_data.iData2 << ")";
			}
			else if (pGroup->getActivityType() != ACTIVITY_AWAKE)
			{
				static const char* acts[] = { "AWAKE", "HOLD", "SLEEP", "HEAL", "SENTRY", "INTERCEPT", "MISSION", "PATROL", "PLUNDER" };
				const int a = pGroup->getActivityType();
				s << " " << ((a >= 0 && a < 9) ? acts[a] : "ACT");
			}
			else if (pUnit->canMove()) s << " IDLE";
		}
		if (pUnit->getTransportUnit() != NULL) s << " in" << pUnit->getTransportUnit()->getID();
		return s.str();
	}

	// One plot of the map: terrain, overlay (feature, else '.'), object (city, units, else bonus or improvement)
	std::string plotCell(CvPlot* pPlot)
	{
		const TeamTypes eTeam = seatTeam();
		if (!pPlot->isRevealed(eTeam, false)) return "   ";
		char t = '?';
		if (pPlot->isPeak()) t = 'M';
		else if (pPlot->isWater()) t = (pPlot->getTerrainType() >= 0 && strstr(GC.getTerrainInfo(pPlot->getTerrainType()).getType(), "COAST")) ? '~' : '=';
		else
		{
			const std::string sT = shortName(GC.getTerrainInfo(pPlot->getTerrainType()).getType());
			t = (char)tolower(sT.empty() ? '?' : sT[0]);
			if (pPlot->isHills()) t = (char)toupper(t);
		}
		char f = '.';
		if (pPlot->getFeatureType() != NO_FEATURE)
		{
			const std::string sF = shortName(GC.getFeatureInfo(pPlot->getFeatureType()).getType());
			f = (char)tolower(sF.empty() ? '?' : sF[0]);
		}
		if (pPlot->isRiver() && f == '.') f = 'r';
		char o = ' ';
		const bool bVisible = pPlot->isVisible(eTeam, false);
		if (pPlot->isCity() && pPlot->getRevealedOwner(eTeam, false) != NO_PLAYER)
		{
			o = (pPlot->getRevealedOwner(eTeam, false) == g_iSeat) ? '@' : 'C';
		}
		else if (bVisible && pPlot->getNumUnits() > 0)
		{
			bool bMine = false, bForeign = false, bEnemy = false;
			CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
			while (pNode != NULL)
			{
				CvUnit* pUnit = ::getUnit(pNode->m_data);
				pNode = pPlot->nextUnitNode(pNode);
				if (pUnit == NULL || pUnit->isInvisible(eTeam, false)) continue;
				if (pUnit->getOwnerINLINE() == g_iSeat) bMine = true;
				else if (GET_TEAM(eTeam).isAtWar(pUnit->getTeam())) bEnemy = true;
				else bForeign = true;
			}
			o = bEnemy ? '!' : (bForeign ? 'f' : (bMine ? 'u' : ' '));
		}
		if (o == ' ' && pPlot->getBonusType(eTeam) != NO_BONUS) o = '*';
		else if (o == ' ' && pPlot->getRevealedImprovementType(eTeam, false) != NO_IMPROVEMENT) o = '+';
		std::string r; r += t; r += f; r += o;
		return r;
	}

	std::string ownerMapChar(CvPlot* pPlot)
	{
		const TeamTypes eTeam = seatTeam();
		if (!pPlot->isRevealed(eTeam, false)) return " ";
		const PlayerTypes eOwner = pPlot->getRevealedOwner(eTeam, false);
		if (eOwner == NO_PLAYER) return pPlot->isWater() ? "~" : ".";
		if (eOwner == g_iSeat) return "@";
		if (GET_PLAYER(eOwner).isBarbarian()) return "b";
		char c = (char)('A' + (eOwner % 26));
		return std::string(1, c);
	}

	void appendMap(std::ostringstream& s, int x0, int y0, int x1, int y1)
	{
		const CvMap& kMap = GC.getMapINLINE();
		x0 = std::max(0, x0); y0 = std::max(0, y0);
		x1 = std::min(kMap.getGridWidthINLINE() - 1, x1); y1 = std::min(kMap.getGridHeightINLINE() - 1, y1);
		s << "MAP x" << x0 << "-" << x1 << " y" << y1 << "-" << y0 << " (3 chars a plot: terrain, feature, object; "
		     "upper case terrain = hills, M peak, ~ coast, = ocean; feature first letter, r river; object @ own city, C foreign city, "
		     "u own units, f foreign units, ! enemy units, * resource, + improvement)\n     ";
		for (int x = x0; x <= x1; ++x) { char b[8]; sprintf(b, "%-3d", x % 1000); s << b; }
		s << "\n";
		for (int y = y1; y >= y0; --y)
		{
			char b[8]; sprintf(b, "%3d  ", y); s << b;
			for (int x = x0; x <= x1; ++x) s << plotCell(kMap.plotINLINE(x, y));
			s << "\n";
		}
		s << "OWNERS (@ own, letter = player id A=0 B=1 ..., b barbarian, . unowned land)\n";
		for (int y = y1; y >= y0; --y)
		{
			char b[8]; sprintf(b, "%3d  ", y); s << b;
			for (int x = x0; x <= x1; ++x) s << ownerMapChar(kMap.plotINLINE(x, y));
			s << "\n";
		}
	}

	// The box around what the seat has revealed of its own land and units, with a margin
	void ownBox(int& x0, int& y0, int& x1, int& y1)
	{
		x0 = y0 = 100000; x1 = y1 = -1;
		int iLoop;
		for (CvCity* pCity = seat().firstCity(&iLoop); pCity != NULL; pCity = seat().nextCity(&iLoop))
		{
			x0 = std::min(x0, pCity->getX_INLINE()); x1 = std::max(x1, pCity->getX_INLINE());
			y0 = std::min(y0, pCity->getY_INLINE()); y1 = std::max(y1, pCity->getY_INLINE());
		}
		for (CvUnit* pUnit = seat().firstUnit(&iLoop); pUnit != NULL; pUnit = seat().nextUnit(&iLoop))
		{
			x0 = std::min(x0, pUnit->getX_INLINE()); x1 = std::max(x1, pUnit->getX_INLINE());
			y0 = std::min(y0, pUnit->getY_INLINE()); y1 = std::max(y1, pUnit->getY_INLINE());
		}
		if (x1 < 0) { x0 = 0; y0 = 0; x1 = 20; y1 = 20; }
		x0 -= 8; y0 -= 6; x1 += 8; y1 += 6;
	}

	int parseType(const std::string& s) { return GC.getInfoTypeForString(s.c_str(), true); }

	CvUnit* ownUnit(int iID)
	{
		CvUnit* pUnit = seat().getUnit(iID);
		return pUnit;
	}

	void note(const std::string& s, bool bAlert)
	{
		char b[32]; sprintf(b, "T%d ", GC.getGameINLINE().getGameTurn());
		g_events += b + s + "\n";
		if (bAlert) g_bAlert = true;
	}


	std::set<std::string> g_lastOptions;   // option items shown in the last view, to mark new ones

	// What the seat could do now that a player must not overlook: civics allowed besides those held, the build
	// menu of all its cities, unit upgrades, its resources, and the threat next to each city. "+" marks an item
	// that was not on the list at the last view.
	void appendOptions(std::ostringstream& s)
	{
		CvPlayerAI& k = seat();
		const TeamTypes eTeam = seatTeam();
		std::set<std::string> now;
		std::string line;
		#define OPT(key, text) { now.insert(key); line += (g_lastOptions.find(key) == g_lastOptions.end() && !g_lastOptions.empty() ? " +" : " "); line += text; }
		s << "OPTIONS (+ = new since the last view)\n  civics allowed:";
		for (int iOpt = 0; iOpt < GC.getNumCivicOptionInfos(); ++iOpt)
		{
			line.clear();
			for (int c = 0; c < GC.getNumCivicInfos(); ++c)
			{
				if (GC.getCivicInfo((CivicTypes)c).getCivicOptionType() != iOpt || k.getCivics((CivicOptionTypes)iOpt) == c) continue;
				if (!k.canDoCivics((CivicTypes)c)) continue;
				const std::string n = shortName(typeName(c, "civic"));
				OPT("civic " + n, n);
			}
			if (!line.empty())
				s << "\n    " << shortName(GC.getCivicOptionInfo((CivicOptionTypes)iOpt).getType()) << " (holds "
				  << shortName(typeName(k.getCivics((CivicOptionTypes)iOpt), "civic")) << "):" << line;
		}
		int iLoop;
		std::map<std::string, std::pair<int, std::string> > units, buildings;   // name -> fewest turns, city
		for (CvCity* pCity = k.firstCity(&iLoop); pCity != NULL; pCity = k.nextCity(&iLoop))
		{
			const std::string cn = CvString(pCity->getName()).GetCString();
			for (int u = 0; u < GC.getNumUnitInfos(); ++u)
			{
				if (!pCity->canTrain((UnitTypes)u)) continue;
				const std::string n = shortName(typeName(u, "unit"));
				const int iTurns = pCity->getProductionTurnsLeft((UnitTypes)u, 0);
				if (units.find(n) == units.end() || iTurns < units[n].first) units[n] = std::make_pair(iTurns, cn);
			}
			for (int b = 0; b < GC.getNumBuildingInfos(); ++b)
			{
				if (!pCity->canConstruct((BuildingTypes)b)) continue;
				const std::string n = shortName(typeName(b, "building"));
				const int iTurns = pCity->getProductionTurnsLeft((BuildingTypes)b, 0);
				if (buildings.find(n) == buildings.end() || iTurns < buildings[n].first) buildings[n] = std::make_pair(iTurns, cn);
			}
		}
		line.clear();
		for (std::map<std::string, std::pair<int, std::string> >::iterator it = units.begin(); it != units.end(); ++it)
		{
			char b[64]; sprintf(b, "%s(%d)", it->first.c_str(), it->second.first);
			OPT("unit " + it->first, b);
		}
		s << "\n  units (fewest turns in any city):" << line;
		line.clear();
		for (std::map<std::string, std::pair<int, std::string> >::iterator it = buildings.begin(); it != buildings.end(); ++it)
		{
			char b[64]; sprintf(b, "%s(%d)", it->first.c_str(), it->second.first);
			OPT("building " + it->first, b);
		}
		s << "\n  buildings (fewest turns in any city):" << (line.empty() ? std::string(" none") : line);
		line.clear();
		std::set<std::string> seenUp;
		for (CvUnit* pUnit = k.firstUnit(&iLoop); pUnit != NULL; pUnit = k.nextUnit(&iLoop))
		{
			for (int u = 0; u < GC.getNumUnitInfos(); ++u)
			{
				if (!pUnit->canUpgrade((UnitTypes)u)) continue;
				const std::string n = shortName(typeName(pUnit->getUnitType(), "unit")) + "->" + shortName(typeName(u, "unit"));
				if (seenUp.insert(n).second) { char b[96]; sprintf(b, "%s(%d gold)", n.c_str(), pUnit->upgradePrice((UnitTypes)u)); OPT("upgrade " + n, b); }
			}
		}
		s << "\n  upgrades possible now:" << (line.empty() ? std::string(" none") : line);
		line.clear();
		for (int i = 0; i < GC.getNumBonusInfos(); ++i)
		{
			if (k.getNumAvailableBonuses((BonusTypes)i) <= 0) continue;
			char b[64]; sprintf(b, "%s(%d)", shortName(typeName(i, "bonus")).c_str(), k.getNumAvailableBonuses((BonusTypes)i));
			OPT("bonus " + shortName(typeName(i, "bonus")), b);
		}
		s << "\n  resources connected:" << (line.empty() ? std::string(" none") : line);
		s << "\n  threats (attack units seen within 3 plots of a city: owner, war, units, summed strength; own defenders):";
		const CvMap& kMap = GC.getMapINLINE();
		for (CvCity* pCity = k.firstCity(&iLoop); pCity != NULL; pCity = k.nextCity(&iLoop))
		{
			std::map<int, std::pair<int, int> > byOwner;   // owner -> units, strength
			for (int dx = -3; dx <= 3; ++dx) for (int dy = -3; dy <= 3; ++dy)
			{
				CvPlot* pPlot = plotXY(pCity->getX_INLINE(), pCity->getY_INLINE(), dx, dy);
				if (pPlot == NULL || !pPlot->isVisible(eTeam, false)) continue;
				CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
				while (pNode != NULL)
				{
					CvUnit* pUnit = ::getUnit(pNode->m_data);
					pNode = pPlot->nextUnitNode(pNode);
					if (pUnit == NULL || pUnit->getTeam() == eTeam || pUnit->isInvisible(eTeam, false) || !pUnit->canAttack()) continue;
					byOwner[pUnit->getOwnerINLINE()].first++;
					byOwner[pUnit->getOwnerINLINE()].second += pUnit->baseCombatStr();
				}
			}
			if (byOwner.empty()) continue;
			int iDef = 0, iDefStr = 0;
			CLLNode<IDInfo>* pNode = pCity->plot()->headUnitNode();
			while (pNode != NULL)
			{
				CvUnit* pU = ::getUnit(pNode->m_data);
				pNode = pCity->plot()->nextUnitNode(pNode);
				if (pU != NULL && pU->getOwnerINLINE() == g_iSeat && pU->canDefend()) { ++iDef; iDefStr += pU->baseCombatStr(); }
			}
			s << "\n    " << CvString(pCity->getName()).GetCString() << " (" << pCity->getX_INLINE() << "," << pCity->getY_INLINE() << ") defenders "
			  << iDef << " str" << iDefStr << " def" << pCity->getDefenseModifier(false) << "%:";
			for (std::map<int, std::pair<int, int> >::iterator it = byOwner.begin(); it != byOwner.end(); ++it)
				s << " P" << it->first << (GET_TEAM(eTeam).isAtWar(GET_PLAYER((PlayerTypes)it->first).getTeam()) ? " WAR " : " peace ")
				  << it->second.first << " units str" << it->second.second << ";";
		}
		s << "\n";
		#undef OPT
		g_lastOptions = now;
	}

	// Why a unit has no path to a plot: the first of the game's own tests that fails, in the order the pathfinder meets
	// them (CvUnit::canMoveInto and its parts); "" if none of these fails (the plot is shut off by plots in between)
	std::string jnum(int i);
	std::string noPathReason(CvUnit* pUnit, CvPlot* pTo)
	{
		const TeamTypes eTeam = seatTeam();
		if (!pTo->isRevealed(eTeam, false)) return "the plot is not revealed";
		if (pUnit->getDomainType() == DOMAIN_LAND && pTo->isWater() && !pUnit->canMoveAllTerrain()) return "a land unit cannot enter water (it needs a transport)";
		if (pUnit->getDomainType() == DOMAIN_SEA && !pTo->isWater() && !pTo->isFriendlyCity(*pUnit, true)) return "a sea unit enters land only in a friendly coastal city";
		if (pUnit->getDomainType() == DOMAIN_LAND && pTo->getArea() != pUnit->plot()->getArea()) return "the plot is on another landmass (area " + jnum(pTo->getArea()) + ", the unit's is " + jnum(pUnit->plot()->getArea()) + ")";
		if (pTo->getTeam() != NO_TEAM && !pUnit->canEnterTerritory(pTo->getTeam())) return "the plot is in the borders of team " + jnum(pTo->getTeam()) + ", closed to us (no open borders, no war)";
		if (pTo->getTerrainType() != NO_TERRAIN && pUnit->getUnitInfo().getTerrainImpassable(pTo->getTerrainType()))
		{
			const int eTech = pUnit->getUnitInfo().getTerrainPassableTech(pTo->getTerrainType());
			if (eTech == NO_TECH || !GET_TEAM(eTeam).isHasTech((TechTypes)eTech)) return std::string("the unit cannot enter ") + GC.getTerrainInfo(pTo->getTerrainType()).getType() + (eTech != NO_TECH ? std::string(" before ") + GC.getTechInfo((TechTypes)eTech).getType() : std::string("")) + " (sea units may inside our borders)";
		}
		if (pTo->isImpassable()) return "the plot is impassable (a peak, or a feature no unit enters)";
		if (!pUnit->canMoveInto(pTo)) return "the unit cannot enter the plot (CvUnit::canMoveInto: units or a city there)";
		return "";
	}

	std::string jnum(int i) { char b[24]; sprintf(b, "%d", i); return b; }

	bool dealWith(PlayerTypes eOther, TradeableItems eItem, int iData, bool bBothSides, std::string& out)
	{
		CLinkList<TradeData> ourList, theirList;
		TradeData item;
		setTradeItem(&item, eItem, iData);
		if (!seat().canTradeItem(eOther, item, true)) { out = "cannot trade that item"; return false; }
		ourList.insertAtEnd(item);
		if (bBothSides)
		{
			TradeData theirItem;
			setTradeItem(&theirItem, eItem, iData);
			theirList.insertAtEnd(theirItem);
		}
		if (!GET_PLAYER(eOther).AI_considerOffer((PlayerTypes)g_iSeat, &ourList, &theirList))
		{
			out = "refused";
			return false;
		}
		GC.getGameINLINE().implementDeal((PlayerTypes)g_iSeat, eOther, &ourList, &theirList);
		out = "accepted";
		return true;
	}
}

// Events the rest of the harness reports (HarnessScenario.cpp)
void HH_playNoteCombat(CvUnit* pWinner, CvUnit* pLoser)
{
	if (g_iSeat < 0 || pWinner == NULL || pLoser == NULL) return;
	const bool bMineW = pWinner->getOwnerINLINE() == g_iSeat, bMineL = pLoser->getOwnerINLINE() == g_iSeat;
	if (!bMineW && !bMineL) return;
	std::ostringstream s;
	s << "combat at (" << pLoser->getX_INLINE() << "," << pLoser->getY_INLINE() << "): "
	  << (bMineW ? "own " : "P") << (bMineW ? "" : "") ;
	if (!bMineW) s << pWinner->getOwnerINLINE() << " ";
	s << shortName(GC.getUnitInfo(pWinner->getUnitType()).getType()) << " " << pWinner->getID() << " beat "
	  << (bMineL ? "own " : "P");
	if (!bMineL) s << pLoser->getOwnerINLINE() << " ";
	s << shortName(GC.getUnitInfo(pLoser->getUnitType()).getType()) << " " << pLoser->getID()
	  << " (winner hp " << (pWinner->maxHitPoints() - pWinner->getDamage()) << ")";
	note(s.str(), true);
}

void HH_playNoteWar(bool bWar, TeamTypes eTeam, TeamTypes eOther)
{
	if (g_iSeat < 0) return;
	if (eTeam != seatTeam() && eOther != seatTeam()) return;
	std::ostringstream s;
	s << (bWar ? "WAR: team " : "PEACE: team ") << eTeam << (bWar ? " declared war on team " : " and team ") << eOther;
	note(s.str(), true);
}

extern "C" __declspec(dllexport) int HH_playInit(int iSeat)
{
	if (iSeat < 0 || iSeat >= MAX_CIV_PLAYERS || !GET_PLAYER((PlayerTypes)iSeat).isAlive()) return 0;
	g_iSeat = iSeat;
	GC.getInitCore().setSlotStatus((PlayerTypes)iSeat, SS_TAKEN);
	GET_PLAYER((PlayerTypes)iSeat).updateHuman();
	if (GC.getGameINLINE().getActivePlayer() != (PlayerTypes)iSeat) GC.getGameINLINE().setActivePlayer((PlayerTypes)iSeat, false);
	return GET_PLAYER((PlayerTypes)iSeat).isHuman() ? 1 : 0;
}

// 1 while the seat's turn is open and waits for orders (no unit busy)
extern "C" __declspec(dllexport) int HH_playReady()
{
	if (g_iSeat < 0) return 0;
	CvPlayerAI& k = seat();
	if (!k.isAlive()) return 0;
	return (k.isTurnActive() && !k.isEndTurn() && !k.isAutoMoves() && !k.hasBusyUnit()) ? 1 : 0;
}

extern "C" __declspec(dllexport) void HH_playEndTurn()
{
	if (g_iSeat >= 0 && seat().isTurnActive()) seat().setEndTurn(true);
}

// 1 when an auto-ended turn should stop for the player: an alert event, a city without orders, no research,
// an idle unit, or a foreign military unit near the seat's cities or inside its land that was not there before
extern "C" __declspec(dllexport) int HH_playInterrupt(char* szWhy, int iSize)
{
	// Observing must not change the game: the AI getters below fill per-turn caches (HarnessPeek.h).
	const HarnessPeekGuard kNoSideEffects;
	if (g_iSeat < 0) return 0;
	std::string why;
	CvPlayerAI& k = seat();
	if (g_bAlert) why += "events; ";
	int iLoop;
	for (CvCity* pCity = k.firstCity(&iLoop); pCity != NULL; pCity = k.nextCity(&iLoop))
	{
		if (pCity->getOrderQueueLength() == 0) { why += "city without orders; "; break; }
	}
	if (k.getCurrentResearch() == NO_TECH)
	{
		for (int i = 0; i < GC.getNumTechInfos(); ++i) if (k.canResearch((TechTypes)i)) { why += "no research; "; break; }
	}
	for (CvUnit* pUnit = k.firstUnit(&iLoop); pUnit != NULL; pUnit = k.nextUnit(&iLoop))
	{
		CvSelectionGroup* pGroup = pUnit->getGroup();
		if (pGroup != NULL && pGroup->getHeadUnit() == pUnit && !pGroup->isAutomated() && pGroup->headMissionQueueNode() == NULL &&
			pGroup->getActivityType() == ACTIVITY_AWAKE && pUnit->canMove() && pUnit->getTransportUnit() == NULL)
		{
			why += "idle unit; "; break;
		}
	}
	// Foreign military near the seat's cities (3 plots) or in its land: units of a team at war with the seat
	// or barbarians stop the auto turns when first seen; units of a team at peace only when two or more of
	// one owner stand there (a stack being staged), again only when one of them is new.
	std::set<int> nearUnits;
	std::map<int, std::vector<int> > peaceByOwner;
	const TeamTypes eTeam = seatTeam();
	const CvMap& kMap = GC.getMapINLINE();
	for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
	{
		CvPlot* pPlot = kMap.plotByIndexINLINE(i);
		if (!pPlot->isVisible(eTeam, false) || pPlot->getNumUnits() == 0) continue;
		bool bNear = pPlot->getOwnerINLINE() == g_iSeat;
		if (!bNear)
		{
			for (CvCity* pCity = k.firstCity(&iLoop); pCity != NULL && !bNear; pCity = k.nextCity(&iLoop))
				bNear = plotDistance(pCity->getX_INLINE(), pCity->getY_INLINE(), pPlot->getX_INLINE(), pPlot->getY_INLINE()) <= 3;
		}
		if (!bNear) continue;
		CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
		while (pNode != NULL)
		{
			CvUnit* pUnit = ::getUnit(pNode->m_data);
			pNode = pPlot->nextUnitNode(pNode);
			if (pUnit == NULL || pUnit->getTeam() == eTeam || pUnit->isInvisible(eTeam, false) || !pUnit->canAttack()) continue;
			const int iKey = pUnit->getOwnerINLINE() * 100000 + pUnit->getID();
			nearUnits.insert(iKey);
			if (GET_TEAM(eTeam).isAtWar(pUnit->getTeam()))
			{
				if (g_seenForeign.find(iKey) == g_seenForeign.end() && why.find("enemy") == std::string::npos) why += "enemy units near; ";
			}
			else peaceByOwner[pUnit->getOwnerINLINE()].push_back(iKey);
		}
	}
	for (std::map<int, std::vector<int> >::iterator it = peaceByOwner.begin(); it != peaceByOwner.end(); ++it)
	{
		if (it->second.size() < 2) continue;
		for (size_t j = 0; j < it->second.size(); ++j)
			if (g_seenForeign.find(it->second[j]) == g_seenForeign.end() && why.find("foreign") == std::string::npos) why += "foreign stack near; ";
	}
	g_seenForeign = nearUnits;
	if (szWhy != NULL && iSize > 0) { strncpy(szWhy, why.c_str(), iSize - 1); szWhy[iSize - 1] = 0; }
	return why.empty() ? 0 : 1;
}

extern "C" __declspec(dllexport) int HH_playView(char* szBuf, int iSize, int bFullMap)
{
	// Observing must not change the game: the AI getters below fill per-turn caches (HarnessPeek.h).
	const HarnessPeekGuard kNoSideEffects;
	if (g_iSeat < 0) return 0;
	std::ostringstream s;
	CvPlayerAI& k = seat();
	const TeamTypes eTeam = seatTeam();
	CvTeamAI& kTeam = GET_TEAM(eTeam);
	CvGame& kGame = GC.getGameINLINE();
	s << "TURN " << kGame.getGameTurn() << " year " << kGame.getGameTurnYear() << "  seat P" << g_iSeat << " "
	  << shortName(typeName(k.getCivilizationType(), "civ")) << "  era " << k.getCurrentEra()
	  << "  score " << kGame.getPlayerScore((PlayerTypes)g_iSeat) << "\n";
	s << "GOLD " << k.getGold() << " (" << (k.calculateGoldRate() >= 0 ? "+" : "") << k.calculateGoldRate() << "/turn)"
	  << "  slider research " << k.getCommercePercent(COMMERCE_RESEARCH) << " gold " << k.getCommercePercent(COMMERCE_GOLD)
	  << " culture " << k.getCommercePercent(COMMERCE_CULTURE) << " espionage " << k.getCommercePercent(COMMERCE_ESPIONAGE)
	  << "  research rate " << k.calculateResearchRate() << "\n";
	s << "RESEARCH ";
	if (k.getCurrentResearch() != NO_TECH)
		s << shortName(typeName(k.getCurrentResearch(), "tech")) << " (" << k.getResearchTurnsLeft(k.getCurrentResearch(), true) << " turns)";
	else s << "NONE";
	int iTechs = 0;
	for (int i = 0; i < GC.getNumTechInfos(); ++i) if (kTeam.isHasTech((TechTypes)i)) ++iTechs;
	s << "  queue:";
	for (CLLNode<TechTypes>* pQ = k.headResearchQueueNode(); pQ != NULL; pQ = k.nextResearchQueueNode(pQ)) s << " " << shortName(typeName(pQ->m_data, "tech"));
	s << "  techs known " << iTechs << "\n  can research:";
	for (int i = 0; i < GC.getNumTechInfos(); ++i)
		if (k.canResearch((TechTypes)i)) s << " " << shortName(typeName(i, "tech")) << "(" << k.getResearchTurnsLeft((TechTypes)i, true) << ")";
	s << "\nCIVICS";
	for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i)
		if (k.getCivics((CivicOptionTypes)i) != NO_CIVIC) s << " " << shortName(typeName(k.getCivics((CivicOptionTypes)i), "civic"));
	if (k.getRevolutionTimer() > 0) s << "  (next change in " << k.getRevolutionTimer() << ")";
	if (k.isAnarchy()) s << "  ANARCHY";
	if (k.isGoldenAge()) s << "  GOLDEN AGE";
	s << "\n";

	s << "PLAYERS met:";
	for (int i = 0; i < MAX_PLAYERS; ++i)
	{
		CvPlayerAI& kOther = GET_PLAYER((PlayerTypes)i);
		if (i == g_iSeat || !kOther.isAlive() || !kTeam.isHasMet(kOther.getTeam())) continue;
		s << "\n  P" << i << " " << shortName(typeName(kOther.getCivilizationType(), "civ")) << " team" << kOther.getTeam();
		if (kOther.isBarbarian()) { s << " barbarian"; continue; }
		s << (kTeam.isAtWar(kOther.getTeam()) ? " WAR" : " peace");
		if (kTeam.isOpenBorders(kOther.getTeam())) s << " openborders";
		static const char* att[] = { "FURIOUS", "ANNOYED", "CAUTIOUS", "PLEASED", "FRIENDLY" };
		const int a = kOther.AI_getAttitude((PlayerTypes)g_iSeat);
		s << " attitude " << ((a >= 0 && a < 5) ? att[a] : "?") << " score " << kGame.getPlayerScore((PlayerTypes)i)
		  << " cities " << kOther.getNumCities();
	}
	s << "\n";

	s << "CITIES\n";
	int iLoop;
	for (CvCity* pCity = k.firstCity(&iLoop); pCity != NULL; pCity = k.nextCity(&iLoop))
	{
		s << "  " << pCity->getID() << " " << CvString(pCity->getName()).GetCString() << " (" << pCity->getX_INLINE() << "," << pCity->getY_INLINE() << ")"
		  << " pop" << pCity->getPopulation() << " food" << (pCity->foodDifference() >= 0 ? "+" : "") << pCity->foodDifference();
		if (pCity->foodDifference() > 0) s << "(grow " << pCity->getFoodTurnsLeft() << ")";
		s << " hammers" << pCity->getYieldRate(YIELD_PRODUCTION) << " commerce" << pCity->getYieldRate(YIELD_COMMERCE)
		  << " happy" << pCity->happyLevel() << "/unhappy" << pCity->unhappyLevel(0)
		  << " health" << pCity->goodHealth() << "/" << pCity->badHealth(false)
		  << " def" << pCity->getDefenseModifier(false) << "%";
		int iDef = 0;
		CLLNode<IDInfo>* pNode = pCity->plot()->headUnitNode();
		while (pNode != NULL) { CvUnit* pU = ::getUnit(pNode->m_data); pNode = pCity->plot()->nextUnitNode(pNode); if (pU && pU->getOwnerINLINE() == g_iSeat && pU->canDefend()) ++iDef; }
		s << " defenders" << iDef;
		if (pCity->isOccupation()) s << " OCCUPIED" << pCity->getOccupationTimer();
		if (pCity->isDisorder()) s << " DISORDER";
		s << "\n    queue:";
		const int n = pCity->getOrderQueueLength();
		for (int i = 0; i < n; ++i)
		{
			const OrderData o = pCity->getOrderData(i);
			s << " " << orderText(o);
			if (i == 0) s << "(" << pCity->getProductionTurnsLeft() << ")";
		}
		if (n == 0) s << " EMPTY";
		s << "\n";
	}

	s << "UNITS\n";
	for (CvUnit* pUnit = k.firstUnit(&iLoop); pUnit != NULL; pUnit = k.nextUnit(&iLoop)) s << "  " << unitLine(pUnit) << "\n";

	s << "FOREIGN UNITS SEEN (plot: owner type str hp)\n";
	const CvMap& kMap = GC.getMapINLINE();
	for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
	{
		CvPlot* pPlot = kMap.plotByIndexINLINE(i);
		if (!pPlot->isVisible(eTeam, false) || pPlot->getNumUnits() == 0) continue;
		std::map<std::string, int> counts;
		CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
		while (pNode != NULL)
		{
			CvUnit* pUnit = ::getUnit(pNode->m_data);
			pNode = pPlot->nextUnitNode(pNode);
			if (pUnit == NULL || pUnit->getTeam() == eTeam || pUnit->isInvisible(eTeam, false)) continue;
			char b[160];
			sprintf(b, "P%d %s str%d hp%d", pUnit->getOwnerINLINE(), shortName(GC.getUnitInfo(pUnit->getUnitType()).getType()).c_str(),
				pUnit->baseCombatStr(), 100 * (pUnit->maxHitPoints() - pUnit->getDamage()) / std::max(1, pUnit->maxHitPoints()));
			counts[b]++;
		}
		if (counts.empty()) continue;
		s << "  (" << pPlot->getX_INLINE() << "," << pPlot->getY_INLINE() << ")";
		if (pPlot->getOwnerINLINE() == g_iSeat) s << " IN OWN LAND";
		for (std::map<std::string, int>::iterator it = counts.begin(); it != counts.end(); ++it)
		{
			s << " " << it->first;
			if (it->second > 1) s << " x" << it->second;
		}
		s << "\n";
	}

	s << "FOREIGN CITIES KNOWN\n";
	for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
	{
		CvPlot* pPlot = kMap.plotByIndexINLINE(i);
		if (!pPlot->isCity() || !pPlot->isRevealed(eTeam, false)) continue;
		const PlayerTypes eOwner = pPlot->getRevealedOwner(eTeam, false);
		if (eOwner == NO_PLAYER || eOwner == g_iSeat) continue;
		CvCity* pCity = pPlot->getPlotCity();
		s << "  P" << eOwner << " " << CvString(pCity->getName()).GetCString() << " (" << pPlot->getX_INLINE() << "," << pPlot->getY_INLINE() << ")";
		if (pPlot->isVisible(eTeam, false)) s << " size" << pCity->getPopulation() << " def" << pCity->getDefenseModifier(false) << "% (seen)";
		s << "\n";
	}

	appendOptions(s);
	if (!g_events.empty()) s << "EVENTS\n" << g_events;
	g_lastEvents = g_events;        // the view clears the list; the state is written after it
	g_events.clear();
	g_bAlert = false;

	if (bFullMap || !g_bMapShown)
	{
		int x0, y0, x1, y1; ownBox(x0, y0, x1, y1);
		appendMap(s, x0, y0, x1, y1);
		g_bMapShown = true;
	}
	const std::string r = s.str();
	const int n = std::min((int)r.size(), iSize - 1);
	memcpy(szBuf, r.c_str(), n);
	szBuf[n] = 0;
	return (int)r.size();
}

struct _object;
extern "C" int HH_pyCall(const char* szModule, const char* szFxn, _object* pArgs, int iKind, void* pOut, int* piSize);
namespace
{
	std::string denialName(int d);
	bool parseTradeItems(std::istringstream& in, const std::string& stop, CLinkList<TradeData>& list, std::string& err, std::string& next);
}

// One order line. Returns the length of the reply written to szOut.
extern "C" __declspec(dllexport) int HH_playCommand(const char* szLine, char* szOut, int iSize)
{
	std::ostringstream out;
	if (g_iSeat < 0) { out << "no play seat"; }
	else
	{
		std::istringstream in(szLine);
		std::string cmd; in >> cmd;
		CvPlayerAI& k = seat();
		if (cmd == "research")
		{
			std::string t, mode; in >> t >> mode;
			const int e = parseType(std::string("TECH_") + t) >= 0 ? parseType(std::string("TECH_") + t) : parseType(t);
			if (e < 0) out << "unknown tech " << t;
			else
			{
				// A refused technology leaves the queue as it was (it is cleared first only for a replacement)
				std::vector<TechTypes> was;
				for (CLLNode<TechTypes>* pQ = k.headResearchQueueNode(); pQ != NULL; pQ = k.nextResearchQueueNode(pQ)) was.push_back(pQ->m_data);
				if (mode != "append") k.clearResearchQueue();
				if (k.pushResearch((TechTypes)e, false)) out << "research set";
				else
				{
					out << "cannot research that" << (k.canEverResearch((TechTypes)e) ? "" : " (never, for this civilization)");
					if (mode != "append") for (size_t i = 0; i < was.size(); ++i) k.pushResearch(was[i], false);
				}
				out << "; researching " << (k.getCurrentResearch() != NO_TECH ? shortName(typeName(k.getCurrentResearch(), "tech")) : std::string("NONE")) << "; queue:";
				for (CLLNode<TechTypes>* pQ = k.headResearchQueueNode(); pQ != NULL; pQ = k.nextResearchQueueNode(pQ)) out << " " << shortName(typeName(pQ->m_data, "tech"));
			}
		}
		else if (cmd == "slider")
		{
			int r = -1, g = -1, c = 0, e = 0; in >> r >> g >> c >> e;
			if (r < 0 || g < 0 || r + g + c + e != 100) out << "slider needs research gold culture espionage summing to 100";
			else
			{
				k.setCommercePercent(COMMERCE_CULTURE, c); k.setCommercePercent(COMMERCE_ESPIONAGE, e);
				k.setCommercePercent(COMMERCE_RESEARCH, r); k.setCommercePercent(COMMERCE_GOLD, g);
				out << "slider " << k.getCommercePercent(COMMERCE_RESEARCH) << "/" << k.getCommercePercent(COMMERCE_GOLD) << "/"
				    << k.getCommercePercent(COMMERCE_CULTURE) << "/" << k.getCommercePercent(COMMERCE_ESPIONAGE);
			}
		}
		else if (cmd == "build" || cmd == "queue")
		{
			int iCity = -1; in >> iCity;
			CvCity* pCity = k.getCity(iCity);
			if (pCity == NULL) out << "no city " << iCity;
			else
			{
				// Every item is checked with the game's own test first; the queue is replaced (build) or extended
				// (queue) only with the accepted ones, so a refused item never empties it. The reply ends with the
				// queue as the city holds it afterwards.
				std::vector<std::pair<OrderTypes, int> > ok;
				std::string t;
				while (in >> t)
				{
					int e;
					if ((e = parseType("UNIT_" + t)) >= 0 || (t.compare(0, 5, "UNIT_") == 0 && (e = parseType(t)) >= 0))
					{
						if (pCity->canTrain((UnitTypes)e)) { ok.push_back(std::make_pair(ORDER_TRAIN, e)); out << t << " accepted; "; }
						else out << t << " cannot be trained; ";
					}
					else if ((e = parseType("BUILDING_" + t)) >= 0 || (t.compare(0, 9, "BUILDING_") == 0 && (e = parseType(t)) >= 0))
					{
						if (pCity->canConstruct((BuildingTypes)e)) { ok.push_back(std::make_pair(ORDER_CONSTRUCT, e)); out << t << " accepted; "; }
						else out << t << " cannot be built; ";
					}
					else if ((e = parseType("PROCESS_" + t)) >= 0 || (t.compare(0, 8, "PROCESS_") == 0 && (e = parseType(t)) >= 0))
					{
						if (pCity->canMaintain((ProcessTypes)e)) { ok.push_back(std::make_pair(ORDER_MAINTAIN, e)); out << t << " accepted; "; }
						else out << t << " cannot be maintained; ";
					}
					else if ((e = parseType("PROJECT_" + t)) >= 0 || (t.compare(0, 8, "PROJECT_") == 0 && (e = parseType(t)) >= 0))
					{
						if (pCity->canCreate((ProjectTypes)e)) { ok.push_back(std::make_pair(ORDER_CREATE, e)); out << t << " accepted; "; }
						else out << t << " cannot be created; ";
					}
					else out << "unknown " << t << "; ";
				}
				if (ok.empty()) out << "nothing queued, queue unchanged; ";
				else
				{
					if (cmd == "build") pCity->clearOrderQueue();
					for (size_t i = 0; i < ok.size(); ++i) pCity->pushOrder(ok[i].first, ok[i].second, -1, false, false, true);
				}
				out << "queue now:";
				for (int i = 0; i < pCity->getOrderQueueLength(); ++i) out << " " << orderText(pCity->getOrderData(i));
				if (pCity->getOrderQueueLength() == 0) out << " EMPTY";
			}
		}
		else if (cmd == "move" || cmd == "attack" || cmd == "moveto")
		{
			int id, x, y; in >> id >> x >> y;
			CvUnit* pUnit = ownUnit(id);
			if (pUnit == NULL) out << "no unit " << id;
			else
			{
				// The game's pathfinder decides first (CvUnit::generatePath, as the interface does before it moves a
				// unit): without a path nothing is ordered. With one the mission is pushed, and the reply gives the
				// path's turns, where the unit is after this turn's steps, and whether the mission is still under way.
				const int iFlags = (cmd == "attack") ? MOVE_DIRECT_ATTACK : 0;
				CvPlot* pTo = GC.getMapINLINE().plot(x, y);
				int iTurns = 0;
				if (pTo == NULL) out << "no plot (" << x << "," << y << ")";
				else if (pUnit->atPlot(pTo)) out << "unit " << id << " is already at (" << x << "," << y << ")";
				else if (!pUnit->generatePath(pTo, iFlags, false, &iTurns))
					out << "no path for unit " << id << " from (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ") to (" << x << "," << y << "); not moved";
				else
				{
					pUnit->getGroup()->pushMission(MISSION_MOVE_TO, x, y, iFlags, false, true);
					CvUnit* pAfter = ownUnit(id);
					if (pAfter == NULL) out << "unit " << id << " is gone (it attacked and died, or was consumed)";
					else
					{
						out << "unit " << id << " moving to (" << x << "," << y << "), " << iTurns << " turn(s); now at (" << pAfter->getX_INLINE() << "," << pAfter->getY_INLINE() << ")";
						if (pAfter->atPlot(pTo)) out << ", arrived";
						else if (pAfter->getGroup()->getLengthMissionQueue() > 0) out << ", continues next turn";
						else out << ", stopped (mission ended before the target)";
					}
				}
			}
		}
		else if (cmd == "group")
		{
			int id; in >> id;
			CvUnit* pHead = ownUnit(id);
			int other;
			while (pHead != NULL && in >> other)
			{
				CvUnit* pUnit = ownUnit(other);
				if (pUnit != NULL && pUnit->plot() == pHead->plot()) pUnit->joinGroup(pHead->getGroup());
				else out << other << " not on the same plot; ";
			}
			if (pHead != NULL) out << "group of " << pHead->getGroup()->getNumUnits();
		}
		else if (cmd == "split")
		{
			int id; in >> id;
			CvUnit* pUnit = ownUnit(id);
			if (pUnit != NULL) { pUnit->joinGroup(NULL); out << "split"; }
		}
		else if (cmd == "mission" || cmd == "fortify" || cmd == "sleep" || cmd == "skip" || cmd == "heal" || cmd == "sentry" ||
		         cmd == "found" || cmd == "pillage" || cmd == "bombard" || cmd == "buildimp")
		{
			int id; in >> id;
			std::string m = cmd;
			int d1 = -1, d2 = -1;
			if (cmd == "mission") { in >> m; in >> d1 >> d2; }
			else if (cmd == "buildimp") { std::string b; in >> b; m = "BUILD"; d1 = parseType("BUILD_" + b) >= 0 ? parseType("BUILD_" + b) : parseType(b); }
			std::string mt = m; for (size_t i = 0; i < mt.size(); ++i) mt[i] = (char)toupper(mt[i]);
			if (mt.compare(0, 8, "MISSION_") != 0) mt = "MISSION_" + mt;
			const int eMission = parseType(mt);
			CvUnit* pUnit = ownUnit(id);
			if (pUnit == NULL) out << "no unit " << id;
			else if (eMission < 0) out << "unknown mission " << mt;
			else if (!pUnit->getGroup()->canStartMission(eMission, d1, d2, pUnit->plot()))
				out << mt << " not possible at (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ")";
			else
			{
				// What happened, not what was asked: a unit without moves left holds the mission and acts at its next turn
				const int x = pUnit->getX_INLINE(), y = pUnit->getY_INLINE();
				const bool bMoves = pUnit->canMove();
				pUnit->getGroup()->pushMission((MissionTypes)eMission, d1, d2, 0, false, true);
				CvUnit* pAfter = ownUnit(id);
				CvPlot* pAt = GC.getMapINLINE().plot(x, y);
				if (eMission == MISSION_FOUND)
				{
					if (pAt->isCity() && pAt->getOwnerINLINE() == g_iSeat) out << "city founded at (" << x << "," << y << ")";
					else out << "MISSION_FOUND held at (" << x << "," << y << "): " << (bMoves ? "the city was not founded" : "no moves left; it founds at its next turn");
				}
				else if (eMission == MISSION_BUILD && pAfter != NULL)
				{
					if (pAfter->getBuildType() == (BuildTypes)d1)
						out << "building " << shortName(GC.getBuildInfo((BuildTypes)d1).getType()) << " at (" << x << "," << y << "), "
						    << pAt->getBuildTurnsLeft((BuildTypes)d1, 0, 0, true) << " turn(s) with the workers on it";
					else out << "MISSION_BUILD held at (" << x << "," << y << "): " << (bMoves ? "not started" : "no moves left; it starts at its next turn");
				}
				else out << mt << " started at (" << x << "," << y << ")" << (bMoves ? "" : "; no moves left, it acts at its next turn");
			}
		}
		else if (cmd == "improve" || cmd == "settle")
		{
			// improve <unit> <x> <y> <BUILD>: move there, then build (MISSION_MOVE_TO, then MISSION_BUILD appended);
			// settle <unit> <x> <y>: move there, then found a city (MISSION_FOUND appended). Each is tested first where it
			// will happen (CvUnit::canBuild on the target plot; CvPlayer::canFound and the unit's bFound), then the path
			// (CvUnit::generatePath); nothing is ordered if either fails.
			int id = -1, x = -1, y = -1; std::string b; in >> id >> x >> y; if (cmd == "improve") in >> b;
			CvUnit* pUnit = ownUnit(id);
			CvPlot* pTo = GC.getMapINLINE().plot(x, y);
			const int eBuild = cmd == "improve" ? (parseType("BUILD_" + b) >= 0 ? parseType("BUILD_" + b) : parseType(b)) : -1;
			int iTurns = 0;
			if (pUnit == NULL) out << "no unit " << id;
			else if (pTo == NULL) out << "no plot (" << x << "," << y << ")";
			else if (cmd == "improve" && eBuild < 0) out << "unknown build " << b;
			else if (cmd == "improve" && !pUnit->canBuild(pTo, (BuildTypes)eBuild)) out << "unit " << id << " cannot build " << b << " at (" << x << "," << y << ")";
			else if (cmd == "settle" && !pUnit->isFound()) out << "unit " << id << " cannot found cities";
			else if (cmd == "settle" && !k.canFound(x, y)) out << "cannot found a city at (" << x << "," << y << ")";
			else if (!pUnit->atPlot(pTo) && !pUnit->generatePath(pTo, 0, false, &iTurns))
				out << "no path for unit " << id << " to (" << x << "," << y << "); not ordered";
			else
			{
				const MissionTypes eM = cmd == "improve" ? MISSION_BUILD : MISSION_FOUND;
				CvSelectionGroup* pGroup = pUnit->getGroup();
				pGroup->clearMissionQueue();
				if (!pUnit->atPlot(pTo)) pGroup->pushMission(MISSION_MOVE_TO, x, y, 0, false, true);
				CvUnit* pAfter = ownUnit(id);
				if (pAfter == NULL) { out << "unit " << id << " is gone"; }
				else
				{
					pAfter->getGroup()->pushMission(eM, eBuild, -1, 0, true, true);
					pAfter = ownUnit(id);
					out << cmd << " (" << x << "," << y << "): path " << iTurns << " turn(s)";
					if (cmd == "improve") out << ", then " << shortName(GC.getBuildInfo((BuildTypes)eBuild).getType()) << " " << pTo->getBuildTurnsLeft((BuildTypes)eBuild, (PlayerTypes)g_iSeat) << " turn(s) for one worker";
					if (pAfter == NULL) out << "; the unit is gone (a city was founded)" << (pTo->isCity() ? " at the target" : "");
					else
					{
						out << "; now at (" << pAfter->getX_INLINE() << "," << pAfter->getY_INLINE() << ")";
						if (pAfter->getBuildType() != NO_BUILD) out << ", building " << shortName(GC.getBuildInfo(pAfter->getBuildType()).getType());
						else if (pAfter->getGroup()->getLengthMissionQueue() > 0) out << ", " << pAfter->getGroup()->getLengthMissionQueue() << " mission(s) held";
						else out << ", no mission held (the game dropped it)";
					}
				}
			}
		}
		else if (cmd == "civiccost")
		{
			// civiccost <CIVIC>...: the anarchy and civic upkeep the game computes for the seat's civics with these replaced
			// (CvPlayer::getCivicAnarchyLength, getCivicUpkeep), and whether the revolution is possible now (canRevolution)
			std::vector<CivicTypes> a(GC.getNumCivicOptionInfos());
			for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) a[i] = k.getCivics((CivicOptionTypes)i);
			std::vector<CivicTypes> cur = a;
			std::string t; bool bAll = true;
			while (in >> t)
			{
				const int e = parseType("CIVIC_" + t) >= 0 ? parseType("CIVIC_" + t) : parseType(t);
				if (e < 0) { out << "unknown civic " << t << "; "; bAll = false; continue; }
				if (!k.canDoCivics((CivicTypes)e)) { out << t << " not allowed yet; "; bAll = false; }
				a[GC.getCivicInfo((CivicTypes)e).getCivicOptionType()] = (CivicTypes)e;
			}
			out << "civics:";
			for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) out << " " << shortName(typeName(a[i], "civic"));
			out << "; anarchy " << k.getCivicAnarchyLength(&a[0]) << " turn(s); upkeep " << k.getCivicUpkeep(&cur[0], true) << " -> " << k.getCivicUpkeep(&a[0], true)
			    << " gold/turn; " << (bAll && k.canRevolution(&a[0]) ? "possible now" : (bAll ? "not possible now (revolution timer or anarchy)" : "not possible (civics not allowed)"));
		}
		else if (cmd == "automate")
		{
			int id; std::string what; in >> id >> what;
			CvUnit* pUnit = ownUnit(id);
			const int e = parseType(what == "explore" ? "AUTOMATE_EXPLORE" : (what == "build" ? "AUTOMATE_BUILD" : what.c_str()));
			if (pUnit == NULL || e < 0) out << "no unit or unknown automation";
			else { pUnit->getGroup()->setAutomateType((AutomateTypes)e); out << "automated"; }
		}
		else if (cmd == "work")
		{
			int iCity, x, y; in >> iCity >> x >> y;
			CvCity* pCity = k.getCity(iCity);
			CvPlot* pPlot = GC.getMapINLINE().plot(x, y);
			const int iIndex = (pCity != NULL && pPlot != NULL) ? pCity->getCityPlotIndex(pPlot) : -1;
			if (iIndex < 0) out << "not a plot of that city";
			else { pCity->alterWorkingPlot(iIndex); out << (pCity->isWorkingPlot(iIndex) ? "working" : "not working") << " (" << x << "," << y << ")"; }
		}
		else if (cmd == "command")
		{
			int id; std::string c, d; in >> id >> c >> d;
			CvUnit* pUnit = ownUnit(id);
			const int e = parseType(c.compare(0, 8, "COMMAND_") == 0 ? c : "COMMAND_" + c);
			const int iData = d.empty() ? -1 : (isdigit(d[0]) ? atoi(d.c_str()) : parseType(d));
			if (pUnit == NULL || e < 0) out << "no unit or unknown command";
			else if (!pUnit->canDoCommand((CommandTypes)e, iData, -1)) out << "command not possible";
			else { pUnit->doCommand((CommandTypes)e, iData, -1); out << "done"; }
		}
		else if (cmd == "civics")
		{
			std::vector<CivicTypes> a(GC.getNumCivicOptionInfos());
			for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) a[i] = k.getCivics((CivicOptionTypes)i);
			std::string t;
			while (in >> t)
			{
				const int e = parseType("CIVIC_" + t) >= 0 ? parseType("CIVIC_" + t) : parseType(t);
				if (e < 0) { out << "unknown civic " << t << "; "; continue; }
				if (!k.canDoCivics((CivicTypes)e)) { out << t << " not allowed yet; "; continue; }
				a[GC.getCivicInfo((CivicTypes)e).getCivicOptionType()] = (CivicTypes)e;
			}
			if (k.canRevolution(&a[0])) { k.revolution(&a[0]); out << "revolution"; }
			else out << "cannot change to these civics now";
			// What the seat holds afterwards, and any held civic the game's own test refuses (CvPlayer::verifyCivics
			// would replace it at the start of the next turn)
			out << "; civics now:";
			for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) out << " " << shortName(typeName(k.getCivics((CivicOptionTypes)i), "civic"));
			out << "; anarchy " << k.getAnarchyTurns() << " turn(s)";
			for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i)
				if (!k.canDoCivics(k.getCivics((CivicOptionTypes)i))) out << "; WARNING: holds " << shortName(typeName(k.getCivics((CivicOptionTypes)i), "civic")) << ", which canDoCivics refuses";
		}
		else if (cmd == "declare")
		{
			int p; in >> p;
			const TeamTypes eTeam = GET_PLAYER((PlayerTypes)p).getTeam();
			if (!GET_TEAM(seatTeam()).canDeclareWar(eTeam)) out << "cannot declare war on P" << p;
			else { GET_TEAM(seatTeam()).declareWar(eTeam, true, NO_WARPLAN); out << "war declared"; }
		}
		else if (cmd == "peace" || cmd == "openborders")
		{
			int p; in >> p;
			std::string r;
			dealWith((PlayerTypes)p, cmd == "peace" ? TRADE_PEACE_TREATY : TRADE_OPEN_BORDERS, 0, true, r);
			out << cmd << " with P" << p << ": " << r;
		}
		else if (cmd == "load" || cmd == "unload")
		{
			// load <unit> <transport>: the unit boards that transport on its plot if the game allows it
			// (CvUnit::canLoadUnit, then setTransportUnit as CvUnit::load does); unload <unit>: CvUnit::canUnload, unload
			int id = -1, tid = -1; in >> id; if (cmd == "load") in >> tid;
			CvUnit* pUnit = ownUnit(id);
			CvUnit* pTrans = (cmd == "load") ? ownUnit(tid) : NULL;
			if (pUnit == NULL || (cmd == "load" && pTrans == NULL)) out << "no unit " << (pUnit == NULL ? id : tid);
			else if (cmd == "load")
			{
				if (pUnit->getTransportUnit() == pTrans) out << "unit " << id << " is already aboard " << tid;
				else if (!pUnit->canLoadUnit(pTrans, pUnit->plot())) out << "cannot load unit " << id << " onto " << tid << " (same plot, cargo space and cargo type needed)";
				else { pUnit->setTransportUnit(pTrans); out << (pUnit->getTransportUnit() == pTrans ? "loaded" : "load failed") << ": unit " << id << " on " << tid << ", " << pTrans->getCargo() << " aboard"; }
			}
			else
			{
				if (pUnit->getTransportUnit() == NULL) out << "cannot unload unit " << id << ": it is not aboard";
				else if (!pUnit->canUnload()) out << "cannot unload unit " << id << " here";
				else { pUnit->unload(); out << (pUnit->getTransportUnit() == NULL ? "unloaded" : "unload failed") << ": unit " << id << " at (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ")"; }
			}
		}
		else if (cmd == "hurry")
		{
			// hurry <city> <GOLD|POPULATION|HURRY_type>: CvCity::canHurry, then hurry; the reply gives what it cost
			int iCity = -1; std::string t; in >> iCity >> t;
			CvCity* pCity = k.getCity(iCity);
			const int e = parseType("HURRY_" + t) >= 0 ? parseType("HURRY_" + t) : parseType(t);
			if (pCity == NULL) out << "no city " << iCity;
			else if (e < 0) out << "unknown hurry " << t;
			else if (!pCity->canHurry((HurryTypes)e)) out << "cannot hurry " << (pCity->getOrderQueueLength() > 0 ? orderText(pCity->getOrderData(0)) : std::string("(empty queue)")) << " with " << shortName(typeName(e, "hurry")) << " now";
			else
			{
				const int iGold = k.getGold(), iPop = pCity->getPopulation(), iCostG = pCity->hurryGold((HurryTypes)e), iCostP = pCity->hurryPopulation((HurryTypes)e);
				const std::string item = orderText(pCity->getOrderData(0));
				pCity->hurry((HurryTypes)e);
				out << "hurried " << item << ": gold " << iGold << " -> " << k.getGold() << " (cost " << iCostG << "), population " << iPop << " -> " << pCity->getPopulation()
				    << " (cost " << iCostP << "), production " << pCity->getProduction() << "/" << pCity->getProductionNeeded() << " (completes at the turn's end)";
			}
		}
		else if (cmd == "specialist")
		{
			// specialist <city> <TYPE> <change>: CvCity::isSpecialistValid for an added one, then alterSpecialistCount
			int iCity = -1, n = 0; std::string t; in >> iCity >> t >> n;
			CvCity* pCity = k.getCity(iCity);
			const int e = parseType("SPECIALIST_" + t) >= 0 ? parseType("SPECIALIST_" + t) : parseType(t);
			if (pCity == NULL) out << "no city " << iCity;
			else if (e < 0) out << "unknown specialist " << t;
			else if (n == 0) out << "usage: specialist <city> <type> <change, e.g. 1 or -1>";
			else if (n > 0 && !pCity->isSpecialistValid((SpecialistTypes)e, n)) out << "cannot add " << n << " " << shortName(typeName(e, "specialist")) << " (no free slot or citizen)";
			else if (n < 0 && pCity->getSpecialistCount((SpecialistTypes)e) < -n) out << "cannot remove " << -n << " " << shortName(typeName(e, "specialist")) << ": only " << pCity->getSpecialistCount((SpecialistTypes)e);
			else
			{
				const int iBefore = pCity->getSpecialistCount((SpecialistTypes)e);
				pCity->alterSpecialistCount((SpecialistTypes)e, n);
				out << shortName(typeName(e, "specialist")) << " " << iBefore << " -> " << pCity->getSpecialistCount((SpecialistTypes)e)
				    << "; happy " << pCity->happyLevel() << " unhappy " << pCity->unhappyLevel(0) << " food " << pCity->foodDifference();
				if (pCity->getSpecialistCount((SpecialistTypes)e) == iBefore) out << " (unchanged: the game did not accept it)";
			}
		}
		else if (cmd == "city")
		{
			int iCity; in >> iCity;
			CvCity* pCity = k.getCity(iCity);
			if (pCity == NULL) out << "no city";
			else
			{
				out << CvString(pCity->getName()).GetCString() << ": food " << pCity->getFood() << "/" << pCity->growthThreshold()
				    << " production " << pCity->getProduction() << " culture " << pCity->getCulture((PlayerTypes)g_iSeat)
				    << " research " << pCity->getCommerceRate(COMMERCE_RESEARCH) << " gold " << pCity->getCommerceRate(COMMERCE_GOLD)
				    << " maintenance " << pCity->getMaintenance() << "\n  buildings:";
				for (int i = 0; i < GC.getNumBuildingInfos(); ++i)
					if (pCity->getNumRealBuilding((BuildingTypes)i) > 0) out << " " << shortName(typeName(i, "building"));
				out << "\n  can train:";
				for (int i = 0; i < GC.getNumUnitInfos(); ++i)
					if (pCity->canTrain((UnitTypes)i)) out << " " << shortName(typeName(i, "unit")) << "(" << pCity->getProductionTurnsLeft((UnitTypes)i, 0) << ")";
				out << "\n  can build:";
				for (int i = 0; i < GC.getNumBuildingInfos(); ++i)
					if (pCity->canConstruct((BuildingTypes)i)) out << " " << shortName(typeName(i, "building")) << "(" << pCity->getProductionTurnsLeft((BuildingTypes)i, 0) << ")";
				out << "\n  worked:";
				for (int i = 0; i < NUM_CITY_PLOTS; ++i)
				{
					CvPlot* pPlot = pCity->getCityIndexPlot(i);
					if (pPlot != NULL && pCity->isWorkingPlot(i))
						out << " (" << pPlot->getX_INLINE() << "," << pPlot->getY_INLINE() << ")" << pPlot->getYield(YIELD_FOOD) << "/"
						    << pPlot->getYield(YIELD_PRODUCTION) << "/" << pPlot->getYield(YIELD_COMMERCE);
				}
			}
		}
		else if (cmd == "plot")
		{
			int x, y; in >> x >> y;
			CvPlot* pPlot = GC.getMapINLINE().plot(x, y);
			if (pPlot == NULL || !pPlot->isRevealed(seatTeam(), false)) out << "not revealed";
			else
			{
				out << "(" << x << "," << y << ") " << shortName(typeName(pPlot->getTerrainType(), "terrain"))
				    << (pPlot->isHills() ? " hills" : "") << (pPlot->isPeak() ? " peak" : "") << (pPlot->isRiver() ? " river" : "")
				    << " feature " << shortName(typeName(pPlot->getFeatureType(), "feature"))
				    << " bonus " << shortName(typeName(pPlot->getBonusType(seatTeam()), "bonus"))
				    << " improvement " << shortName(typeName(pPlot->getRevealedImprovementType(seatTeam(), false), "improvement"))
				    << " owner P" << pPlot->getRevealedOwner(seatTeam(), false)
				    << " yield " << pPlot->calculateYield(YIELD_FOOD, true) << "/" << pPlot->calculateYield(YIELD_PRODUCTION, true) << "/" << pPlot->calculateYield(YIELD_COMMERCE, true)
				    << " defence " << pPlot->defenseModifier(seatTeam(), false) << "%"
				    << (seat().canFound(x, y) ? " can found" : "");
			}
		}
		else if (cmd == "path")
		{
			// path <unit> <x> <y>: the game's pathfinder (CvSelectionGroup::generatePath) for the unit's group, nothing ordered:
			// the turns, the plot where each turn ends (the path's nodes, FAStarNode turn counter), or why there is no path
			int id = -1, x = -1, y = -1; in >> id >> x >> y;
			CvUnit* pUnit = ownUnit(id);
			CvPlot* pTo = GC.getMapINLINE().plot(x, y);
			int iTurns = 0;
			if (pUnit == NULL) out << "no unit " << id;
			else if (pTo == NULL) out << "no plot (" << x << "," << y << ")";
			else if (pUnit->atPlot(pTo)) out << "unit " << id << " is at (" << x << "," << y << "): 0 turns";
			else if (!pUnit->getGroup()->generatePath(pUnit->plot(), pTo, 0, false, &iTurns))
			{
				const std::string why = noPathReason(pUnit, pTo);
				out << "no path for unit " << id << " from (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ") to (" << x << "," << y << "): "
				    << (why.empty() ? std::string("every way there is blocked by plots the unit cannot enter") : why);
			}
			else
			{
				std::vector<CvPlot*> plots; std::vector<int> turns;
				for (FAStarNode* pN = gDLL->getFAStarIFace()->GetLastNode(&GC.getPathFinder()); pN != NULL; pN = pN->m_pParent)
				{ plots.push_back(GC.getMapINLINE().plotINLINE(pN->m_iX, pN->m_iY)); turns.push_back(pN->m_iData2); }
				FAStarNode* pLastN = gDLL->getFAStarIFace()->GetLastNode(&GC.getPathFinder());
				out << "path for unit " << id << " (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ") -> (" << x << "," << y << "): " << iTurns << " turn(s), " << (int)plots.size() - 1
				    << " step(s), " << (pLastN != NULL ? pLastN->m_iData1 : 0) / GC.getMOVE_DENOMINATOR() << " move(s) left on arrival; ends of turns:";
				for (int i = (int)plots.size() - 1; i >= 0; --i)
					if (i == 0 || turns[i - 1] != turns[i]) out << " T" << turns[i] << " (" << plots[i]->getX_INLINE() << "," << plots[i]->getY_INLINE() << ")";
			}
		}
		else if (cmd == "reach")
		{
			// reach <unit> <turns>: every revealed plot the game's pathfinder reaches within that many turns, by turns
			int id = -1, n = 1; in >> id >> n;
			CvUnit* pUnit = ownUnit(id);
			if (pUnit == NULL) out << "no unit " << id;
			else
			{
				n = std::max(1, std::min(n, 10));
				const int r = std::min(24, n * std::max(1, pUnit->maxMoves() / GC.getMOVE_DENOMINATOR()) * 3);
				std::map<int, std::vector<std::string> > by;
				for (int dx = -r; dx <= r; ++dx) for (int dy = -r; dy <= r; ++dy)
				{
					CvPlot* p = plotXY(pUnit->getX_INLINE(), pUnit->getY_INLINE(), dx, dy);
					if (p == NULL || !p->isRevealed(seatTeam(), false) || p == pUnit->plot()) continue;
					int t = 0;
					if (pUnit->getGroup()->generatePath(pUnit->plot(), p, 0, false, &t) && t <= n)
					{ char b[24]; sprintf(b, "(%d,%d)", p->getX_INLINE(), p->getY_INLINE()); by[t].push_back(b); }
				}
				out << "reach of unit " << id << " from (" << pUnit->getX_INLINE() << "," << pUnit->getY_INLINE() << ") within " << n << " turn(s), revealed plots within " << r << " plots:";
				for (std::map<int, std::vector<std::string> >::iterator it = by.begin(); it != by.end(); ++it)
				{
					out << "\n  T" << it->first << " (" << it->second.size() << "):";
					for (size_t i = 0; i < it->second.size(); ++i) out << " " << it->second[i];
				}
			}
		}
		else if (cmd == "connected")
		{
			// connected <x> <y>: is the plot in the trade network of the capital (CvPlot::isConnectedToCapital) and of each of
			// the seat's cities (CvPlot::isConnectedTo): a resource there counts for the cities it is connected to
			int x = -1, y = -1; in >> x >> y;
			CvPlot* p = GC.getMapINLINE().plot(x, y);
			if (p == NULL) out << "no plot (" << x << "," << y << ")";
			else
			{
				out << "(" << x << "," << y << ") connected to the capital: " << (p->isOwned() && p->isConnectedToCapital((PlayerTypes)g_iSeat) ? "yes" : "no") << "; to cities:";
				int iLoop, n = 0;
				// CvPlot::isConnectedTo assumes an owned plot (it reads the plot group of the plot's owner)
				for (CvCity* c = k.firstCity(&iLoop); c != NULL; c = k.nextCity(&iLoop)) if (p->isOwned() && p->isConnectedTo(c)) { out << " " << c->getID(); ++n; }
				if (n == 0) out << " none";
				out << "; the plot carries the trade network: " << (p->isTradeNetwork(seatTeam()) ? "yes" : "no") << " (route " << (p->getRouteType() != NO_ROUTE ? GC.getRouteInfo(p->getRouteType()).getType() : "none") << ", river " << (p->isRiver() ? "yes" : "no") << ")";
			}
		}
		else if (cmd == "canfound")
		{
			// canfound <x> <y>: CvPlayer::canFound, and the first of its rules that fails, in its own order
			int x = -1, y = -1; in >> x >> y;
			CvPlot* p = GC.getMapINLINE().plot(x, y);
			if (p == NULL) out << "no plot (" << x << "," << y << ")";
			else
			{
				const bool bOk = k.canFound(x, y);
				std::string why;
				if (!bOk)
				{
					const CvTerrainInfo& kT = GC.getTerrainInfo(p->getTerrainType());
					if (p->isImpassable()) why = "impassable";
					else if (p->getFeatureType() != NO_FEATURE && GC.getFeatureInfo(p->getFeatureType()).isNoCity()) why = std::string("the feature ") + GC.getFeatureInfo(p->getFeatureType()).getType() + " allows no city";
					else if (p->isOwned() && p->getOwnerINLINE() != g_iSeat) why = "owned by player " + jnum(p->getOwnerINLINE());
					else if (!kT.isFound() && !(kT.isFoundCoast() && p->isCoastalLand()) && !(kT.isFoundFreshWater() && p->isFreshWater()))
						why = std::string(kT.getType()) + " allows a city " + (kT.isFoundCoast() ? "only on the coast" : (kT.isFoundFreshWater() ? "only with fresh water" : "nowhere"));
					else
					{
						const int r = GC.getMIN_CITY_RANGE();
						for (int dx = -r; dx <= r && why.empty(); ++dx) for (int dy = -r; dy <= r && why.empty(); ++dy)
						{
							CvPlot* q = plotXY(x, y, dx, dy);
							if (q != NULL && q->isCity() && q->area() == p->area()) why = "a city at (" + jnum(q->getX_INLINE()) + "," + jnum(q->getY_INLINE()) + ") is within " + jnum(r) + " plots (MIN_CITY_RANGE)";
						}
					}
					if (why.empty()) why = "a rule not listed here (a Python callback or the one-city challenge)";
				}
				out << "(" << x << "," << y << ") can found: " << (bOk ? "yes" : "no: " + why);
			}
		}
		else if (cmd == "units")
		{
			int x, y; in >> x >> y;
			CvPlot* pPlot = GC.getMapINLINE().plot(x, y);
			if (pPlot == NULL || !pPlot->isVisible(seatTeam(), false)) out << "not visible";
			else
			{
				CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
				while (pNode != NULL)
				{
					CvUnit* pUnit = ::getUnit(pNode->m_data);
					pNode = pPlot->nextUnitNode(pNode);
					if (pUnit == NULL || pUnit->isInvisible(seatTeam(), false)) continue;
					out << "P" << pUnit->getOwnerINLINE() << " " << shortName(GC.getUnitInfo(pUnit->getUnitType()).getType()) << " id" << pUnit->getID()
					    << " str" << pUnit->baseCombatStr() << " hp" << (pUnit->maxHitPoints() - pUnit->getDamage()) << " promotions:";
					for (int i = 0; i < GC.getNumPromotionInfos(); ++i) if (pUnit->isHasPromotion((PromotionTypes)i)) out << " " << shortName(typeName(i, "promotion"));
					out << "\n";
				}
			}
		}
		else if (cmd == "map")
		{
			int x0 = -1, y0 = -1, x1 = -1, y1 = -1; in >> x0 >> y0 >> x1 >> y1;
			std::ostringstream m;
			if (x1 < 0) ownBox(x0, y0, x1, y1);
			appendMap(m, x0, y0, x1, y1);
			out << m.str();
		}
		else if (cmd == "trade")
		{
			// trade <player> give <items> get <items> [dry]; items: gold N, gpt N, tech T, openborders, peace, map, pact, nothing
			int p = -1; in >> p;
			std::string w, err, next; in >> w;
			CLinkList<TradeData> ourList, theirList;
			bool bDry = false;
			if (p < 0 || p >= MAX_CIV_PLAYERS || !GET_PLAYER((PlayerTypes)p).isAlive() || w != "give") out << "usage: trade <player> give <items> get <items> [dry]";
			else if (!parseTradeItems(in, "get", ourList, err, next)) out << err;
			else if (next == "get" && !parseTradeItems(in, "dry", theirList, err, next)) out << err;
			else
			{
				bDry = (next == "dry");
				bool bOk = true;
				for (CLLNode<TradeData>* pN = ourList.head(); pN != NULL; pN = ourList.next(pN))
					if (!k.canTradeItem((PlayerTypes)p, pN->m_data, false)) { out << "we cannot give item " << pN->m_data.m_eItemType << "; "; bOk = false; }
				for (CLLNode<TradeData>* pN = theirList.head(); pN != NULL; pN = theirList.next(pN))
					if (!GET_PLAYER((PlayerTypes)p).canTradeItem((PlayerTypes)g_iSeat, pN->m_data, false))
					{ out << "they cannot give item " << pN->m_data.m_eItemType << "; "; bOk = false; }
					else if (GET_PLAYER((PlayerTypes)p).getTradeDenial((PlayerTypes)g_iSeat, pN->m_data) != NO_DENIAL)
						out << "they deny item " << pN->m_data.m_eItemType << ": " << denialName(GET_PLAYER((PlayerTypes)p).getTradeDenial((PlayerTypes)g_iSeat, pN->m_data)) << "; ";
				if (bOk)
				{
					const bool bAccept = GET_PLAYER((PlayerTypes)p).AI_considerOffer((PlayerTypes)g_iSeat, &ourList, &theirList);
					out << (bAccept ? "they accept" : "they refuse");
					if (bAccept && !bDry)
					{
						const int iGold = k.getGold(), iTechs = seatTechCount();
						GC.getGameINLINE().implementDeal((PlayerTypes)g_iSeat, (PlayerTypes)p, &ourList, &theirList);
						out << ": deal done; our techs " << iTechs << " -> " << seatTechCount() << ", gold " << iGold << " -> " << k.getGold();
					}
					else if (bDry) out << " (dry run, nothing traded)";
				}
			}
		}
		else if (cmd == "revwatch")
		{
			// The Revolution mod's own breakdown for each of the seat's cities, as its Revolution Watch screen
			// shows it (harness_boot.py attaches the helper to CvAppInterface)
			CvString szText;
			if (HH_pyCall("CvAppInterface", "harness_rev_watch", NULL, 2, &szText, NULL) != 1) out << "the Revolution mod is not running (HARNESS_PYTHON)";
			else out << szText.GetCString();
		}
		else if (cmd == "convert")
		{
			// adopt a state religion (CvPlayer::canConvert, convert): needs a civic that allows one, no anarchy now, the
			// conversion timer run out; the conversion itself costs getReligionAnarchyLength turns of anarchy
			std::string t; in >> t;
			int e = parseType("RELIGION_" + t) >= 0 ? parseType("RELIGION_" + t) : parseType(t);
			if (t == "NONE" || t == "NO_RELIGION") e = NO_RELIGION;
			else if (e < 0) { out << "unknown religion " << t; e = -2; }
			if (e != -2)
			{
				const int iAn = k.getReligionAnarchyLength();
				if (!k.canConvert((ReligionTypes)e)) out << "cannot convert now (" << (k.isAnarchy() ? "anarchy" : !k.isStateReligion() ? "no civic allows a state religion" : k.getConversionTimer() > 0 ? "conversion timer" : "the game refuses") << ")";
				else { k.convert((ReligionTypes)e); out << "converted; anarchy " << iAn << " turn(s)"; }
				out << "; state religion now " << (k.getStateReligion() != NO_RELIGION ? GC.getReligionInfo(k.getStateReligion()).getType() : "NONE");
			}
		}
		else if (cmd == "combatcheck")
		{
			// For checking combat.py, nothing changed: every ordered pair of units the seat sees (its own included), of
			// different teams and the same domain, that could fight (canAttack, canDefend): the game's getCombatOdds, the
			// attacker's currCombatStr and currFirepower, and the defender's against that attacker on its own plot.
			// One JSON object: units (what the seat sees of each) and pairs [attacker index, defender index in units (unit ids
			// are per player), odds per mille,
			// aStr, aFP, dStr, dFP].
			out << combatCheckJson();
		}
		else if (cmd == "odds")
		{
			int id, x, y; in >> id >> x >> y;
			CvUnit* pUnit = ownUnit(id);
			CvPlot* pPlot = GC.getMapINLINE().plot(x, y);
			if (pUnit == NULL || pPlot == NULL || !pPlot->isVisible(seatTeam(), false)) out << "no unit or plot not visible";
			else
			{
				CvUnit* pDef = pPlot->getBestDefender(NO_PLAYER, (PlayerTypes)g_iSeat, pUnit, true);
				if (pDef == NULL) out << "no defender there";
				else
				{
					out << "odds " << getCombatOdds(pUnit, pDef) / 10.0 << "% against P" << pDef->getOwnerINLINE() << " "
					    << shortName(GC.getUnitInfo(pDef->getUnitType()).getType()) << " (str " << pDef->baseCombatStr() << ", hp "
					    << (pDef->maxHitPoints() - pDef->getDamage()) << "), the defender the game picks now (CvPlot::getBestDefender)";
					// against each other unit there that could defend, each as if it defended alone (getCombatOdds)
					CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
					while (pNode != NULL)
					{
						CvUnit* pU = ::getUnit(pNode->m_data);
						pNode = pPlot->nextUnitNode(pNode);
						if (pU == NULL || pU == pDef || pU->isInvisible(seatTeam(), false) || !pU->canDefend()) continue;
						out << "\n  " << getCombatOdds(pUnit, pU) / 10.0 << "% against P" << pU->getOwnerINLINE() << " " << shortName(GC.getUnitInfo(pU->getUnitType()).getType())
						    << " (str " << pU->baseCombatStr() << ", hp " << (pU->maxHitPoints() - pU->getDamage()) << ")";
					}
				}
			}
		}
		else out << "unknown order " << cmd;
	}
	const std::string r = out.str();
	const int n = std::min((int)r.size(), iSize - 1);
	memcpy(szOut, r.c_str(), n);
	szOut[n] = 0;
	return n;
}

// ---------------------------------------------------------------------------------------------------------------
// The seat's full state, each turn, as JSON (HH_playState): everything a human player can see on the game's
// screens (city screen, units, technology and civics screens, foreign advisor and diplomacy, religion and wonder
// screens, the power graph), never what the game hides from that team. play_screens.py renders it into
// advisor screens together with the rule records.
namespace
{
	static const char* g_aszDenial[] = { "UNKNOWN", "NEVER", "TOO_MUCH", "MYSTERY", "JOKING", "ANGER_CIVIC", "FAVORITE_CIVIC",
		"MINORITY_RELIGION", "CONTACT_THEM", "VICTORY", "ATTITUDE", "ATTITUDE_THEM", "TECH_WHORE", "TECH_MONOPOLY", "POWER_US",
		"POWER_YOU", "POWER_THEM", "TOO_MANY_WARS", "NO_GAIN", "NOT_ALLIED", "RECENT_CANCEL", "WORST_ENEMY", "POWER_YOUR_ENEMIES",
		"TOO_FAR", "VASSAL", "WAR_NOT_POSSIBLE_US", "WAR_NOT_POSSIBLE_YOU", "PEACE_NOT_POSSIBLE_US", "PEACE_NOT_POSSIBLE_YOU" };

	std::string denialName(int d)
	{
		if (d < 0) return "OK";
		if (d < (int)(sizeof(g_aszDenial) / sizeof(g_aszDenial[0]))) return g_aszDenial[d];
		return "DENIAL";
	}

	std::string jq(const std::string& v)
	{
		std::string r = "\"";
		for (size_t i = 0; i < v.size(); ++i)
		{
			const unsigned char c = (unsigned char)v[i];
			if (c == '"' || c == '\\') { r += '\\'; r += (char)c; }
			else if (c < 32 || c > 126) r += ' ';
			else r += (char)c;
		}
		return r + "\"";
	}
	std::string jn(int i) { char b[24]; sprintf(b, "%d", i); return b; }
	std::string jb(bool b) { return b ? "true" : "false"; }

	struct JObj
	{
		std::vector<std::string> parts;
		JObj& add(const char* k, const std::string& raw) { parts.push_back(jq(k) + ":" + raw); return *this; }
		JObj& n(const char* k, int v) { return add(k, jn(v)); }
		JObj& s(const char* k, const std::string& v) { return add(k, jq(v)); }
		JObj& b(const char* k, bool v) { return add(k, jb(v)); }
		std::string str() const
		{
			std::string r = "{";
			for (size_t i = 0; i < parts.size(); ++i) { if (i) r += ","; r += parts[i]; }
			return r + "}";
		}
	};
	struct JArr
	{
		std::vector<std::string> items;
		JArr& add(const std::string& raw) { items.push_back(raw); return *this; }
		JArr& s(const std::string& v) { return add(jq(v)); }
		std::string str() const
		{
			std::string r = "[";
			for (size_t i = 0; i < items.size(); ++i) { if (i) r += ","; r += items[i]; }
			return r + "]";
		}
	};

	std::string tn(int iInfo, const char* kind) { return typeName(iInfo, kind); }

	// A plot's yield as the game shows it to the seat (CvPlot::calculateYield with bDisplay: for a plot no one owns, as if
	// the active player, the seat, owned it, so its resource counts; else as the plot is)
	std::string plotYields(CvPlot* pPlot)
	{
		JArr a;
		for (int y = 0; y < NUM_YIELD_TYPES; ++y) a.add(jn(pPlot->calculateYield((YieldTypes)y, true)));
		return a.str();
	}

	// Could the seat's workers build this today? On the seat's own plots the game's test (CvPlayer::canBuild). On a plot no one
	// owns, where improvements may not be built until it is inside the seat's borders, the same tests without that rule:
	// CvPlot::canBuild with bTestVisible (which skips only the borders rule and the irrigation need), canHaveImprovement
	// without bPotential (the irrigation need again), and the build's and the feature's techs. Plots of other players: no.
	bool buildNow(CvPlot* pPlot, BuildTypes eBuild)
	{
		const PlayerTypes eOwner = pPlot->getOwnerINLINE();
		if (eOwner == g_iSeat) return seat().canBuild(pPlot, eBuild);
		if (eOwner != NO_PLAYER) return false;
		const CvBuildInfo& kB = GC.getBuildInfo(eBuild);
		CvTeamAI& kTeam = GET_TEAM(seatTeam());
		if (kB.getTechPrereq() != NO_TECH && !kTeam.isHasTech((TechTypes)kB.getTechPrereq())) return false;
		if (pPlot->getFeatureType() != NO_FEATURE && kB.getFeatureTech(pPlot->getFeatureType()) != NO_TECH && !kTeam.isHasTech((TechTypes)kB.getFeatureTech(pPlot->getFeatureType()))) return false;
		if (!pPlot->canBuild(eBuild, (PlayerTypes)g_iSeat, true)) return false;
		if (kB.getImprovement() != NO_IMPROVEMENT && !pPlot->canHaveImprovement((ImprovementTypes)kB.getImprovement(), seatTeam(), false)) return false;
		return true;
	}

	// An improvement and every stage it grows into, on this plot, for the seat: each stage's yield (the plot's
	// nature yield, without the feature if the build removes it, plus CvPlot::calculateImprovementYieldChange, which
	// counts the seat's civics and techs) and the worked turns to the next stage (the DLL's own upgrade clock,
	// CvPlot::getUpgradeTimeLeft, at the seat's upgrade rate). City yield modifiers
	// (capital, civics' YieldModifiers) come on top, in the city.
	std::string improvementChain(CvPlot* pPlot, ImprovementTypes eImp, bool bRemoveFeature, int iProgress)
	{
		CvPlayerAI& k = seat();
		JArr st;
		for (int guard = 0; eImp != NO_IMPROVEMENT && guard < 6; ++guard)
		{
			JObj s; s.s("imp", tn(eImp, "improvement"));
			JArr yy;
			for (int y = 0; y < NUM_YIELD_TYPES; ++y)
				yy.add(jn(pPlot->calculateNatureYield((YieldTypes)y, seatTeam(), bRemoveFeature) + pPlot->calculateImprovementYieldChange(eImp, (YieldTypes)y, (PlayerTypes)g_iSeat)));
			s.add("yield", yy.str());
			const ImprovementTypes eNext = (ImprovementTypes)GC.getImprovementInfo(eImp).getImprovementUpgrade();
			if (eNext != NO_IMPROVEMENT)
			{
				// A hypothetical new build must start at zero even if the existing
				// plot has accumulated progress on this same type.
				const int progress = guard == 0 ? iProgress : 0;
				const int left = GC.getGameINLINE().getImprovementUpgradeTime(eImp) - progress;
				const int rate = k.getImprovementUpgradeRate();
				int turns = left;
				if (rate != 0)
				{
					turns = left / rate;
					if (turns * rate < left) ++turns;
					turns = std::max(1, turns);
				}
				s.n("turnsToNext", turns);
			}
			st.add(s.str());
			eImp = eNext;
		}
		return st.str();
	}

	// What a worker could do on this plot: every build the plot allows (CvPlot::canBuild, which tests the plot and not
	// the techs) that makes an improvement or only removes the feature; "now" when the seat can do it today
	// (CvPlayer::canBuild), else the techs it lacks; with the stages that improvement grows into.
	std::string plotBuilds(CvPlot* pPlot)
	{
		CvPlayerAI& k = seat();
		JArr a;
		for (int b = 0; b < GC.getNumBuildInfos(); ++b)
		{
			const CvBuildInfo& kB = GC.getBuildInfo((BuildTypes)b);
			const ImprovementTypes eImp = (ImprovementTypes)kB.getImprovement();
			const bool bRemove = pPlot->getFeatureType() != NO_FEATURE && kB.isFeatureRemove(pPlot->getFeatureType());
			if (kB.getRoute() != NO_ROUTE) continue;
			if (eImp == NO_IMPROVEMENT && !bRemove) continue;
			if (eImp != NO_IMPROVEMENT && pPlot->getImprovementType() == eImp) continue;
			// listed: what the plot allows (as owned by the seat for a plot no one owns: bTestVisible skips the borders rule)
			if (!pPlot->canBuild((BuildTypes)b, (PlayerTypes)g_iSeat, pPlot->getOwnerINLINE() == NO_PLAYER)) continue;
			JArr needs;
			if (kB.getTechPrereq() != NO_TECH && !GET_TEAM(seatTeam()).isHasTech((TechTypes)kB.getTechPrereq())) needs.s(tn(kB.getTechPrereq(), "tech"));
			if (bRemove && kB.getFeatureTech(pPlot->getFeatureType()) != NO_TECH && !GET_TEAM(seatTeam()).isHasTech((TechTypes)kB.getFeatureTech(pPlot->getFeatureType())))
				needs.s(tn(kB.getFeatureTech(pPlot->getFeatureType()), "tech"));
			JObj e; e.s("build", kB.getType()).b("now", buildNow(pPlot, (BuildTypes)b)).b("onceOwned", pPlot->getOwnerINLINE() == NO_PLAYER).b("removesFeature", bRemove).add("needs", needs.str());
			// worker turns: the build's time on this plot less its progress (CvPlot::getBuildTime, getBuildProgress), and the turns
			// one worker of the seat needs now (CvPlot::getBuildTurnsLeft at CvPlayer::getWorkRate), as the game's interface shows them
			e.n("time", std::max(0, pPlot->getBuildTime((BuildTypes)b) - pPlot->getBuildProgress((BuildTypes)b)));
			{ const int iRate = k.getWorkRate((BuildTypes)b); e.n("workRate", iRate).n("turns", iRate > 0 ? pPlot->getBuildTurnsLeft((BuildTypes)b, (PlayerTypes)g_iSeat) : -1); }
			if (eImp != NO_IMPROVEMENT) e.add("stages", improvementChain(pPlot, eImp, bRemove, 0));
			else { JArr yy; for (int y = 0; y < NUM_YIELD_TYPES; ++y) yy.add(jn(pPlot->calculateNatureYield((YieldTypes)y, seatTeam(), true))); e.add("yieldAfter", yy.str()); }
			a.add(e.str());
		}
		return a.str();
	}

	// The map as the seat's team has revealed it, one array per revealed plot:
	//   [x, y, terrain, kind (w water, p peak, h hills, f flat), feature, river 0/1, resource the team sees, improvement and
	//    route as revealed, revealed owner (-1 none), food, hammers, commerce as the game shows them to the seat (plotYields),
	//    coastal land 0/1
	//    (CvPlot::isCoastalLand), fresh water 0/1, the seat can found a city there 0/1 (CvPlayer::canFound), city 0/1,
	//    visible now 0/1, area (CvPlot::getArea: the landmass or body of water), builds]
	// builds: for a plot that no other player owns (land or water; not a peak or a city), each improvement the seat's workers can build there today
	// (buildNow: on a plot no one owns, once it is inside the seat's borders) as [build, food, hammers, commerce, worker turns]:
	// the yield is the plot's nature yield for the seat's team (without
	// the feature if the build removes it) plus CvPlot::calculateImprovementYieldChange for the seat; the turns are
	// CvPlot::getBuildTurnsLeft for one worker. Types are given without their prefix.
	std::string mapJson()
	{
		CvPlayerAI& k = seat();
		const TeamTypes eTeam = seatTeam();
		const CvMap& kMap = GC.getMapINLINE();
		JArr pl;
		for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
		{
			CvPlot* pPlot = kMap.plotByIndexINLINE(i);
			if (!pPlot->isRevealed(eTeam, false)) continue;
			JArr e;
			e.add(jn(pPlot->getX_INLINE())).add(jn(pPlot->getY_INLINE()));
			e.s(shortName(typeName(pPlot->getTerrainType(), "terrain")));
			e.s(pPlot->isWater() ? "w" : (pPlot->isPeak() ? "p" : (pPlot->isHills() ? "h" : "f")));
			e.s(pPlot->getFeatureType() != NO_FEATURE ? shortName(typeName(pPlot->getFeatureType(), "feature")) : std::string(""));
			e.add(jn(pPlot->isRiver() ? 1 : 0));
			e.s(pPlot->getBonusType(eTeam) != NO_BONUS ? shortName(typeName(pPlot->getBonusType(eTeam), "bonus")) : std::string(""));
			const ImprovementTypes eImp = pPlot->getRevealedImprovementType(eTeam, false);
			e.s(eImp != NO_IMPROVEMENT ? shortName(typeName(eImp, "improvement")) : std::string(""));
			const RouteTypes eRoute = pPlot->getRevealedRouteType(eTeam, false);
			e.s(eRoute != NO_ROUTE ? shortName(GC.getRouteInfo(eRoute).getType()) : std::string(""));
			const PlayerTypes eOwner = pPlot->getRevealedOwner(eTeam, false);
			e.add(jn(eOwner));
			for (int y = 0; y < NUM_YIELD_TYPES; ++y) e.add(jn(pPlot->calculateYield((YieldTypes)y, true)));
			e.add(jn(pPlot->isCoastalLand() ? 1 : 0)).add(jn(pPlot->isFreshWater() ? 1 : 0));
			e.add(jn(k.canFound(pPlot->getX_INLINE(), pPlot->getY_INLINE()) ? 1 : 0)).add(jn(pPlot->isCity() ? 1 : 0)).add(jn(pPlot->isVisible(eTeam, false) ? 1 : 0));
			e.add(jn(pPlot->getArea()));
			JArr bl;
			if (!pPlot->isPeak() && !pPlot->isCity() && (eOwner == NO_PLAYER || eOwner == g_iSeat))
			{
				for (int b = 0; b < GC.getNumBuildInfos(); ++b)
				{
					const CvBuildInfo& kB = GC.getBuildInfo((BuildTypes)b);
					const ImprovementTypes eNew = (ImprovementTypes)kB.getImprovement();
					if (eNew == NO_IMPROVEMENT || kB.getRoute() != NO_ROUTE || pPlot->getImprovementType() == eNew) continue;
					if (!buildNow(pPlot, (BuildTypes)b)) continue;
					const bool bRemove = pPlot->getFeatureType() != NO_FEATURE && kB.isFeatureRemove(pPlot->getFeatureType());
					JArr x; x.s(shortName(kB.getType()));
					for (int y = 0; y < NUM_YIELD_TYPES; ++y)
						x.add(jn(pPlot->calculateNatureYield((YieldTypes)y, eTeam, bRemove) + pPlot->calculateImprovementYieldChange(eNew, (YieldTypes)y, (PlayerTypes)g_iSeat)));
					x.add(jn(k.getWorkRate((BuildTypes)b) > 0 ? pPlot->getBuildTurnsLeft((BuildTypes)b, (PlayerTypes)g_iSeat) : -1));
					bl.add(x.str());
				}
			}
			e.add(bl.str());
			// river crossings: bit d set when moving or attacking from this plot in direction d (DirectionTypes, N=0
			// clockwise) crosses a river (CvPlot::isRiverCrossing; the river defence bonus in combat)
			int iRC = 0;
			for (int d = 0; d < NUM_DIRECTION_TYPES; ++d) if (pPlot->isRiverCrossing((DirectionTypes)d)) iRC |= (1 << d);
			e.add(jn(iRC));
			pl.add(e.str());
		}
		JObj o; o.n("w", kMap.getGridWidthINLINE()).n("h", kMap.getGridHeightINLINE()).b("wrapX", kMap.isWrapXINLINE()).b("wrapY", kMap.isWrapYINLINE());
		o.add("plots", pl.str());
		return o.str();
	}

	// Path turns between plots, for operations: the game's pathfinder (CvSelectionGroup::generatePath from a given plot) for
	// a land unit of the seat with two moves, preferring one that builds improvements (named, with its moves now: the state
	// is written at the start of the seat's turn, when units have their moves). jobPlots: the city plots and every plot of
	// our cities where a worker can build an improvement now (buildNow), at most 40; jobTurns: row i, column j = turns from
	// plot i to plot j (-1: no path). citySites: per city, [x, y, turns] to every revealed plot within 8 plots where the
	// seat can found a city.
	std::string routesJson()
	{
		CvPlayerAI& k = seat();
		int iLoop;
		CvUnit* pRef = NULL;
		for (CvUnit* u = k.firstUnit(&iLoop); u != NULL; u = k.nextUnit(&iLoop))
		{
			if (u->getDomainType() != DOMAIN_LAND || u->getTransportUnit() != NULL || u->getGroup() == NULL || u->maxMoves() != 2 * GC.getMOVE_DENOMINATOR()) continue;
			if (pRef == NULL || (u->getUnitInfo().getWorkRate() > 0 && pRef->getUnitInfo().getWorkRate() <= 0)) pRef = u;
		}
		JObj o;
		if (pRef == NULL) { o.b("none", true); return o.str(); }
		o.n("unit", pRef->getID()).s("type", tn(pRef->getUnitType(), "unit")).n("moves", pRef->movesLeft()).n("maxMoves", pRef->maxMoves());
		std::vector<CvPlot*> pl;
		std::set<int> seen;
		for (CvCity* c = k.firstCity(&iLoop); c != NULL; c = k.nextCity(&iLoop))
			if (seen.insert(GC.getMapINLINE().plotNum(c->getX_INLINE(), c->getY_INLINE())).second) pl.push_back(c->plot());
		for (CvCity* c = k.firstCity(&iLoop); c != NULL && (int)pl.size() < 40; c = k.nextCity(&iLoop))
			for (int i = 0; i < NUM_CITY_PLOTS && (int)pl.size() < 40; ++i)
			{
				CvPlot* q = c->getCityIndexPlot(i);
				if (q == NULL || q->getOwnerINLINE() != g_iSeat || q->isWater() || q->isPeak() || q->isCity()) continue;
				bool bJob = false;
				for (int b = 0; b < GC.getNumBuildInfos() && !bJob; ++b)
					if (GC.getBuildInfo((BuildTypes)b).getImprovement() != NO_IMPROVEMENT && GC.getBuildInfo((BuildTypes)b).getRoute() == NO_ROUTE && buildNow(q, (BuildTypes)b)) bJob = true;
				if (bJob && seen.insert(GC.getMapINLINE().plotNum(q->getX_INLINE(), q->getY_INLINE())).second) pl.push_back(q);
			}
		JArr pp, tt;
		for (size_t i = 0; i < pl.size(); ++i) { JArr e; e.add(jn(pl[i]->getX_INLINE())).add(jn(pl[i]->getY_INLINE())); pp.add(e.str()); }
		for (size_t i = 0; i < pl.size(); ++i)
		{
			JArr row;
			for (size_t j = 0; j < pl.size(); ++j)
			{
				int t = 0;
				if (i == j) t = 0;
				else if (!pRef->getGroup()->generatePath(pl[i], pl[j], 0, false, &t)) t = -1;
				row.add(jn(t));
			}
			tt.add(row.str());
		}
		o.add("jobPlots", pp.str()).add("jobTurns", tt.str());
		JArr cs;
		for (CvCity* c = k.firstCity(&iLoop); c != NULL; c = k.nextCity(&iLoop))
		{
			JArr sites;
			for (int dx = -8; dx <= 8; ++dx) for (int dy = -8; dy <= 8; ++dy)
			{
				CvPlot* q = plotXY(c->getX_INLINE(), c->getY_INLINE(), dx, dy);
				if (q == NULL || !q->isRevealed(seatTeam(), false) || !k.canFound(q->getX_INLINE(), q->getY_INLINE())) continue;
				int t = 0;
				if (!pRef->getGroup()->generatePath(c->plot(), q, 0, false, &t)) continue;
				JArr e; e.add(jn(q->getX_INLINE())).add(jn(q->getY_INLINE())).add(jn(t));
				sites.add(e.str());
			}
			JObj ce; ce.n("city", c->getID()).add("sites", sites.str());
			cs.add(ce.str());
		}
		o.add("citySites", cs.str());
		return o.str();
	}

	// Military, from the seat's view (visible plots only). attacks: for each of our units that can attack (at most 30), every
	// visible plot within 6 plots holding units or a city of a team at war with us that the game's pathfinder reaches with
	// the attack flag (CvSelectionGroup::generatePath, MOVE_DIRECT_ATTACK): [unit, x, y, turns, odds per mille against the
	// defender it would meet now (CvPlot::getBestDefender, getCombatOdds), defender type, defender strength]. defence: for each
	// of our cities, its best defender (getBestDefender) and every visible foreign unit that can attack within 4 plots, with
	// the odds per mille of that unit attacking the city now.
	std::string militaryJson()
	{
		CvPlayerAI& k = seat();
		const TeamTypes eTeam = seatTeam();
		int iLoop, n = 0;
		JArr at;
		for (CvUnit* u = k.firstUnit(&iLoop); u != NULL && n < 30; u = k.nextUnit(&iLoop))
		{
			if (!u->canAttack() || u->getTransportUnit() != NULL || u->getGroup() == NULL) continue;
			++n;
			for (int dx = -6; dx <= 6; ++dx) for (int dy = -6; dy <= 6; ++dy)
			{
				CvPlot* q = plotXY(u->getX_INLINE(), u->getY_INLINE(), dx, dy);
				if (q == NULL || !q->isVisible(eTeam, false)) continue;
				bool bEnemy = q->isCity() && q->getTeam() != NO_TEAM && GET_TEAM(eTeam).isAtWar(q->getTeam());
				CLLNode<IDInfo>* pNode = q->headUnitNode();
				while (pNode != NULL && !bEnemy) { CvUnit* e = ::getUnit(pNode->m_data); pNode = q->nextUnitNode(pNode); if (e && !e->isInvisible(eTeam, false) && GET_TEAM(eTeam).isAtWar(e->getTeam())) bEnemy = true; }
				if (!bEnemy) continue;
				int t = 0;
				if (!u->getGroup()->generatePath(u->plot(), q, MOVE_DIRECT_ATTACK, false, &t)) continue;
				CvUnit* pDef = q->getBestDefender(NO_PLAYER, (PlayerTypes)g_iSeat, u, true);
				JArr e; e.add(jn(u->getID())).add(jn(q->getX_INLINE())).add(jn(q->getY_INLINE())).add(jn(t)).add(jn(pDef != NULL ? getCombatOdds(u, pDef) : 1000))
				 .s(pDef != NULL ? tn(pDef->getUnitType(), "unit") : std::string("NONE")).add(jn(pDef != NULL ? pDef->baseCombatStr() : 0));
				at.add(e.str());
			}
		}
		JArr df;
		for (CvCity* c = k.firstCity(&iLoop); c != NULL; c = k.nextCity(&iLoop))
		{
			JObj ce; ce.n("city", c->getID());
			CvUnit* pBest = NULL;
			JArr th;
			for (int dx = -4; dx <= 4; ++dx) for (int dy = -4; dy <= 4; ++dy)
			{
				CvPlot* q = plotXY(c->getX_INLINE(), c->getY_INLINE(), dx, dy);
				if (q == NULL || !q->isVisible(eTeam, false)) continue;
				CLLNode<IDInfo>* pNode = q->headUnitNode();
				while (pNode != NULL)
				{
					CvUnit* e = ::getUnit(pNode->m_data); pNode = q->nextUnitNode(pNode);
					if (e == NULL || e->getTeam() == eTeam || e->isInvisible(eTeam, false) || !e->canAttack()) continue;
					// the defender the city would put up against this unit; the at-war test is off, so units of players at peace
					// are measured as if they attacked (1000 per mille: no defender at all)
					CvUnit* pDef = c->plot()->getBestDefender((PlayerTypes)g_iSeat, e->getOwnerINLINE(), e, false);
					if (pDef != NULL) pBest = pDef;
					JArr x; x.add(jn(e->getOwnerINLINE())).s(tn(e->getUnitType(), "unit")).add(jn(q->getX_INLINE())).add(jn(q->getY_INLINE()))
					 .add(jn(GET_TEAM(eTeam).isAtWar(e->getTeam()) ? 1 : 0)).add(jn(pDef != NULL ? getCombatOdds(e, pDef) : 1000));
					th.add(x.str());
				}
			}
			if (pBest == NULL) pBest = c->plot()->getBestDefender((PlayerTypes)g_iSeat);
			ce.s("defender", pBest != NULL ? tn(pBest->getUnitType(), "unit") : std::string("NONE")).n("defenderStr", pBest != NULL ? pBest->baseCombatStr() : 0);
			ce.add("threats", th.str());
			df.add(ce.str());
		}
		// trade partners, as CvCity::updateTradeRoutes chooses them (canHaveTradeRoutesWith, not already a route of
		// another city of ours unless same team, same plot group or IGNORE_PLOT_GROUP_FOR_TRADE_ROUTES), with
		// calculateTradeProfit; only cities whose plot we have revealed
		JArr tr;
		for (CvCity* c = k.firstCity(&iLoop); c != NULL; c = k.nextCity(&iLoop))
		{
			std::vector<std::pair<int, std::string> > cand;
			for (int i = 0; i < MAX_PLAYERS; ++i)
			{
				if (!k.canHaveTradeRoutesWith((PlayerTypes)i)) continue;
				int iL2;
				for (CvCity* o = GET_PLAYER((PlayerTypes)i).firstCity(&iL2); o != NULL; o = GET_PLAYER((PlayerTypes)i).nextCity(&iL2))
				{
					if (o == c || !o->plot()->isRevealed(eTeam, false)) continue;
					bool bCurrent = false;
					for (int r = 0; r < c->getTradeRoutes(); ++r) if (c->getTradeCity(r) == o) bCurrent = true;
					if (!bCurrent && o->isTradeRoute((PlayerTypes)g_iSeat) && eTeam != GET_PLAYER((PlayerTypes)i).getTeam()) continue;
					if (o->plotGroup((PlayerTypes)g_iSeat) != c->plotGroup((PlayerTypes)g_iSeat) && !GC.getDefineINT("IGNORE_PLOT_GROUP_FOR_TRADE_ROUTES")) continue;
					JArr e; e.add(jn(i)).add(jn(o->getX_INLINE())).add(jn(o->getY_INLINE())).add(jn(c->calculateTradeProfit(o))).add(jn(bCurrent ? 1 : 0));
					cand.push_back(std::make_pair(-c->calculateTradeProfit(o), e.str()));
				}
			}
			std::sort(cand.begin(), cand.end());
			JArr ca; for (size_t i = 0; i < cand.size() && i < 8; ++i) ca.add(cand[i].second);
			JObj ce; ce.n("city", c->getID()).n("routes", c->getTradeRoutes()).add("partners", ca.str());
			tr.add(ce.str());
		}
		JObj o; o.add("attacks", at.str()).add("defence", df.str()).add("trade", tr.str());
		return o.str();
	}

	std::string cityJson(CvCity* pCity)
	{
		CvPlayerAI& k = seat();
		JObj o;
		o.n("id", pCity->getID()).s("name", CvString(pCity->getName()).GetCString()).n("x", pCity->getX_INLINE()).n("y", pCity->getY_INLINE());
		o.b("capital", pCity->isCapital()).n("pop", pCity->getPopulation()).n("food", pCity->getFood()).n("growthThreshold", pCity->growthThreshold());
		o.n("foodDiff", pCity->foodDifference()).n("foodTurns", pCity->foodDifference() > 0 ? pCity->getFoodTurnsLeft() : -1);
		JArr yr; for (int y = 0; y < NUM_YIELD_TYPES; ++y) yr.add(jn(pCity->getYieldRate((YieldTypes)y)));
		o.add("yieldRate", yr.str());
		JArr cr; for (int c = 0; c < NUM_COMMERCE_TYPES; ++c) cr.add(jn(pCity->getCommerceRate((CommerceTypes)c)));
		o.add("commerceRate", cr.str());
		o.n("happy", pCity->happyLevel()).n("unhappy", pCity->unhappyLevel(0)).n("angry", pCity->angryPopulation());
		o.n("goodHealth", pCity->goodHealth()).n("badHealth", pCity->badHealth(false));
		// the next sizes as the game computes them with that many more citizens and all else as now (the iExtra arguments):
		// growth threshold, unhappiness, angry citizens (they work no tile), bad health, food eaten (with the health penalty)
		{
			JArr gs;
			for (int e = 0; e <= 5; ++e)
			{
				JObj x; x.n("pop", pCity->getPopulation() + e).n("threshold", k.getGrowthThreshold(pCity->getPopulation() + e)).n("happy", pCity->happyLevel())
				 .n("unhappy", pCity->unhappyLevel(e)).n("angry", pCity->angryPopulation(e)).n("badHealth", pCity->badHealth(false, e))
				 .n("goodHealth", pCity->goodHealth()).n("eats", pCity->foodConsumption(false, e));
				gs.add(x.str());
			}
			o.add("sizes", gs.str());
		}
		o.n("culture", pCity->getCulture((PlayerTypes)g_iSeat)).n("cultureThreshold", pCity->getCultureThreshold());
		o.s("cultureLevel", pCity->getCultureLevel() >= 0 ? GC.getCultureLevelInfo(pCity->getCultureLevel()).getType() : "NONE");
		o.n("revolutionIndex", pCity->getRevolutionIndex()).n("defense", pCity->getDefenseModifier(false)).n("defenseNoBuildings", pCity->getDefenseModifier(true));
		o.n("revPerTurn", pCity->getLocalRevIndex()).n("revAverage", pCity->getRevIndexAverage()).n("revolutionCounter", pCity->getRevolutionCounter());
		o.b("connectedToCapital", pCity->isCapital() || pCity->isConnectedToCapital());
		o.n("maintenance", pCity->getMaintenance()).n("tradeRoutes", pCity->getTradeRoutes());
		// the parts the city's yields and costs are made of, for what-if sums: yield = base x modifier / 100
		// (CvCity::getYieldRate); trade yield = route profit x the player's trade yield modifier / 100
		JArr by, bm, ty;
		for (int y = 0; y < NUM_YIELD_TYPES; ++y) { by.add(jn(pCity->getBaseYieldRate((YieldTypes)y))); bm.add(jn(pCity->getBaseYieldRateModifier((YieldTypes)y))); ty.add(jn(pCity->getTradeYield((YieldTypes)y))); }
		o.add("baseYield", by.str()).add("yieldModifier", bm.str()).add("tradeYield", ty.str());
		int iProfit = 0;
		for (int i = 0; i < pCity->getTradeRoutes(); ++i) { CvCity* pT = pCity->getTradeCity(i); if (pT != NULL) iProfit += pCity->calculateTradeProfit(pT); }
		o.n("tradeProfit", iProfit);
		o.n("maintNumCities100", pCity->calculateNumCitiesMaintenanceTimes100()).n("maintDistance100", pCity->calculateDistanceMaintenanceTimes100())
		 .n("maintColony100", pCity->calculateColonyMaintenanceTimes100()).n("maintModifier", pCity->getMaintenanceModifier());
		{
			int iMil = 0;
			CLLNode<IDInfo>* pN = pCity->plot()->headUnitNode();
			while (pN != NULL) { CvUnit* pU = ::getUnit(pN->m_data); pN = pCity->plot()->nextUnitNode(pN); if (pU && pU->getOwnerINLINE() == g_iSeat && pU->getUnitInfo().getCombat() > 0) ++iMil; }
			o.n("militaryUnits", iMil);
		}
		o.b("disorder", pCity->isDisorder()).n("occupation", pCity->getOccupationTimer());
		JArr rel; for (int r = 0; r < GC.getNumReligionInfos(); ++r) if (pCity->isHasReligion((ReligionTypes)r)) rel.s(GC.getReligionInfo((ReligionTypes)r).getType());
		o.add("religions", rel.str());
		JArr bld; for (int b = 0; b < GC.getNumBuildingInfos(); ++b) if (pCity->getNumRealBuilding((BuildingTypes)b) > 0) bld.s(tn(b, "building"));
		o.add("buildings", bld.str());
		JArr q;
		for (int i = 0; i < pCity->getOrderQueueLength(); ++i)
		{
			const OrderData od = pCity->getOrderData(i);
			JObj e; e.s("item", orderText(od));
			if (i == 0) e.n("turns", pCity->getProductionTurnsLeft());
			q.add(e.str());
		}
		o.add("queue", q.str());
		// production stored, needed for the item in production, and added per turn (CvCity::getCurrentProductionDifference:
		// with the food surplus for a food-production item such as a Settler or Worker)
		o.n("production", pCity->getProduction()).n("productionNeeded", pCity->getOrderQueueLength() > 0 ? pCity->getProductionNeeded() : 0)
		 .n("productionDiff", pCity->getCurrentProductionDifference(false, false)).n("hammersDiff", pCity->getCurrentProductionDifference(true, false))
		 .b("foodProduction", pCity->isFoodProduction());
		// per unit: the free experience a unit built here gets (CvCity::getProductionExperience, given only to a unit that
		// can take a promotion, CvCity::addProductionExperience), the promotions it buys (levels from 1 while the experience
		// reaches calculateExperience(level), the mod's getExperienceNeeded), and the city's free promotions for its combat type
		JArr tr; for (int u = 0; u < GC.getNumUnitInfos(); ++u) if (pCity->canTrain((UnitTypes)u)) {
			JObj e; e.s("type", tn(u, "unit")).n("turns", pCity->getProductionTurnsLeft((UnitTypes)u, 0)).n("needed", pCity->getProductionNeeded((UnitTypes)u)).b("food", pCity->isFoodProduction((UnitTypes)u));
			const CvUnitInfo& ui = GC.getUnitInfo((UnitTypes)u);
			if (ui.getCombat() > 0 && ui.getUnitCombatType() != NO_UNITCOMBAT)
			{
				const int iXP = pCity->getProductionExperience((UnitTypes)u);
				int iLevel = 1; while (iXP > 0 && iLevel < 50 && iXP >= calculateExperience(iLevel, (PlayerTypes)g_iSeat)) ++iLevel;
				e.n("xp", iXP).n("promotionsFromXp", iLevel - 1);
				JArr fp; for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pCity->isFreePromotion((PromotionTypes)p) && GC.getPromotionInfo((PromotionTypes)p).getUnitCombat(ui.getUnitCombatType())) fp.s(GC.getPromotionInfo((PromotionTypes)p).getType());
				e.add("cityFreePromotions", fp.str());
			}
			tr.add(e.str()); }
		o.add("canTrain", tr.str());
		JArr cb; for (int b = 0; b < GC.getNumBuildingInfos(); ++b) if (pCity->canConstruct((BuildingTypes)b)) { JObj e; e.s("type", tn(b, "building")).n("turns", pCity->getProductionTurnsLeft((BuildingTypes)b, 0)).n("needed", pCity->getProductionNeeded((BuildingTypes)b)); cb.add(e.str()); }
		o.add("canBuild", cb.str());
		JArr cm; for (int m = 0; m < GC.getNumProcessInfos(); ++m) if (pCity->canMaintain((ProcessTypes)m)) cm.s(tn(m, "process"));
		o.add("canMaintain", cm.str());
		// hurry options for the item in production (CvCity::canHurry) with their cost, as the city screen offers them
		JArr hu;
		for (int h = 0; h < GC.getNumHurryInfos(); ++h)
			if (pCity->canHurry((HurryTypes)h)) { JObj e; e.s("type", tn(h, "hurry")).n("gold", pCity->hurryGold((HurryTypes)h)).n("population", pCity->hurryPopulation((HurryTypes)h)); hu.add(e.str()); }
		o.add("hurry", hu.str());
		JArr spa;
		for (int i = 0; i < GC.getNumSpecialistInfos(); ++i)
			if (pCity->isSpecialistValid((SpecialistTypes)i, 1)) spa.s(tn(i, "specialist"));
		o.add("specialistsAddable", spa.str());
		JArr pl;
		for (int i = 0; i < NUM_CITY_PLOTS; ++i)
		{
			CvPlot* pPlot = pCity->getCityIndexPlot(i);
			if (pPlot == NULL || !pPlot->isRevealed(seatTeam(), false)) continue;
			JObj e; e.n("x", pPlot->getX_INLINE()).n("y", pPlot->getY_INLINE()).add("yield", plotYields(pPlot)).b("worked", pCity->isWorkingPlot(i));
			e.n("owner", pPlot->getOwnerINLINE());
			if (pPlot->getBonusType(seatTeam()) != NO_BONUS) e.s("bonus", tn(pPlot->getBonusType(seatTeam()), "bonus"));
			if (pPlot->getImprovementType() != NO_IMPROVEMENT) e.s("improvement", tn(pPlot->getImprovementType(), "improvement"));
			if (pPlot->getFeatureType() != NO_FEATURE) e.s("feature", tn(pPlot->getFeatureType(), "feature"));
			e.s("terrain", tn(pPlot->getTerrainType(), "terrain")).b("hills", pPlot->isHills()).b("river", pPlot->isRiver());
			// CvPlot::isConnectedTo assumes an owned plot (it reads the plot group of the plot's owner): unowned plots are not
			// connected to anything
			e.b("connected", pPlot->isOwned() && pPlot->isConnectedTo(pCity));
			// the city this plot belongs to now (CvPlot::getWorkingCity): only that city can work it (CvCity::canWork); a
			// 'work' order from another city sets the plot's override first (CvCity::alterWorkingPlot)
			e.n("workingCity", pPlot->getWorkingCity() != NULL ? pPlot->getWorkingCity()->getID() : -1);
			if (pPlot->getRouteType() != NO_ROUTE) e.s("route", GC.getRouteInfo(pPlot->getRouteType()).getType());
			if (pPlot->getImprovementType() != NO_IMPROVEMENT)
			{
				// the improvement there now, its progress, and what it grows into
				e.add("chain", improvementChain(pPlot, pPlot->getImprovementType(), false, pPlot->getUpgradeProgress()));
			}
			if (pPlot->getOwnerINLINE() == g_iSeat || pPlot->getOwnerINLINE() == NO_PLAYER) e.add("builds", plotBuilds(pPlot));
			pl.add(e.str());
		}
		o.add("plots", pl.str());
		JObj sp;
		for (int s = 0; s < GC.getNumSpecialistInfos(); ++s)
			if (pCity->getSpecialistCount((SpecialistTypes)s) + pCity->getFreeSpecialistCount((SpecialistTypes)s) > 0)
				sp.n(GC.getSpecialistInfo((SpecialistTypes)s).getType(), pCity->getSpecialistCount((SpecialistTypes)s) + pCity->getFreeSpecialistCount((SpecialistTypes)s));
		o.add("specialists", sp.str());
		(void)k;
		return o.str();
	}

	std::string combatCheckJson()
	{
		std::vector<CvUnit*> us;
		const CvMap& kMap = GC.getMapINLINE();
		for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
		{
			CvPlot* pPlot = kMap.plotByIndexINLINE(i);
			if (!pPlot->isVisible(seatTeam(), false)) continue;
			for (CLLNode<IDInfo>* pNode = pPlot->headUnitNode(); pNode != NULL; pNode = pPlot->nextUnitNode(pNode))
			{
				CvUnit* pU = ::getUnit(pNode->m_data);
				if (pU != NULL && !pU->isInvisible(seatTeam(), false) && pU->canFight()) us.push_back(pU);
			}
		}
		JArr ua, pa;
		for (size_t i = 0; i < us.size(); ++i)
		{
			CvUnit* pU = us[i];
			JObj e; e.n("id", pU->getID()).n("owner", pU->getOwnerINLINE()).s("type", tn(pU->getUnitType(), "unit")).n("x", pU->getX_INLINE()).n("y", pU->getY_INLINE())
				.n("damage", pU->getDamage()).n("fortifyTurns", pU->getFortifyTurns()).b("barbarian", pU->isBarbarian()).b("animal", pU->isAnimal());
			JArr pr; for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pU->isHasPromotion((PromotionTypes)p)) pr.s(tn(p, "promotion"));
			e.add("promotions", pr.str());
			ua.add(e.str());
		}
		for (size_t i = 0; i < us.size(); ++i)
			for (size_t j = 0; j < us.size(); ++j)
			{
				CvUnit* a = us[i]; CvUnit* d = us[j];
				if (a->getTeam() == d->getTeam() || a->getDomainType() != d->getDomainType() || !a->canAttack() || !d->canDefend()) continue;
				std::ostringstream q;
				q << "[" << i << "," << j << "," << getCombatOdds(a, d) << "," << a->currCombatStr(NULL, NULL) << "," << a->currFirepower(NULL, NULL)
				  << "," << d->currCombatStr(d->plot(), a) << "," << d->currFirepower(d->plot(), a) << "]";
				pa.add(q.str());
			}
		return "{\"units\":" + ua.str() + ",\"pairs\":" + pa.str() + "}";
	}

	std::string unitJson(CvUnit* pUnit)
	{
		JObj o;
		CvSelectionGroup* pGroup = pUnit->getGroup();
		o.n("id", pUnit->getID()).s("type", tn(pUnit->getUnitType(), "unit")).n("x", pUnit->getX_INLINE()).n("y", pUnit->getY_INLINE());
		o.n("hp", 100 * (pUnit->maxHitPoints() - pUnit->getDamage()) / std::max(1, pUnit->maxHitPoints()));
		o.n("moves", pUnit->movesLeft() / GC.getMOVE_DENOMINATOR()).n("maxMoves", pUnit->maxMoves() / GC.getMOVE_DENOMINATOR());
		o.n("str", pUnit->baseCombatStr()).n("xp", pUnit->getExperience()).n("level", pUnit->getLevel()).b("canMove", pUnit->canMove());
		o.n("fortifyTurns", pUnit->getFortifyTurns()).n("damage", pUnit->getDamage());
		JArr pr; for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pUnit->isHasPromotion((PromotionTypes)p)) pr.s(tn(p, "promotion"));
		o.add("promotions", pr.str());
		JArr po; if (pUnit->isPromotionReady()) for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pUnit->canPromote((PromotionTypes)p, -1)) po.s(tn(p, "promotion"));
		o.add("promoOptions", po.str());
		JArr up; for (int u = 0; u < GC.getNumUnitInfos(); ++u) if (pUnit->canUpgrade((UnitTypes)u)) { JObj e; e.s("to", tn(u, "unit")).n("price", pUnit->upgradePrice((UnitTypes)u)); up.add(e.str()); }
		o.add("upgrades", up.str());
		if (pGroup != NULL)
		{
			o.n("group", pGroup->getID()).b("head", pGroup->getHeadUnit() == pUnit).n("groupSize", pGroup->getNumUnits()).b("automated", pGroup->isAutomated());
			CLLNode<MissionData>* pNode = pGroup->headMissionQueueNode();
			if (pNode != NULL)
			{
				o.s("mission", GC.getMissionInfo(pNode->m_data.eMissionType).getType());
				if (pNode->m_data.eMissionType == MISSION_MOVE_TO) o.n("toX", pNode->m_data.iData1).n("toY", pNode->m_data.iData2);
			}
			static const char* acts[] = { "AWAKE", "HOLD", "SLEEP", "HEAL", "SENTRY", "INTERCEPT", "MISSION", "PATROL", "PLUNDER" };
			const int a = pGroup->getActivityType();
			o.s("activity", (a >= 0 && a < 9) ? acts[a] : "OTHER");
		}
		if (pUnit->getTransportUnit() != NULL) o.n("transport", pUnit->getTransportUnit()->getID());
		if (pUnit->cargoSpace() > 0) o.n("cargo", pUnit->getCargo()).n("cargoSpace", pUnit->cargoSpace());
		// the game's path turns (CvSelectionGroup::generatePath, as the path query) to the plots this unit's job concerns:
		// for a unit that founds cities, every revealed plot within 10 plots where the seat can found one; for a land unit
		// that builds improvements, every plot of the seat's cities. [x, y, turns]; unreachable plots are left out.
		if (pUnit->getGroup() != NULL && pUnit->getTransportUnit() == NULL)
		{
			std::vector<CvPlot*> targets;
			if (pUnit->isFound())
			{
				for (int dx = -10; dx <= 10; ++dx) for (int dy = -10; dy <= 10; ++dy)
				{
					CvPlot* q = plotXY(pUnit->getX_INLINE(), pUnit->getY_INLINE(), dx, dy);
					if (q != NULL && q->isRevealed(seatTeam(), false) && seat().canFound(q->getX_INLINE(), q->getY_INLINE())) targets.push_back(q);
				}
			}
			else if (pUnit->getUnitInfo().getWorkRate() > 0 && pUnit->getDomainType() == DOMAIN_LAND)
			{
				std::set<int> seen;
				int iLoop;
				for (CvCity* c = seat().firstCity(&iLoop); c != NULL; c = seat().nextCity(&iLoop))
					for (int i = 0; i < NUM_CITY_PLOTS; ++i)
					{
						CvPlot* q = c->getCityIndexPlot(i);
						if (q != NULL && q->getOwnerINLINE() == g_iSeat && !q->isWater() && seen.insert(GC.getMapINLINE().plotNum(q->getX_INLINE(), q->getY_INLINE())).second) targets.push_back(q);
					}
			}
			if (!targets.empty())
			{
				JArr pa;
				for (size_t i = 0; i < targets.size(); ++i)
				{
					CvPlot* q = targets[i];
					int t = 0, iLeft = pUnit->movesLeft();
					if (pUnit->atPlot(q)) t = 0;
					else if (!pUnit->getGroup()->generatePath(pUnit->plot(), q, 0, false, &t)) continue;
					else { FAStarNode* pN = gDLL->getFAStarIFace()->GetLastNode(&GC.getPathFinder()); iLeft = pN != NULL ? pN->m_iData1 : 0; }
					// [x, y, turns, moves left on arrival in MOVE_DENOMINATOR units (the path's last node)]
					JArr e; e.add(jn(q->getX_INLINE())).add(jn(q->getY_INLINE())).add(jn(t)).add(jn(iLeft));
					pa.add(e.str());
				}
				o.add("paths", pa.str());
			}
			// a military group's head, or a ship that fights or carries: the game's path turns (as if at war:
			// MOVE_DECLARE_WAR, the flag the AI plans wars with) to the nearest plot next to each foreign city the seat
			// has revealed within 25 plots: land plots for a land group, water plots for a ship. [city x, city y, plot x,
			// plot y, turns, moves left on arrival]. Cities with no such path are left out.
			const bool bSea = pUnit->getDomainType() == DOMAIN_SEA;
			if (pGroup != NULL && pGroup->getHeadUnit() == pUnit && (pUnit->canAttack() || (bSea && pUnit->cargoSpace() > 0)) &&
			    (pUnit->getDomainType() == DOMAIN_LAND || bSea))
			{
				JArr cp;
				const CvMap& kMap = GC.getMapINLINE();
				for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
				{
					CvPlot* pc = kMap.plotByIndexINLINE(i);
					if (!pc->isCity() || !pc->isRevealed(seatTeam(), false) || pc->getRevealedOwner(seatTeam(), false) == g_iSeat) continue;
					if (plotDistance(pUnit->getX_INLINE(), pUnit->getY_INLINE(), pc->getX_INLINE(), pc->getY_INLINE()) > 25) continue;
					int best = -1, bx = -1, by = -1, bl = 0;
					for (int d = 0; d < NUM_DIRECTION_TYPES; ++d)
					{
						CvPlot* q = plotDirection(pc->getX_INLINE(), pc->getY_INLINE(), (DirectionTypes)d);
						if (q == NULL || !q->isRevealed(seatTeam(), false) || q->isWater() != bSea || q->isCity()) continue;
						int t = 0, iLeft = pUnit->movesLeft();
						if (!pUnit->atPlot(q))
						{
							if (!pGroup->generatePath(pUnit->plot(), q, MOVE_DECLARE_WAR, false, &t)) continue;
							FAStarNode* pN = gDLL->getFAStarIFace()->GetLastNode(&GC.getPathFinder()); iLeft = pN != NULL ? pN->m_iData1 : 0;
						}
						else t = 0;
						if (best < 0 || t < best || (t == best && iLeft > bl)) { best = t; bx = q->getX_INLINE(); by = q->getY_INLINE(); bl = iLeft; }
					}
					if (best < 0) continue;
					JArr e; e.add(jn(pc->getX_INLINE())).add(jn(pc->getY_INLINE())).add(jn(bx)).add(jn(by)).add(jn(best)).add(jn(bl));
					cp.add(e.str());
				}
				o.add("cityPaths", cp.str());
			}
		}
		return o.str();
	}

	std::string playerJson(int iPlayer)
	{
		CvPlayerAI& k = seat();
		CvPlayerAI& p = GET_PLAYER((PlayerTypes)iPlayer);
		const TeamTypes eMe = seatTeam(), eThem = p.getTeam();
		CvTeamAI& kMe = GET_TEAM(eMe);
		CvTeamAI& kThem = GET_TEAM(eThem);
		CvGame& g = GC.getGameINLINE();
		JObj o;
		o.n("id", iPlayer).s("civ", tn(p.getCivilizationType(), "civ")).s("leader", GC.getLeaderHeadInfo(p.getLeaderType()).getType()).n("team", eThem);
		JArr tr; for (int t = 0; t < GC.getNumTraitInfos(); ++t) if (p.hasTrait((TraitTypes)t)) tr.s(GC.getTraitInfo((TraitTypes)t).getType());
		o.add("traits", tr.str());
		o.n("score", g.getPlayerScore((PlayerTypes)iPlayer)).n("power", p.getPower()).n("cities", p.getNumCities()).n("population", p.getTotalPopulation());
		o.s("era", GC.getEraInfo((EraTypes)p.getCurrentEra()).getType());
		o.s("stateReligion", p.getStateReligion() != NO_RELIGION ? GC.getReligionInfo(p.getStateReligion()).getType() : "NONE");
		JObj cv; for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) cv.s(GC.getCivicOptionInfo((CivicOptionTypes)i).getType(), tn(p.getCivics((CivicOptionTypes)i), "civic"));
		o.add("civics", cv.str());
		o.b("atWar", kMe.isAtWar(eThem)).b("openBorders", kMe.isOpenBorders(eThem)).b("defensivePact", kMe.isDefensivePact(eThem));
		o.b("theirVassal", kThem.isVassal(eMe)).b("ourMaster", kMe.isVassal(eThem)).b("willingToTalk", p.AI_isWillingToTalk((PlayerTypes)g_iSeat));
		o.n("goldForTrade", p.AI_maxGoldTrade((PlayerTypes)g_iSeat)).n("gptForTrade", p.AI_maxGoldPerTurnTrade((PlayerTypes)g_iSeat));
		o.n("attitudeVal", p.AI_getAttitudeVal((PlayerTypes)g_iSeat));
		static const char* att[] = { "FURIOUS", "ANNOYED", "CAUTIOUS", "PLEASED", "FRIENDLY" };
		const int a = p.AI_getAttitude((PlayerTypes)g_iSeat);
		o.s("attitude", (a >= 0 && a < 5) ? att[a] : "?");
		const PlayerTypes me = (PlayerTypes)g_iSeat;
		JObj ac;
		ac.n("closeBorders", p.AI_getCloseBordersAttitude(me)).n("war", p.AI_getWarAttitude(me)).n("peace", p.AI_getPeaceAttitude(me));
		ac.n("sameReligion", p.AI_getSameReligionAttitude(me)).n("differentReligion", p.AI_getDifferentReligionAttitude(me));
		ac.n("bonusTrade", p.AI_getBonusTradeAttitude(me)).n("openBorders", p.AI_getOpenBordersAttitude(me));
		ac.n("defensivePact", p.AI_getDefensivePactAttitude(me)).n("rivalDefensivePact", p.AI_getRivalDefensivePactAttitude(me));
		ac.n("rivalVassal", p.AI_getRivalVassalAttitude(me)).n("shareWar", p.AI_getShareWarAttitude(me)).n("favoriteCivic", p.AI_getFavoriteCivicAttitude(me));
		ac.n("trade", p.AI_getTradeAttitude(me)).n("rivalTrade", p.AI_getRivalTradeAttitude(me)).n("firstImpression", p.AI_getFirstImpressionAttitude(me));
		ac.n("teamSize", p.AI_getTeamSizeAttitude(me)).n("betterRank", p.AI_getBetterRankDifferenceAttitude(me)).n("worseRank", p.AI_getWorseRankDifferenceAttitude(me));
		ac.n("lowRank", p.AI_getLowRankAttitude(me)).n("lostWar", p.AI_getLostWarAttitude(me)).n("colony", p.AI_getColonyAttitude(me));
		int iMemory = 0; for (int m = 0; m < NUM_MEMORY_TYPES; ++m) iMemory += p.AI_getMemoryAttitude(me, (MemoryTypes)m);
		ac.n("memory", iMemory);
		o.add("attitudeParts", ac.str());
		const TeamTypes eWorst = kThem.AI_getWorstEnemy();
		o.n("worstEnemyTeam", eWorst);
		JArr wars; for (int t = 0; t < MAX_CIV_TEAMS; ++t) if (t != eThem && GET_TEAM((TeamTypes)t).isAlive() && kThem.isAtWar((TeamTypes)t) && kMe.isHasMet((TeamTypes)t)) wars.add(jn(t));
		o.add("warsWithTeams", wars.str());
		int iTechs = 0;
		JArr theyHave, weHave;
		for (int t = 0; t < GC.getNumTechInfos(); ++t)
		{
			const bool bThem = kThem.isHasTech((TechTypes)t), bUs = kMe.isHasTech((TechTypes)t);
			if (bThem) ++iTechs;
			TradeData item; setTradeItem(&item, TRADE_TECHNOLOGIES, t);
			if (bThem && !bUs)
			{
				JObj e; e.s("tech", tn(t, "tech")).b("canTrade", p.canTradeItem(me, item, false)).s("denial", denialName(p.getTradeDenial(me, item)));
				theyHave.add(e.str());
			}
			else if (bUs && !bThem)
			{
				JObj e; e.s("tech", tn(t, "tech")).b("canGive", k.canTradeItem((PlayerTypes)iPlayer, item, false));
				weHave.add(e.str());
			}
		}
		o.n("techCount", iTechs).add("techsTheyHave", theyHave.str()).add("techsWeHave", weHave.str());
		TradeData ob; setTradeItem(&ob, TRADE_OPEN_BORDERS, 0);
		o.s("openBordersDenial", p.canTradeItem(me, ob, false) ? denialName(p.getTradeDenial(me, ob)) : "CANNOT");
		TradeData mp; setTradeItem(&mp, TRADE_MAPS, 0);
		o.s("mapDenial", p.canTradeItem(me, mp, false) ? denialName(p.getTradeDenial(me, mp)) : "CANNOT");
		if (kMe.isAtWar(eThem))
		{
			TradeData pc; setTradeItem(&pc, TRADE_PEACE_TREATY, 0);
			o.s("peaceDenial", p.canTradeItem(me, pc, false) ? denialName(p.getTradeDenial(me, pc)) : "CANNOT");
		}
		return o.str();
	}

	bool parseTradeItems(std::istringstream& in, const std::string& stop, CLinkList<TradeData>& list, std::string& err, std::string& next)
	{
		std::string w;
		next.clear();
		while (in >> w)
		{
			if (w == stop || w == "dry") { next = w; return true; }
			TradeData item;
			if (w == "gold" || w == "gpt") { int n = 0; in >> n; setTradeItem(&item, w == "gold" ? TRADE_GOLD : TRADE_GOLD_PER_TURN, n); }
			else if (w == "tech") { std::string t; in >> t; int e = parseType("TECH_" + t) >= 0 ? parseType("TECH_" + t) : parseType(t); if (e < 0) { err = "unknown tech " + t; return false; } setTradeItem(&item, TRADE_TECHNOLOGIES, e); }
			else if (w == "openborders") setTradeItem(&item, TRADE_OPEN_BORDERS, 0);
			else if (w == "peace") setTradeItem(&item, TRADE_PEACE_TREATY, 0);
			else if (w == "map") setTradeItem(&item, TRADE_MAPS, 0);
			else if (w == "pact") setTradeItem(&item, TRADE_DEFENSIVE_PACT, 0);
			else if (w == "nothing") continue;
			else { err = "unknown trade item " + w; return false; }
			list.insertAtEnd(item);
		}
		return true;
	}
}

extern "C" __declspec(dllexport) int HH_playState(char* szBuf, int iSize)
{
	// Observing must not change the game: the AI getters below fill per-turn caches (HarnessPeek.h).
	const HarnessPeekGuard kNoSideEffects;
	if (g_iSeat < 0) return 0;
	CvPlayerAI& k = seat();
	const TeamTypes eTeam = seatTeam();
	CvTeamAI& kTeam = GET_TEAM(eTeam);
	CvGame& g = GC.getGameINLINE();
	JObj root;
	JObj game;
	// activeIsSeat: the plot yields shown for plots no one owns are computed for the game's active player (HARNESS_ACTIVE)
	game.b("activeIsSeat", g.getActivePlayer() == g_iSeat);
	game.s("startEra", GC.getEraInfo(g.getStartEra()).getType());
	game.n("turn", g.getGameTurn()).n("year", g.getGameTurnYear()).n("seat", g_iSeat).s("speed", GC.getGameSpeedInfo(g.getGameSpeedType()).getType());
	JArr opts; for (int i = 0; i < GC.getNumGameOptionInfos(); ++i) if (g.isOption((GameOptionTypes)i)) opts.s(GC.getGameOptionInfo((GameOptionTypes)i).getType());
	game.add("options", opts.str());
	JArr vic; for (int i = 0; i < GC.getNumVictoryInfos(); ++i) if (g.isVictoryValid((VictoryTypes)i)) vic.s(GC.getVictoryInfo((VictoryTypes)i).getType());
	game.add("victories", vic.str());
	root.add("game", game.str());

	JObj me;
	me.s("civ", tn(k.getCivilizationType(), "civ")).s("leader", GC.getLeaderHeadInfo(k.getLeaderType()).getType());
	JArr tr; for (int t = 0; t < GC.getNumTraitInfos(); ++t) if (k.hasTrait((TraitTypes)t)) tr.s(GC.getTraitInfo((TraitTypes)t).getType());
	me.add("traits", tr.str());
	me.n("gold", k.getGold()).n("goldRate", k.calculateGoldRate()).n("expenses", k.calculateInflatedCosts()).n("researchRate", k.calculateResearchRate());
	JArr sl; for (int c = 0; c < NUM_COMMERCE_TYPES; ++c) sl.add(jn(k.getCommercePercent((CommerceTypes)c)));
	me.add("slider", sl.str());
	me.s("research", k.getCurrentResearch() != NO_TECH ? tn(k.getCurrentResearch(), "tech") : "NONE");
	if (k.getCurrentResearch() != NO_TECH) me.n("researchTurns", k.getResearchTurnsLeft(k.getCurrentResearch(), true));
	JArr rq; for (CLLNode<TechTypes>* pQ = k.headResearchQueueNode(); pQ != NULL; pQ = k.nextResearchQueueNode(pQ)) rq.s(tn(pQ->m_data, "tech"));
	me.add("researchQueue", rq.str());
	JArr known, canR;
	for (int t = 0; t < GC.getNumTechInfos(); ++t)
	{
		if (kTeam.isHasTech((TechTypes)t)) known.s(tn(t, "tech"));
		else if (k.canResearch((TechTypes)t)) { JObj e; e.s("tech", tn(t, "tech")).n("turns", k.getResearchTurnsLeft((TechTypes)t, true)); canR.add(e.str()); }
	}
	me.add("techs", known.str()).add("canResearch", canR.str());
	JObj cv; for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) cv.s(GC.getCivicOptionInfo((CivicOptionTypes)i).getType(), tn(k.getCivics((CivicOptionTypes)i), "civic"));
	me.add("civics", cv.str());
	{
		// what-if inputs for civics: for every civic not held, the anarchy and the civic upkeep the game computes for the
		// seat's civics with that one changed (getCivicAnarchyLength, getCivicUpkeep); the player-wide modifiers the
		// per-city sums need
		std::vector<CivicTypes> cur(GC.getNumCivicOptionInfos());
		for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) cur[i] = k.getCivics((CivicOptionTypes)i);
		const int iUpCur = k.getCivicUpkeep(&cur[0], true);
		JArr cw;
		for (int c = 0; c < GC.getNumCivicInfos(); ++c)
		{
			std::vector<CivicTypes> a = cur;
			const int o = GC.getCivicInfo((CivicTypes)c).getCivicOptionType();
			if (a[o] == (CivicTypes)c) continue;
			a[o] = (CivicTypes)c;
			JObj e; e.s("civic", tn(c, "civic")).b("allowed", k.canDoCivics((CivicTypes)c)).n("anarchy", k.getCivicAnarchyLength(&a[0])).n("upkeepDelta", k.getCivicUpkeep(&a[0], true) - iUpCur);
			cw.add(e.str());
		}
		me.add("civicWhatIf", cw.str()).n("civicUpkeep", iUpCur);
		JArr tym; for (int y = 0; y < NUM_YIELD_TYPES; ++y) tym.add(jn(k.getTradeYieldModifier((YieldTypes)y)));
		me.add("tradeYieldModifiers", tym.str());
		me.n("maintNumCitiesModifier", k.getNumCitiesMaintenanceModifier()).n("maintDistanceModifier", k.getDistanceMaintenanceModifier()).n("upgradeRateModifier", k.getImprovementUpgradeRateModifier());
		me.n("workerSpeedModifier", k.getWorkerSpeedModifier());
	}
	JArr refused; for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) if (!k.canDoCivics(k.getCivics((CivicOptionTypes)i))) refused.s(tn(k.getCivics((CivicOptionTypes)i), "civic"));
	me.add("civicsRefused", refused.str());
	JArr allowed;
	std::vector<CivicTypes> cur(GC.getNumCivicOptionInfos());
	for (int i = 0; i < GC.getNumCivicOptionInfos(); ++i) cur[i] = k.getCivics((CivicOptionTypes)i);
	for (int c = 0; c < GC.getNumCivicInfos(); ++c)
	{
		if (!k.canDoCivics((CivicTypes)c)) continue;
		const int iOpt = GC.getCivicInfo((CivicTypes)c).getCivicOptionType();
		std::vector<CivicTypes> alt = cur; alt[iOpt] = (CivicTypes)c;
		JObj e; e.s("civic", tn(c, "civic")).n("anarchyAlone", cur[iOpt] == c ? 0 : k.getCivicAnarchyLength(&alt[0])).n("upkeep", k.getSingleCivicUpkeep((CivicTypes)c, true));
		allowed.add(e.str());
	}
	me.add("civicsAllowed", allowed.str());
	me.n("anarchyTurns", k.getAnarchyTurns()).n("revolutionTimer", k.getRevolutionTimer()).b("goldenAge", k.isGoldenAge());
	me.s("stateReligion", k.getStateReligion() != NO_RELIGION ? GC.getReligionInfo(k.getStateReligion()).getType() : "NONE");
	// state religion: whether a civic allows one, the anarchy a conversion costs now, the timer, the religions convert accepts now
	{
		me.b("stateReligionAllowed", k.isStateReligion()).n("religionAnarchy", k.getReligionAnarchyLength()).n("conversionTimer", k.getConversionTimer());
		JArr cr; for (int r = 0; r < GC.getNumReligionInfos(); ++r) if (k.canConvert((ReligionTypes)r)) cr.s(GC.getReligionInfo((ReligionTypes)r).getType());
		me.add("canConvert", cr.str());
	}
	// How the AI rates each unit our cities can train, role by role: CvPlayerAI::AI_unitValue(unit, UnitAI, area of the
	// capital) for every UnitAI type with a value above 0 (the function the AI's production, upgrades and conscription
	// choose by). {"UNIT_X": {"UNITAI_ATTACK": v, ...}, ...}
	{
		std::set<int> trainable;
		int iLoopC;
		for (CvCity* pc = k.firstCity(&iLoopC); pc != NULL; pc = k.nextCity(&iLoopC))
			for (int u = 0; u < GC.getNumUnitInfos(); ++u) if (pc->canTrain((UnitTypes)u)) trainable.insert(u);
		CvCity* pCap = k.getCapitalCity();
		CvArea* pArea = pCap != NULL ? pCap->area() : NULL;
		JObj av;
		for (std::set<int>::iterator it = trainable.begin(); it != trainable.end(); ++it)
		{
			JObj e; bool bAny = false;
			for (int a = 0; a < NUM_UNITAI_TYPES; ++a)
			{
				const int v = k.AI_unitValue((UnitTypes)*it, (UnitAITypes)a, pArea);
				if (v > 0) { e.n(GC.getUnitAIInfo((UnitAITypes)a).getType(), v); bAny = true; }
			}
			if (bAny) av.add(tn(*it, "unit").c_str(), e.str());
		}
		me.add("aiUnitValue", av.str());
	}
	me.s("era", GC.getEraInfo((EraTypes)k.getCurrentEra()).getType()).n("score", g.getPlayerScore((PlayerTypes)g_iSeat)).n("power", k.getPower());
	me.n("population", k.getTotalPopulation()).n("cities", k.getNumCities());
	// the player's commerce of every kind after modifiers (CvPlayer::calculateTotalCommerce), as the war log's M lines give it
	me.n("totalCommerce", k.calculateTotalCommerce());
	JArr bon; for (int i = 0; i < GC.getNumBonusInfos(); ++i) if (k.getNumAvailableBonuses((BonusTypes)i) > 0) { JObj e; e.s("bonus", tn(i, "bonus")).n("count", k.getNumAvailableBonuses((BonusTypes)i)); bon.add(e.str()); }
	me.add("bonuses", bon.str());
	root.add("me", me.str());

	int iLoop;
	JArr cities; for (CvCity* pCity = k.firstCity(&iLoop); pCity != NULL; pCity = k.nextCity(&iLoop)) cities.add(cityJson(pCity));
	root.add("cities", cities.str());
	JArr units; for (CvUnit* pUnit = k.firstUnit(&iLoop); pUnit != NULL; pUnit = k.nextUnit(&iLoop)) units.add(unitJson(pUnit));
	root.add("units", units.str());

	JArr players;
	for (int i = 0; i < MAX_CIV_PLAYERS; ++i)
	{
		CvPlayerAI& p = GET_PLAYER((PlayerTypes)i);
		if (i == g_iSeat || !p.isAlive() || !kTeam.isHasMet(p.getTeam())) continue;
		players.add(playerJson(i));
	}
	root.add("players", players.str());

	JArr rels;
	for (int r = 0; r < GC.getNumReligionInfos(); ++r)
	{
		JObj e; e.s("religion", GC.getReligionInfo((ReligionTypes)r).getType()).b("founded", g.isReligionFounded((ReligionTypes)r));
		if (g.isReligionFounded((ReligionTypes)r))
		{
			e.n("turn", g.getReligionGameTurnFounded((ReligionTypes)r));
			CvCity* pHoly = g.getHolyCity((ReligionTypes)r);
			if (pHoly != NULL && pHoly->plot()->isRevealed(eTeam, false))
				e.n("holyX", pHoly->getX_INLINE()).n("holyY", pHoly->getY_INLINE()).n("holyOwner", kTeam.isHasMet(pHoly->getTeam()) ? pHoly->getOwnerINLINE() : -1);
		}
		e.s("tech", tn(GC.getReligionInfo((ReligionTypes)r).getTechPrereq(), "tech"));
		rels.add(e.str());
	}
	root.add("religions", rels.str());

	JArr wonders;
	for (int c = 0; c < GC.getNumBuildingClassInfos(); ++c)
	{
		if (!isWorldWonderClass((BuildingClassTypes)c) || g.getBuildingClassCreatedCount((BuildingClassTypes)c) <= 0) continue;
		JObj e; e.s("wonder", GC.getBuildingClassInfo((BuildingClassTypes)c).getType());
		const BuildingTypes eB = (BuildingTypes)GC.getBuildingClassInfo((BuildingClassTypes)c).getDefaultBuildingIndex();
		for (int i = 0; i < MAX_CIV_PLAYERS && eB != NO_BUILDING; ++i)
		{
			CvPlayerAI& p = GET_PLAYER((PlayerTypes)i);
			if (!p.isAlive()) continue;
			int iL;
			for (CvCity* pc = p.firstCity(&iL); pc != NULL; pc = p.nextCity(&iL))
				if (pc->getNumRealBuilding(eB) > 0) { e.n("owner", (i == g_iSeat || kTeam.isHasMet(p.getTeam())) ? i : -1); if (pc->plot()->isRevealed(eTeam, false)) e.n("x", pc->getX_INLINE()).n("y", pc->getY_INLINE()); }
		}
		wonders.add(e.str());
	}
	root.add("wonders", wonders.str());

	JArr fu, fc;
	const CvMap& kMap = GC.getMapINLINE();
	for (int i = 0; i < kMap.numPlotsINLINE(); ++i)
	{
		CvPlot* pPlot = kMap.plotByIndexINLINE(i);
		if (pPlot->isCity() && pPlot->isRevealed(eTeam, false) && pPlot->getRevealedOwner(eTeam, false) != NO_PLAYER && pPlot->getRevealedOwner(eTeam, false) != g_iSeat)
		{
			CvCity* pc = pPlot->getPlotCity();
			JObj e; e.n("owner", pPlot->getRevealedOwner(eTeam, false)).s("name", CvString(pc->getName()).GetCString()).n("x", pPlot->getX_INLINE()).n("y", pPlot->getY_INLINE());
			if (pPlot->isVisible(eTeam, false)) e.n("size", pc->getPopulation()).n("defense", pc->getDefenseModifier(false)).n("defenseNoBuildings", pc->getDefenseModifier(true));
			fc.add(e.str());
		}
		if (!pPlot->isVisible(eTeam, false) || pPlot->getNumUnits() == 0) continue;
		CLLNode<IDInfo>* pNode = pPlot->headUnitNode();
		while (pNode != NULL)
		{
			CvUnit* pUnit = ::getUnit(pNode->m_data);
			pNode = pPlot->nextUnitNode(pNode);
			if (pUnit == NULL || pUnit->getTeam() == eTeam || pUnit->isInvisible(eTeam, false)) continue;
			JObj e; e.n("owner", pUnit->getOwnerINLINE()).s("type", tn(pUnit->getUnitType(), "unit")).n("x", pPlot->getX_INLINE()).n("y", pPlot->getY_INLINE());
			e.n("str", pUnit->baseCombatStr()).n("hp", 100 * (pUnit->maxHitPoints() - pUnit->getDamage()) / std::max(1, pUnit->maxHitPoints())).b("atWar", kTeam.isAtWar(pUnit->getTeam()));
			e.b("inOurLand", pPlot->getOwnerINLINE() == g_iSeat);
			// what the game shows a player about a unit it sees: its promotions and how long it has fortified (combat.py)
			e.n("id", pUnit->getID()).n("fortifyTurns", pUnit->getFortifyTurns()).n("damage", pUnit->getDamage());
			JArr pr; for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pUnit->isHasPromotion((PromotionTypes)p)) pr.s(tn(p, "promotion"));
			e.add("promotions", pr.str());
			fu.add(e.str());
		}
	}
	root.add("foreignUnits", fu.str()).add("foreignCities", fc.str());
	root.add("map", mapJson());
	root.add("routes", routesJson());
	root.add("military", militaryJson());
	root.s("events", g_lastEvents);

	const std::string sOut = root.str();
	const int n = std::min((int)sOut.size(), iSize - 1);
	memcpy(szBuf, sOut.c_str(), n);
	szBuf[n] = 0;
	return (int)sOut.size();
}

// ---------------------------------------------------------------------------------------------------------------
// HH_perturb (prediction P25, the economy levers H13): one-time changes to one player right after a save is loaded,
// to measure what each is worth. spec: items separated by ';':
//   gold=N                 N gold
//   tech=TECH_A,TECH_B     technologies, given at once (no research cost)
//   pop=N                  N citizens added to every city
//   settler=N, worker=N    that many Settlers or Workers at the capital (the AI founds and works them)
//   civics=CIVIC_A,CIVIC_B the civics switched to at once by revolution (anarchy and the revolution timer as usual)
// The text of what was done is written to szOut.
extern "C" __declspec(dllexport) int HH_perturb(int iPlayer, const char* szSpec, char* szOut, int iSize)
{
	std::ostringstream out;
	if (iPlayer < 0 || iPlayer >= MAX_CIV_PLAYERS || !GET_PLAYER((PlayerTypes)iPlayer).isAlive()) out << "no such player";
	else
	{
		CvPlayerAI& k = GET_PLAYER((PlayerTypes)iPlayer);
		std::string spec(szSpec != NULL ? szSpec : "");
		size_t i = 0;
		while (i < spec.size())
		{
			size_t j = spec.find(';', i);
			if (j == std::string::npos) j = spec.size();
			const std::string item = spec.substr(i, j - i);
			i = j + 1;
			const size_t e = item.find('=');
			if (e == std::string::npos) continue;
			const std::string key = item.substr(0, e), val = item.substr(e + 1);
			CvCity* pCapital = k.getCapitalCity();
			if (key == "gold") { k.changeGold(atoi(val.c_str())); out << "gold " << val << "; "; }
			else if (key == "tech")
			{
				size_t a = 0;
				while (a < val.size())
				{
					size_t b = val.find(',', a); if (b == std::string::npos) b = val.size();
					const std::string t = val.substr(a, b - a); a = b + 1;
					const int eT = GC.getInfoTypeForString(t.c_str(), true);
					if (eT < 0) { out << "unknown tech " << t << "; "; continue; }
					GET_TEAM(k.getTeam()).setHasTech((TechTypes)eT, true, (PlayerTypes)iPlayer, false, false);
					out << "tech " << t << "; ";
				}
			}
			else if (key == "pop")
			{
				int iCity, n = 0;
				for (CvCity* pCity = k.firstCity(&iCity); pCity != NULL; pCity = k.nextCity(&iCity)) { pCity->changePopulation(atoi(val.c_str())); ++n; }
				out << "pop " << val << " in " << n << " cities; ";
			}
			else if ((key == "settler" || key == "worker") && pCapital != NULL)
			{
				const int eU = GC.getInfoTypeForString(key == "settler" ? "UNIT_SETTLER" : "UNIT_WORKER", true);
				const int eAI = GC.getInfoTypeForString(key == "settler" ? "UNITAI_SETTLE" : "UNITAI_WORKER", true);
				for (int n = 0; n < atoi(val.c_str()); ++n) k.initUnit((UnitTypes)eU, pCapital->getX_INLINE(), pCapital->getY_INLINE(), (UnitAITypes)eAI);
				out << key << " x" << val << "; ";
			}
			else if (key == "civics")
			{
				std::vector<CivicTypes> a(GC.getNumCivicOptionInfos());
				for (int o = 0; o < GC.getNumCivicOptionInfos(); ++o) a[o] = k.getCivics((CivicOptionTypes)o);
				size_t p = 0;
				while (p < val.size())
				{
					size_t q = val.find(',', p); if (q == std::string::npos) q = val.size();
					const std::string c = val.substr(p, q - p); p = q + 1;
					const int eC = GC.getInfoTypeForString(c.c_str(), true);
					if (eC < 0) { out << "unknown civic " << c << "; "; continue; }
					a[GC.getCivicInfo((CivicTypes)eC).getCivicOptionType()] = (CivicTypes)eC;
				}
				if (k.canRevolution(&a[0])) { k.revolution(&a[0]); out << "revolution (" << k.getAnarchyTurns() << " anarchy turns); "; }
				else out << "revolution not possible now (anarchy " << k.isAnarchy() << ", timer " << k.getRevolutionTimer() << "); ";
			}
			else out << "unknown item " << item << "; ";
		}
	}
	const std::string r = out.str();
	const int n = std::min((int)r.size(), iSize - 1);
	memcpy(szOut, r.c_str(), n);
	szOut[n] = 0;
	return n;
}
