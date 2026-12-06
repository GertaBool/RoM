# Drafts for gated code

Changes the rule map's checks call for in code under `toolchain/harness/`, a gated path: a commit there needs a
registered prediction (`Serves: P..`). Nothing here is committed or registered. The ids H15 and P50 were the next free
ones when this was written; the register is append-only, so check them before registering.

State on 2026-12-06: sections 1 to 4 and 6 to 8 are applied to the working tree. The C++ compiles: build
/root/build/play-main23 holds sections 1 and 4, /root/build/play-main24 adds section 8 (an incremental build: only
HarnessPlay.cpp recompiled), rebuilt once more without the duplicate maintenance modifier. Test runs on copies, never
on the real games (section 9).

## 1. The experience a level needs (engine.cpp, HarnessRoM.cpp)

What the game does: `calculateExperience` (CvGameCoreUtils.cpp:3304-3315) asks the Python `getExperienceNeeded`
with the level and the owner, with no switch. The mod has no such function; BUG binds the base game's
(BugGameUtils.py:158-162), which gives level^2 + 1, then adds (that * the owner's level experience modifier + 99) / 100
(/root/src/sdk-mz/Assets/Python/CvGameUtils.py:402-415; the same in the game's Python the user supplied). Python 2
integer division rounds down, so with TRAIT_CHARISMATIC (-25) levels 2, 3 and 4 need 4, 8 and 13 experience, not 5,
10 and 17.

What the harness does: level^2 + 1, no modifier (engine.cpp:540-544).

What the check found: no saved state where the two rules give other levels (birth (a), 6 entries); our leader was
Charismatic only in g3b to g3e, games before the birth figures were exported. The draft makes the harness give the
game's numbers; for a non-Charismatic player it changes nothing (the modifier is 0). Tested since (section 9): with the
game's Python a Charismatic seat's axemen become ready at 4, 8, 13 and 20 experience at levels 2 to 5; with the draft
and without the game's Python the harness gives the same flags in all 17 units.

The rounding has to be written out: C++ division rounds toward zero, which would give 5, 9, 14 and 21 at levels 2 to 5
(the game: 4, 8, 13, 20).

```diff
--- a/toolchain/harness/HarnessRoM.cpp
+++ b/toolchain/harness/HarnessRoM.cpp
@@ -201,6 +201,20 @@
 	return -1;
 }
 
+// CvGameUtils.getExperienceNeeded (the base game's; BUG binds it, the mod has none): level^2 + 1, plus
+// (that * the owner's level experience modifier + 99) / 100 in Python 2 integer division, which rounds down.
+extern "C" __declspec(dllexport) int HH_pyExperienceNeeded(int iLevel, int ePlayer)
+{
+	int iNeeded = iLevel * iLevel + 1;
+	const int iModifier = (ePlayer >= 0 && ePlayer < MAX_PLAYERS) ? GET_PLAYER((PlayerTypes)ePlayer).getLevelExperienceModifier() : 0;
+	if (iModifier != 0)
+	{
+		const int iNum = iNeeded * iModifier + 99;
+		iNeeded += (iNum >= 0) ? iNum / 100 : -((-iNum + 99) / 100);
+	}
+	return iNeeded;
+}
+
 extern "C" __declspec(dllexport) int HH_pyUnitCostMod(int ePlayer, int eUnit)
 {
 	if (ePlayer < 0 || eUnit < 0) return -1;
```

```diff
--- a/toolchain/harness/engine.cpp
+++ b/toolchain/harness/engine.cpp
@@ -527,6 +527,7 @@
 	static const HHFnPtrInt pfnCannotConstruct = (HHFnPtrInt)harnessDllProc("HH_pyCannotConstruct");
 	static const HHFnIntInt pfnBuildingCostMod = (HHFnIntInt)harnessDllProc("HH_pyBuildingCostMod");
 	static const HHFnIntInt pfnUnitCostMod = (HHFnIntInt)harnessDllProc("HH_pyUnitCostMod");
+	static const HHFnIntInt pfnExperienceNeeded = (HHFnIntInt)harnessDllProc("HH_pyExperienceNeeded");
 	if (strcmp(fxn, "cannotConstruct") == 0) return pfnCannotConstruct ? pfnCannotConstruct(argGameObject(args, 0), argInt(args, 1)) : 0;
 	if (strcmp(fxn, "getBuildingCostMod") == 0) return pfnBuildingCostMod ? pfnBuildingCostMod(argInt(args, 0), argInt(args, 2)) : -1;
 	if (strcmp(fxn, "getUnitCostMod") == 0) return pfnUnitCostMod ? pfnUnitCostMod(argInt(args, 0), argInt(args, 1)) : -1;
@@ -539,8 +540,8 @@
 	for (size_t i = 0; i < sizeof(aszTrue) / sizeof(aszTrue[0]); ++i) if (strcmp(fxn, aszTrue[i]) == 0) return 1;
 	if (strcmp(fxn, "getExperienceNeeded") == 0)
 	{
-		const long iLevel = argInt(args, 0);   // BTS: level^2 + 1 (leader modifiers not applied)
-		return iLevel * iLevel + 1;
+		const long iLevel = argInt(args, 0);   // BTS: level^2 + 1, raised by the owner's level experience modifier
+		return pfnExperienceNeeded ? pfnExperienceNeeded(iLevel, argInt(args, 1)) : iLevel * iLevel + 1;
 	}
 	return 0;
 }
```

## 2. The Settler in the reach screen (reach.py)

UNIT_SETTLER is the only unit with iCost 0 (records: 26 units have -1, the rest above 0). `CvPlayer::getProductionNeeded`
scales iCost by instances, speed, start era and, for the AI, handicap, then adds the class's extra cost (CvPlayer.cpp:7476-7507).
The player sets that extra cost to `getNewCityProductionValue` for every class whose unit has bFound (CvPlayer.cpp:1501-1509):
UNIT_SETTLER (iCost 0) and UNIT_COLONIST, UNIT_PIONEER, UNIT_ROMAN_COLONIST (iCost 200, 250, 80). The Settler's need is
therefore the new city value alone; the cost check equals the game's with it (README.md, Checks). reach.py skipped every
unit with iCost 0 or less, so the screen never listed the Settler. iCost -1 means a unit cannot be built: `CvPlayer::canTrain`
refuses it unless told to ignore the cost (CvPlayer.cpp:6864-6866). The `cost` the screen then carries for the Settler is 0; a
reader of that field should take the city's production needed from the state.

```diff
--- a/toolchain/harness/reach.py
+++ b/toolchain/harness/reach.py
@@ -306,7 +306,8 @@
         reach_b = {b['type'] for b in B}
         out, hidden = [], 0
         for t, (kind, r) in self.R.recs.items():
-            if kind != 'UnitInfo' or (r.get('iCost') or 0) <= 0 or r.get('Domain') == 'DOMAIN_AIR': continue
+            # iCost -1: cannot be built; 0: the Settler, whose need is the new city's value (CvPlayer::getNewCityProductionValue)
+            if kind != 'UnitInfo' or (r.get('iCost') if r.get('iCost') is not None else -1) < 0 or r.get('Domain') == 'DOMAIN_AIR': continue
             if r.get('PrereqCorporation') not in (None, 'NONE') or r.get('PrereqReligion') not in (None, 'NONE') and r['PrereqReligion'] not in self.founded: continue
             cls = r.get('Class'); cr = self.R.rec(cls)
             if cls in self.repl_u and self.repl_u[cls] != t: continue
```

## 3. The fallback cost on unit lines (play_screens.py)

`unit_line` prints the production a city lists for the unit, or else `cost<iCost>`: the XML value, before the game
speed, start era and instance costs, and without the new city value that units with bFound add (section 2). The draft says
which it is. (In the working tree the bFound line also prints iCost when it is above 0, for the Colonist, Pioneer and Roman
Colonist; the diff below is the first version.)

```diff
--- a/toolchain/harness/play_screens.py
+++ b/toolchain/harness/play_screens.py
@@ -208,7 +208,10 @@
         r = self.R.rec(t)
         need = next((e['needed'] for c in self.S['cities'] for e in c.get('canTrain', []) if e['type'] == t), None)
         fs = int(r.get('iFirstStrikes') or 0) + int(r.get('iChanceFirstStrikes') or 0)
-        return f"{short(t)} str{r.get('iCombat')} mv{r.get('iMoves')}" + (f" fs{fs}" if fs else '') + (f" {need}h" if need is not None else f" cost{r.get('iCost')}")
+        if need is not None: cost = f" {need}h"
+        elif r.get('bFound'): cost = ' cost: the new city value (no city lists it now)'
+        else: cost = f" iCost{r.get('iCost')} (XML, before speed, era and instance costs)"
+        return f"{short(t)} str{r.get('iCombat')} mv{r.get('iMoves')}" + (f" fs{fs}" if fs else '') + cost
 
     # ------------------------------------------------------------------ screens
     def overview(self):
```

## 4. Export additions (HarnessPlay.cpp)

Each addition is a value a check needs and the state lacks (README.md, Checks), read with the DLL's own getter:

| added | getter | the check that needs it |
|---|---|---|
| game: worldSize, handicap, seatHandicap | GC.getMapINLINE().getWorldSize(), CvGame::getHandicapType, CvPlayer::getHandicapType | maintenance (only the scenario games carry them now) |
| city: defenseDamage | CvCity::getDefenseDamage | defense (no state carries the damage) |
| city: weLoveTheKingDay | CvCity::isWeLoveTheKingDay | maintenance (the one city whose zero is read by elimination now) |
| city: corporations | CvCity::isHasCorporation | build (taken as none now: 9 guildhall buildings) |
| city: holyCityOf | CvCity::isHolyCity | build, train (religion rules) |
| city: freeBuildings | CvCity::getNumFreeBuilding | build, birth |
| me: highestUnitLevel | CvPlayer::getHighestUnitLevel | build (iUnitLevelPrereq; section 8) |
| unit: promotionReady | CvUnit::isPromotionReady | promote (7731 empty lists cannot be told apart: not ready, or ready with no option) |
| attack: defender id and owner, appended as columns 8 and 9 | CvUnit::getID, getOwnerINLINE | combat (21 attacks fit more than one defender) |
| map row: build list null where the plot is not visible and its owner, improvement or route now differ from the row's (as last seen) | CvPlot::getOwnerINLINE, getImprovementType, getRouteType | plot builds (877 plots differ for this reason) |

The appended columns keep every reader by position working (battery.py, operations.py, combat.py read the first 7).
The screens read the build list with `p.get('builds') or []`, so null reads as no builds. check.py already reads both
(the defender id when present; a null build list is counted apart).

```diff
--- a/toolchain/harness/HarnessPlay.cpp
+++ b/toolchain/harness/HarnessPlay.cpp
@@ -1538,7 +1538,10 @@
 			e.add(jn(k.canFound(pPlot->getX_INLINE(), pPlot->getY_INLINE()) ? 1 : 0)).add(jn(pPlot->isCity() ? 1 : 0)).add(jn(pPlot->isVisible(eTeam, false) ? 1 : 0));
 			e.add(jn(pPlot->getArea()));
 			JArr bl;
-			if (!pPlot->isPeak() && !pPlot->isCity() && (eOwner == NO_PLAYER || eOwner == g_iSeat))
+			// the builds are computed from the plot as it is now; on a plot not visible whose owner or improvement changed
+			// since it was last seen they would not match this row's columns: null there (unknown to the seat)
+			const bool bAsSeen = pPlot->isVisible(eTeam, false) || (pPlot->getOwnerINLINE() == eOwner && pPlot->getImprovementType() == eImp && pPlot->getRouteType() == eRoute);
+			if (bAsSeen && !pPlot->isPeak() && !pPlot->isCity() && (eOwner == NO_PLAYER || eOwner == g_iSeat))
 			{
 				for (int b = 0; b < GC.getNumBuildInfos(); ++b)
 				{
@@ -1554,7 +1557,7 @@
 					bl.add(x.str());
 				}
 			}
-			e.add(bl.str());
+			e.add(bAsSeen ? bl.str() : std::string("null"));
 			// river crossings: bit d set when moving or attacking from this plot in direction d (DirectionTypes, N=0
 			// clockwise) crosses a river (CvPlot::isRiverCrossing; the river defence bonus in combat)
 			int iRC = 0;
@@ -1663,7 +1666,8 @@
 				if (!u->getGroup()->generatePath(u->plot(), q, MOVE_DIRECT_ATTACK, false, &t)) continue;
 				CvUnit* pDef = q->getBestDefender(NO_PLAYER, (PlayerTypes)g_iSeat, u, true);
 				JArr e; e.add(jn(u->getID())).add(jn(q->getX_INLINE())).add(jn(q->getY_INLINE())).add(jn(t)).add(jn(pDef != NULL ? getCombatOdds(u, pDef) : 1000))
-				 .s(pDef != NULL ? tn(pDef->getUnitType(), "unit") : std::string("NONE")).add(jn(pDef != NULL ? pDef->baseCombatStr() : 0));
+				 .s(pDef != NULL ? tn(pDef->getUnitType(), "unit") : std::string("NONE")).add(jn(pDef != NULL ? pDef->baseCombatStr() : 0))
+				 .add(jn(pDef != NULL ? pDef->getID() : -1)).add(jn(pDef != NULL ? pDef->getOwnerINLINE() : -1));
 				at.add(e.str());
 			}
 		}
@@ -1776,6 +1780,13 @@
 			o.n("militaryUnits", iMil);
 		}
 		o.b("disorder", pCity->isDisorder()).n("occupation", pCity->getOccupationTimer());
+		o.n("defenseDamage", pCity->getDefenseDamage()).b("weLoveTheKingDay", pCity->isWeLoveTheKingDay());
+		JArr corp; for (int c = 0; c < GC.getNumCorporationInfos(); ++c) if (pCity->isHasCorporation((CorporationTypes)c)) corp.s(GC.getCorporationInfo((CorporationTypes)c).getType());
+		o.add("corporations", corp.str());
+		JArr holy; for (int r = 0; r < GC.getNumReligionInfos(); ++r) if (pCity->isHolyCity((ReligionTypes)r)) holy.s(GC.getReligionInfo((ReligionTypes)r).getType());
+		o.add("holyCityOf", holy.str());
+		JArr fb; for (int b = 0; b < GC.getNumBuildingInfos(); ++b) if (pCity->getNumFreeBuilding((BuildingTypes)b) > 0) fb.s(tn(b, "building"));
+		o.add("freeBuildings", fb.str());
 		JArr rel; for (int r = 0; r < GC.getNumReligionInfos(); ++r) if (pCity->isHasReligion((ReligionTypes)r)) rel.s(GC.getReligionInfo((ReligionTypes)r).getType());
 		o.add("religions", rel.str());
 		JArr bld; for (int b = 0; b < GC.getNumBuildingInfos(); ++b) if (pCity->getNumRealBuilding((BuildingTypes)b) > 0) bld.s(tn(b, "building"));
@@ -1904,7 +1915,7 @@
 		o.n("hp", 100 * (pUnit->maxHitPoints() - pUnit->getDamage()) / std::max(1, pUnit->maxHitPoints()));
 		o.n("moves", pUnit->movesLeft() / GC.getMOVE_DENOMINATOR()).n("maxMoves", pUnit->maxMoves() / GC.getMOVE_DENOMINATOR());
 		o.n("str", pUnit->baseCombatStr()).n("xp", pUnit->getExperience()).n("level", pUnit->getLevel()).b("canMove", pUnit->canMove());
-		o.n("fortifyTurns", pUnit->getFortifyTurns()).n("damage", pUnit->getDamage());
+		o.n("fortifyTurns", pUnit->getFortifyTurns()).n("damage", pUnit->getDamage()).b("promotionReady", pUnit->isPromotionReady());
 		JArr pr; for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pUnit->isHasPromotion((PromotionTypes)p)) pr.s(tn(p, "promotion"));
 		o.add("promotions", pr.str());
 		JArr po; if (pUnit->isPromotionReady()) for (int p = 0; p < GC.getNumPromotionInfos(); ++p) if (pUnit->canPromote((PromotionTypes)p, -1)) po.s(tn(p, "promotion"));
@@ -2119,6 +2130,8 @@
 	game.add("options", opts.str());
 	JArr vic; for (int i = 0; i < GC.getNumVictoryInfos(); ++i) if (g.isVictoryValid((VictoryTypes)i)) vic.s(GC.getVictoryInfo((VictoryTypes)i).getType());
 	game.add("victories", vic.str());
+	game.s("worldSize", GC.getWorldInfo(GC.getMapINLINE().getWorldSize()).getType()).s("handicap", GC.getHandicapInfo(g.getHandicapType()).getType());
+	game.s("seatHandicap", GC.getHandicapInfo(k.getHandicapType()).getType());
 	root.add("game", game.str());
 
 	JObj me;
```

## 6. Resuming a game across this export change (resume.py)

`resume.py` checks that the state after the replay equals the game's last state. With the export of section 4 a plot
not visible whose owner, improvement or route changed since it was last seen gets a null build list where the older
build wrote the list of the plot as it is now. At g10's turn 304 (copy /root/play/t10) that was 548 plots: 479 with
`[]`, 69 with builds; no other value differed. The draft compares the rest of such a row and nothing else
(resume.py, after `common`). With it the copy resumed: "0 order file(s) replayed, the state equals the game's last".

## 7. The game's need on reach's unit lines (reach.py)

reach printed `cost <iCost>` for every unit, the XML value (0 for the Settler). The units now also carry `needed`, the
production the cheapest of our cities lists for the unit (canTrain), and the line prints that; else, for a unit with
bFound, its iCost when above 0 plus "the new city value (no city lists it now)"; else the XML value, named as such. `cost` keeps the XML value
(army.py scales it).

## 8. The highest unit level (HarnessPlay.cpp)

`me.highestUnitLevel` = CvPlayer::getHighestUnitLevel. CvPlayer::canConstruct refuses a building whose iLevelPrereq
(m_iUnitLevelPrereq, CvInfos.cpp:11309) exceeds it (CvPlayer.cpp:7260); CvUnit::setLevel raises it (CvUnit.cpp:11392),
so the levels of the units alive bound it only from below. BUILDING_WEST_POINT and BUILDING_HEROIC_EPIC (iLevelPrereq
6) were left open by that in 95 city states of the play-main23 later-era runs, where the game refuses both.

```diff
-	me.n("anarchyTurns", k.getAnarchyTurns()).n("revolutionTimer", k.getRevolutionTimer()).b("goldenAge", k.isGoldenAge());
+	me.n("anarchyTurns", k.getAnarchyTurns()).n("revolutionTimer", k.getRevolutionTimer()).b("goldenAge", k.isGoldenAge()).n("highestUnitLevel", k.getHighestUnitLevel());   // raised by CvUnit::setLevel; CvPlayer::canConstruct tests it against iUnitLevelPrereq
```

## 9. Test runs

All on copies or new game folders under /root/play; the real games (g10, g11 and the others) are untouched. The
games, scenarios and figures are in README.md (Test runs, Checks).

| run | build | seat, turns | states |
|---|---|---|---|
| t10: g10's turn-304 snapshot resumed (section 6), then `end` each turn | play-main23 | 0, 304 to 330 | 27 |
| t10b, t10c: g10's turn-304 and turn-303 snapshots resumed | play-main24 | 0, 304; 303 | 1 each |
| emed, eren, eind: greco-huge at start era Medieval, Renaissance, Industrial | play-main24 | 1, 2, 1; 0 to 50 | 50, 52, 52 |
| t10d: g10's turn-300 snapshot resumed, play.prev5's orders replayed to turn 302 | play-main24 (rebuilt) | 0, 300 to 302 | 7 |
| ecmb, echr, echrn, eera: constructed scenarios (combat, Charismatic with and without Python, era rules) | play-main24 (rebuilt) | 0, 0 to 1 | 2 each |

What the runs showed about these drafts:

- Section 4: every addition is present in all 183 states (the city fields in the 180 with a city; `highestUnitLevel`
  in the 156 of play-main24), and `check.py` equals the game with each: defence with the
  damage (383 city states, damage 0 in all), the day (one city state, Paros, t10 turn 330), world size and handicap
  (180 states, all equal to the scenario's), corporations (decides PrereqCorporation in 3447 city states), holy city
  (302), promotionReady (2405 unit states), the named defender (481 attacks, and 14 of g10's 21 ambiguous attacks
  through the copies), the null build list (2468 plots; no non-null plot differs in the 14 states with the map).
- The first draft wrote the maintenance modifier twice (`maintModifier`, already exported, and `maintenanceModifier`,
  the same getter; equal in all 383 city states). play-main24 was rebuilt without the second after the runs (smoke test /root/play-smoke/esmk, 5 states: the field
  absent, `highestUnitLevel` present); the table above no longer lists it. The 183 run states still carry it.
- Section 8 was added after the first later-era runs: without it BUILDING_WEST_POINT and BUILDING_HEROIC_EPIC were
  *open* in 95 city states where the game refuses both; with it iUnitLevelPrereq decides 151 city states, all equal.
- Section 6 let g10's snapshots resume across the export change (548 plots at turn 304 differ only in the build list).
- Section 1 (experience): the later-era Charismatic seat's 581 unit states were all at level 1 with 0 or 3 experience,
  where the modifier changes nothing. The Charismatic test (echr, echrn: Brennus, 17 axemen at levels 1 to 5 placed
  around the thresholds, one turn ended) settles it: the game with its Python and the harness with the draft and no
  Python make the same 12 units ready (at 2, 4, 8, 13 and 20 experience for levels 1 to 5).
- Section 4 in the constructed states: the named defender in 324 attacks of the combat test (157 against the
  barbarian player) and 92 per state in t10d, all equal; the day flag for Eretria in t10d at turn 302 (a reading
  before); colony maintenance and corporations in the era test, all equal.
- Sections 2, 3 and 7 were not exercised by a test (no screen was read in the runs); they change printed text only.

Found while running: a Medieval start with only a scout and a settler per player crashes the mod's AI
(CvPlayerAI::AI_unitValue divides by zero, CvPlayerAI.cpp:12048), and a map without water crashes it at the end of the
first turn (CvCityAI::AI_chooseProduction passes the null of findBiggestArea(true) on, CvCityAI.cpp:986; README.md,
Found while building it). The scenarios were given the era's starting defence units and workers, and the test maps
water; the DLL was not changed for either.

## 10. A drafted hypothesis and prediction, in the register's format

For the human to judge: whether the line and variable are the right ones, and whether the experience change (it
changes what a Charismatic player's units need) belongs in the same prediction as the exports.

```json
{
 "id": "H15",
 "type": "hypothesis",
 "line": "harness-play",
 "text": "The play state and screens show the seat values the game does not hold, found by the rule map's checks (rulemap/README.md): the reach screen never lists the Settler (reach.py skips iCost 0, the Settler's, whose need is the new city's value); the map export gives a not-visible plot's columns as last seen but its build list from the plot now (877 plots in 5 states differ); an attack does not name its defender, so 21 of 276 attacks fit more than one; the export lacks the world size, handicap, defence damage, We Love the King Day, corporations, holy city, free buildings, the highest unit level and the promotion-ready flag that the game's rules read; and the harness answers getExperienceNeeded without the owner's level experience modifier that the base game's Python applies (TRAIT_CHARISMATIC -25). Exports and answers that match the game remove these false readings without changing what the game does, except for Charismatic players, whose levels then cost what they cost in the game."
}
```

```json
{
 "id": "P50",
 "type": "prediction",
 "line": "harness-play",
 "hypotheses": [
  "H15"
 ],
 "variable": "completed",
 "evidence": "runs",
 "change": "Exports and answers that match the game (rulemap/DRAFTS.md): HarnessPlay.cpp exports the game's world size and handicaps, per city the defence damage, We Love the King Day, corporations, holy city and free buildings, the player's highest unit level, per unit the promotion-ready flag, per attack the defender's id and owner, and null for the build list of a plot not visible whose owner, improvement or route changed since it was last seen; HarnessRoM.cpp HH_pyExperienceNeeded and engine.cpp answer getExperienceNeeded as the base game's CvGameUtils.py does (level^2 + 1, plus (that * the owner's level experience modifier + 99) / 100 rounded down); reach.py lists units of iCost 0 (the Settler) and prints the production a city lists for each unit; resume.py accepts the null build lists of a state written before the change; play_screens.py names what its fallback cost is. Arm a: a play build with this commit's harness files; arm b: the current play build; both GitLab main ede81881b7de with its own XML, the Mediterranean Standard scenario from turn 0, all seats AI, Noble, Marathon, 150 turns, seeds from ledger.py seeds.",
 "claim": {
  "direction": "a>=b",
  "alpha": 0.05,
  "min_effect": 0.6,
  "min_n": 10,
  "seat": 0
 },
 "paths": [
  "toolchain/harness/"
 ]
}
```
