# How the computer opponent perceives threats and fights: a review for blindness and miscalculation

Written by hand at GitLab `main` `ede81881b7de`, from the code map (`codemap/map`, `tool/query.py`) and the
source. "Blind" here means the AI decides on less than it could know, or on a wrong picture of it;
"miscalculation" means arithmetic, units or caching that do not match what the game does.

Sections 1 to 3 describe. Section 4 holds the readings. Section 5 lists what stays open. Section 6 is a
second pass: new holes, one finding of the first pass withdrawn, and what was checked and is sound.

## 1. Method

1. **The perception layer, from the map.** Every function of the AI classes and of `CvPlot`, `CvUnit`,
   `CvSelectionGroup`, `CvCity`, `CvTeam`, `CvPlayer` and `CvArea` whose name concerns danger, threat,
   strength, odds, power, visibility, defence or forecast (136 functions), ranked by their callers. The
   most consumed carry the AI's view of threats and fights:

   | Function | Callers | Where |
   |---|---|---|
   | `CvPlayerAI::AI_getEnemyPlotStrength` | 30 | `CvPlayerAI.cpp:23489` |
   | `CvPlayerAI::AI_getAnyPlotDanger` | 24 | `CvPlayerAI.cpp:3748` |
   | `CvTeamAI::AI_getOurPlotStrength`, `CvPlayerAI::AI_getOurPlotStrength` | 22, 14 | `CvTeamAI.cpp:236`, `CvPlayerAI.cpp:23425` |
   | `CvCityAI::AI_isDanger` | 18 | `CvCityAI.cpp:6824` |
   | `CvPlayerAI::AI_getPlotDanger` | 10 | `CvPlayerAI.cpp:3880` |
   | `CvCityAI::AI_cityThreat` | 7 | `CvCityAI.cpp:13547` |
   | `CvSelectionGroupAI::AI_attackOdds`, `CvUnitAI::AI_attackOdds` | 7, 3 | `CvSelectionGroupAI.cpp:380`, `CvUnitAI.cpp:928` |
   | `CvSelectionGroupAI::AI_compareStacks`, `CvPlot::AI_sumStrength` | 5, 4 | `CvSelectionGroupAI.cpp:569`, `CvPlot.cpp:2805` |
   | `AI_assaultForecast` (through `AI_cityAssaultForecast`) | 1 (2) | `CvSelectionGroupAI.cpp:1234` |

2. **Each read in full,** and set against what it estimates: the movement rules (`CvPlot::movementCost`
   and the route records in `CIV4RouteInfos.xml`), combat resolution (`CvUnit::resolveCombat`), the
   game options and defines in force, and the callers (from the map, `query.py callers`).
3. **Upstream or RoM.** Each flaw found was looked up in the BBAI-based BTS SDK at
   `beyond-the-sword-sdk-develop` (`/root/src/sdk-gl`) to tell inherited code from RoM's own, and in the
   history of the RoM repository (`git log -S`).
4. **No instrumented build.** CLAUDE.md rule 1 forbids rebuilding the DLL for an analysis, so the effects
   below are shown from the code paths, not measured; section 5 says how they would be.

## 2. Findings

### 2.1 Blindness

| ID | Where | Fact |
|---|---|---|
| B1 | `AI_getAnyPlotDanger`, `AI_getPlotDanger`, `AI_getEnemyPlotStrength` | Each skips every plot whose area differs from the target's (`pLoopPlot->area() == pPlot->area()`). For a land plot, every unit at sea is skipped, transports with troops aboard included. A loaded land unit can attack a coastal plot from its ship: combat gives it the amphibious penalty unless it has the Amphibious promotion (`CvUnit.cpp:9405–9409`). |
| B2 | `AI_cityThreat` (`CvCityAI.cpp:13547`) | The sea threat to a coastal city is a flat number by era: `max(0, 10 * era / 3 - 6)`, with the source's comment "there are better ways to do this". No ship or transport is counted. `AI_getWaterDanger`, the one function that looks at units at sea, is called only by `AI_chooseProduction` (whether to build sea workers), `AI_attackSeaMove` and `AI_assaultSeaMove`. |
| B3 | `AI_getAnyPlotDanger`, `AI_getPlotDanger`, `AI_getEnemyPlotStrength` with `bTestMoves` (the default of the first two) | An enemy unit counts as able to reach the plot when `baseMoves() + (1 if it stands on a valid route)` is at least its step distance, within a window of `DANGER_RANGE` (4, `CvDefines.h:147`) or the range given. Route costs in RoM (`CIV4RouteInfos.xml`, `MOVE_DENOMINATOR` 120): track 120 (one plot per move), road 60 (two; 40 after Motorized Transportation), paved road 40 (three), Roman and modern roads 30 (four; modern road down to 20), railroad, electric railroad, gravtube and jumplane 30, 30, 20 and 15 with flat costs 12, 10, 6 and 3. A plot on a route costs `min(movement cost, flat cost × baseMoves)` (`CvPlot::movementCost`, `CvPlot.cpp:3008–3019`; "flat" is the route's flat movement cost, not the terrain), so a unit of `m` moves covers `max(120 / flat cost, 120 m / movement cost)` plots a turn: on railroad `max(10, 4m)`, electric railroad `max(12, 4m)`, gravtube `max(20, 6m)`, jumplane `max(40, 8m)`; on the roads, whose two costs are equal, a fixed number per move. So a two-move unit on paved road reaches six plots and is counted for three; a one-move unit on railroad reaches ten and is counted for two; any unit beyond four plots is never seen, however fast its route. |
| B4 | `CvPlayerAI::AI_getOurPlotStrength` (`CvPlayerAI.cpp:23425`) with `bTestMoves` | The AI's own units count only when `baseMoves()` covers the distance: no route term at all, where the enemy's get one. The same function is the AI's own side of `AI_isDanger`'s staged test, `AI_neededDefenders` and the defence checks. |
| B5 | `AI_compareStacks` and `CvPlot::AI_sumStrength` | Defenders are summed as `currEffectiveStr(plot, NULL)`: the plot's defence counts, the attacker-specific modifiers (unit-class bonuses such as a spearman's against mounted units) do not. The exact odds the AI attacks on (`getCombatOdds`) include them. Planning and attacking use different pictures of the same defenders. |

### 2.2 Miscalculation

| ID | Where | Fact |
|---|---|---|
| M1 | The no-danger cache of `AI_getAnyPlotDanger` (`CvPlayerAI.cpp:3858–3871`) | During the active player's turn, a call that finds no danger marks the plot safe (`setIsActivePlayerNoDangerCache(true)`) whatever range and movement test it used; the guard `if( bTestMoves )` is commented out. The movement test does not matter here: without it every unit in range counts, a superset, so "no danger" without it implies "no danger" with it (the source's own comment says so, `CvPlayerAI.cpp:3858`). The range does: a call with a smaller range marks the plot safe for every later range up to 4. Every later call with the movement test and a range up to 4, from `AI_getAnyPlotDanger` or `AI_getPlotDanger`, then returns "no danger" at once (`CvPlayerAI.cpp:3756–3759`, `3902–3906`). The cache is cleared only when a player's turn starts (`CvMap::invalidateIsActivePlayerNoDangerCache`, called from `CvPlayer::setTurnActive`, `CvPlayer.cpp:12152`, `12467`). Calls with ranges below 4 are common: 12 calls of `AI_getPlotDanger` and 9 of `AI_getAnyPlotDanger` at range 2, others at 1 and 3, `AI_isDanger` at 2 without the movement test. A concrete case: `CvUnitAI::AI_attackMove` (`CvUnitAI.cpp:2166`) calls `AI_reinforceOperation`, which, for a lone AI unit that is not cargo, has at most 20 damage and is neither in an operation's group nor an operation's general (lines 2147–2149), tests danger at range 2 on the unit's plot (line 2150); if none, the plot is marked safe, and `AI_attackMove`'s own test at range 3 three lines later (line 2175) returns "safe" from the cache, even with an enemy three plots away. Every unit that tests that plot for the rest of the turn, the pathfinder's safe-path tests included (`pathDestValid`, `pathValidFrom` are callers), gets the same answer up to range 4. |
| M2 | `AI_cityThreat` under the Crush strategy | **Withdrawn.** The `iValue /= 2` read in the first version sits in a commented-out block of the original code (`CvCityAI.cpp:13625–13627`); the live code halves only the player's own term (`iTempValue /= 2`, line 13632). The first version filtered out comment lines but not the inside of `/* … */` blocks. Every claim in this review has since been checked against the source with comments removed (`codemap/tool/state.py`'s `strip`). |
| M3 | `CvPlayerAI::AI_corporationValue` (review of passes 2 to 8, R3) | Gross value in hundredths per resource times three against maintenance in hundredths of gold: gold paid weighs about a hundred times less than gold produced. |

### 2.3 Not blind: the AI sees more than a human

| ID | Where | Fact |
|---|---|---|
| S1 | `AI_getEnemyPlotStrength`, `AI_getAnyPlotDanger`, `AI_getPlotDanger`, `CvTeam::countEnemyPowerByArea`, `CvTeam::getPower` | None tests whether the plot is visible to the AI's team. Enemy units in the fog count; only units of an invisible type the team cannot see are skipped (`isInvisible`). Area AI type, war planning and danger rest on the true positions and power of every unit. |

### 2.4 Checked and found consistent

| Where | What was checked |
|---|---|
| `getCombatOdds` (`CvGameCoreUtils.cpp:724`) against `CvUnit::resolveCombat` (`CvUnit.cpp:1267`) | The same strengths (`currCombatStr` of the attacker with no plot, of the defender on its plot against the attacker), the same damage formula, first strikes with chances and immunity, and the attacker's combat limit. Lead From Behind is on with exact odds (`LFB_ENABLE` 1, `LFB_USECOMBATODDS` 1), so `AI_attackOdds` returns `getCombatOdds` plus the player's stored `AI_getAttackOddsChange`. What the AI computes before an attack is what the roll uses. |
| `maxCombatStr` with the attacker passed as itself | `AI_compareStacks` sums its own units with `currEffectiveStr(target plot, self)`; `maxCombatStr` treats `pAttacker == this` as attacking an unknown defender on that plot and applies the attack modifiers there. Deliberate (BBAI). |
| `AI_assaultForecast` | A state-by-state forecast of a city assault: siege units first by collateral, then the best odds; collateral damage, combat limits and the capture rule are modelled. Its approximation is the defender order (strength times health in place of the game's best-defender choice). |
| The combat options in force | RoM's Python sets the DCM defines from its options at game start (`Contrib/RevDCM.py`, `optionUpdate`): ranged bombard, naval bombard and battle effects are on in the game (`Config/RevDCM.xml` defaults), although the XML defines say 0. Harness games with Python inert ran with them off; with `HARNESS_PYTHON=1` they run as in the game. |

### 2.5 Origin

| Finding | In the original BTS SDK (`bts-sdk`) | In the BBAI-based SDK (`sdk-gl`) | In RoM's repository |
|---|---|---|---|
| M1 (cache with the guard commented out) | no such cache (`AI_getAnyPlotDanger` is BBAI's) | the same code, the same commented-out guard | since the source was added (`65363bd`) |
| B1, B3, B4 (area filter, route term) | the same rules (`AI_getPlotDanger`, `AI_getOurPlotStrength`) | the same rules | the same rules; RoM's faster routes widen B3 |
| B2 (flat coastal threat) | the same line and comment (`CvCityAI.cpp:9127`) | the same | the same |
| M3 | — | — | passes 3 to 7 |

Checked for this table by reading the three functions in each SDK with comments removed (audit of the guides,
`codemap/guides/audit-of-the-reviews.md`).

## 3. What each finding reaches

From the map's callers:

- B1, B3 and M1 act through `AI_getAnyPlotDanger` (24 callers: `AI_isDanger`, 18 unit moves, the
  pathfinder's `pathDestValid` and `pathValidFrom`, `CvSelectionGroup::doTurn` and `autoMission`,
  `AI_doTurnUnitsPost`'s upgrades) and `AI_getPlotDanger` (10: `AI_guardCity`, `AI_chokeDefend`,
  `AI_settleMove`, `AI_foundRange`, `AI_retreatToCity`, `AI_generalMove`, `AI_cityThreat`, and three
  outside the AI).
- B1 and B3 also act through `AI_getEnemyPlotStrength` (30 callers: `AI_doPanic`, `AI_chooseProduction`,
  `AI_doDraft`, `AI_pickTargetCity`, `AI_leaveAttack`, `AI_attackMove`, `AI_attackCityMove`, every naval
  and air move, the surrender test).
- Through `AI_isDanger` (review of passes 2 to 8, section 7.3) they reach city production, governors,
  drafting, hurrying, garrisons and invasion transports.

## 4. Readings

**1. The AI does not see an army coming by sea until it lands.**
- *Facts:* B1, B2. No danger, strength or threat measure a land city uses counts units at sea.
- *Would contradict it:* a city defence decision that reads `AI_getWaterDanger` or counts enemy cargo;
  none of the map's callers of those functions is one.

**2. The AI's sense of reach falls further behind as roads improve, and it is blind to railroads.**
- *Facts:* B3 against the route records. The error grows from paved roads on and is worst with railroads,
  when the search window of four plots is the limit, not the unit's reach.
- *Would contradict it:* the route term being applied elsewhere before these functions are called; it is
  not in any of them.

**3. Within a turn, the AI can call a plot safe that is not, after testing it at a short range.**
- *Facts:* M1, with the concrete sequence in `AI_attackMove`.
- *Would contradict it:* every call before a long-range test on the same plot being itself long-range,
  or finding danger; the counts of calls at ranges 1 to 3 say otherwise.

**4. Where the AI is not blind, it is omniscient.**
- *Facts:* S1. Its threat picture rests on units a human in its place could not see.

## 5. Open

- **How often each flaw changes a decision in play.** Measuring it needs the danger functions run twice
  (with and without the cache, with and without the route term) inside the game, which means an
  instrumented DLL; CLAUDE.md rule 1 forbids that for an analysis. As a change, each would need a
  registered prediction on an outcome first.
- **Amphibious losses.** Whether the AI loses coastal cities to landings more than to land attacks can be
  read from the harness telemetry's assaults (`as` records) once the attacking stacks' origin is
  recorded; the telemetry does not say today whether a stack attacked from a ship.
- **No fix was made.** The candidates: keep the no-danger cache to full-range tests (or key it by range);
  use the route's real movement cost for reach; count enemy cargo next to coastal cities.

## 6. Second pass

A second reading, led by the map's state view: every cached member of the game and AI classes
(`map/state.tsv`), who writes it and who clears it, and every function that clears one (`query.py
callers`). Each claim below was checked against the source with comments removed.

### 6.1 New holes

| ID | Where | Fact |
|---|---|---|
| M4 | The no-danger cache and war declared during the turn | The cache (M1) is cleared only when a player's turn starts or ends (`CvMap::invalidateIsActivePlayerNoDangerCache`, called from `CvPlayer::setTurnActive` at line 12467 and `setTurnActiveForPbem`). `CvTeam::declareWar` and `makePeace` clear the team border cache (`CvMap::invalidateIsTeamBorderCache`) but not this one. War is declared during the AI's own turn by its unit moves: `CvSelectionGroup::groupDeclareWar`, called from `groupPathTo`, `groupAttack`, `groupAmphibMove`, `groupStackAttack`, `CvUnit::bombard`, `CvUnit::airBomb` and `CvUnitAI::AI_blockade`; `declareWar` also brings in defensive pacts and vassals. Plots tested earlier in the turn, while the other side was not yet an enemy, stay "safe" for every later test with the movement test and a range up to 4, for the rest of the turn, next to the new enemy's army. |
| M5 | The no-danger cache and visibility | A unit of an invisible type the team cannot see is skipped by the danger test (`isInvisible`). When one of the team's own units comes to see it later in the turn, the plot keeps the "safe" answer computed before: nothing clears the cache on a change of visibility. |
| M6 | `CvCityAI::AI_calculateCulturePressure` (`CvCityAI.cpp:12560`) | For a plot with foreign culture, `iTempValue` is the foreign share (`100 - own share`, between 25 and 100 here) times 4 over the 21 city plots (at most 19), plus the plot resource's `AI_bonusVal` times 4 when the owner has none to trade, times 2 otherwise. When it is over 80 on a plot the city's owner holds ("captured territory"), it is tapered as `iTempValue *= (100 - iTempValue); iTempValue /= 100` (line 12620): a taper for a 0–100 scale. Over 100, the result is negative and grows with the square; the next lines halve it because the plot is the owner's (`iTempValue /= 2`): a plot worth 150 contributes −37, one worth 200 contributes −100. The sum passes 100 whenever the resource is worth more than about 21 to an owner without it. So the plots most worth holding, the owner's resource plots under foreign culture, lower the pressure. Original BTS code (`bts-sdk`, `CvCityAI.cpp:8267`). |
| M7 | The same function, for a great work (`bGreatWork`) | On a plot of a Friendly player, the code runs `iValue /= 10` (line 12635): it divides the running total of every plot counted before, not this plot's term. The result depends on the order of the plots. Original BTS code (`bts-sdk`, `CvCityAI.cpp:8282`). `bGreatWork` is passed by `CvUnitAI::AI_greatWork` (`CvUnitAI.cpp:14248`), which picks the city a great artist culture-bombs. |
| M8 | `CvPlayerAI::AI_getWaterDanger` (`CvPlayerAI.cpp:4093`) | The `bTestMoves` argument is never read, and `pWaterArea` is computed and not used: every armed enemy unit on adjacent water within the range counts, whatever its moves. Its three callers are those in B2. |

What M6 and M7 reach: `AI_calculateCulturePressure` has five callers. `AI_updateLocalGovernor` (the
Curator is eligible from a pressure of 30, the Castellan from 70), `AI_chooseProduction` and
`AI_buildGovernorChooseProduction` (culture buildings), `AI_greatWork`, and the plot help text.

### 6.2 Checked and not holes

| Where | What was checked |
|---|---|
| The team border cache | Set by `AI_getAnyPlotDanger` when an enemy plot is within one plot (two on a route). Cleared on war and peace for the team, on every plot each game turn (`CvGame::doTurn`, line 7075), and within four plots of any plot that changes owner (`CvPlot::setOwner`, lines 5247–5257). Sound. |
| `CvSelectionGroup::getBombardTurns` | It converts with `getTotalDefense(false)` even for groups that ignore building defence, but so does the bombard itself (`CvCity::changeDefenseModifier`): the estimate matches the mechanics. |
| `AI_getReachablePower`, `AI_getReachableDefence` | Own and vassal power in the land areas holding the target's cities, against own, master and pact power where our cities are. Units at sea count on neither side. Consistent. |
| `AI_playerCloseness` | Its per-turn cache is keyed by the distance asked. Overseas cities count at half distance: a weighting, original BTS. |
| `AI_isDefended` | Counts only group heads (`PUF_canDefendGroupHead`), so grouped defenders count once. Original BTS, and it keeps stacks passing through from counting as a garrison: a judgement, not a hole. |
| The Open Borders cancellation (passes) | Visible armed land units of the partner within two plots, by raw strength, against the city plot's own strength with defence. Consistent. |
| `AI_finalOddsThreshold` | The adjustments that appear twice in a plain listing are the original BTS block, commented out, and BBAI's; only BBAI's runs. |
