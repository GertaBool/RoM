# Rule map

The game's rules as nodes and edges: every record the game loads is a node, every field value that names another
record is an edge, and every field is tied to the DLL member it fills and the code that reads that member. Design and
order of work: `DESIGN.md`. Changes this work calls for in gated code, as drafts for review: `DRAFTS.md`. The
game runs that would exercise the rules no saved state reaches, for approval: `RUNPLAN.md`.

## Build

Run from the repository root, with the mod source at the code map's commit (ede81881b7de) and the harness's base-game
XML (`toolchain/harness/setup.sh` makes it):

```bash
python3 rulemap/tool/records.py /root/src/rom/Assets /root/harness-work/btsxml <work dir> <records dir>
```

```bash
python3 rulemap/tool/fields.py <records dir>/records.json /root/src/rom/Assets/CvGameCoreDLL codemap rulemap/map "/root/inputs/drive2/Python (2):/root/inputs/drive2/Python (1)"
```

```bash
python3 rulemap/tool/extract.py <records dir>/records.json rulemap/map /root/src/rom/Assets/Python
```

```bash
python3 rulemap/tool/check.py rulemap/map /root/play/*/play/state.*.json --records=<records dir>/records.json
```

```bash
python3 rulemap/tool/questions.py rulemap/questions.tsv rulemap/map codemap /root/src/rom/Assets/CvGameCoreDLL
```

## Tools

| tool | reads | writes |
|---|---|---|
| `records.py` | the mod's Assets, the base-game XML layer | `records.json`, `files.json` (xmlread.py's), `layers.tsv` (each file: mod or base layer; a base file against gen_bts_xml.py's output), `rereads.tsv` (values read again as the DLL reads them) |
| `fields.py` | records.json, the DLL's read functions, codemap `map/*.tsv`, the mod's Python, the base game's Python (optional: the harness's HARNESS_BASE_PYTHON directories, for the files the mod does not ship) | `map/fields.tsv` (every field: member, readers, class), `map/defines.tsv`, `completeness.tsv` |
| `extract.py` | records.json, `map/fields.tsv`, the mod's `zCivics.py` | `map/nodes.tsv` (node, record type, sources, attributes), `map/edges.tsv` (source, field, target, value) |
| `check.py` | `map/nodes.tsv`, `map/edges.tsv`, `map/defines.tsv`, saved states, each game's scenario (`game.json`), `toolchain/harness/combat.py`, records.json (`--records=`) | the map's answers against the game's, per check, with coverage (printed) |
| `questions.py` | `questions.tsv` (each question with the DLL functions that compute its answer), the code map, `map/fields.tsv`, `map/defines.tsv`, the DLL source | `map/answers.tsv` (per question: every field read by the closure of its functions, or feeding a state member they read, with the reader and the family), `map/answer_state.tsv` (the state members each question reads, with the fields that feed them or 'play'), `map/families.tsv` (each field a question uses: its family, from its nearest reader), `QUESTIONS.md` |

## What it holds (source commit ede81881b7de, records as the harness's game loads them)

- 95 record types read, 2038 fields. Every field has a class (`fields.py` stops if one has none): attribute 744,
  excluded 709 (art, sound, interface, text, hotkeys, load order), edge 230, AI only 104 (every game reader is AI code,
  and no Python rule reads it), unset 88 (applied by game code, no record sets a value), identity 69, python 43
  (applied by no DLL game code, read by the mod's Python), display only 33, not read by the DLL 13, define 4, not a
  member 1.
- Every applied field (edge, attribute, unset, python, AI only: 1209) has the code evidence of its member in
  `fields.tsv` (`match_evidence`: file, tag line, member line, and how the line shows the member takes the tag's value):
  in the same call 971, the same variable 134, written inside the tag's block 98, through a variable derived from it 3,
  a setter given the tag's variable 2, the inner tags of the block 1. None rests on an unchecked match.
- 4843 nodes of 69 record types, 28212 edges of 247 fields, 4 of them Python rules (zCivics.py: Slave Market needs
  Slavery, Manor needs Peasantry, Agora needs Assembly, Statue of Liberty needs Humanistic). An entry that names a record
  with change or modifier values of zero is kept with the node's attributes, not as an edge.
- `completeness.tsv`: every field that is not an edge, attribute, identity, define or AI only, with its reason; the 5
  DLL tags no record carries; the 47 members of info classes filled by no XML tag, by who writes them (read functions
  from other values 21, other code 22, the cache loader only 3, nothing 1; all presentation, counters, font characters
  or command and mission indices); 2 members read by nothing; and the defines no DLL or Python code names in a call
  with a literal name. The code searched is the DLL, the mod's Python, and the base game's Python for the modules the
  mod does not ship (the game loads those: the base options screen reads USE_MODDERS_PLAYEROPTION_1 to 3). 88 defines
  are named only in another quoted string (a lookup by a built name may read them). 58 are named nowhere in that code,
  nor in the BTS SDK's DLL source (/root/src/bts-sdk): only the closed-source executable could read them, or nothing
  does. 51 of the 58 are about display, camera, interface, saving or the version (CAMERA_..., RENDER_..., FLAG_OFFSET_...,
  BUG_..._HOVER_..., QUICKSAVE, MIN_VERSION); 7 name rule values: ADVANCED_START_CULTURE_COST_INCREASE,
  INITIAL_CITY_MAINTENANCE, MAX_CIVIC_OPTIONS, OC_MIN_REV_TREND, OC_THRESHOLD_BIG_INQUISITION_STATE,
  OC_THRESHOLD_SMALL_INQUISITION_STATE, RAND_YIELD_PRESENCE_DIE_ROLLS. Whether the executable reads any of the 7 is
  *open* (it is not on this machine).
- `rereads.tsv` (in the records directory): the 6 field values `records.py` reads again the way the DLL reads them,
  with xmlread.py's value beside the DLL's (Found while building it).

## Questions (stage B)

`questions.tsv` holds 68 questions: the war AI's decision areas in mission.md's order (siege, combat, defence, war
timing, campaign, formations, raids, IDW), then great generals, espionage, naval assault, air, diplomacy, the city
governor, the AI engines (production, founding, operations, strategy, valuation), the economy, and the play screens
(units, reach, picture, operations). Each names the DLL functions that compute its answer, found in the code and
checked against the code map; `questions.py` stops if one is missing. The fields come from the code, not from a list:
the functions' closure through calls that do not change the game's state, the info members it reads, and the record
fields that feed the state members it reads (a promotion's iCityAttack feeds CvUnit::m_iExtraCityAttackPercent, which
CvUnit::cityAttackModifier reads). `QUESTIONS.md` lists, per question, the fields read and fed, the defines, the Python
and the play state.

- 853 of the 1209 applied fields answer at least one question (attribute 519, edge 182, AI only 93, unset 57, python
  2); 290 defines, read by the closures or named in a value they feed; 31 Python calls to 30 functions (canRazeCity is
  called at two places). The game makes 13 of these calls: 5 behind a switch set to 1 (cannotConstruct,
  cannotDoCivic, getBuildingCostMod, getUnitCostMod, getUpgradePriceOverride), 8 with no switch (AI_chooseProduction,
  AI_doWar, one canRazeCity call, doCityCaptureGold, doPillageGold, getConscriptUnitType, getExperienceNeeded, and the
  map script's minStartingDistanceModifier). cannotCreate sits behind USE_CANNOT_CREATE_PROJECT_CALLBACK, which no
  record carries; `CvGlobals::getDefineINT` returns 0 for a name not loaded (CvGlobals.cpp:3109-3114), so the call is
  never made. 711 state members, 442 of them fed by no record (the state layer has to supply them: damage, fortify
  turns, culture level, owner, war and peace, espionage points).
- Three questions are answered by no record field: S3 (a city's defence comes back by the define
  CITY_DEFENSE_DAMAGE_HEAL_RATE per turn when it was not bombarded), W1 (declaring war and making peace: the teams'
  state, and a Python callback switched off) and E3 (espionage points: the player's espionage commerce rate and spending
  weights, both state).
- Families (DESIGN.md section 5), from the role of the nearest reader: AI valuation 246, economy 146, combat 106,
  requirement 91, effect 70, production 67, espionage 59, movement 52, capture and raids 49, unit jobs 48, work 45, free
  things 19, promotion 17, replacement and time 13, war weariness 7, recovery 7, great generals 5. 711 fields have one
  family, 142 more than one; 417 are read by consumers of two or more roles. `families.tsv` lists the roles of each
  field's farther readers beside it. AI valuation and effect (the process functions that apply a record's effects) are
  a field's family only when no consumer of the questions reads it; AI valuation grew from 77 when the AI engine
  questions (Z1 to Z5) were added, since their entry functions are the AI's.

## Checks

`check.py` compares the map's answers with the game's in saved states. Each check's rules are written from the code
beside it (each with its function); a check reports how many states it compared, how many agree, each difference, and
its coverage: the rules that alone decided a result in these states (a wrong rule would show there) and the rules that
decided nothing (not tested by these states). Figures below: all 1318 states in /root/play, the 1120 saved before
2026-12-06 and the 198 of the test runs (section Test runs); in brackets, the test runs alone.

| check | game figure (HarnessPlay.cpp export) | compared | equal | rules tested alone / not tested |
|---|---|---|---|---|
| train | canTrain (CvCity::canTrain) | 3826 city states (457) | all | 14 / 17 |
| promote | promoOptions (CvUnit::canPromote, ready units) | 2620 unit states (198) | all | 8 / 11 |
| ready | promotionReady (CvUnit::testPromotionReady) | 2875 unit states (2875) | all | |
| build | canBuild (CvCity::canConstruct, with RoMGameUtils.cannotConstruct) | 3826 city states (457) | all | 29 / 13 |
| defense | defense, defenseNoBuildings (CvCity::getDefenseModifier) | 3826 city states (457) | all | |
| maintenance | maintenance and its parts, city and player modifiers | 1040 city states (457) | all | |
| growth | growthThreshold (CvPlayer::getGrowthThreshold) | 486 city states (457) | all | |
| birth | xp, promotionsFromXp, cityFreePromotions per trainable unit; each unit's promotions | 4658 entries (4652); 13072 unit states (2919) | all | |
| cost | needed per canTrain and canBuild entry (CvCity::getProductionNeeded) | 7160 unit and 5012 building entries (6837, 4897) | all | |
| plot builds | the map export's builds per plot (CvPlot::canBuild, getBuildTurnsLeft yields) | 21292 plots in 34 states (15693 in 29) | all but 877 not visible in g10's old exports, explained by the copies (below) | 11 / 5 |
| combat records | combat.py reading the map against reading records.json | 422 unit types, 244 promotions, 72 terrains, features and improvements, 9 handicaps, 9 defines | all | every combat field carried by 2 records or more |
| combat | military.attacks odds (CvUnit::getDefenderCombatValues; combat.py with every record read from the map) | 1701 attacks in 17 states (1425 in 14) | all | 28 / 1 field |

The patch tests of fixes 0023 and 0024 (`fixes/ai-crash-guards`, `fixes/carrier-unitai-tag`) later added 33 state files
to /root/play (folders xcar-\*, xmed-\*, xmedf-\*, xnw-\*), 21 of them city states; the figures above leave them out. Over
all 1351 state files, train and build each differ in 8 city states: the 4 of xcar-fix23 and the 4 of xcar-fix24. Their
cities were made before the game was initialized, so no city is a capital (`fixes/carrier-unitai-tag/README.md`) and the
state's resource list, the player's read through the capital (CvPlayer.cpp:5826-5833), is empty. The game reads each
city's own resources (`pCity->hasBonus`, CvPlot.cpp:10418-10431; CvCity::getNumBonuses, CvCity.cpp:11130-11135). With
the empty list the map refuses UNIT_TRANSPORT, UNIT_LANDING_SHIP and UNIT_STEALTH_TORPEDOBOAT (PrereqBonuses BONUS_DIESEL or
BONUS_URANIUM), and so offers UNIT_FLUYT, UNIT_GALLEON and UNIT_TRIREME, which the game refuses: a unit is refused when
every upgrade class leads, at some step, to a unit the city can train (allUpgradesAvailable, CvCity.cpp:2089-2136). The
Fluyt's and the Galleon's one upgrade is UNITCLASS_TRANSPORT; the Trireme's UNITCLASS_SLOOP line needs a resource at
every step, and the step the game finds is UNIT_STEALTH_TORPEDOBOAT. The map also
refuses BUILDING_CANNERY (PrereqBonuses BONUS_IRON, BONUS_ALUMINUM or BONUS_STEEL) and BUILDING_MANHATTAN (PrereqBonuses
BONUS_URANIUM), which the game offers. check.py still decides with the player's list, and reports the resource rules
open in a city the state marks not connected to the capital. Taking those resources as present instead made 20 city
states differ, because offering a unit refuses the units it upgrades from.

- train: tested alone: not the civilization's unit, PrereqTech, PrereqBuilding, iCost -1, allUpgradesAvailable,
  TechTypes, player instances, PrereqBonuses, BonusType, sea unit not coastal, sea unit with no water next to the
  city, bPrereqBonuses, iMinAreaSize (water), bStateReligion (not in the city: the Inquisitor, era test). Not tested:
  HolyCity, PrereqCorporation, one city challenge, no espionage, MaxStartEra, ForceObsoleteTech, the game options, the
  civic rules (PrereqOrCivics), StateReligion, bStateReligion without a state religion, bPrereqReligion,
  PrereqReligion, iMinAreaSize (land), ForceObsoleteUnitClasses, PrereqBuildingClasses. Of these, no unit record
  carries HolyCity, MaxStartEra, ForceObsoleteTech or a land iMinAreaSize above 0, so those rules decide nothing in this
  mod; the game options and the civic rules are carried by UNIT_INQUISITOR and UNIT_LION only. A state without the map
  export (play.sh keeps the map in the last three states only) takes its area sizes, and for bPrereqBonuses its water
  areas' resources, from the game's scenario map, where every state of that game with the export fits the scenario
  (scenario_fits) and every resource those exports show is the scenario's (game_scenario): 46352 decisions by area size
  and 2504 by resources.
- promote: the 10452 unit states with an empty list are not compared. Tested alone: PromotionPrereqOr, UnitCombats,
  PromotionPrereq, TechPrereq, bLeader, StateReligionPrereq, held, no collateral. Not tested: the spy rules,
  bOnlyDefensive, bIgnoreTerrainCost, one move and blitz, interception, the prerequisites' own validity, the
  withdrawal, interception and evasion caps (blitz and interception promotions need Industrial techs).
- ready: experience at least the Python getExperienceNeeded (level^2 + 1, plus (that * the level experience modifier +
  99) / 100 rounded down) and a promotion canAcquirePromotion allows. The Charismatic test (echr, modifier -25) puts
  axemen at levels 1 to 5 around the thresholds: the game makes them ready at 2, 4, 8, 13 and 20 experience, the
  rounded-down rule; rounding toward zero would give 5, 9, 14 and 21 at levels 2 to 5, and no modifier 5, 10, 17 and 26.
  14 unit states are decided by the modifier, all equal. The same scenario without the game's Python (echrn, the
  harness's own rule, DRAFTS.md section 1) gives the same flags in all 17 units. Not compared: 44 units the scenario
  gave experience or levels, in its start-turn state (the scenario sets them after the unit's birth test,
  HarnessScenario.cpp:243-244, and no CvUnit::doTurn has run).
- build: tested alone 29 rules, among them MaxStartEra, HolyCity, iUnitLevelPrereq (the player's highest unit level,
  exported since play-main24), PrereqCorporation from the city's corporations, world wonders per city (14 city states,
  7 buildings; a city holding MAX_WORLD_WONDERS_PER_CITY = 6), land area size (BUILDING_NEWTONS_UNIVERSITY, iMinAreaSize
  20, in a city on a two-plot island) and a corporation's prerequisite bonus (below). Not tested: game options,
  StateReligion, VictoryPrereq, team instances, bPrereqReligion, bStateReligion, the team and national wonders per
  city, latitude, and the Python Copernicus, peak or hill and desert rules. No building record carries a game option,
  bPrereqReligion or a team instance limit; the latitude limits are carried by four Modern buildings only. States
  before play-main23 take a city's corporations as none (30321 city states). Open where the map offered a building:
  water area size in a state without the map export and no fitting scenario (2183), start era not in the state (1280).
- build, corporations: a building that founds a corporation needs the city to have one of the corporation's
  PrereqBonuses (CvCity::canConstruct, CvCity.cpp:2516-2533); check.py left this *open* and the era test showed the map
  offering four such buildings the game refused. It now applies the rule (8 city states, 4 buildings, all equal). Still
  *open* with a prerequisite bonus: whether the corporation is founded or a competing headquarters is in the city (not
  in the state); no state reached that case.
- defense: 457 city states carry the defence damage (all 0); the others equal with no damage.
- maintenance: the parts need the world size and handicap: the scenario's for g9, g10, g11, gtest and the test games,
  and since play-main23 the state's own (193 states, all equal to the scenario's). We Love the King Day is in two city
  states of the new exports: Paros (t10, turn 330) and Eretria (t10d, turn 302), each with population 8, both parts
  above 0 and maintenance 0 (CvCity.cpp:6485). g10's old state at turn 302 shows Eretria with the same figures and no
  flag; the copy t10d, resumed from the turn-300 snapshot to the same state, carries the flag. Colony maintenance in 4
  city states (two cities on the second continent of the era test, with the vassal-states option off), all equal. For
  the games without a scenario, the (world size, handicap) pairs that give every city state: g6b and g8 standard/noble
  only; g6b.lost and g7 several.
- growth: needs the game speed and start era, in 486 city states, all equal taken as human. In the 14 games without
  them, marathon is the only speed that gives every city state.
- birth: (a) 4658 entries (4610 with experience); none has a city free promotion. (b) 13072 unit states hold every promotion
  their unit type and our traits give at birth, and none holds more promotions than its levels buy.
- cost: with the state's speed and start era, at the four start eras. Python modifiers applied in 162 building
  entries (BUILDING_BARRACKS 160, BUILDING_OBELISK 2) and in 2 missionary entries under State Religion; instance
  costs in 211.
- plot builds: 34 states with build lists: g10 states 0 to 2 and g11 states 0 and 1 with the old export; 29 test-run
  states with the new one, which gives a plot not visible a null build list where its owner, improvement or route now
  differ from the row's (5096 plots). Every visible plot equals, builds and yields.
  - In the 29 new states no plot differs: 3907 visible and 11786 not visible plots equal.
  - The 877 that differ are all in g10's three old states (297 at turn 302, 289 at turn 303, 291 at turn 304). Three
    copies of g10 resumed on the new build from its turn-300, turn-303 and turn-304 snapshots (t10d, t10c, t10b) reach
    the same states (resume.py: every column but the build list equal) and differ on no plot; there the game's list of
    each such plot is null, so each of the 877 is a plot whose owner, improvement or route changed since the seat last
    saw it. The 9 cottage plots and 3 route yields that differ belong to these plots.
  - Irrigation carried from plot to plot: 4 decisions on visible plots (the era test's farms in a chain from a river,
    TECH_WATERWORKS), all equal. Open: 1224 answers where a neighbour is not in the export; the game offers the build on
    none.
  - Tested alone: PrereqTech, nothing makes it valid, bWater, bRequiresFlatlands, bRequiresFeature, bRequiresIrrigation,
    the feature's tech, PrereqNatureYields, the feature's bNoImprovement (FEATURE_OASIS), same last upgrade, the plot
    improvement's bPermanent (IMPROVEMENT_EXPLORETEMPLE). Not tested: city, impassable, bNoFreshWater (no record
    carries it), bRequiresRiverSide, already there.
- combat: 1701 attacks: g10 states 0 to 2 (276) and the test runs (1425: t10, the copies t10b, t10c and t10d, and the
  combat test ecmb). Since play-main23 each attack names its defender, and all 1425 equal with it. In g10's old states
  21 attacks fit more than one defender of the same type, 7 per state; in all 21 the game's odds are those against the
  candidate the attacker has the lowest odds against, and the copies' states at turns 302, 303 and 304 hold the same
  attacks with the defender named, all equal. The combat test (below) puts 29 attackers next to 16 defenders on forest,
  jungle, hills, hills with forest, across a river, in a walled city, on desert, marsh and plains, with promotions and
  units chosen for the fields no game state had tested, barbarians and animals among the defenders (157 attacks
  against the barbarian player, 76 against animals; check.py now takes a defender of player 50 as barbarian and a unit
  type with bAnimal as an animal, and the play seat as human). Fields that changed some attack's odds when left out:
  all 28 but bAmphib. bAmphib cannot be tested with this export: it lists no attack of a unit on a transport
  (HarnessPlay.cpp militaryJson skips them).
- combat records: combat.py reads the same values from the map as from records.json for every unit type alone (422),
  every promotion on one carrier unit (244), every terrain's and feature's defence and every improvement's defence
  modifier (72), the handicaps' animal and barbarian bonuses (9) and the 9 combat defines.

## Test runs (2026-12-06)

Copies and new game folders only; the real games are untouched. Builds /root/build/play-main23 (the drafts of
DRAFTS.md sections 1 and 4) and play-main24 (section 8 added). play-main24 was rebuilt after the first runs with the
duplicate maintenance modifier taken out (below); t10, t10b, t10c, emed, eren and eind ran on the earlier build and
carry the duplicate. The states are in /root/play; the scenario writers are in the session's scratchpad (mkcombat.py,
mkcharis.py, mkera.py).

| game | what | seat | turns | states |
|---|---|---|---|---|
| t10 | g10 resumed from its turn-304 snapshot on play-main23, then ended turn by turn (`end`) | 0 (Greece, at war) | 304 to 330 | 27 |
| t10b, t10c | g10 resumed on play-main24 from its turn-304 and turn-303 snapshots, one view each | 0 | 304; 303 | 1 each |
| t10d | g10's turn-300 snapshot resumed with the orders of play.prev5 replayed to turn 302 | 0 | 300 to 302 | 7 |
| emed, eren, eind | greco-huge, start era Medieval, Renaissance, Industrial, 50 turns | 1, 2, 1 | 0 to 50 | 50, 52, 52 |
| ecmb | combat test: 14 x 9 map, the seat's two stacks among one defender per plot, war declared by order | 0 | 0 | 2 |
| echr, echrn | Charismatic test (Brennus): 17 axemen at levels 1 to 5, one turn ended; echrn without the game's Python | 0 | 0 to 1 | 2 each |
| eera | era test: Renaissance start, state religion, holy city, wonders, two continents, an island, farm chain | 0 | 0 to 1 | 2 |

The later-era starts are greco-huge with the GAME line's era changed and, per player, the era's starting defence units
and workers added (iStartingDefenseUnits and iStartingWorkerUnits of CIV4EraInfos.xml); a scenario start adds none, and
without them the Medieval start crashed (below). The test maps carry water: a map without any crashed at the end of the
first turn (below).

## Found while building it

- records.json held the mod's XML only. The game also loads the base game's files for everything the mod does not ship:
  31 record types were missing, among them HurryInfo, UpkeepInfo, VoteSourceInfo, GoodyInfo, DomainInfo,
  EmphasizeInfo, ClimateInfo, SeaLevelInfo. `records.py` adds that layer; the mod's records are unchanged by it.
- In the harness's base layer, `GameInfo/CIV4UpkeepInfo.xml` has population/city percents 8/40, 12/50, 16/60; its
  generator (`gen_bts_xml.py`) writes 5/50, 10/100, 15/150. The game files the user supplied have the harness's values
  (`/root/inputs/drive2/XML (1)/GameInfo (1)/CIV4UpKeepInfo.xml`): the base layer is the game's file, the generator's
  output is not used.
- **xmlread.py reads two kinds of value otherwise than the DLL.** (1) Repeated child tags: the DLL's list readers
  (`CvXMLLoadUtility::SetVariableListTagPair`) ignore the child's tag name and take, per child, its first and next
  element; xmlread keys by tag name and drops a child whose tags differ from the others. (2) Merging a module's record
  into the base record: the DLL copies an array element by element where the module's value is not the default
  (copyNonDefaults); xmlread merges lists keyed by their first value, which drops a repeated scalar. `records.py` now
  reads both the DLL's way and lists each in `rereads.tsv`. Values that changed:
  - BONUS_FUR YieldChanges: xmlread [0, 1] (1 production), the DLL [0, 0, 1] (1 commerce). BONUS_IVORY and BONUS_WHALE
    change only in length.
  - PROMOTION_ANTIBIOLOGICAL UnitCombats: two of its eight children are `UnitCombatMod` (UNITCOMBAT_WHEELED with
    iUnitCombatMod 35, UNITCOMBAT_TRACKED with 20) among `UnitCombat` children with bUnitCombat. The DLL reads them as
    the pair (combat type, bool from '35' or '20'). The file breaks its schema here: CIV4UnitSchema.xml:918-920 allows
    only `UnitCombat` children in `UnitCombats`. The harness's string-to-bool gives false (engine.cpp isTrue), so the
    promotion is not open to wheeled and tracked units there. The text is turned into a bool by the executable
    (CvXMLLoadUtility::GetNextXmlVal calls GetLastNodeValue, closed source), which is not on this machine: what the
    game gives is *open*. The
    promotion needs TECH_BIOLOGICAL_WARFARE; wheeled and tracked units come from the Industrial era on (UNIT_JEEP:
    TECH_MACHINE_TOOLS; UNIT_EARLY_TANK: TECH_ARMORED_VEHICLES), so no saved state reaches it.
  - BUILDING_ROMAN_DEPOT and BUILDING_PRAEFECTURA_ANNONAE Flavors: FLAVOR_MILITARY 5, where xmlread had FLAVOR_GROWTH 5
    (AI only).
- **questions.py gave run-dependent output.** It walked a closure's members as a Python set, whose order changes from
  run to run with string hashing, and listed a fed field with the first member that fed it: two runs differed in 84
  lines of QUESTIONS.md (the member shown, not the fields or counts). It now walks them in a fixed order; two runs with
  different hash seeds give the same files.
- **extract.py dropped entries given as a list of lists** (HandicapInfo FreeTechs and AIFreeTechs, ImprovementInfo
  BonusTypeStructs): they are now edges (6, 10 and 210).
- CvCity::canTrain does not offer a unit when every upgrade path of it leads to a unit the city can train
  (`allUpgradesAvailable`). The Javelineer's upgrade class is UNITCLASS_SPEARMAN; in the saved states the Javelineer and
  the Spearman (PrereqTech TECH_METAL_CASTING) are never offered together (2105 city states with the Javelineer, 1264
  with the Spearman).
- UNIT_TRADE_CARAVAN and UNIT_TRADE_MERCHANT_MAN: iMaxPlayerInstances 5, counted as units of the class plus train
  orders queued in our cities.
- UNIT_GALLEY and UNIT_TRIREME: iMinAreaSize 20 (an adjacent water area of 20 tiles or more); UNIT_WORKBOAT:
  bPrereqBonuses (the adjacent water area must hold a resource).
- USE_CAN_TRAIN_CALLBACK and USE_CANNOT_TRAIN_CALLBACK are 0: Python is never asked about training.
- **UNIT_SETTLER has iCost 0,** the only unit with it. Its production need is the extra cost set for every class whose
  unit can found a city (CvPlayer::getNewCityProductionValue: the start-era buildings, the advanced start city cost,
  the new city's population); the cost check equals the game with that rule. `toolchain/harness/reach.py` skipped
  every unit with iCost 0 or less, so the reach screen never listed the Settler; it now skips iCost below 0 only and
  prints the need a city lists (`DRAFTS.md` sections 2 and 7, applied to the working tree).
- **SpecialUnitInfo: tag name mismatch.** `CvSpecialUnitInfo::read` reads `CarrierUnitAITypes` (CvInfos.cpp:7122);
  the XML and its schema use `CarrierUnitAIs` (4 records set it). The flag list is filled with false when its tag is
  absent (CvXMLLoadUtilitySet.cpp:3095-3096), so `isCarrierUnitAIType` is false for every special unit type. Its one
  game reader is `CvPlayerAI::AI_unitValue` (CvPlayerAI.cpp:11821), and only as a fallback: the function first accepts
  any role the unit lists in its own UnitAIs (`bValid = getUnitAIType(eUnitAI)`, CvPlayerAI.cpp:11445), and the switch
  with the flag runs only for roles the unit does not list. Of the 26 loaded units with special cargo and iCargo above
  0, 25 list every role their cargo's flags name (the Caravel, China Junk, Brigantine, Ironclad and submarines list
  UNITAI_MISSIONARY_SEA and UNITAI_SPY_SEA; the carriers list UNITAI_CARRIER_SEA). The one pair the flags would add
  is UNIT_STEALTH_TORPEDOBOAT for UNITAI_MISSILE_CARRIER_SEA (records.json; `fixes/carrier-unitai-tag/README.md`).
  The harness agrees: play-main24 rates the Caravel 1451 for UNITAI_MISSIONARY_SEA and UNITAI_SPY_SEA in eren's
  state 48 (`aiUnitValue`). An earlier version of this entry said the AI rates every unit 0 in these four roles; that
  was read from the switch alone and is wrong. The base SDK copy on this machine
  (/root/src/sdk-mz/CvGameCoreDLL/CvInfos.cpp:5189) reads the same tag, and both base XML copies use CarrierUnitAIs:
  the mismatch is in the base code too.
- ImprovementInfo iPillageGold is read in the DLL only by AI code; the gold a pillage gives comes from Python
  (`CvUnit::pillage` calls `doPillageGold`, CvUnit.cpp:5483; RoMGameUtils.doPillageGold reads getPillageGold).
- **Python rules the game always calls, outside the records.** The mod routes the callbacks through BUG's dispatcher,
  which binds every callback the mod does not handle to the base game's CvGameUtils (BugGameUtils.py:158-162) or to a
  default it sets itself (AI_chooseProduction and AI_doWar: False, so the AI goes on; BugGameUtils.py:202-204). A copy
  of the base file on this machine (/root/src/sdk-mz/Assets/Python/CvGameUtils.py:402-413) gives the experience for a
  level as level^2 + 1, raised by the player's level experience modifier, rounded up. The harness answered
  getExperienceNeeded with level^2 + 1 and no modifier (toolchain/harness/engine.cpp:540-544); the working tree's
  harness applies the modifier the same way (DRAFTS.md section 1). One record sets the
  modifier: TRAIT_CHARISMATIC, iLevelExperienceModifier -25. The game's Python the user supplied (`/root/inputs/drive2/
  Python (2)/CvGameUtils.py:402-415`) has the same rule as the copy; the older `Python (1)` has no
  getExperienceNeeded. Our leader was Cyrus (Charismatic) in g3b to g3e; the birth check found no saved state where the two
  rules give other levels. The Charismatic test (Checks, ready) shows the game applying the modifier, rounded up, at
  levels 2 to 5, and the working tree's harness giving the same flags without the game's Python. The harness's other answers equal the base or mod Python in the states played: canRazeCity
  true, getConscriptUnitType -1 (base), cannotDoCivic nothing (zCivics configures no civic rule),
  getUpgradePriceOverride -1 (RoMGameUtils returns -1 without TECH_RAPID_PROTOTYPING and the Replicators resource),
  AI_chooseProduction and AI_doWar 0 (BUG's False). minStartingDistanceModifier is asked of the map script, not the
  game module; the harness does not handle it, so the call reports no answer and the start distance is not changed.
- `CvGlobals::getUSE_USE_CANNOT_SPREAD_RELIGION_CALLBACK` (the name doubled) reads the define
  USE_CANNOT_SPREAD_RELIGION_CALLBACK (CvGlobals.cpp:2983): no effect.
- VoteSourceInfo ReligionYields is loaded with `SetCommerce` (an array sized for the 4 commerce types) and read by yield
  index (3 yields): one unused slot, no other effect.
- The map export takes a plot not visible now as last seen (owner, improvement, route: CvPlot::getRevealed...), while
  the build list beside it is computed from the plot now (plot builds, above). A screen reading the export's builds for
  such a plot reads a list that does not match the plot's other columns. Since play-main23 the export writes null there
  (DRAFTS.md section 4); resume.py accepts that change when it resumes a game written before (section 6).
- **check.py compared eras in the wrong order.** It took ERA in nodes.tsv order, which is sorted by name (ANCIENT,
  CLASSICAL, FUTURE, INDUSTRIAL, MEDIEVAL, MODERN, RENAISSANCE, TRANSHUMAN), while the game compares EraTypes, the load
  order. Every era comparison past Classical was wrong: MaxStartEra in train and build, FreeStartEra in the new city
  value (the Settler's and colonists' cost), the AI's growth per era, and the era alternatives of PrereqBuildingClasses.
  The Industrial run showed it: 5 buildings with MaxStartEra Medieval or Renaissance offered by the map, and
  UNIT_COLONIST and UNIT_ROMAN_COLONIST 1170 hammers short. The saved states hold Ancient and Classical only, where both
  orders agree, so no earlier result changes. extract.py now keeps each record's index (`_index`, the type's enum value
  as the game loaded it) as an attribute and check.py sorts the eras by it; the map is otherwise unchanged (edges
  byte-identical, questions.py's output identical).
- **The mod's AI divides by zero for a player with no attack or defence units.** CvPlayerAI::AI_unitValue, valuing a
  unit with bombard or collateral damage for UNITAI_ATTACK_CITY, divides by the number of the player's attack and
  defence units (CvPlayerAI.cpp:12048: iNumOffensiveUnits + iNumDefensiveUnits). The Medieval start with only the
  scenario's scout and settler crashed there after the seat founded its city (wine: integer divide by zero at
  CvGameCoreDLL+0x1E488A; the address lies in AI_unitValue's code in CvPlayerAI.obj). The Ancient start of g10 and g11
  gives the same units and did not crash: reading, not checked, no player could then train a bombard or collateral unit
  (the Ram needs a tech) while it had no attack or defence unit. A start without a scenario and without advanced
  start gives each player city defence units: the start era's count plus the handicap's, plus the AI handicap's for a
  player who is not human (CvPlayer.cpp:1900-1911). So the case needs a scenario, an advanced start (which gives none,
  CvPlayer.cpp:1851), or a player that loses all such units.
- The export draft first wrote the city's maintenance modifier twice (`maintModifier` and `maintenanceModifier`, both
  CvCity::getMaintenanceModifier, equal in all 383 city states); the second is taken out of play-main24, rebuilt after the test runs.
- **A map without water crashes the play build's AI.** CvCityAI::AI_chooseProduction takes, for a city with no water
  area, GC.getMap().findBiggestArea(true) and passes it to AI_totalWaterAreaUnitAIs(.., UNITAI_SETTLER_SEA) without a
  test (CvCityAI.cpp:986 in the play build's source, the same in /root/src/rom and in the base BBAI copy); on a map
  with no water it is null, and CvPlayerAI::AI_totalAreaUnitAIs reads through it (wine: page fault at
  CvGameCoreDLL+0x1300, a CvArea accessor; the callers named by the object files' symbols). The played games' maps
  have water; the test maps carry a coast row.
- **A scenario's cities get no Palace and no capital unless their CITY line lists them.** HarnessScenario.cpp
  creates the cities before `setFinalInitialized(true)`, and `CvCity::init` gives the civ's free building classes
  (the Palace) only to a first city after it (CvCity.cpp:311-325); buildings the player gets free in every city
  come at once (`isBuildingFree`, CvCity.cpp:277-279). combat-test and charis-test (2 cities each) list no Palace;
  era-test lists one in 1 of its 9 cities. Their states agree with the checks as the game computed them, but these
  rules run there only in their no-capital form:
  - Distance maintenance takes the distance to the nearest government centre. With none, it takes the distance
    to the player's farthest city (CvCity.cpp:6546-6554).
  - The player's available resources are those of the capital's plot group. With no capital they are 0
    (CvPlayer.cpp:5826-5833).
  - The connection to the capital (CvCity.cpp:5883).

  155 of the 422 units in the records name a PrereqBuilding. A city trains such a unit only when it holds that
  building, unless the building's special building type is not required for the player (CvCity.cpp:1987-1996).
  Units whose building the CITY lines do not list are therefore not exercised. Which of the results above rest
  only on these states is *open*.
- **A scenario's unit levels and experience come after the unit's birth test.** HarnessScenario.cpp sets them after
  initUnit (lines 243-244), and CvUnit::setExperience does not test readiness (CvUnit.cpp:11336-11347); the flag is
  first set at the start of the unit's first doTurn (CvUnit.cpp:824). check.py's ready check leaves such units out at the scenario's start turn.
- **Corrections to the earlier readings.** g10's turn 302 was described as having no snapshot to resume from; it has one
  at turn 300 (run.jsonl.t300) and the orders since in play.prev5, from which t10d was resumed. With it the 297 plots,
  the 7 attacks and Eretria's day at turn 302 are checked, not read.
- resume.py's test for a running harness matches any process whose command line holds both `harness.exe` and the game
  folder's name, the shell that runs resume.py included when its command names both: run it in a command of its own.

## Limits

- Families are assigned for the 853 fields the questions use (`families.tsv`); the other applied fields keep their
  field names as edge types. A family is the role of the question function that reads the field first, given by name
  in `questions.py` (FAMILY); it says which rule reads the field, not every use.
- The question closures follow calls whose function names do not mark a change of state (set, change, do, ...; the
  list is in `questions.py`). A computation inside a function so named is reached only by naming it in the question
  (CvCity::changeDefenseModifier holds the bombard arithmetic, so S1 names it) or a line range of it
  (CvCity::doTurn:1235-1239). The feeds are read statement by statement, and one step back through a local variable
  the written value names; a value decided by a loop's control flow (the culture level) is listed as play state.
- edge or attribute is decided by the values: a field whose values name records is an edge. Fields no record sets are
  `unset`.
- 'AI only' rests on the code map's readers: a field read through a function the code map does not resolve would be
  missed.
- The rules check.py applies are written by hand from the code (its docstring names each function); the check is what
  holds them to the game.
- What comes next, and in what order: DESIGN.md section 12.
