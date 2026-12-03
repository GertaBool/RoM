# The play package: a guide

This package lets one seat of a Rise of Mankind game be played from outside, as the human player, with every number
taken from the game itself. Its purpose is to win: to see what a human player sees, decide at the level of the whole
game, and test whole plans against the game before committing to one. `newgame.sh` writes this guide into every game
folder, after a section on that game's setup.

## 1. How to decide

A strategy game is not won by choosing each variable on its own (one tile, one civic, one build) at its local best. A
decision is a plan: where the cities go and in what order, what feeds and grows them, what the workers build, which techs
come in which order, which civics are held together, and what the units do. The micro choices follow from the plan and
are checked against it. The package is built for that loop:

1. **Setup first.** Read the "This game" section above: traits (with their effects from the records), options,
   victories, the civilization's own units and buildings, the start. Rules come from the records (`pedia.py <TYPE>`) and
   the DLL's code, never from memory of the base game.
2. **Describe before inferring.** Read the screens: `sites` (where cities can go), `tiles` (what each tile gives now and
   after each build), `cities`, `tech`, `civics`, the map. Note facts with their turn; keep reasons apart from them.
3. **Write two to four plans** that differ in one strategic choice (research order, first city site, grow before or
   after the settler, which civics together). Each plan is a short file (section 5).
4. **Play them forward** with `fork.py`: each plan runs in its own copy of the game from the current turn, with the real
   AI opponents, and the plans are compared turn by turn (cities, population, yields, food surplus, techs, events).
5. **Choose, play the turns, re-plan** when the facts change: new land seen, a contact, a war, a tech arriving earlier,
   a plan's assumption failing. A plan is a hypothesis; the game's outcome judges it.

What the forks taught in the first test (Rome, turn 0 of the test game): with the first Worker and every later Worker or
Settler built back to back, the capital stayed at size 1 for sixty turns whatever the research order, because a Worker
or Settler eats the whole food surplus while it is built (`bFood`). Growth is a plan-level choice; the forks make its cost
visible.

## 2. Starting a game

```bash
source <toolchain environment>      # VCTOOLKIT_DIR, PSDK_DIR, BTS_SDK_DIR, WINEPREFIX (toolchain/README.md)
export PLAYBUILD=<build dir> HARNESS_PY24=<python 2.4> HARNESS_BASE_PYTHON="<BTS Python>:<Civ4 Python>" HARNESS_WORK=<work dir>
newgame.sh <game root> <scenario.scn> <seat> [seed] [speed] [handicap] [turns]
```

- `check_scenario.py` first checks that the mod knows every type the scenario names (civics, options, techs, units,
  civilizations). A scenario made for another version of the mod is refused, with the unknown names and their lines.
- The game root gets `game.json` (build, mod, seat, environment: what `fork.py` needs), a snapshot of every turn
  (`play.sh` keeps the last two and every 25th), `play/` (the seat's files) and `GUIDE.md`.
- Scenarios are made from WorldBuilder files by `wbs2scn.py` (README.md, "WorldBuilder scenarios").

## 3. Each turn

```bash
export PLAYDIR=<game root>/play
play.sh                      # the overview of the pending view
play.sh screen sites         # one screen
play.sh "order" "order" ...  # orders, one per argument; the replies and the next view follow
```

- Orders without `end` are run and a new view of the same turn is written; `end` ends the turn; `auto <k>` ends k turns
  unless something needs the player (combat or war events, a city without orders, no research, an idle unit, enemy units
  seen near our cities).
- Every reply ends with what the game holds after the order (the queue, the position, the civics, the research), so a
  reply cannot claim what did not happen. A refused order changes nothing.

## 4. The screens

Each is written to `play/screens.<n>/<name>.txt` for view n; the overview is printed after every set of orders.

| Screen | What it answers | Where its numbers come from |
|---|---|---|
| digest | The strategic picture on one page: each city's limits (food going into production, no surplus, angry citizens or unhealth now or at the next size), growth and best tiles by ring; worker jobs, one per plot with its soonest worker, ranked by food gained per worker turn, with walk and build turns; sites with our founder's path turns and the nearest foreign city known (contested within 6 plots); regions; rivals; idle units, unconnected resources, shared tiles, foreign units within their moves of a city, map memory ages | `picture.py`: the game's path turns, build turns and city figures, each property defined in its docstring |
| operations (military, trade) | Attack options by enemy plot (the best odds of any of our units against the defender it would meet now, the soonest arrival, how many of our units reach it); city defence (our best defender and the odds of every visible foreign unit within 4 plots if it attacked now); trade (each city's routes, its partners as the game ranks them with their profit, what one more route would bring, and the techs, civics and buildings that give routes with their turns) | the state's `military`: the game's pathfinder, `getCombatOdds`, `getBestDefender`, `calculateTradeProfit` |
| operations (orders) | `operations.py <records> <play> <n> orders` prints the improve order of every idle worker: first the resources on our plots that do not count yet (the improvement that makes them count, or the route build), then the scheduled job; at war no job within 2 plots of an enemy fighter, and a worker that close goes to our nearest city | `operations.py` |
| operations | The worker schedule (each worker's jobs in order, chosen by food gained per worker turn, walking job to job by the game's path turns, with the turn each is done); settler operations (each city's turns to a Settler, then path turns to each site and the turn the city would show); shared tiles (moving a worked tile between our cities: both cities' food surplus and turns to grow, now and after, with the orders that do it) | `operations.py`: the state's path turns (`routes`), build turns and city figures |
| army | Units by role against the foreign units we see, with the game's combat odds: city defence per city; field and city attack; DEFENCE (per city, the enemies at war that can reach it within 1 and 3 turns by the AI's reach rule, the chance they take it attacking in turn against our defenders as they stand, and the fewest fresh units of one type that bring it to 5%); ROLES (moves, escort, siege, bombard, annihilator, blitz, withdrawal, counters and countered-by; escort and siege also against what the rivals at war can field with their known techs; the AI's own rating by role, `AI_unitValue`); COUNTERS (each enemy type seen or fieldable: our types with a bonus against it, its bonuses against ours); UPGRADES ranked by the gain in the chance to hold; ships. Every figure is a game quantity, none a blend of weights | `army.py`, `combat.py`, `forecast.py`; the state's `me.aiUnitValue` |
| choose | Our land fighting units judged on their own records, no enemy needed: cost, strength, moves, first strikes, withdrawal, bonuses, the promotions they are born with (unit, traits, city) and those their free experience buys, picked per role as a player would among those the game allows; each against each in our capital, on open grassland and on forest hills (chance to win, hammers lost per hammer killed); and the battle at equal hammers: for defenders of one type bought with the same budget in a city like our capital, the hammers of each attacker type for a 90% capture (damaged survivors, the game's defender choice, collateral) | `choose.py`: records, `army.free_promotions`, the state's `promotionsFromXp`, `combat.py`, `forecast.py` |
| war | Each foreign city as a target: size, defence and defenders, seen now or remembered with the turn seen and its age (STALE after 3 turns); our groups and ships with the game's path turns to the plot next to it (as if at war); each unit type's chance against its best defender; FORECAST: the chance our fighters within 10 turns take it, with expected losses, and the fewest fresh units of our two strongest types for 90%; STACKS: each group's units, slowest mover, escort, siege and collateral | `war.py`: `cityPaths`, `memory.py`, `forecast.py` |
| reach | What we could have within 80 turns of research, as a player reads a build menu: every building and wonder with, per city, its gain in the city's numbers (sea plot yields times the water plots worked, yield and commerce changes and modifiers on the city's base, happiness and health including those from our connected resources, trade routes times the next partner's profit, food kept, the bonus yields it would add with a resource) and the game's turns to build it; what blocks the rest (a resource: connected, on our plot with what is missing there, such as the tech, the mine and its worker turns, or the route; unowned or another player's with the plot and distance; hidden until a tech; a religion not founded or not in the city; a building needed in the city; river or coast; a rule the game applies that the screen does not model, from the game's own build list); units with stats and what they lack; each tech with what it opens, its buildings' summed value, its civics measured, its resources | `reach.py`: the records (requirements and effects), the state's cities, `canBuild`, resources, map and religions, whatif for civics |
| region.png | The seat's region as a picture in layers: terrain, hills, peaks, forest, rivers, borders by owner, resources, improvements, cities with their size (our capital starred), our units by role and count per plot, foreign units, the digest's sites numbered, plots not seen for 10+ turns greyed, unrevealed black, a grid with coordinates | `render.py` over the state's map, the memory and the digest |
| overview | The turn at a glance; every alert (events, threats, idle units, empty queues, unhappiness, starvation, revolution risk, promotions, new techs, civics, units and buildings in reach, deals the AIs would make now); options now; one line per city | the seat's state |
| sites | Where a city can be founded now, from what is revealed: per site the four best tiles workable now that our cities do not already cover, coast, river, fresh water, resources, plots shared or foreign, plots unrevealed, distances; which tiles come only at the next culture level (ring 2) | `CvPlayer::canFound`; display yields; builds as on `tiles`; culture levels from the records |
| tiles | Each tile of each city: yield now, the improvement and when it grows, every build with the yield of each stage, worker turns, and when an unowned plot comes inside our borders | `calculateNatureYield` + `calculateImprovementYieldChange`; `getBuildTurnsLeft`; the DLL's upgrade clock; `CvCity::doPlotCulture` |
| cities | Each city: yields, growth, happiness, health, culture, buildings, plots, queue with production stored, needed and per turn, build menu with turns and production needed; the next sizes as the game computes them (food to grow, food eaten, the first size with an angry citizen and with a health penalty) | `CvCity`, with `iExtra` citizens for the next sizes |
| civics | Every civic: what switching to it changes on our empire (yields, happiness, maintenance, upkeep), its anarchy, the cost of that anarchy in this turn's output and the turns the gain needs to repay it, worker turns with its worker speed | `whatif.py` on the city parts; `getCivicAnarchyLength`, `getCivicUpkeep` |
| tech | Each tech in reach: turns, what it unlocks, the builds it opens on our tiles, its civics measured; the major unlocks ahead with path and turns | records; research rate |
| plans | The latest comparison of plans run by `fork.py` for this game | `plans/latest.txt` |
| diplomacy | Every player met: attitude and its parts, wars, pacts, civics, power, score, tradeable gold, techs each side lacks with the AI's denial | `CvPlayerAI` |
| military | Own units by stack, threats to each city, foreign units seen | the state |
| world | Religions, wonders, rankings, foreign cities known | the state |

Facts the screens rest on, from the DLL's code and the records:

- A citizen eats `FOOD_CONSUMPTION_PER_POPULATION` food (GlobalDefines). A Worker or Settler (`bFood`) takes the food
  surplus into production while it is built, so the city does not grow meanwhile.
- Anarchy stops a city's food surplus, production and commerce (`CvCity::isDisorder`).
- Tile yields are before the city's modifiers (civics such as Oral Law, the capital, buildings); city yields are after.
- A plot no one owns is shown as the game shows it to the player: as if the seat owned it, so its resource counts.
- Improvements are built only inside one's own borders; sea units may enter impassable water there (`CvUnit::canMoveInto`),
  so a work boat reaches an ocean resource once it is inside our borders.
- A city's culture claims the plots at culture distance (max(dx, dy) + min(dx, dy) / 2, at least 1) up to its culture
  level; a new city claims the first ring at once and the second at the next level.

How to read the digest: every line is a fact in the game's units or a property with a written definition. Readings
(what to do about it) are yours to make and to write down with the facts they rest on. A founder that arrives with moves
left founds the same turn; without moves left it founds at its next turn (the city shows in the view after that).

**Which view to read.** `viewtest.py` asks ten questions whose answers it computes from a state (units near the capital, the
nearest foreign city, foreign cities known, the best site, coastal cities, cities without food surplus, foreign units near
our cities, an unimproved resource, the largest foreign city, the direction of the nearest unrevealed plot) and scores answers
given from one view. In the first run (one state per view, three regions, so an anecdote): the picture 7 right, 2 wrong, 1
not shown; the digest 8 right, 1 wrong, 1 not shown; the screens 9 right, 0 wrong, 1 not shown, at about twenty times the
digest's length. Every miss had a concrete cause, since fixed: the picture marked neither the capital nor the number of units
on a plot and had no grid (a row misread); the digest listed no units and nothing about the unrevealed map; the screens
show nothing spatial. Read the digest and the picture first, the screens for detail.

**Moving a tile between cities.** A plot two of our cities share belongs to one of them (its working city); only that city can
work it. The orders: the receiving city `work` on the tile it gives up, then `work` on the shared plot twice (the first order
passes the plot to it and frees the other city's citizen, the second works it), then the giving city `work` on its free tile.
The operations screen gives both cities' surplus after the move; the battery checks it against the game.

**The journal.** `journal.py` (`<game root>/journal.json`) records our trajectory and each met rival's visible figures every turn,
and holds what the player believes: each belief with the facts it rests on and a condition that would contradict it,
written as an expression over the state, the picture, the operations and the memory (with `dist`, `city`, `rival`,
`foreign_cities`). Every view checks every held belief; the digest shows the contradicted ones and those whose condition
fails to evaluate, and the current plan with the state of each belief it assumes:

```bash
journal.py believe "$PLAYDIR" "site (26,33) is ours to take" --rests "no foreign city within 8 plots, turn 40" --contradicted-if "any(dist(f, (26, 33)) <= 6 for f in foreign_cities())"
journal.py plan "$PLAYDIR" plans/grow.plan --assumes B1,B2
journal.py retire "$PLAYDIR" B1 "a Greek city was founded at (24,35)"
```

Every 10 turns `play.sh` prints a sweep, whatever the plan: our trajectory since the last sweep, new contacts, moved score
ranks, foreign cities newly known, techs learned, civics changed, and the beliefs contradicted or failing.

**The yardstick.** The digest sets our cities, total commerce, research and power beside the human's and the median AI's
in the three logged human games with trajectory tables (games 3, 4 and 5 of `research/ai-warfare`, read from their figure
registries at the same turn). Commerce is the player's total commerce of every kind after modifiers, as those games' logs
define it. Those games were on other maps (game 4 at Monarch); they show a strong human game's pace, not a target.

## 5. Plans: `fork.py`

```bash
fork.py <game root> <out dir> <plan file>... [--turns N] [--jobs J] [--keep]
```

Each plan starts from the latest snapshot at or before the pending view's turn; the orders the game already received since
are fed again, and the seat's whole state reached must equal the pending view's state (else the plan is not run). Then
the plan gives the orders, one view per turn. `<out dir>/plans.txt` and the game's `plans/latest.txt` (the `plans`
screen) compare the plans every 10 turns and at the end; each plan's folder has `plan.log` (every order and its reply)
and `report.json` (per turn: cities, population, yields, food surplus, techs, gold, score, units; events: units built,
cities founded, techs learned, civics changed).

A plan file:

```
name grow-then-settle
turns 60
start: research AGRICULTURE POTTERY SLAVERY; build Rome WORKER
new WORKER 1: improve $u 26 31 CAMP; improve $u 25 32 CAMP; improve $u 26 30 FARM
new WORKER 2: improve $u 24 32 CAMP
new SETTLER: settle $u 27 34
pop Rome 3: build Rome SETTLER
idle Rome: build Rome WARRIOR
tech POTTERY: civics TABLETS
tech SLAVERY: civics TRIBUTE OLIGARCHY
```

| Trigger | When |
|---|---|
| `start` | at the fork point |
| `turn <k>` | at game turn fork turn + k |
| `tech <TECH>` | once, when the seat knows the tech |
| `new <UNIT> [k]` | for each new unit of the type (or only the k-th); its orders are the unit's task list, given one at a time whenever it is idle; `$u` is its id |
| `idle <city>` | whenever the city's queue is empty |
| `city <n>` | once, when the seat has n cities; `$c` is the newest city |
| `pop <city> <n>` | once, when the city reaches population n |
| `unit <id>` | the task list of a unit that exists at the fork point, as for `new` |

Orders are the play seat's orders (section 6). Cities may be named (`Rome`); `$cap` is the capital; `research A B C`
sets the research queue. A refused order is logged and, in a task list, skipped: read `plan.log` after a run, since a
plan full of refusals tests nothing. Plans see the real AI, so what they show includes the opponents' moves; they do
not react to what their triggers do not name. Early turns are fast (three plans of sixty turns took under a minute in
the test game); later turns take longer as the AI grows.

## 6. Orders

| Order | Effect |
|---|---|
| `research <TECH> [append]` | set (or append to) the research queue; a tech further on queues its prerequisites |
| `slider <research> <gold> <culture> <espionage>` | the commerce slider, summing to 100 |
| `build <city> <TYPE>...`, `queue <city> <TYPE>...` | replace or extend the queue with the items the city can make; refused items are named and leave the queue as it was |
| `move`, `attack <unit> <x> <y>` | only with a path; replies with its turns and where the unit is after this turn |
| `improve <unit> <x> <y> <BUILD>` | move there, then build; tested on the target plot and for a path first; replies with path and build turns |
| `settle <unit> <x> <y>` | move there, then found a city; tested at the target and for a path first |
| `found <unit>`, `buildimp <unit> <BUILD>` | found or build where the unit stands; the reply says whether it happened now or waits for the unit's next turn |
| `fortify`, `sleep`, `skip`, `heal`, `sentry`, `pillage`, `bombard <unit>`; `mission <unit> <MISSION> [d1 d2]` | missions |
| `automate <unit> build\|explore`, `command <unit> <COMMAND> [data]` | automation, promotions, upgrades |
| `group <unit> <unit>...`, `split <unit>`, `load <unit> <transport>`, `unload <unit>` | stacks and transport |
| `work <city> <x> <y>` | toggle a worked plot |
| `hurry <city> GOLD\|POPULATION`, `specialist <city> <TYPE> <change>` | hurry the item in production; specialists |
| `civics <CIVIC>...` | a revolution to these civics together (one anarchy); replies with the civics and anarchy after |
| `civiccost <CIVIC>...` | a query: the anarchy and upkeep of a set of civics, and whether the change is possible now |
| `trade <player> give <items> get <items> [dry]`, `declare`, `peace`, `openborders <player>` | diplomacy through the AI's own judgement |
| `path <unit> <x> <y>` | the game's pathfinder, nothing ordered: turns and where each turn ends, or the first rule that blocks |
| `reach <unit> <turns>` | every revealed plot the unit reaches within that many turns |
| `connected <x> <y>` | is the plot in the trade network of the capital and of each city (a resource there counts for those cities) |
| `canfound <x> <y>` | can a city be founded there, and if not, the rule that refuses |
| `convert <RELIGION>` | adopt a state religion (`CvPlayer::canConvert`, `convert`): needs a civic that allows one (`me.stateReligionAllowed`), no anarchy, the conversion timer run out; costs `me.religionAnarchy` turns of anarchy |
| `autoplay.py <play> <turns> [orders]`, `autoplay.py <play> goto <unit> <x> <y>` | supervised turns, one at a time: idle workers' jobs, empty queues, promotions, open borders offered, tech trades the AIs accept, remembered destinations re-ordered; stops on a combat, a war, a city changing hands, a unit lost, a city that would fall next turn with more than 5%, a gold runway under 10 turns, a destination reached, or a harness that does not answer (`test_autoplay.py` checks it, on g10's turns 167 to 169 among others) |
| `forecast.py <records> <play> <n> <x> <y> <unit>...` | the chance our units take the plot, attacking once each: each fight round by round as `resolveCombat` (first strikes, withdrawal, combat limit), collateral first, the defender the game picks (Lead From Behind) |
| `combatcheck` | for checking `combat.py`: for every pair of units the seat sees, the game's getCombatOdds and both strengths and firepower (`selftest.py` compares them) |
| `odds <unit> <x> <y>` | odds against the defender the game picks, and against every other defender there |
| `city <id>`, `plot <x> <y>`, `units <x> <y>`, `map [x0 y0 x1 y1]`, `revwatch` | queries |

**Memory.** `memory.py` records, for every revealed plot, the turn it was first revealed and last seen and what it held then
(`<game root>/memory.json`; `memory.py <play dir> show` for a summary). Every reading built on the map can then say how old
its facts are. Turns ended by `auto` write no view and are not recorded.

## 7. Checking the package

- `resume.py <game root>`: after the harness stopped (the machine restarted), starts the game again from its latest snapshot, replays the answered
  orders since, checks that the state equals the last one the game wrote, and leaves it running (the old play folder becomes play.prev<N>).
- `selftest.py <game root> <records.json> [--no-fork]`: every screen and the digest render from every state; the state carries the map
  and worker turns and the active player is the seat; each city's yields are rebuilt from their parts; the worker-turn
  formula equals the game's for every build; every listed site is foundable; two forks of one plan replay to the pending
  state and report identical turns; the digest's top worker job lands on the exact turn its walk and build turns give; a worker's first
  two scheduled jobs land on their predicted turns; the
  digest's first site with a founder path shows its city on the exact turn its path turns and arrival moves give; the next sizes at today's size equal the city's figures; the
  memory holds every revealed plot; in a fork, `canfound` agrees with the map and `connected` with each city, and a moved unit
  stands at every end of turn `path` predicted; the journal's belief checks behave (true contradicts, false holds, broken
  is an error); the yardstick's tables read back exactly; each city's current trade partners sum to its trade profit; `test_autoplay.py` passes; the forecast's fight model is within 10 per mille of the game's odds for every pair `combatcheck` gives; in a fork, `combat.py` gives the game's strengths, firepower and odds for every pair of units the seat sees (`combatcheck`); in a fork, a building the reach screen values (happiness, health or culture) moves the city's figures by exactly that when it stands. Run it at the start of a game, after a rebuild, and once the
  first worker and settler exist.
- `battery.sh <build> <run dir> <seed> <records.json> <snapshot>...`: the order battery from a snapshot: every order's
  reply against the state after it and against the game's rules (builds, processes, moves, research, civics, trades,
  loading, `improve`, `settle`, `civiccost`, a shared tile moved, an attack option's odds against the `odds` query;
  `BATTERY_SEAT` for a seat other than 6). The `improve` cases take their expectations from the records alone (the build's
  tech, the improvement's validity rules), never from the DLL's own answer.

## 8. Limits (open)

- `sites` judges tiles by what can be built now; techs ahead and trade routes are not counted. Its sort is by food of
  the four best tiles (food first, as food works the tiles); read the other columns before choosing.
- Trade partners are limited to cities we have revealed; the game itself may route to cities we have not seen. The
  buildings that give routes are listed by tech; their other requirements (coast, river, a building first) are not checked.
- Odds are the game's for one attack now; a sequence of attacks (the defender weakened, the next defender) is not modelled.
- A plan runs only the orders its triggers give; anything else it would need (a war, a new contact) it does not answer.
- The `map` of a state is kept only in the last three states; older states keep everything else.
