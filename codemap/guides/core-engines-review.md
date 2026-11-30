# The core engines: agenda planner, city governors, military operations, generals

A review of RoM's own AI engines at GitLab `main` `ede81881b7de`, written by hand from the code map and
the source. The functions were found from the state map: every function that writes or reads the agenda,
governor, operation and general state (`map/state.tsv`; groups 5, 14, 31 and 74 of `subsystems.md`).
Each was read with comments removed (`codemap/tool/state.py`'s `strip`), and each finding checked the same
way. How the passes changed these engines' inputs is in `passes-2-8-review.md`, section 7; how the AI
perceives danger is in `ai-perception-review.md`. This review is about the engines' own logic.

Sections 1 and 2 describe. Section 3 holds the readings. Section 4 lists what stays open.

## 1. How the engines work

| Engine | Where | What it does |
|---|---|---|
| Agenda planner | `CvPlayerAI::AI_updateAgenda` (`CvPlayerAI.cpp:4623`) | Every `AI_AGENDA_UPDATE_INTERVAL` turns (4), or at once on a war-state change, a strike, a bad-start change or an emergency (at war with enemy power 140 % or more): scores nine agendas from a per-turn snapshot (`AI_getStrategicContext`), the governors' signals (`AIFeedbackPolicy::agendaDelta`) and the doctrine of finished operations; forces Recover on a strike, Survive in an emergency and an expansion agenda on a bad start; keeps the old agenda unless the new one leads by `max(AI_AGENDA_SWITCH_MIN_MARGIN, AI_AGENDA_SWITCH_PERCENT % of its score)` (150, 12 %); stores the agenda's per-mille budgets and derives the intents (`AIHierarchyPolicy::derive`: naval and logistics priority, risk tolerance, expansion horizon, war posture). |
| City governors | `CvCityAI::AI_updateLocalGovernor` (`CvCityAI.cpp:11412`), `AICityGovernorPolicy.h` | At each term's end (20 to 40 turns): measures the city (yields of its plots, trade, culture pressure, danger, health, happiness, maintenance, connection), scores performance as the change in prosperity per turn over the term (discounted for disrupted turns), keeps a governor whose performance is not negative and whose conditions still hold, and otherwise appoints the eligible governor of highest utility. |
| Military operations | `CvPlayerAI::AI_updateMilitaryOperations` (`CvPlayerAI.cpp:16601`) | Every turn, per operation: ends it on capture, loss of the target, loss of the army or a stall; tracks distance, losses, health, siege time and wall damage; moves between assembling, advancing and recovering. At war, below a cap of `min(3, 1 + cities / 6)` operations, it gives a general to the largest unassigned attack-city group and a target (`AI_findOperationTargetCity`). Operations ask cities for units by role (`AI_getOperationRoleTarget`, read by `CvCityAI::AI_bestUnit`). |
| Generals | the same function, `AI_rememberGeneral`, `AI_recordGeneralLoss`, `CvUnitAI::AI_generalMove` | A general's personality (Conqueror, Logistician, Raider, Colonizer: `AIFeedbackPolicy::chooseGeneralPersonality`) sets the roles its operation asks for and a badge promotion. Careers keep authority and performance; finished careers feed the agenda as doctrine, weighted by authority and fading over 80 turns (scaled by speed). Operational generals follow their army; badged generals wait in a city between operations. |

## 2. Findings

### 2.1 Holes

| ID | Where | Fact |
|---|---|---|
| E1 | Agenda, Conquest score (`CvPlayerAI.cpp:4717–4720`), with the snapshot (`CvPlayerAI.cpp:4569`) | Conquest gets `max(0, 120 - iEnemyPower) * 3`. `iEnemyPower` is `AI_getEnemyPowerPercent`, which sums only the teams the AI is at war with or has chosen to fight (`CvTeamAI.cpp:2576`, `2584`), clamped by the snapshot to 25..400. With no enemy at all it reads 25, so a player at peace with everyone gets +285 towards Conquest: "no enemy" scores as "enemies at a quarter of our strength". The same input raises risk tolerance in `derive` by `(100 - 25) * 2` = +150 in peace. |
| E2 | Generals from nothing (`CvPlayerAI.cpp:16612–16640`, `16896–16975`) | Two paths create a `UNITAI_GENERAL` unit of `UNITCLASS_GREAT_GENERAL` with `initUnit`, at no cost in production, gold or Great General points. (a) Commissioning: at war, when the player has fewer badged generals than the operation cap and no unassigned general in the area of its largest attack-city group, a general is created in the city nearest that group. (b) Survival: when an operation's general is dead, a new one is created at the capital with chance `range(80 + 5 (Logistician) + clamp(performance / 20, -15, 5), 60, 90)` %, outside the cap. The badge (`setOperationalGeneralBadge`) is a promotion with effects (`CIV4PromotionInfos.xml`): Conqueror +2 adjacent heal and 20 revolt protection, Logistician +5 same-tile and adjacent heal, Raider enemy routes and +1 sight, Colonizer +3 same-tile and adjacent heal and 10 revolt protection. It is never removed. |
| E3 | Operation targets (`AI_findOperationTargetCity`, `CvPlayerAI.cpp:16323`) and the army's own target (`CvUnitAI::AI_pickTargetCity`, `CvUnitAI.cpp:15410–15415`) | The operation chooses its target among enemy cities in the group's land area by value and straight-line distance (`plotDistance`), with no path test and no test that the city is revealed. The army, while advancing, follows that target only if `generatePath` finds a route (`AI_attackCityMove` asks with no turn limit for every player but the barbarians, who ask within 12 turns, `CvUnitAI.cpp:2951–2956`); otherwise it picks another city by its own rules. The operation keeps measuring progress, siege and capture against its own target: an army that marches on or takes another city earns it nothing, and the operation ends on a stall, with the authority and performance penalties that then go into the general's career and the agenda's doctrine. |
| E4 | Careers (`AI_rememberGeneral`, `AI_recordGeneralLoss`, the doctrine loop of `AI_updateAgenda`, `CvPlayerAI.cpp:4796–4808`) | A career is written under the general's unit id when its operation starts (`CvPlayerAI.cpp:17117`), with the operation's starting authority and performance, and again when the operation ends. While the operation runs, that general's career is skipped by the doctrine (4803). When the general dies, `AI_rememberGeneral` finds no unit and stores a loss record with the operation's current values under a new negative key (16626, 16528); the career written at the start stays, under an id no unit holds, so the doctrine now counts it, with the starting values, until the 80-turn horizon (scaled by speed) drops it (16856–16862). If the survival roll creates a new general, the same operation continues with reduced values (16637–16638), and when it ends the new general's career is written from them. One operation can so leave three records in the doctrine: the dead general's start-of-operation career, the loss record and the new general's career. *Corrected in the audit: the first version said two, and that the new general's career was written every turn; it is written at the operation's end.* |

### 2.2 Inputs from the other reviews

| ID | Fact | Where |
|---|---|---|
| — | The governor's danger input counts peaceful neighbours' units (passes, bit 128) | `passes-2-8-review.md`, GV2, 7.3 |
| — | Specialised governors drop the production, gold and research building foci (passes, economy bit 4) | `passes-2-8-review.md`, GV1 |
| — | The governor's culture-pressure input can turn negative on contested resource plots (BTS) | `ai-perception-review.md`, M6 |
| — | Operations ask for Reserve, City Defence and Worker units, which the reinforcement code never sends | `passes-2-8-review.md`, PRE1 |
| — | Governors push the agenda through `agendaDelta` (up to about ±70 for veteran Castellans) | `passes-2-8-review.md`, GV5 |

### 2.3 Checked and sound

| Where | What was checked |
|---|---|
| `AIFeedbackPolicy::Signal` | Its constructor zeroes the values: the governor signal sums start at zero, and a city without a governor adds nothing. |
| The agenda's defines | `AI_AGENDA_UPDATE_INTERVAL` 4, `AI_AGENDA_SWITCH_MIN_MARGIN` 150, `AI_AGENDA_SWITCH_PERCENT` 12, `AI_AGENDA_MAX_TECH_VALUE` 1200: all in the XML. |
| The budget table | Every row sums to 1000 (asserted at `CvPlayerAI.cpp:4901`). |
| The gold runway | 20 when gold income is not negative, otherwise treasury over deficit, bounded. |
| The war posture in `chooseGeneralPersonality` | `warPosture >= 4` is `POSTURE_PROSECUTE` (the enum runs Survive, Recover, Peaceful, Prepare, Prosecute). |
| Group merges | `AI_groupMergeRange` returns at once for an operation's group (`CvUnitAI.cpp:10816`); other groups may merge into it. `AI_group` with regrouping moves only the calling unit (`joinGroup`), so the operation's group keeps its identity. |
| The delivery cache in `AI_getOperationRoleTarget` | Pointers into the cache are used only within the pass that set them, after any `push_back`. The role target (`AIHierarchyPolicy::operationRoleTarget`: area count plus the capped deficit) is read by `AI_bestUnit`, which subtracts the area count again: what remains is the deficit, with units in training counted once. |
| The state machine | The siege-unsafe test (health lost, or a long wait, with a strength ratio under 110) and the stall test (no progress for 12 turns scaled by speed, or health under 60) lead to recovering; recovering ends when `recoveryReady`, or the operation ends after a second stall period. Readiness counts the field roles only, so undelivered Reserve, City Defence and Worker requests do not hold an operation back. |
| Career expiry | Careers of dead generals (and loss records, under negative keys) are dropped after the horizon. |

### 2.4 Design choices, not holes

| Where | Fact |
|---|---|
| Governor terms | 20 to 40 turns, not scaled by game speed, where the operations scale their periods by `getTrainPercent`. |
| Governor performance | Prosperity grows with the city, so a governor of a growing city rarely scores negative and is rarely replaced unless its conditions fail. |
| Personality scores | The Logistician's score (logistics priority up to 1000 plus 30 per plot to the target) is on a larger scale than the Conqueror's (150 + 70 per defender, +240 when prosecuting a war): long-distance operations go to Logisticians. |

## 3. Readings

**1. An AI at peace leans towards Conquest because it has no enemy.**
- *Facts:* E1.
- *Would contradict it:* the snapshot leaving enemy power at 0 or ignoring it in peace; it clamps it to 25,
  and the Conquest term reads it.

**2. The AI's operational generals cost it nothing and mostly come back.**
- *Facts:* E2. During any war it holds up to three Great Generals it did not earn, with badge promotions,
  and most of those killed reappear at its capital.
- *Would contradict it:* a cost charged elsewhere for `initUnit` in these two places; none is.

**3. An operation can steer by one target while its army fights for another.**
- *Facts:* E3.
- *Would contradict it:* the operation checking a path before choosing its target, or adopting the army's
  target; it does neither.

## 4. Open

- How often each case arises in play (peacetime agenda shares with and without E1, commissioned and
  resurrected generals per war, operations ended by stall while their army attacks another city). The
  harness telemetry counts operations and agendas per turn (`ops`, `agenda`), not their ends or the
  generals created; that would take more telemetry, a harness change under a registered prediction.
- No fix was made. The candidates: read the absence of an enemy as neutral in the Conquest term; charge
  for or drop the commissioning and survival rolls; test a path when choosing an operation's target, or
  let the operation follow its army's target.
