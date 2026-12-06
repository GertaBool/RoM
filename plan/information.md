# Information in the mod: what a player can learn, and what the AI reads directly

The record behind the item "value of information = information as a good" in `plan/competence.md`.
It describes the game as it is: the channels a player has, and what the AI reads straight from the
game state. That is the baseline; the ideal stays in `competence.md`. Collected 2026-12-06 from the
code map (DLL source; the questions recorded under `codemap/queries/`), the Python screens and the
records (`/root/play/records.json`). Paths without a folder are in `Assets/CvGameCoreDLL/`; Python
paths are under `Assets/Python/`.

## 1. Information that can be traded

- The tradeable items (`CvEnums.h:1951-1986`, `TradeableItems`) include maps (`TRADE_MAPS`) and
  techs (`TRADE_TECHNOLOGIES`). No other item carries information.
- A tech can be traded when all of these hold (`CvPlayer::canTradeItem`, `CvPlayer.cpp:5424-5449`):
  the option NO_TECH_TRADING is off; the tech is marked tradeable; the giver has it and it is not
  marked no-trade for the giver; the receiver lacks it; either team has tech trading; the receiver
  can research it.
- Brokering (passing on a tech one received): a traded tech is marked no-trade for the receiver
  (`CvDeal::startTrade`, `CvDeal.cpp:707-709`). Unless NO_TECH_BROKERING is on, every team's
  no-trade marks are cleared each team turn (`CvTeam::doTurn`, `CvTeam.cpp:1138-1145`). When a tech
  is completed by research, it is marked as well, when brokering is allowed and turns are not
  simultaneous (`CvTeam::setResearchProgress`, `CvTeam.cpp:5612-5620`).
- Tech diffusion (Python, `Revolution/Gameready/TechDiffusion.py`): a team that is behind gets
  research credit toward techs known by teams it can contact and that have tech trading. The weight
  depends on the relation: war, defensive pact, open borders, or other (`TechDiffusion.py:178-189`).
  The credit is written with `setResearchProgress` (`TechDiffusion.py:227-234`). Whether this
  component is loaded in a given game: *open*.
- The game options NO_TECH_TRADING, NO_TECH_BROKERING, NO_TECH_DIFFUSION and NO_ESPIONAGE exist in
  the records (`GameOptionInfo`). They are off by default.

## 2. Information espionage reveals

The records list the espionage missions (`EspionageMissionInfo`). Those that reveal information,
and what the code or screens do with them:

| Mission | What it shows | Where |
|---|---|---|
| CITY_VISIBILITY (passive) | the area around a foreign city, including the units in it | `CvCity::updateEspionageVisibility`, `CvCity.cpp:10955-10998` |
| INVESTIGATE_CITY | the foreign city can be opened in the city screen (what that screen then shows: *open*) | `CvCity::canBeSelected`, `CvCity.cpp:1446-1458` |
| SEE_RESEARCH | current research and turns left, on the scoreboard | `Screens/CvMainInterface.py:5414-5421` |
| SEE_DEMOGRAPHICS | power on the scoreboard, the graphs and the military advisor | `Screens/CvMainInterface.py:5206-5213`; `Screens/CvInfoScreen.py:610-617`; `Screens/CvBUGMilitaryAdvisor.py:486-490` |
| BUY_TECH | not information shown: it acquires a tech | records |

The condition for doing a mission (`canDoEspionageMission`) has not been read: *open*.

## 3. Whether another player would go to war

- Asked to declare war on a third party, an AI answers by `CvTeamAI::AI_declareWarTrade`
  (`CvTeamAI.cpp:3315-3452`). The tests run in this order, and the first that holds gives the answer:
  1. the target is the asker's vassal or defensive-pact partner: JOKING
  2. the asked player is human: no denial
  3. it cannot declare war on the target: VASSAL
  4. it is at war with anyone: TOO_MANY_WARS. The comment says this hides war plans; the original
     test on any war plan is commented out.
  5. a reach test, under an `isAICunning` switch: the target's defence on land it can reach
     (`AI_getReachableDefence`) against its own power there (`AI_getReachablePower`): NO_GAIN or
     POWER_THEM. `isAICunning` tests a bit of the define AI_CUNNING_FLAGS
     (`CvGameCoreUtils.cpp:6-8`); in the records that bit is set.
  6. its attitude toward the asker is at or below the leader's refusal threshold: ATTITUDE
  7. its attitude toward the target is above the leader's threshold: ATTITUDE_THEM
  8. the target has nuclear weapons: JOKING
  9. it has any war plan: TOO_MANY_WARS
  10. otherwise no denial.
- BUG asks for this answer for every pair and shows it (`BUG/PlayerUtil.py:420-466`). No denial
  marks a possible war. TOO_MANY_WARS marks WHEOOH ("we have enough on our hands"). It is shown on
  the scoreboard (`Screens/CvMainInterface.py:5479-5486`) and in the military advisor
  (`Screens/CvBUGMilitaryAdvisor.py:357`).

## 4. Who trades with whom

- The attitude string (`CvGameTextMgr::getAttitudeString`, `CvGameTextMgr.cpp:15173-15426`) lists
  the attitude modifiers of one player toward another. Among them are bonus trade, open borders,
  defensive pact, rival defensive pact, share war, trade and rival trade. With the define
  SHOW_HIDDEN_ATTITUDE set (records: set), the hidden modifiers are also listed. The memories and
  war weariness follow.
- The trade modifiers:
  - bonus trade: `AI_getBonusTradeAttitude`, `CvPlayerAI.cpp:7988-8001`; at peace only
  - share war: `AI_getShareWarAttitude`, `CvPlayerAI.cpp:8080-8101`
  - trade: `AI_getTradeAttitude`, `CvPlayerAI.cpp:8131-8134`, from the value of trades and gifts
    received, divided by the turns since contact, within a fixed range
  - rival trade: `AI_getRivalTradeAttitude`, `CvPlayerAI.cpp:8137-8141`, a penalty from the value
    of the other player's trades and gifts with one's worst enemy, divided the same way, within a
    fixed range
- The foreign advisor's deal lists show only the active player's own deals
  (`Screens/CvExoticForeignAdvisor.py:392-445`). Its glance screen shows the summed attitude for
  every pair of met players (`Screens/CvExoticForeignAdvisor.py:900-920`).

## 5. What the AI reads directly

The AI's functions read these facts about other players straight from the game state. The last
column is the channel of sections 2 to 4 that gives a human the same fact.

| Fact about another player | Where the AI reads it | Test in the code | A human's channel |
|---|---|---|---|
| its war plan against the reader | `CvTeamAI::AI_endWarVal` reads `AI_getWarPlan(getID())` of the other team, for a total or dogpile plan (`CvTeamAI.cpp:1499-1509`) | none | indirect: the war-request answer and WHEOOH (section 3), which show war plans in general, not against whom |
| third teams' war plans | `CvTeamAI::AI_shareWar` (`CvTeamAI.cpp:1009`) | none | as above |
| whether its war was chosen | `CvPlayerAI::AI_diploVote` reads `AI_isChosenWar` (`CvPlayerAI.cpp:8598`, `CvPlayerAI.cpp:8605`) | none | none found |
| total and defensive power | `getPower` / `getDefensivePower` of other teams, read in 21 functions, among them `AI_startWarVal`, `AI_endWarVal`, `AI_doWar`, `AI_declareWarTrade`, `AI_considerOffer`, `AI_getEnemyPowerPercent` (`CvTeamAI.cpp:2567-2599`) and `AI_getStrategyHash` (`CvPlayerAI.cpp:22696-22699`) | none in those read; the others *open* | SEE_DEMOGRAPHICS |
| land power per continent | `powerInTargetAreas` (`CvTeamAI.cpp:4085-4104`) sums `countPowerByArea` over the land areas that hold the target's cities; `AI_getReachableDefence` (`CvTeamAI.cpp:4117-4132`) adds it up for a team, its vassals and its defensive pacts | none: a count per area, over all units | none: the graphs show totals |
| its units near a plot, in the fog too | `CvPlayerAI::AI_getPlotDanger` (`CvPlayerAI.cpp:3880-3990`), `CvPlayerAI::AI_getAnyPlotDanger` (`CvPlayerAI.cpp:3748-3876`) | only `CvUnit::isInvisible` (`CvUnit.cpp:10071-10098`), which tests always-invisible units, cargo and invisibility types, not the fog | the visible map; CITY_VISIBILITY |
| its units, counted for city defence | `CvPlayerAI::AI_doEnemyUnitData` (`CvPlayerAI.cpp:25775-25779`) | visible plots only | the same |
| its trade with the reader's worst enemy | when two players trade, each team whose worst enemy is one of them, and that has met the other, adds the deal's value against the other (`CvPlayerAI.cpp:15857-15879`, `CvPlayerAI.cpp:15925-15944`; called from `CvDeal::addTrades` and `CvDeal::doTurn`, `CvDeal.cpp:202-229`, `CvDeal.cpp:298-331`) | met the other | the rival-trade line of the attitude string: the value divided and capped (section 4) |
| a trade partner's current research | `CvTeamAI::AI_techTrade` (`CvTeamAI.cpp:1780-1788`); used only with NO_TECH_BROKERING on (`CvTeamAI.cpp:1791-1803`) | none | SEE_RESEARCH |
| which met teams know a tech | `CvTeamAI::AI_techTrade`, the monopoly test (`CvTeamAI.cpp:1869-1886`) | met | *open* |

Teammates only, not hidden information: `CvPlayerAI::AI_chooseResearch` adopts a teammate's
current research (`CvPlayerAI.cpp:7264-7274`).

**Reading** (separate from the description). In war plans, power and units in the fog, the AI
holds what Howard's measure treats as perfect information: what a human buys with espionage or
infers from the war-request answer, the AI reads at no cost. The facts: the table above. It is
contradicted if one of the unread power readers or callers is gated by espionage or visibility,
or if `countPowerByArea` counts only units the reader can see; how that count is kept has not been
read.

## Open

- `canDoEspionageMission`; the remaining readers of other teams' power; whether the AI reads other
  players' city production; how `countPowerByArea` is kept.
- The measurement row "Belief state" in `competence.md` assumes the AI holds beliefs about units it
  cannot see; the danger functions above read the true units.
- Whether the AI's ideal is set at what a human can learn or at what the AI reads directly: a
  decision for the user.
