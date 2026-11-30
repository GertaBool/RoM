# Audit of the reviews: what the code shows, what was measured, what was read into it

This audit covers every claim in three code reviews and in the passes study:
- `passes-2-8-review.md`
- `ai-perception-review.md`
- `core-engines-review.md`
- `research/ai-warfare/study/passes-2-8.md`

## How each claim was checked

Each claim was turned into a question about the call graph or about live code, and the question was put to
the code map:
- **Which functions call X, and on which lines:** `tool/claims.py sites`, built on `map/calls.tsv`.
- **Does X reach Y:** `claims.py reach`, or `query.py path`.
- **Which members does X write:** `query.py state`.
- **What do X's lines say once comments are removed:** `claims.py body`. It reads each function's span from
  `map/functions.tsv` and removes comments with `state.py`'s `strip`.

Two further sources were used:
- **The original BTS SDK (`/root/src/bts-sdk`) and the BBAI SDK (`/root/src/sdk-gl`)**, for claims about where
  code comes from.
- **The harness telemetry** of the P18 runs and the switch variants, for claims about play.

Nothing was taken from the reviews' own text or from memory.

The audit puts each claim into one of five classes:

| Class | Meaning |
|---|---|
| **Code** | The live code says what the claim says. |
| **Code, corrected** | The code says something narrower or different; the claim has been rewritten in its document, with a note. |
| **Measured** | A harness count says it. The numbers are in the study's tables, and only there. |
| **Reading** | An inference from the facts. It is stated with what would contradict it. |
| **Withdrawn** | No code or measurement supports it. It has been removed or marked in its document. |

## 1. `passes-2-8-review.md`

| Claim | Class | What the check found |
|---|---|---|
| R1 (shipped DLL predates passes 3–8) | Code | `git log` of the DLL, its strings, and the founding Python. |
| R2 (44 of 81 upgrade pairs) | Code | |
| R3 (corporation value units) | Code | |
| Synchronised random numbers: "no desync" | Reading | No multiplayer game was run. Marked as a reading. |
| AG1 (anti-hegemon branch) | Code, corrected | The branch (`CvTeamAI.cpp:5488`) sits inside `if (bMakeWarChecks)` (5234). `bMakeWarChecks` needs: <br>• the better-units test (5222); <br>• finances (5224); <br>• a roll under `iAIDeclareWarProb` (5227). <br>That roll is 25/50/75 at Settler/Chieftain/Warlord and 100 from Noble up. The first version said there was no random gate and that only Friendly blocked it. The candidate tests at 5515–5546 are now listed. |
| AG2 (hegemon test counts the team itself; coalition counts every Cautious team) | Code | `iAliveMetTeams = 1` and `iTotalMetPower = getPower(true)` before the loop (5493–5495). Allies need to be Cautious or worse toward the target and not at war with the team (5539–5540). |
| AG3 (prepared limited plan dropped after `20 × modifier / 100`) | Code | Line 4847. |
| AG4 (war plan: agenda terms; −12 safe percent) | Code | Lines 4232–4234 of `AI_isFinancialTrouble`. |
| AG5, first half (culture and espionage counted as income) | Code | Lines 4205–4210. |
| AG5, "all 40 call sites use it the same way" | Code, corrected | The map counts 40 call sites in 32 functions, plus the Python binding. <br>• Four are interface text or logging. <br>• Some raise gold earning: workers ×3, the wealth process, the commerce weight of gold, gold theft. <br>• `AI_cityTrade` reads another player's trouble. |
| OP1 (collateral units no longer counted) | Code | Line 2004 is live; the counter `AI_getTotalFloatingDefenders` has no `UNITAI_COLLATERAL` (24068–24071). |
| OP2 (1 to 6 defenders; consumers of `AI_isDefended`) | Code | `stagedGarrisonDeficit` clamps to 1..6. The seven callers match the map. |
| OP3 (transports unload in a port in danger) | Code, corrected | Only while the area is at land war (`bLandWar`, `CvUnitAI.cpp:7241`, 7354). |
| OP4 (promotion held back) | Code, corrected | The condition is a plot the owner does not hold, any war, and no healing ability (698–710). It is not "enemy territory". |
| OP5 (MASSING at 65 %) | Code, corrected | `defensiveCounterstrokeAllowed` (`AIStrategicDefensePolicy.h:70–75`), called only at `CvTeamAI.cpp:625`. The rule is gated by the coalition bit (`256`) and refused when the war-success ratio is below −50. Both conditions were missing. |
| OP5 (48 readers, 29 testing DEFENSIVE or MASSING) | Code, corrected | The map gives 38 functions (89 call sites), 28 of them testing those types. |
| OP5 (barbarian hunting) | Code | `bHuntBarbs` (2880–2885) feeds `AI_pickTargetCity` (2956) and `AI_goToTargetBarbCity` (3302). |
| OP6 (lone reserve unit builds a route) | Code | Lines 4057–4064: also not in a city, not on water, no other unit already building there. |
| OP7 (urgent upgrades skip the budget) | Code, corrected | The priority terms (`CvPlayerAI.cpp:686–708`) also reach 1000 for a unit in danger or abroad at war with at least 20 experience (5 for a capped class). The first version gave two of the three ways. |
| OP8 (`AI_Abombard` change off by default) | Code | `GC.getDCM_ARCHER_BOMBARD()` gates it (`CvUnitAI.cpp:25182`); the define is 0 (`GlobalDefinesAlt.xml:74–75`). |
| PRE1 (Reserve, City Defence and Worker requests never sent) | Code | `AI_getOperationReinforcementGroup` returns NULL outside `isOperationFieldRole` (16553, 16362–16364). Its only caller, `AI_reinforceOperation`, is called only by the five field-role moves. |
| GV1 (specialised governors drop economy foci) | Code | `bSpecGov` (1048–1050); the four `AI_chooseBuilding(iEconomyFlags, …)` calls (1498, 2541, 3282, 3291). |
| GV2, GV3 (Castellan utility, −20 prosperity) | Code | `AICityGovernorPolicy::utility` line 91 (danger is 0 or 1, set at `CvCityAI.cpp:11468`) and `prosperity` line 131. |
| 7.3: the list of `AI_isDanger` consumers | Code | The map's callers of `CvCityAI::AI_isDanger` are the eighteen functions listed. |
| 7.3: `AI_neededDefenders` "(6601, 6620): +1, and +1 more in a captured city" | Code, corrected | Line 6601 is inside a commented-out block. The live test (6620) adds one defender, and only in a city taken in the last ten turns. The staged-threat scan in the same function is separate and is now described. |
| 7.3: `AI_doDraft` skips the finance and population checks | Code | Lines 8881, 8884, 8891. |
| 7.3: `AI_assaultSeaMove` unload | Code, corrected | As for OP3. |
| Reading 1 (players run the shipped DLL) | Reading | |
| Reading 2: the table "written from memory" | Withdrawn | A guess about the author. The fact (R2) stays. |
| Reading 3 (passes slow the AI) | Measured, against | P18: `main` is faster. |
| Reading 4 (governors stop building the economy) | Reading | Not measured: no building counts per governor type. |
| Reading 5 (peaceful neighbours act as a siege) | Reading, weakened | Castellans are a small share on that map (study, governor table). |
| Reading 6 (agenda leans to Conquest and Survive) | Measured, in part | Clearing bit `256` alone returns the war-plan share near `c08a472`'s (study, table `var_state`). The bit also gates OP5 and `AI_doPeace`'s choice of items (`CvPlayerAI.cpp:1065`, `1112`, `1148`), so the measurement is of the bit. That the anti-hegemon branch is the cause is a reading: it is the only one of the three that sets war plans. The Castellan half is weak (reading 5). |
| Reading 7 (fewer operations because of garrisons) | Measured, against | Operations are lower on `main` in most games. Clearing bit `128` does not restore them (table `var_state`). The cause is open. |

## 2. `ai-perception-review.md`

| Claim | Class | What the check found |
|---|---|---|
| B1 (danger skips other areas) | Code | `area() ==` tests in all four functions (3791, 3918, 23509, 23445). |
| B2 (flat sea threat; `AI_getWaterDanger` has three callers) | Code | The map gives three callers. The line and its comment are in the original BTS SDK. |
| B3 (route term; four-plot window) | Code, corrected | The rule is right, but the route speeds were mislabelled ("railroad 12 on flat land"). A plot costs `min(movement cost, flat cost × baseMoves)` (`CvPlot.cpp:3008–3019`), so reach per turn is `max(120 / flat, 120 m / movement)`: `max(10, 4m)` on railroad. The examples and the conclusion hold. |
| B4 (own units: no route term) | Code | Line 23469. |
| B5 (planning and attacking sum different strengths) | Code | `CvPlot::AI_sumStrength` sums `currEffectiveStr(pPlot, NULL)` (`CvPlot.cpp:2834`); `CvSelectionGroupAI::AI_compareStacks` uses it for both sides (585, 604). |
| M1 (no-danger cache with its guard commented out) | Code, corrected | It is the range that makes the cache wrong. The movement test does not: without it more units count, as the source's comment says. The example now lists `AI_reinforceOperation`'s preconditions (2147–2149). |
| M2 | Withdrawn earlier | It was read from a commented-out block. |
| M3 | Code | |
| M4 (cache not cleared by war declared in the turn) | Code | The map's only callers of `invalidateIsActivePlayerNoDangerCache` are `setTurnActive` and `setTurnActiveForPbem`. `declareWar` does not reach it. |
| M5 (cache not cleared on a change of visibility) | Code | Same callers. |
| M6, M7 (culture pressure) | Code | `AI_greatWork` passes `true` (14248). |
| M8 (`bTestMoves` and `pWaterArea` unused) | Code | Neither is read after line 4110. |
| S1 (no visibility test) | Code | No `isVisible` or `isRevealed` in the five functions. |
| Origin table | Code | The rows were checked in both SDKs. A column for the original BTS SDK has been added. |

## 3. `core-engines-review.md`

| Claim | Class | What the check found |
|---|---|---|
| E1 (no enemy reads as 25 % enemy power) | Code | Clamp at 4569; Conquest term at 4720. `AI_getEnemyPowerPercent` sums at-war teams and teams with a war plan (2576–2590). |
| E2 (generals from nothing) | Code | `initUnit` at 16629 (survival) and 16967 (commissioning); no cost lines in the function. The badge setter only switches among the four badges (16257): none is removed for good. |
| E3 (operation target without a path test) | Code, corrected | The callees of `AI_findOperationTargetCity` include `plotDistance` but not `generatePath` or `isRevealed`. Barbarians ask `AI_pickTargetCity` within twelve turns; others have no limit. This is now stated. |
| E4 (one operation counted twice in doctrine) | Code, corrected | Careers are written when an operation starts (17117) and when it ends, not every turn. When the general dies, its start career stays and is counted, beside the loss record. With a survival roll, the new general's career adds a third record. |
| 2.3 checked-sound items | Code | |
| 2.4 design choices | Reading | These are judgements of intent. |
| Readings 1–3 | Reading | Each rests on E1–E3 as corrected. |

## 4. `research/ai-warfare/study/passes-2-8.md`

| Claim | Class | What the check found |
|---|---|---|
| Outcome tables, switch arms, civics, Python runs | Measured | |
| Lost cities caused by economy bit `2` | Measured | By ablation, ten games per arm. |
| Mechanism of bit `2` in `AI_civicValue` | Code | |
| "These games have not been played again that way" | Withdrawn | Out of date: the Python section replays them. Revised. |
| Turn time: "something else costs less, or the AI does less" | Withdrawn | No profile was taken. Replaced by "not measured". |
| War plans attributed to AG1–AG4 | Measured for the bit; reading for the branch | Table `var_state`, new. Bit `256` also gates OP5 and the peace-deal items. The text now notes this and AG1's corrected premise. |
| Fewer operations from garrisons | Measured, against | Table `var_state`. Rewritten as "cause open". |
| Castellans rare | Measured | |

## 5. How the errors arose

Each error falls into one of five kinds:

1. **Commented-out code read as live.** This happened twice: M2, and the `AI_neededDefenders` line in 7.3. Both
   came from line-oriented searches, which do not see `/* … */` blocks. `claims.py body` removes comments
   first.
2. **A condition lost from the enclosing block, or a branch left out.** Five cases:
   - AG1: `bMakeWarChecks`;
   - OP7: one of three ways to the priority;
   - OP3 and 7.3: `bLandWar`;
   - OP4: the plot-owner test;
   - E4: when careers are written.

   Each claim was read at its line and not up to the `if` that contains it.
3. **A generalisation from some call sites to all of them.** AG5. `claims.py sites` lists every site.
4. **Counts the map does not reproduce.** OP5's 48 and 29.
5. **Inference presented as fact.** Three cases: a guess about how code was written (reading 2), an
   explanation of turn time, and a cause of the operations drop that its own test then contradicted.

The register is append-only, so hypothesis H10 (`method/mission/register.json`) still says the anti-hegemon
branch has "no random gate". This audit records the correction. At Noble, the level of every harness game so
far, the gate always passes, so the predictions made under H10 are not affected.

## 6. Open

- **Why operations are fewer on `main`.** No single switch restores them in every game.
- **Reading 4** (governor building foci). No building counts per governor type have been taken.
- **The AG1 premise at lower levels.** At Warlord and below, the anti-hegemon branch is behind a real roll.
  No games have been run below Noble.
