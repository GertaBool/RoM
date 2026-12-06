<!-- Rendered by method/docs.py from report.md.in. Do not edit; edit the template. -->
# Resource and trade networks: what the game does, what the agencies offer, and what the AI could do with it

Method: `method/docs/data-protocol.md`. Every number below comes from `networks.fig.json`, written by
`networks.py` from the harness state files of the g10 line, `records.json` and the human's command logs. The network
rules are in `netmodel.py`; each is cited to the DLL source through the code map (map commit `ede81881b7de`). Facts
come first (section 1 to section 7). Readings come in section 8, each with the facts it rests on and what would
contradict it. The research on agency and open-source tools is in section 9; the uses for the AI, the optimisations
and how I would play are in section 10 to section 12. Unknowns are marked *open* and collected in section 13.

## 1. Questions and their sources

| Question | Source |
|---|---|
| Which plots carry a player's resources, and which links join them? | DLL: `CvPlot::isTradeNetwork`, `isBonusNetwork`, `isTradeNetworkConnected`, read through the code map (section 3) |
| Does a model of those rules reproduce the game? | The state files: each city's `connectedToCapital` and the player's resource list `me.bonuses` (section 4) |
| Which single plot, route or improvement, if lost, cuts a city or a resource from the capital? | The validated model on the state files (section 5) |
| Which war with a third player would cut the network? | The same, with all of that player's plots removed (`isTradeNetwork` is false at war) |
| How many plots must be lost before each city is cut? | Max flow on the model's graph (Menger's theorem) |
| What do the rivals' networks look like, as far as the seat can see? | The model run for each rival over the revealed plots, with each rival's own war list |
| How does the AI choose what to pillage? | DLL: `CvUnitAI::AI_pillage`, `AI_pillageValue` (section 3.4) |
| How often does the human pillage, plunder or build routes? | `games/game*/human_commands.csv` (section 5.6) |
| What have intelligence agencies and open-source investigators published for graphing resource and logistics networks? | Their code repositories and papers, and the operations-research literature (section 9) |

No question needed a new DLL build. The state files were already exported; the model and the analysis are Python.

## 2. Setup

- **Game:** the harness game g10 and its copies: `t10d` replays it from its own snapshot, `t10` is a copy resumed
  further. State files: 8 (turns 300 to 330). The real games were only read.
- **Settings:** WORLDSIZE_HUGE, GAMESPEED_MARATHON, HANDICAP_NOBLE; options NO_BARBARIANS, NO_VASSAL_STATES, NO_EVENTS, NO_REVOLUTION, LIMITED_RELIGIONS, NO_BARBARIAN_CIV, NO_TECH_DIFFUSION, DYNAMIC_CIV_NAMES.
- **Map:** 9309 plots, of which the seat had revealed 2014 at turn `304` and
  2208 at turn `330`. Plots never revealed are not in the state files.
- **Seat:** player 2, capital KNOSSOS, 8 cities at turn `330`. At war with player
  17 at turn `304` and with player 17 at turn `330`.

## 3. The game's rules

### 3.1 Which plots carry the network

For a team, a plot carries the trade network (`CvPlot::isTradeNetwork`, `CvPlot.cpp:4059-4082`) unless

- the team is at war with the plot's owner,
- an enemy ship blockades the plot,
- the plot is impassable (a peak, or impassable terrain or feature: `CvPlot::isImpassable`, `CvPlot.cpp:4207-4217`)
  and is not a river the team can trade along, or
- the plot is unowned and the team has not revealed it.

If none of these holds, the plot carries the network if it is a bonus network plot (`CvPlot::isBonusNetwork`,
`CvPlot.cpp:4036-4051`): it has a route, or it is a river network plot (`isRiverNetwork`, `CvPlot.cpp:3994-4006`: a
river, and the team has river trade or owns the plot), or it is network terrain (`isNetworkTerrain`,
`CvPlot.cpp:4017-4026`: the team's techs open the terrain to trade, or it is water the team owns). River trade and
terrain trade come from techs (`CvTeam::processTech`, `CvTeam.cpp:6886-6897`; TechInfo `bRiverTrade`,
`TerrainTrades`). In the records, TECH_SAILING opens rivers and coast, TECH_NAVIGATION opens ocean.

### 3.2 Which neighbours are linked

`CvPlot::isTradeNetworkConnected` (`CvPlot.cpp:4090-4164`) links two adjacent plots when both have routes; when one
is the team's city and the other is network terrain; when both are network terrain; and through a river connection
(`CvPlot::isRiverConnection`, `CvPlot.cpp:1724-1756`) between river plots or between a river plot and network terrain.
The plot groups are the connected sets these links make (`CvPlot::updatePlotGroup`, `CvPlot.cpp:7096-7175`).

### 3.3 How resources reach a city

- A resource counts in the group of its plot's owner (`CvPlot::updatePlotGroupBonus`, `CvPlot.cpp:1281-1323`) when the
  owner has the resource's TechCityTrade, the plot is a city or carries an improvement that trades the resource
  (ImprovementInfo `BonusTypeStructs`, `bBonusTrade`), and the plot is a bonus network plot.
- A city's buildings add free resources (`CvCity::processBuilding`, `CvCity.cpp:4449-4452`): the building's FreeBonus,
  times `CvGame::getNumFreeBonuses` (`CvGame.cpp:4257-4266`), which is the building's `iNumFreeBonuses`, or the world
  size's `iNumFreeBuildingBonuses` (7 here) when that is `-1`.
- The player's resource list is the capital's group (`CvPlayer::getNumAvailableBonuses`, `CvPlayer.cpp:5826-5833`);
  a city trains with what its own group holds (`CvPlot::canTrain` calls `pCity->hasBonus`, `CvPlot.cpp:10418-10431`).
- A ship on a plunder mission blockades the water plots of its own water area within `SHIP_BLOCKADE_RANGE`
  (3 in the records) by path distance, for every team it is at war with
  (`CvUnit::updatePlunder`, `CvUnit.cpp:5650-5731`), and the game then recomputes the plot groups.

### 3.4 How the AI chooses what to pillage

- `CvUnitAI::AI_pillage` (`CvUnitAI.cpp:16918-16942`) looks at every plot of the map, but only at enemy-owned plots
  worked by a city (`getWorkingCity() != NULL`), never in the city the area's attack targets, never with a visible
  enemy unit, and not if another of its groups already goes there. It divides the value by `iPathTurns + 1`.
- `CvUnitAI::AI_pillageValue` (`CvUnitAI.cpp:23622-23751`):
  - a route plot: `iValue++`, plus `iBonusValue * 4` for a resource on the plot (`iBonusValue` is the owner's
    `AI_bonusVal`);
  - `+= 10` for each adjacent city and `+= 2` for each adjacent land plot without a route, with the neighbours
    taken around the *unit's* position (`plotDirection(getX_INLINE(), getY_INLINE(), …)`, `CvUnitAI.cpp:23679-23697`),
    not around the candidate plot, so these terms add the same amount to every candidate;
  - an improvement on a worked plot: its yield changes weighted `* 5` (food), `* 4` (production) and `* 3`
    (commerce), plus its pillage gold, plus `iBonusValue * 4` if it trades the resource, and that term `*= 2` when the
    plot is connected to the owner's capital and is the only connected source of that resource
    (`getPlotGroupConnectedBonus == 1`, `CvUnitAI.cpp:23741`).
- So the AI knows when an improvement is the last source of a resource. It does not know when a route plot is the
  last link between two parts of a network. It never considers route plots outside every city's worked radius,
  which is where the links between cities often run.

## 4. The model and its check

`netmodel.py` applies section 3.1 to section 3.3 to a state file. It takes blockades as none (the state files do
not record them) and a fort-like improvement (`bActsAsCity`) as a city of its plot's team. The check compares, in
every state file with cities, each city's `connectedToCapital` with the model's groups, and the count of each
resource type in the capital's group with the game's list.

| state | turn | cities | connection agrees | resource types | counts equal |
|---|---|---|---|---|---|
| t10d/0 | 300 | 8 | 8 | 9 | 9 |
| t10d/1 | 301 | 8 | 8 | 9 | 9 |
| g10/0 | 302 | 8 | 8 | 10 | 10 |
| g10/1 | 303 | 8 | 8 | 11 | 11 |
| g10/2 | 304 | 8 | 8 | 11 | 11 |
| t10/24 | 328 | 8 | 8 | 12 | 12 |
| t10/25 | 329 | 8 | 8 | 12 | 12 |
| t10/26 | 330 | 8 | 8 | 12 | 12 |
| t10d/6 | 302 | 8 | 8 | 10 | 10 |
| t10c/0 | 303 | 8 | 8 | 11 | 11 |
| t10b/0 | 304 | 8 | 8 | 11 | 11 |
| eera/1 | 1 | 7 | 7 | 0 | 0 |
| eind/51 | 50 | 1 | 1 | 0 | 0 |
| emed/49 | 48 | 1 | 1 | 0 | 0 |
| eren/51 | 50 | 1 | 1 | 1 | 1 |

*cities at save; who: the seat of each state; turn: per row; rows counted: None; source: harness state file (map export, turn shown) and netmodel.py; resource columns are resource types. Every value counted (15).*

Cities agreeing: 98 of 98. Resource counts equal: 119 of
119, over 15 states. Pairs of plots where the link test differs by direction:
0, so the network is an undirected graph.

## 5. Description

### 5.1 The seat's network, by turn

| turn | capital group | articulation | articulation that cut | of them water | seat land | other owner | unowned | route plots | route cuts | route cuts a city | improvement single source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 300 | 1078 | 46 | 0 | 0 | 0 | 0 | 0 | 116 | 1 | 0 | 4 |
| 301 | 1078 | 46 | 0 | 0 | 0 | 0 | 0 | 116 | 1 | 0 | 4 |
| 302 | 1079 | 47 | 1 | 0 | 1 | 0 | 0 | 117 | 1 | 0 | 4 |
| 303 | 1079 | 47 | 1 | 0 | 1 | 0 | 0 | 117 | 1 | 0 | 4 |
| 304 | 1079 | 47 | 1 | 0 | 1 | 0 | 0 | 117 | 1 | 0 | 4 |
| 328 | 1084 | 39 | 1 | 0 | 1 | 0 | 0 | 136 | 0 | 0 | 3 |
| 329 | 1082 | 39 | 1 | 0 | 1 | 0 | 0 | 136 | 0 | 0 | 3 |
| 330 | 1082 | 39 | 1 | 0 | 1 | 0 | 0 | 137 | 0 | 0 | 3 |

*distinct plots; who: the seat (player 2); turn: 300-330; rows counted: None; source: netmodel.py over the state files; networks.py seat_cuts. Every value counted (8).*

| turn | links | links in capital group |
|---|---|---|
| 300 | 4062 | 2777 |
| 301 | 4063 | 2777 |
| 302 | 4065 | 2778 |
| 303 | 4071 | 2778 |
| 304 | 4087 | 2778 |
| 328 | 4468 | 2811 |
| 329 | 4484 | 2803 |
| 330 | 4493 | 2803 |

*links; who: the seat (player 2); turn: 300-330; rows counted: None; source: netmodel.py: pairs passing CvPlot::isTradeNetworkConnected. Every value counted (8).*

The groups outside the capital's are small sets of owned water or river plots that touch nothing else:
26 groups in all at turn `304`, 29 at turn `330`.

### 5.2 Resources, and what single cuts take away

| turn | types | count | types one plot cut removes | types one route pillage removes | types one improvement pillage removes | unit types that lose a need |
|---|---|---|---|---|---|---|
| 300 | 9 | 18 | 0 | 1 | 4 | 0 |
| 301 | 9 | 18 | 0 | 1 | 4 | 0 |
| 302 | 10 | 20 | 1 | 1 | 4 | 0 |
| 303 | 11 | 21 | 1 | 1 | 4 | 0 |
| 304 | 11 | 21 | 1 | 1 | 4 | 0 |
| 328 | 12 | 32 | 1 | 0 | 3 | 0 |
| 329 | 12 | 32 | 1 | 0 | 3 | 0 |
| 330 | 12 | 32 | 1 | 0 | 3 | 0 |

*resources; who: the seat (player 2); turn: 300-330; rows counted: None; source: netmodel.py; the last column is unit types (UnitInfo BonusType, PrereqBonuses) among the cities' canTrain lists. Every value counted (8).*

| resource | count in capital group |
|---|---|
| BONUS_ALCOHOL | 7 |
| BONUS_CLAM | 1 |
| BONUS_COPPER | 2 |
| BONUS_CORN | 2 |
| BONUS_COW | 3 |
| BONUS_GOLD | 1 |
| BONUS_HORSE | 8 |
| BONUS_IRON | 1 |
| BONUS_OLIVES | 2 |
| BONUS_PIG | 1 |
| BONUS_SHEEP | 2 |
| BONUS_STONE | 2 |

*resources; who: the seat (player 2); turn: 330; rows counted: None; source: netmodel group_bonuses (equals me.bonuses, see validation). Every value counted (12).*

| BonusInfo | Fields set (records.json) |
|---|---|
| BONUS_ALCOHOL | `BonusClassType` BONUSCLASS_GENERAL; `Rands` {"iRandApp1":0,"iRandApp2":0,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_FERMENTATION; `iHappiness` 1; `iMaxLatitude` 90; `iMinAreaSize` -1; `iPlacementOrder` -1 |
| BONUS_CLAM | `BonusClassType` BONUSCLASS_SEAFOOD; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechReveal` TECH_FISHING; `TerrainBooleans` [{"TerrainType":"TERRAIN_COAST","bTerrain":true}]; `YieldChanges` [1,0,0]; `bNormalize` True; `iConstAppearance` 50; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 10; `iPlacementOrder` 7; `iTilesPer` 32; `iUnique` 1 |
| BONUS_COPPER | `BonusClassType` BONUSCLASS_RUSH; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true},{"FeatureType":"FEATURE_FOREST","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bFeatureTerrain":true},{"TerrainType":"TERRAIN_TUNDRA","bFeatureTerrain":true}]; `Rands` {"iRandApp1":10,"iRandApp2":10,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_MINING; `TechReveal` TECH_METAL_CASTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true},{"TerrainType":"TERRAIN_DESERT","bTerrain":true},{"TerrainType":"TERRAIN_TUNDRA","bTerrain":true},{"TerrainType":"TERRAIN_SNOW","bTerrain":true}]; `YieldChanges` [0,1,0]; `bFlatlands` True; `bHills` True; `bNoRiverSide` True; `iAITradeModifier` 10; `iConstAppearance` 100; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 1; `iPlayer` 50; `iTilesPer` 128 |
| BONUS_CORN | `BonusClassType` BONUSCLASS_GRAIN; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_AGRICULTURE; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 4; `iTilesPer` 16 |
| BONUS_COW | `BonusClassType` BONUSCLASS_LIVESTOCK; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 3; `iPlacementOrder` 4; `iTilesPer` 16 |
| BONUS_GOLD | `BonusClassType` BONUSCLASS_LUXURY; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true},{"FeatureType":"FEATURE_FOREST","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_PLAINS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_MINING; `TechReveal` TECH_MINING; `TerrainBooleans` [{"TerrainType":"TERRAIN_PLAINS","bTerrain":true},{"TerrainType":"TERRAIN_DESERT","bTerrain":true}]; `YieldChanges` [0,0,1]; `bArea` True; `bHills` True; `bNormalize` True; `iAITradeModifier` 25; `iConstAppearance` 80; `iGroupRand` 25; `iGroupRange` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 2; `iPlayer` 100; `iUnique` 2 |
| BONUS_HORSE | `BonusClassType` BONUSCLASS_RUSH; `Rands` {"iRandApp1":10,"iRandApp2":10,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true},{"TerrainType":"TERRAIN_TUNDRA","bTerrain":true}]; `YieldChanges` [0,1,0]; `bFlatlands` True; `bNoRiverSide` True; `iConstAppearance` 100; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 1; `iPlayer` 100; `iTilesPer` 256; `iUnique` 6 |
| BONUS_IRON | `BonusClassType` BONUSCLASS_RUSH; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true},{"FeatureType":"FEATURE_FOREST","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bFeatureTerrain":true},{"TerrainType":"TERRAIN_TUNDRA","bFeatureTerrain":true}]; `Rands` {"iRandApp1":10,"iRandApp2":10,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_MINING; `TechReveal` TECH_IRON_WORKING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true},{"TerrainType":"TERRAIN_DESERT","bTerrain":true},{"TerrainType":"TERRAIN_TUNDRA","bTerrain":true},{"TerrainType":"TERRAIN_SNOW","bTerrain":true}]; `YieldChanges` [0,1,0]; `bFlatlands` True; `bHills` True; `bNoRiverSide` True; `iAITradeModifier` 10; `iConstAppearance` 100; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlayer` 100; `iTilesPer` 128; `iUnique` 7 |
| BONUS_OLIVES | `BonusClassType` BONUSCLASS_GENERAL; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true},{"FeatureType":"FEATURE_FOREST","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_BRONZE_WORKING; `TechReveal` TECH_NATUROPATHY; `YieldChanges` [0,0,1]; `bArea` True; `bFlatlands` True; `bHills` True; `bNormalize` True; `iAITradeModifier` 3; `iConstAppearance` 50; `iGroupRand` 50; `iGroupRange` 1; `iHappiness` 1; `iMaxLatitude` 50; `iMinAreaSize` 3; `iMinLatitude` 10; `iPlacementOrder` 6; `iPlayer` 100 |
| BONUS_PIG | `BonusClassType` BONUSCLASS_LIVESTOCK; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 3; `iMinLatitude` 10; `iPlacementOrder` 4; `iTilesPer` 16 |
| BONUS_SHEEP | `BonusClassType` BONUSCLASS_LIVESTOCK; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bHills` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iMinLatitude` 30; `iPlacementOrder` 4; `iTilesPer` 16 |
| BONUS_STONE | `BonusClassType` BONUSCLASS_WONDER; `Rands` {"iRandApp1":10,"iRandApp2":10,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_MASONRY; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true},{"TerrainType":"TERRAIN_DESERT","bTerrain":true},{"TerrainType":"TERRAIN_TUNDRA","bTerrain":true},{"TerrainType":"TERRAIN_SNOW","bTerrain":true}]; `YieldChanges` [0,1,0]; `bFlatlands` True; `bHills` True; `bNormalize` True; `iConstAppearance` 100; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 3; `iPlayer` 100 |

*Yield arrays are food, production, commerce; commerce arrays gold, research, culture, espionage.*

### 5.3 Every single cut that costs a city or a resource

A *plot* cut takes the plot out of the network: a blockade of a water plot, a plot passing to an enemy, or a city
taken. A *route* cut is a pillaged route. An *improvement* cut is a pillaged improvement. Only articulation plots
(plots whose removal splits the graph) can cut anything as plot cuts; the table lists those that cut a city or a
resource type. Turn `304`, during the war with player 17:

| cut | plot | owner | other cities cut | resource types lost | of them held on the plot itself | plots separated | unit types lose a need | steps from capital |
|---|---|---|---|---|---|---|---|---|
| plot (61,25) | city | seat | 0 | OLIVES | - | 1 | 0 | 7 |
| route (60,25) | land | seat | 0 | STONE | STONE | - | 0 | 7 |
| improvement (64,24) | water | seat | 0 | CLAM | CLAM | - | 0 | 10 |
| improvement (60,25) | land | seat | 0 | STONE | STONE | - | 0 | 7 |
| improvement (49,39) | land | seat | 0 | GOLD | GOLD | - | 0 | 11 |
| improvement (48,43) | land | seat | 0 | PIG | PIG | - | 0 | 15 |

*cities at save; who: the seat (player 2); turn: 304; rows counted: None; source: networks.py seat_cuts; columns 7-9 are plots, unit types and plots. Every value counted (6).*

Turn `330`:

| cut | plot | owner | other cities cut | resource types lost | of them held on the plot itself | plots separated | unit types lose a need | steps from capital |
|---|---|---|---|---|---|---|---|---|
| plot (61,25) | city | seat | 0 | OLIVES | - | 1 | 0 | 7 |
| improvement (64,24) | water | seat | 0 | CLAM | CLAM | - | 0 | 10 |
| improvement (49,39) | land | seat | 0 | GOLD | GOLD | - | 0 | 11 |
| improvement (48,43) | land | seat | 0 | PIG | PIG | - | 0 | 15 |

*cities at save; who: the seat (player 2); turn: 330; rows counted: None; source: networks.py seat_cuts; columns 7-9 are plots, unit types and plots. Every value counted (4).*

| resource | cuts that remove it |
|---|---|
| BONUS_CLAM | 1 |
| BONUS_GOLD | 1 |
| BONUS_OLIVES | 1 |
| BONUS_PIG | 1 |

*resources; who: the seat (player 2); turn: 330; rows counted: None; source: networks.py seat_cuts. Every value counted (4).*

| BonusInfo | Fields set (records.json) |
|---|---|
| BONUS_CLAM | `BonusClassType` BONUSCLASS_SEAFOOD; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechReveal` TECH_FISHING; `TerrainBooleans` [{"TerrainType":"TERRAIN_COAST","bTerrain":true}]; `YieldChanges` [1,0,0]; `bNormalize` True; `iConstAppearance` 50; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 10; `iPlacementOrder` 7; `iTilesPer` 32; `iUnique` 1 |
| BONUS_GOLD | `BonusClassType` BONUSCLASS_LUXURY; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true},{"FeatureType":"FEATURE_FOREST","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_PLAINS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_MINING; `TechReveal` TECH_MINING; `TerrainBooleans` [{"TerrainType":"TERRAIN_PLAINS","bTerrain":true},{"TerrainType":"TERRAIN_DESERT","bTerrain":true}]; `YieldChanges` [0,0,1]; `bArea` True; `bHills` True; `bNormalize` True; `iAITradeModifier` 25; `iConstAppearance` 80; `iGroupRand` 25; `iGroupRange` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 2; `iPlayer` 100; `iUnique` 2 |
| BONUS_OLIVES | `BonusClassType` BONUSCLASS_GENERAL; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true},{"FeatureType":"FEATURE_FOREST","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_BRONZE_WORKING; `TechReveal` TECH_NATUROPATHY; `YieldChanges` [0,0,1]; `bArea` True; `bFlatlands` True; `bHills` True; `bNormalize` True; `iAITradeModifier` 3; `iConstAppearance` 50; `iGroupRand` 50; `iGroupRange` 1; `iHappiness` 1; `iMaxLatitude` 50; `iMinAreaSize` 3; `iMinLatitude` 10; `iPlacementOrder` 6; `iPlayer` 100 |
| BONUS_PIG | `BonusClassType` BONUSCLASS_LIVESTOCK; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 3; `iMinLatitude` 10; `iPlacementOrder` 4; `iTilesPer` 16 |

*Yield arrays are food, production, commerce; commerce arrays gold, research, culture, espionage.*

Water plots whose blockade alone cuts something: 0 at turn `304`, 0 at turn
`330`. Route plots whose pillage alone cuts something: 1 of 117 at turn `304`,
0 of 137 at turn `330`. Improvements that are the only source of their type:
4 and 3. No single cut at either turn takes a resource that a unit the seat's
cities can train needs.

### 5.4 Wars with third players

A war removes all of that player's plots from the seat's network. Turn `304`:

| war with | its plots in capital group | cities cut off | resource types lost | unit types lose a need |
|---|---|---|---|---|
| player 3 | 52 | - | - | 0 |
| player 5 | 9 | - | - | 0 |
| player 6 | 29 | - | - | 0 |
| player 8 | 9 | - | - | 0 |
| player 13 | 34 | - | - | 0 |
| player 18 | 47 | PERGAMON | CLAM, OLIVES, STONE | 0 |
| player 19 | 6 | - | - | 0 |

*distinct plots; who: the seat (player 2); turn: 304; rows counted: None; source: networks.py: plots of one owner removed (CvPlot::isTradeNetwork at war); columns 3-5 are city names, resource types and unit types. Every value counted (7).*

Turn `330`:

| war with | its plots in capital group | cities cut off | resource types lost | unit types lose a need |
|---|---|---|---|---|
| player 1 | 15 | - | - | 0 |
| player 3 | 66 | - | - | 0 |
| player 5 | 9 | - | - | 0 |
| player 6 | 43 | - | - | 0 |
| player 8 | 9 | - | - | 0 |
| player 13 | 36 | - | - | 0 |
| player 18 | 49 | PERGAMON | CLAM, OLIVES | 0 |
| player 19 | 8 | - | - | 0 |

*distinct plots; who: the seat (player 2); turn: 330; rows counted: None; source: networks.py: plots of one owner removed (CvPlot::isTradeNetwork at war); columns 3-5 are city names, resource types and unit types. Every value counted (8).*

A war with player 18 cuts PERGAMON from the capital at both turns. No single
plot of that player is an articulation plot; the cut needs all of them.

### 5.5 How many plots must fall before each city is cut

The fewest plots whose loss cuts a city from the capital (vertex connectivity, by max flow), with one smallest set:

| city | plots to cut | one smallest cut | steps from capital |
|---|---|---|---|
| PAROS | 3 | (49,35) (50,37) (51,34) | 8 |
| PHOCAEA | 6 | (51,28) (54,28) (54,29) (55,29) (57,27) (57,28) | 16 |
| MEGARA | 3 | (50,37) (50,39) (51,39) | 11 |
| EPHESUS | 6 | (51,28) (54,28) (54,29) (55,29) (57,27) (57,28) | 5 |
| MYCENAE | 3 | (56,24) (56,25) (56,27) | 2 |
| ERETRIA | 6 | (51,28) (54,28) (54,29) (55,29) (57,27) (57,28) | 10 |
| PERGAMON | 2 | (60,27) (62,26) | 7 |

*distinct plots; who: the seat (player 2); turn: 304; rows counted: None; source: max flow on split plots (Menger), networks.py vertex_connectivity. Every value counted (7).*

| city | plots to cut | one smallest cut | steps from capital |
|---|---|---|---|
| PAROS | 3 | (49,35) (50,37) (51,34) | 8 |
| PHOCAEA | 6 | (51,28) (54,28) (54,29) (55,29) (57,27) (57,28) | 16 |
| MEGARA | 3 | (50,37) (50,39) (51,39) | 11 |
| EPHESUS | 6 | (51,28) (54,28) (54,29) (55,29) (57,27) (57,28) | 5 |
| MYCENAE | 3 | (56,24) (56,25) (56,27) | 2 |
| ERETRIA | 6 | (51,28) (54,28) (54,29) (55,29) (57,27) (57,28) | 10 |
| PERGAMON | 2 | (60,27) (62,26) | 7 |

*distinct plots; who: the seat (player 2); turn: 330; rows counted: None; source: max flow on split plots (Menger), networks.py vertex_connectivity. Every value counted (7).*

The least is 2 (PERGAMON), the most 6. No city is cut by
one plot at turn `304` (0) or turn `330` (0).

### 5.6 The rivals, as far as the seat can see

Each rival's network over the plots the seat has revealed, with its own war list from the state
(`players[].warsWithTeams`). The main group is the one holding most of the rival's known cities.

| rival | cities (players[].cities) | known to the seat | groups holding them |
|---|---|---|---|
| player 3 | 9 | 4 | 1 |
| player 6 | 11 | 3 | 1 |
| player 13 | 19 | 3 | 1 |
| player 16 | 5 | 3 | 1 |
| player 17 | 7 | 3 | 1 |
| player 18 | 5 | 3 | 1 |
| player 19 | 10 | 2 | 1 |

*cities at save; who: rivals with a known city; turn: 304; rows counted: None; source: harness state file (map export, turn shown): players, foreignCities. Every value counted (7).*

| rival | main group plots (revealed) | of them its own | articulation | articulation that cut a known city | single-source improvement plots |
|---|---|---|---|---|---|
| player 3 | 1115 | 53 | 40 | 0 | 5 |
| player 6 | 1114 | 29 | 39 | 0 | 4 |
| player 13 | 1114 | 34 | 40 | 0 | 9 |
| player 16 | 261 | 51 | 16 | 0 | 3 |
| player 17 | 987 | 38 | 48 | 0 | 4 |
| player 18 | 1114 | 47 | 40 | 0 | 1 |
| player 19 | 1116 | 8 | 40 | 0 | 0 |

*distinct plots; who: rivals with a known city; turn: 304; rows counted: None; source: netmodel over the plots the seat has revealed, each rival's warsWithTeams. Every value counted (7).*

| rival | cities (players[].cities) | known to the seat | groups holding them |
|---|---|---|---|
| player 1 | 24 | 1 | 1 |
| player 3 | 13 | 6 | 1 |
| player 6 | 19 | 5 | 1 |
| player 13 | 34 | 3 | 1 |
| player 16 | 5 | 4 | 2 |
| player 17 | 8 | 3 | 1 |
| player 18 | 6 | 4 | 1 |
| player 19 | 12 | 2 | 1 |

*cities at save; who: rivals with a known city; turn: 330; rows counted: None; source: harness state file (map export, turn shown): players, foreignCities. Every value counted (8).*

| rival | main group plots (revealed) | of them its own | articulation | articulation that cut a known city | single-source improvement plots |
|---|---|---|---|---|---|
| player 1 | 1142 | 15 | 39 | 0 | 0 |
| player 3 | 960 | 67 | 26 | 0 | 5 |
| player 6 | 1142 | 43 | 38 | 0 | 4 |
| player 13 | 1071 | 36 | 42 | 0 | 8 |
| player 16 | 261 | 51 | 16 | 0 | 3 |
| player 17 | 1001 | 42 | 42 | 0 | 3 |
| player 18 | 1142 | 49 | 39 | 0 | 2 |
| player 19 | 1144 | 10 | 39 | 0 | 0 |

*distinct plots; who: rivals with a known city; turn: 330; rows counted: None; source: netmodel over the plots the seat has revealed, each rival's warsWithTeams. Every value counted (8).*

Rivals with a known city at turn `330`: 8, with 28 known cities. Articulation
plots that cut a known rival city from its others: 0. The main groups of most rivals share the
same coastal plots: with coast trade every sea-going player's network runs along the same coast.

The enemy's resources with a single source in its main group, as last seen:

| plot | resource | improvement (as last seen) | owner |
|---|---|---|---|
| (59,22) | BONUS_DYE | CAMP | 17 |
| (61,20) | BONUS_CORN | FARM | 17 |
| (62,22) | BONUS_SHEEP | PASTURE | 17 |
| (65,23) | BONUS_CLAM | FISHING_BOATS | 17 |

*distinct plots; who: player 17 (at war with the seat); turn: 304; rows counted: None; source: netmodel bonus_sources over revealed plots: the only source of its type in the main group. Every value counted (4).*

| BonusInfo | Fields set (records.json) |
|---|---|
| BONUS_CLAM | `BonusClassType` BONUSCLASS_SEAFOOD; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechReveal` TECH_FISHING; `TerrainBooleans` [{"TerrainType":"TERRAIN_COAST","bTerrain":true}]; `YieldChanges` [1,0,0]; `bNormalize` True; `iConstAppearance` 50; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 10; `iPlacementOrder` 7; `iTilesPer` 32; `iUnique` 1 |
| BONUS_CORN | `BonusClassType` BONUSCLASS_GRAIN; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_AGRICULTURE; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 4; `iTilesPer` 16 |
| BONUS_DYE | `BonusClassType` BONUSCLASS_GENERAL; `FeatureBooleans` [{"FeatureType":"FEATURE_JUNGLE","bFeature":true}]; `FeatureTerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bFeatureTerrain":true}]; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_NATUROPATHY; `YieldChanges` [0,0,1]; `bArea` True; `bFlatlands` True; `bNormalize` True; `iAITradeModifier` 3; `iConstAppearance` 40; `iGroupRand` 50; `iGroupRange` 1; `iHappiness` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 6; `iPlayer` 100 |
| BONUS_SHEEP | `BonusClassType` BONUSCLASS_LIVESTOCK; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bHills` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iMinLatitude` 30; `iPlacementOrder` 4; `iTilesPer` 16 |

*Yield arrays are food, production, commerce; commerce arrays gold, research, culture, espionage.*

| plot | resource | improvement (as last seen) | owner |
|---|---|---|---|
| (61,20) | BONUS_CORN | FARM | 17 |
| (62,22) | BONUS_SHEEP | PASTURE | 17 |
| (65,23) | BONUS_CLAM | FISHING_BOATS | 17 |

*distinct plots; who: player 17 (at war with the seat); turn: 330; rows counted: None; source: netmodel bonus_sources over revealed plots: the only source of its type in the main group. Every value counted (3).*

| BonusInfo | Fields set (records.json) |
|---|---|
| BONUS_CLAM | `BonusClassType` BONUSCLASS_SEAFOOD; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechReveal` TECH_FISHING; `TerrainBooleans` [{"TerrainType":"TERRAIN_COAST","bTerrain":true}]; `YieldChanges` [1,0,0]; `bNormalize` True; `iConstAppearance` 50; `iHealth` 1; `iMaxLatitude` 50; `iMinAreaSize` 10; `iPlacementOrder` 7; `iTilesPer` 32; `iUnique` 1 |
| BONUS_CORN | `BonusClassType` BONUSCLASS_GRAIN; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_AGRICULTURE; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iPlacementOrder` 4; `iTilesPer` 16 |
| BONUS_SHEEP | `BonusClassType` BONUSCLASS_LIVESTOCK; `Rands` {"iRandApp1":25,"iRandApp2":25,"iRandApp3":0,"iRandApp4":0}; `TechCityTrade` TECH_ANIMAL_HUSBANDRY; `TechReveal` TECH_HUNTING; `TerrainBooleans` [{"TerrainType":"TERRAIN_GRASS","bTerrain":true},{"TerrainType":"TERRAIN_PLAINS","bTerrain":true}]; `YieldChanges` [1,0,0]; `bArea` True; `bFlatlands` True; `bHills` True; `bNoRiverSide` True; `bNormalize` True; `iConstAppearance` 40; `iHealth` 1; `iMaxLatitude` 80; `iMinAreaSize` 3; `iMinLatitude` 30; `iPlacementOrder` 4; `iTilesPer` 16 |

*Yield arrays are food, production, commerce; commerce arrays gold, research, culture, espionage.*

### 5.7 The human's network orders

| game | PILLAGE | PLUNDER | ROUTE_TO | SEAPATROL | BUILD | all MISSION lines |
|---|---|---|---|---|---|---|
| game1 | 0 | 0 | 2 | 37 | 91 | 577 |
| game2 | 4 | 1 | 12 | 26 | 126 | 536 |
| game3 | 0 | 0 | 28 | 0 | 166 | 467 |
| game4 | 0 | 1 | 24 | 49 | 276 | 1119 |

*orders; who: the human; turn: whole game; rows counted: None; source: research/ai-warfare/games/game*/human_commands.csv (MISSION lines, field 5). Every value counted (4).*

Over the logged games with command files: pillage orders 4, plunder orders 2, route orders
66, sea patrol orders 112, of 2699 mission orders.

## 6. Statistics and fits

### 6.1 Distributions

Links per plot of the capital's group:

| statistic | value |
|---|---|
| n | 1079 |
| mean | 5.15 |
| sd | 1.81 |
| min | 1 |
| q1 | 4 |
| median | 5 |
| q3 | 7 |
| max | 8 |

*links; who: the seat (player 2); turn: 304; rows counted: None; source: netmodel graph: links per plot of the capital group. Every value counted (8).*

| statistic | value |
|---|---|
| n | 1082 |
| mean | 5.18 |
| sd | 1.81 |
| min | 1 |
| q1 | 4 |
| median | 5 |
| q3 | 7 |
| max | 8 |

*links; who: the seat (player 2); turn: 330; rows counted: None; source: netmodel graph: links per plot of the capital group. Every value counted (8).*

Plots each articulation plot separates from the capital:

| statistic | value |
|---|---|
| n | 47 |
| mean | 23.74 |
| sd | 52.78 |
| min | 1 |
| q1 | 1 |
| median | 2 |
| q3 | 20 |
| max | 243 |

*distinct plots; who: the seat (player 2); turn: 304; rows counted: None; source: plots an articulation plot separates from the capital (excluding itself). Every value counted (8).*

| statistic | value |
|---|---|
| n | 39 |
| mean | 9.82 |
| sd | 22.23 |
| min | 1 |
| q1 | 1 |
| median | 1 |
| q3 | 3 |
| max | 82 |

*distinct plots; who: the seat (player 2); turn: 330; rows counted: None; source: plots an articulation plot separates from the capital (excluding itself). Every value counted (8).*

### 6.2 Least-squares fits

| model | n | b0 | b1 | b2 | R2 | adjusted R2 |
|---|---|---|---|---|---|---|
| separated plots ~ steps, linear | 39 | -1.141 | 0.3 | - | 0.057 | 0.031 |
| separated plots ~ steps, quadratic | 39 | -16.31 | 1.464 | -0.0167 | 0.095 | 0.045 |
| capital group plots ~ turn, linear | 8 | 1033.0 | 0.15 | - | 0.89 | 0.872 |
| capital group plots ~ turn, quadratic | 8 | -140.8 | 7.609 | -0.01182 | 0.925 | 0.895 |
| articulation plots ~ capital group plots, linear | 8 | 1801.0 | -1.627 | - | 0.843 | 0.817 |
| rival articulation ~ main group plots, linear | 8 | 8.578 | 0.02701 | - | 0.772 | 0.734 |
| rival articulation ~ main group plots, quadratic | 8 | 11.14 | 0.01609 | 7.817e-06 | 0.774 | 0.684 |
| route scan operations ~ R(V+E), linear | 15 | -58.99 | 1.721 | - | 1.0 | 1.0 |
| route scan operations ~ R(V+E), quadratic | 15 | 0.03474 | 1.713 | 1.614e-08 | 1.0 | 1.0 |

*fit statistic; who: per row; turn: per row; rows counted: None; source: networks.py lstsq (normal equations); n is the cases fitted. Every value counted (9).*

Correlation of separated plots with steps from the capital, over the articulation plots at turn `330`:
0.238. Each polynomial was fitted by the normal equations; the adjusted R squared charges each added
term. The turn fits have only two clusters of turns (`300`-`304` and `328`-`330`), and the rival fits use cases that
share most of their plots; section 8 reads them with that in mind.

## 7. Cost of the computations

| Task | Method | Cost |
|---|---|---|
| Plot groups | Breadth-first search | O(V + E) |
| Articulation plots and bridges | Hopcroft-Tarjan, iterative | O(V + E) |
| Every single route cut, brute force | A search per route plot | O(R (V + E)) |
| Every single route cut, exact and faster | Tarjan, then a search only for route plots that are articulation plots, end a bridge, or hold a resource | O(V + E) plus O(C (V + E)) for C candidates |
| Fewest plots to cut a city | Max flow on split plots (Menger) | O(k (V + E)) for connectivity k |
| Cut sets of size k | Enumeration | O(V^k (V + E)) |
| Best set of cuts under a budget (network interdiction) | Mixed-integer programming | NP-hard in general (Wood, `1993`) |

Counted operations (plot and link visits) for the route-cut scans:

| turn | plots V | links E | route plots R | candidates | brute force | Tarjan and candidates |
|---|---|---|---|---|---|---|
| 300 | 1078 | 2777 | 116 | 16 | 769170 | 113788 |
| 301 | 1078 | 2777 | 116 | 16 | 769170 | 113788 |
| 302 | 1079 | 2778 | 117 | 18 | 776149 | 127106 |
| 303 | 1079 | 2778 | 117 | 18 | 776149 | 127106 |
| 304 | 1079 | 2778 | 117 | 18 | 776149 | 127106 |
| 328 | 1084 | 2811 | 136 | 20 | 911852 | 141864 |
| 329 | 1082 | 2803 | 136 | 20 | 909404 | 141484 |
| 330 | 1082 | 2803 | 137 | 20 | 916092 | 141484 |

*operations; who: the analysis; turn: 300-330; rows counted: None; source: networks.py OPS counter; columns 2-5 are plots, links, plots and plots. Every value counted (8).*

Both scans give the same cuts in every state: True. At turn `330` the faster scan costs
0.154 of the brute force. The brute force's operations fit O(R (V + E)) over 15
states (the fits table); the quadratic term adds nothing to the adjusted R squared. The whole analysis runs in
seconds in plain Python on a map of this size.

## 8. Readings

1. **The seat's network is robust to single cuts, and its weak points are improvements, not links.** Facts: no
   city is cut by one plot at either turn (section 5.5); no water plot's blockade cuts anything (section 5.3); the
   single cuts that cost something are improvements that are the last source of their type, a city plot whose
   capture strands a resource behind it, and at turn `304` a route plot whose pillage drops the resource on that same plot
   (section 5.3). Rivers and coast carry most links, and neither can be pillaged. Contradiction: a state where an
   enemy unit pillages a route and a city loses `connectedToCapital`.
2. **The real threat to the network is diplomatic.** Facts: a war with player 18 cuts
   PERGAMON and resources at both turns, though no single plot of that player does (section 5.4);
   the city with the least connectivity is the same city (section 5.5). Contradiction: a state at war with that player
   where the city stays connected, which would mean a path the model misses.
3. **The AI's pillage choice cannot see network cuts, but in this game few exist.** Facts: section 3.4 (no
   connectivity term for routes; neighbour terms read at the unit's own position; only worked plots); section 5.3 and
   section 5.6 (few cut points on either side). So a cut-aware pillage value would change few choices against this
   map's networks. It would matter more on maps with long road-only corridors. Contradiction: harness runs where a
   cut-aware value changes many pillage targets.
4. **What the AI already values, the last source of a resource, is where the cuts are.** Facts: the improvement
   term doubles when the plot is the only connected source (`CvUnitAI.cpp:23741`); the seat's and the enemy's single
   cuts are mostly single-source improvements (section 5.3, section 5.6). Contradiction: AI pillage orders logged in
   runs that skip such plots when they are in reach.
5. **The fits say little beyond the clusters.** Facts: the turn fits rest on two clusters of turns, so their high R
   squared measures the difference between the clusters, not a trend; the articulation count falls as the network
   grows, consistent with roads built between turn `304` and turn `328` closing loops (section 5.1: more route
   plots, fewer articulation plots); separated plots hardly
   depend on steps from the capital (adjusted R squared in the fits table). The run-cost fit is the one that holds:
   operations follow R (V + E). Contradiction: more turns between the clusters that bend the curve.
6. **The rivals' picture is partial and should be read as a lower bound on what the seat could know.** Facts: the
   seat had revealed 2208 of 9309 plots at turn `330`; rivals' main groups mostly share the
   same coastal plots (section 5.6). An earlier roads-only count had found single plots cutting rival cities; with
   rivers and coast included, none remain among the revealed plots (0). Contradiction: a
   rival city that loses its connection when one plot changes hands.
7. **The human hardly uses network warfare.** Facts: section 5.7. Pillage and plunder orders are rare against
   route and patrol orders. So beating the human does not require defending against it; it may offer a gap the AI
   could use if the human's networks have cut points. *Open:* the human's networks in those games (no map exports
   exist for them).

## 9. Agency and open-source findings, and where they meet the game

### 9.1 What exists

| Source | What it is | What it does with networks | Meets the game? |
|---|---|---|---|
| NSA LemonGraph | A Python graph engine on LMDB (released `2018`) | Stores and queries graphs of entities and links | A plain dict does the same at this size |
| NSA DataWave, Accumulo, Timely | Ingest, a sorted key-value store, a time-series store | Index and query very large record sets | No: the map is small |
| NSA NiFi, Emissary | Data-flow and workflow frameworks | Move and route data between processors | No |
| GCHQ Gaffer | A graph database on Accumulo with access control (archived; last major version `2.0`, `2023`) | Stores large typed graphs, summarises edges | The idea of typed edges with summaries fits (route, river, coast links); the software does not |
| CIA | No official open-source code found | | |
| OCCRP Aleph (and its forks), FollowTheMoney, OpenSanctions nomenklatura | Investigative data platforms and an entity model | Link people, companies and money; match duplicate entities | The entity model is a schema for "who owns what"; the game's plots and owners are already exact |
| C4ADS | Nothing found | | |
| Network interdiction (Wood, `1993`) | Mathematics | Which links an attacker with a budget should cut to hurt a flow most | Yes: pillage and blockade are interdiction |
| Defender-attacker-defender (Brown, Carlyle, Salmerón, Wood, `2006`); defender-attacker-operator (Brown and Craparo, `2023`) | Mathematics (Naval Postgraduate School) | What to protect, given that an attacker then cuts the best remaining links and the defender reroutes | Yes: where to station defenders and build redundant roads |
| Contested Logistics (arXiv `2408.13057`, GameSec `2024`) | A game between a logistics planner and an interdictor, solved by double oracle | Plans that hold up when the opponent's cuts are modelled | Yes, as a model for planning troop and resource paths under raids |
| Pyomo network interdiction example; PAO (Sandia) | Solvers | Bilevel and interdiction programs | Usable offline; not needed at this size |
| CARVER (US Army Special Forces; CARVER plus Shock for food defence) | A target-ranking checklist | Criticality, accessibility, recuperability, vulnerability, effect, recognisability | Each factor maps to a computable term (section 10) |
| Influence maps and influence graphs (game AI literature); sneak-attack path planning (real-time strategy research) | Game-AI methods | Spread of control over a map; paths that avoid detection | Yes: frontier and raid planning |

### 9.2 The intersections

- **Interdiction is pillage, blockade and war.** The game's three ways to cut a network are exactly the three
  operations of interdiction models: remove a link (pillage a route), remove a node (blockade a water plot, take a
  plot or a city), remove a set (a war with the owner of the plots). Section 5 measures them all.
- **Defender-attacker-defender is road building and garrisons.** The defender's first move is to add links (roads
  that close loops) and protect nodes; the attacker cuts; the defender reroutes. Section 5.1 shows the seat's network
  losing articulation plots between the two clusters of turns as roads closed loops.
- **Menger's theorem is the measure the AI lacks.** The fewest plots to cut a city (section 5.5) is the number a
  defender should raise and an attacker should look for. It costs one max flow per city.
- **Typed graphs (Gaffer) and entity models (FollowTheMoney) are the data model, not the analysis.** Their
  lesson for the game is to keep link types (route, river, coast, city) and their owners, which `netmodel.py` does.
- **CARVER is a scoring sheet a computed value already answers:** criticality is what a cut costs (section 5.3),
  accessibility is path turns (the AI already divides by them), recuperability is the turns to rebuild an improvement
  or a route, vulnerability is the defenders on the plot, effect is the cities and resources cut, recognisability is
  whether the plot is revealed.
- **Pattern-of-life analysis is the intelligence memory the harness already keeps** (foreign city defenders with
  the turn seen). Applied to networks, it is the last-seen route, improvement and owner of each plot, which the state
  files carry.

## 10. Uses for the in-game AI

Realistic uses first, then speculative ones. Each names the rule it uses and what it needs. None is built; each
would need a registered prediction and the experiment of `method/docs/framework.md` (section 7).

1. **Pillage by cut value.** Add to `AI_pillageValue` the resources and cities a route cut would disconnect, computed
   from the plot groups the game already keeps. Fix the neighbour terms to read around the candidate plot. Consider
   plots outside the worked radius when they are articulation plots. Cost: one Tarjan pass per enemy per turn.
2. **Defence of articulation plots.** Garrison or road-loop the plots and cities with the least connectivity
   (section 5.5). The AI's city defence counts threats; it could add the cost of the city being cut.
3. **Blockade targeting.** Choose the plunder station whose blockade range removes the most enemy water links in
   the enemy's network, by the same cut test over water plots in range.
4. **War cost from network dependence.** Before declaring war, compute what the war removes from the AI's own
   network (section 5.4). A war with a neighbour whose plots carry the AI's links costs cities and resources at once.
5. **Road building for redundancy.** Workers' route choice could favour the routes that raise the least city
   connectivity, the defender's first move in defender-attacker-defender.
6. **Site selection.** Prefer city sites that join the existing network by more than one path (rivers, coast and
   roads together).
7. **Resource leverage in trade.** A resource whose only source can be cut is worth less in a deal; one the AI can
   cut from a rival is leverage.
8. **Reserves placed by graph centre.** Station mobile defenders at the plots that minimise the worst path time to
   the articulation plots and cities with the least connectivity (a k-centre problem on the network graph).
9. **Tech choice by network effect.** TECH_SAILING and TECH_NAVIGATION open river, coast and ocean trade (section 3.1);
   the change in connectivity and resources they bring is computable before research.
10. **Speculative: an interdiction planner.** Solve the budgeted interdiction program over an enemy's network for
    a raiding force, or the double-oracle game of Contested Logistics for the AI's own supply under raids.
11. **Speculative: a fused enemy picture.** Combine last-seen plots, foreign city defenders and unit sightings into
    one graph with ages, and plan raids on the plots whose last sighting is oldest and least defended.
12. **Speculative: diplomacy by network.** A graph of which players' plots carry which others' links; peace with
    players whose plots carry the AI's links, wars on players whose links the AI's plots carry.

## 11. Optimisations

- Compute articulation plots and bridges once per player per turn (Tarjan); test only the candidates (section 7).
- The game recomputes plot groups when a plot changes; an incremental cut test can reuse those groups and recompute
  only the component that held the changed plot.
- Cache each city's connectivity and recompute it only when a plot in its smallest cut changes.
- Keep the analysis read-only and outside the turn loop until a prediction shows a gain worth the time
  (`turn_seconds` is an essential variable).

## 12. How I would play this position

- **Hold the diplomatic cut.** Stay at peace with player 18, whose plots carry the links to
  PERGAMON, or build the road loop that frees the city from those plots before any war with that
  player (section 5.4 and section 5.5).
- **Protect the last sources.** Put a defender or a second source behind each improvement that is the only source of
  its type (section 5.3), starting with the ones nearest the front with player 17.
- **Raid the enemy's last sources.** The enemy's single-source improvements (section 5.6) are pillage targets worth
  more than any of its routes; take the ones within reach of the front first, and expect them to be rebuilt.
- **Do not spend units on blockades or road cuts here.** No single water plot or route of either side cuts a city
  (section 5.3, section 5.6); ships are worth more escorting or bombarding.
- **Watch the human's map for corridors.** The human rarely pillages (section 5.7); where the human's cities hang on
  single links, the AI's raids would cost the human more than the human's raids cost the AI.

## 13. Open

- Whether base BtS has the same neighbour lines in `AI_pillageValue` (the gate keeps the base source out of reach).
- How often the AI pillages in the harness runs (no log line records it).
- Blockades: the state files do not record them; the model takes none.
- Plots never revealed: rivals' networks are measured only over revealed plots.
- Cities' free resources for rivals: their buildings are not in the state, so rivals' counts leave them out.
- Rival-to-rival wars beyond `warsWithTeams`, and whether those lists are complete for players the seat has not met.
- The human's networks in the logged games: no map exports exist for them.
- The worked radius in RoM, which bounds the plots `AI_pillage` considers.

## 14. Sources

- NSA: [code.nsa.gov](https://code.nsa.gov), [NSA on GitHub](https://github.com/nationalsecurityagency),
  [NSA open-source booklet](https://www.nsa.gov/what-we-do/research/technology-transfer/assets/files/oss_booklet.pdf),
  [NiFi release](https://www.nsa.gov/Research/Technology-Transfer-Program/Success-Stories/Article/3306190/nsa-releases-niagarafiles-to-open-source-software).
- LemonGraph: [Simon Willison](https://simonwillison.net/2018/Jun/22/lemongraph/),
  [Ayende's code review](https://ayende.net/blog/184066-C/reading-the-nsas-codebase-lemongraph-review-part-i-storing-nodes).
- GCHQ Gaffer: [repository](https://www.github.com/gchq/Gaffer),
  [Help Net Security](https://www.helpnetsecurity.com/2015/12/15/gchq-open-sources-gaffer-a-data-collection-and-mining-framework/).
- OCCRP: [Aleph](https://docs.aleph.occrp.org/about),
  [Aleph Pro announcement](https://occrp.org/en/announcement/occrp-announces-a-new-chapter-for-its-investigative-data-platform-aleph-pro),
  [FollowTheMoney](https://knowledge.iadb.org/en/code-development/open-source-solutions/followthemoney).
- Brown, Carlyle, Salmerón and Wood, *Defending Critical Infrastructure*, Interfaces (`2006`):
  [PDF](https://faculty.nps.edu/jsalmero/docs/2006_INTERFACES.pdf). Brown and Craparo, *Implementing
  Defender-Attacker-Operator* (`2023`): [PDF](https://faculty.nps.edu/gbrown/docs/Brown-ImplementingDefenderAttackerOperatorDAO-2023.pdf).
  [NPS Center for Infrastructure Defense](https://nps.edu/web/cid/peer-reviewed-research).
- Wood, *Deterministic network interdiction*, Mathematical and Computer Modelling (`1993`).
- *Contested Logistics* (arXiv `2408.13057`): [PDF](https://arxiv.org/pdf/2408.13057).
- Solvers: [Pyomo network interdiction](https://www.github.com/Pyomo/PyomoGallery/wiki/Network-Interdiction),
  [PAO](https://www.github.com/whart222/pao).
- CARVER: [overview](https://en.wikipedia.org/wiki/CARVER_matrix),
  [FDA CARVER plus Shock primer](https://www.fda.gov/food/food-defense-programs/carver-shock-primer).
- Game AI: [influence graphs (Utkin, UNR)](https://www.cse.unr.edu/~utkin/Paper.pdf),
  [sneak-attack paths (Memorial University)](https://www.cs.mun.ca/~dchurchill/publications/pdf/cog2021sneak.pdf).
- DLL source: the functions cited above, through the code map's recorded queries (`codemap/queries`).

## Figures used

| Figure | Value | Unit | Who | Turn | n | Source |
|---|---|---|---|---|---|---|
| `n.n_states` | 8 | runs | harness | 300-330 |  | state files of the g10 line: t10d/0, t10d/1, g10/0, g10/1, g10/2, t10/24, t10/25, t10/26 |
| `n.turn_first` | 300 | turn | game | 300 |  | harness state file (map export, turn shown) |
| `n.turn_last` | 330 | turn | game | 330 |  | harness state file (map export, turn shown) |
| `n.world` | WORLDSIZE_HUGE | xml | game | 300 |  | harness state file (map export, turn shown): game.worldSize |
| `n.speed` | GAMESPEED_MARATHON | xml | game | 300 |  | harness state file (map export, turn shown): game.speed |
| `n.handicap` | HANDICAP_NOBLE | xml | game | 300 |  | harness state file (map export, turn shown): game.handicap |
| `n.options` | NO_BARBARIANS, NO_VASSAL_STATES, NO_EVENTS, NO_REVOLUTION, LIMITED_RELIGIONS, NO_BARBARIAN_CIV, NO_TECH_DIFFUSION, DYNAMIC_CIV_NAMES | xml | game | 300 |  | harness state file (map export, turn shown): game.options |
| `n.map_plots` | 9309 | distinct plots | map | 300 |  | harness state file (map export, turn shown): map.w times map.h |
| `n.plots_map_304` | 2014 | distinct plots | map | 304 |  | harness state file (map export, turn shown): map.plots (revealed plots only) |
| `n.plots_map` | 2208 | distinct plots | map | 330 |  | harness state file (map export, turn shown): map.plots (revealed plots only) |
| `n.seat` | 2 | xml | harness | 300 |  | harness state file (map export, turn shown): game.seat |
| `n.capital` | KNOSSOS | category | the seat (player 2) | 330 |  | harness state file (map export, turn shown): cities[].capital |
| `n.cities_last` | 8 | cities at save | the seat (player 2) | 330 |  | harness state file (map export, turn shown) |
| `n.war_with_304` | 17 | category | the seat (player 2) | 304 |  | harness state file (map export, turn shown): players[].atWar |
| `n.war_with` | 17 | category | the seat (player 2) | 330 |  | harness state file (map export, turn shown): players[].atWar |
| `n.free_world` | 7 | xml | game | 300 |  | records.json WorldInfo WORLDSIZE_HUGE iNumFreeBuildingBonuses |
| `n.blockade_range` | 3 | xml | game | 300 |  | records.json Define SHIP_BLOCKADE_RANGE iDefineIntVal (read by CvUnit::updatePlunder, CvUnit.cpp:5651) |
| `n.validation` | table, 15 values | cities at save | the seat of each state | per row |  | harness state file (map export, turn shown) and netmodel.py; resource columns are resource types |
| `n.val_city_ok` | 98 | cities at save | the seats | per state |  | netmodel groups vs connectedToCapital |
| `n.val_city_n` | 98 | cities at save | the seats | per state |  | harness state file (map export, turn shown): cities |
| `n.val_res_ok` | 119 | resources | the seats | per state |  | resource types whose count equals me.bonuses |
| `n.val_res_n` | 119 | resources | the seats | per state |  | resource types in model or me.bonuses |
| `n.val_states` | 15 | runs | harness | per state |  | state files with cities |
| `n.asym` | 0 | links | the seat (player 2) | 300-330 |  | pairs where isTradeNetworkConnected differs by direction in the model |
| `n.seat_plots` | table, 8 values | distinct plots | the seat (player 2) | 300-330 |  | netmodel.py over the state files; networks.py seat_cuts |
| `n.seat_links` | table, 8 values | links | the seat (player 2) | 300-330 |  | netmodel.py: pairs passing CvPlot::isTradeNetworkConnected |
| `n.groups_304` | 26 | plot groups | the seat (player 2) | 304 |  | netmodel graph, connected components |
| `n.groups_last` | 29 | plot groups | the seat (player 2) | 330 |  | netmodel graph, connected components |
| `n.seat_res` | table, 8 values | resources | the seat (player 2) | 300-330 |  | netmodel.py; the last column is unit types (UnitInfo BonusType, PrereqBonuses) among the cities' canTrain lists |
| `n.base_last` | table, 12 values | resources | the seat (player 2) | 330 |  | netmodel group_bonuses (equals me.bonuses, see validation) |
| `n.cuts_304` | table, 6 values | cities at save | the seat (player 2) | 304 |  | networks.py seat_cuts; columns 7-9 are plots, unit types and plots |
| `n.cuts_last` | table, 4 values | cities at save | the seat (player 2) | 330 |  | networks.py seat_cuts; columns 7-9 are plots, unit types and plots |
| `n.cutres_last` | table, 4 values | resources | the seat (player 2) | 330 |  | networks.py seat_cuts |
| `n.water_cut_304` | 0 | distinct plots | the seat (player 2) | 304 |  | articulation water plots whose blockade cuts a city or a resource type |
| `n.water_cut_last` | 0 | distinct plots | the seat (player 2) | 330 |  | articulation water plots whose blockade cuts a city or a resource type |
| `n.route_cut_304` | 1 | distinct plots | the seat (player 2) | 304 |  | route plots whose pillage cuts a city or a resource type |
| `n.route_plots_304` | 117 | distinct plots | the seat (player 2) | 304 |  | route plots of the capital group, not cities |
| `n.route_cut_last` | 0 | distinct plots | the seat (player 2) | 330 |  | route plots whose pillage cuts a city or a resource type |
| `n.route_plots_last` | 137 | distinct plots | the seat (player 2) | 330 |  | route plots of the capital group, not cities |
| `n.imp_cut_304` | 4 | distinct plots | the seat (player 2) | 304 |  | improvement plots that are the only source of their type |
| `n.imp_cut_last` | 3 | distinct plots | the seat (player 2) | 330 |  | improvement plots that are the only source of their type |
| `n.wars_304` | table, 7 values | distinct plots | the seat (player 2) | 304 |  | networks.py: plots of one owner removed (CvPlot::isTradeNetwork at war); columns 3-5 are city names, resource types and unit types |
| `n.wars_last` | table, 8 values | distinct plots | the seat (player 2) | 330 |  | networks.py: plots of one owner removed (CvPlot::isTradeNetwork at war); columns 3-5 are city names, resource types and unit types |
| `n.war_cut_players_last` | 18 | category | the seat (player 2) | 330 |  | networks.py war cuts |
| `n.war_cut_cities_last` | PERGAMON | category | the seat (player 2) | 330 |  | networks.py war cuts |
| `n.kappa_304` | table, 7 values | distinct plots | the seat (player 2) | 304 |  | max flow on split plots (Menger), networks.py vertex_connectivity |
| `n.kappa_last` | table, 7 values | distinct plots | the seat (player 2) | 330 |  | max flow on split plots (Menger), networks.py vertex_connectivity |
| `n.kappa_min_last` | 2 | distinct plots | the seat (player 2) | 330 |  | max flow (vertex connectivity) to the capital |
| `n.kappa_min_city_last` | PERGAMON | category | the seat (player 2) | 330 |  | max flow |
| `n.kappa_max_last` | 6 | distinct plots | the seat (player 2) | 330 |  | max flow |
| `n.kappa1_304` | 0 | cities at save | the seat (player 2) | 304 |  | max flow |
| `n.kappa1_last` | 0 | cities at save | the seat (player 2) | 330 |  | max flow |
| `n.rivalcities_304` | table, 7 values | cities at save | rivals with a known city | 304 |  | harness state file (map export, turn shown): players, foreignCities |
| `n.rivals_304` | table, 7 values | distinct plots | rivals with a known city | 304 |  | netmodel over the plots the seat has revealed, each rival's warsWithTeams |
| `n.rivalcities_330` | table, 8 values | cities at save | rivals with a known city | 330 |  | harness state file (map export, turn shown): players, foreignCities |
| `n.rivals_330` | table, 8 values | distinct plots | rivals with a known city | 330 |  | netmodel over the plots the seat has revealed, each rival's warsWithTeams |
| `n.rival_n_last` | 8 | category | rivals | 330 |  | rivals with a known city in the revealed network |
| `n.rival_known_last` | 28 | cities at save | rivals | 330 |  | harness state file (map export, turn shown): foreignCities |
| `n.rival_cut_aps_last` | 0 | distinct plots | rivals with a known city | 330 |  | articulation plots that cut a known city from the others |
| `n.enemy_17_304` | table, 4 values | distinct plots | player 17 (at war with the seat) | 304 |  | netmodel bonus_sources over revealed plots: the only source of its type in the main group |
| `n.enemy_17_330` | table, 3 values | distinct plots | player 17 (at war with the seat) | 330 |  | netmodel bonus_sources over revealed plots: the only source of its type in the main group |
| `n.human` | table, 4 values | orders | the human | whole game |  | research/ai-warfare/games/game*/human_commands.csv (MISSION lines, field 5) |
| `n.human_pillage` | 4 | orders | the human | whole game |  | human_commands.csv, games 1-4 |
| `n.human_plunder` | 2 | orders | the human | whole game |  | human_commands.csv, games 1-4 |
| `n.human_route_to` | 66 | orders | the human | whole game |  | human_commands.csv, games 1-4 |
| `n.human_seapatrol` | 112 | orders | the human | whole game |  | human_commands.csv, games 1-4 |
| `n.human_missions` | 2699 | orders | the human | whole game |  | human_commands.csv, games 1-4 |
| `n.deg_304` | table, 8 values | links | the seat (player 2) | 304 |  | netmodel graph: links per plot of the capital group |
| `n.deg_last` | table, 8 values | links | the seat (player 2) | 330 |  | netmodel graph: links per plot of the capital group |
| `n.apsize_304` | table, 8 values | distinct plots | the seat (player 2) | 304 |  | plots an articulation plot separates from the capital (excluding itself) |
| `n.apsize_last` | table, 8 values | distinct plots | the seat (player 2) | 330 |  | plots an articulation plot separates from the capital (excluding itself) |
| `n.fits` | table, 9 values | fit statistic | per row | per row |  | networks.py lstsq (normal equations); n is the cases fitted |
| `n.r_sep_steps` | 0.238 | fit statistic | the seat (player 2) | 330 | 39 | Pearson r over articulation plots |
| `n.times` | table, 8 values | operations | the analysis | 300-330 |  | networks.py OPS counter; columns 2-5 are plots, links, plots and plots |
| `n.agree_all` | True | category | the analysis | 300-330 |  | brute-force route scan and Tarjan candidates give the same cuts |
| `n.fast_share_last` | 0.154 | share | the analysis | 330 | 916092 | operations of Tarjan and candidates over operations of the brute-force route scan |
| `n.n_time_states` | 15 | runs | the analysis | per state |  | states with a capital, timed |
