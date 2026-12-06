# Run plan: states that exercise what the saved states do not

DESIGN.md section 12, stage C item 8. Runs 1, 3 and 4 were done on 2026-12-06 on copies and new game folders (results
below and in README.md, Test runs); constructed scenarios took over most of run 2, and what is left of it is listed at the end.

## Why

The 1120 saved states hold the Ancient and Classical eras, five civilizations, Noble, Marathon. All ten checks in
`check.py` equal the game there. Each check also lists the rules no result in these states rested on (README.md,
Checks). The rules most worth testing, by what the questions need:

| check | rules not tested now | what a state must hold to test them |
|---|---|---|
| combat | terrain, feature and hills modifiers (TerrainDefenses, FeatureDefenses, iHillsDefense...), river and amphibious attacks (bRiver, bAmphib), chance first strikes and immunity, bNoDefensiveBonus, bIgnoreBuildingDefense, class and domain modifiers, iKamikazePercent, iAnimalCombat | attacks onto forest, jungle and hills plots, across rivers and from ships; units with chance first strikes (archers, Medieval); a siege unit with bIgnoreBuildingDefense against a walled city; animals |
| train | obsolescence (ForceObsoleteTech, ForceObsoleteUnitClasses), the state religion and civic rules, MaxStartEra, game options, PrereqBuildingClasses, BonusType and PrereqBonuses | Medieval and later techs; a state religion; a unit that needs a resource |
| build | obsolescence, state religion, team instances, land area size, government centre, the per-city wonder limits, Bonus, latitude, the Python observatory, Copernicus and Djenne rules, corporations | later eras; wonders; corporations (and their export) |
| promote | the spy rules, bOnlyDefensive, bIgnoreTerrainCost, blitz, collateral, interception, the caps | spies, siege units, air units, units near the caps |
| plot builds | irrigation carried plot to plot (needs TECH_WATERWORKS, bIrrigation), bRequiresRiverSide, bNoFreshWater, PrereqNatureYields, bPermanent | a seat with Waterworks and farms in chains; the builds those flags name |
| maintenance | the maintenance modifier, colony maintenance | a city with a maintenance building; cities on another continent |
| cost | the Python cost modifiers, instance costs | a missionary under State Religion; a cathedral with Djenne; a class with iInstanceCostModifier |
| birth | the city's free promotions; the Charismatic experience rule | a city with a free-promotion building; a Charismatic seat with units past level 2 |

## Proposed runs

Each run uses the play package as the guide describes (`newgame.sh`, `play.sh`), one seat, the others AI.

1. **The export first.** The drafted export additions (`DRAFTS.md`: world size and handicap in the game; defence
   damage, We Love the King Day, the maintenance modifier, corporations, holy city and free buildings per city; the
   promotion-ready flag per unit; the defender's id per attack; no build list for a plot changed since last seen) go
   into a play build before any run, so every new state carries them. They need a registered prediction (gated path).
2. **A long run past the Classical era.** greco-huge.scn (g10's and g11's scenario), Noble, Marathon, the seat
   played by the supervised loop (`autoplay.py`) with the stand-in deciding at its stops, to turn 600 or the
   Renaissance, whichever comes first. A state every 25 turns (the play package keeps them). This tests the era-bound
   rules (obsolescence, state religion, chance first strikes, Waterworks, cathedrals) on the same map the current states
   come from.
3. **Later-era starts, a few turns each.** The scenario's GAME line names its start era (`wbs2scn.py`). The same map
   with the start era set to Medieval, Renaissance and Industrial, five turns each, a state every turn. This tests the
   later units, buildings, builds and the start era's cost percents without playing the whole game. The harness's
   scenario start sets the era from the GAME line (HarnessScenario.cpp:109) and then calls CvGame::initFreeState
   (HarnessScenario.cpp:166). For every tech and every alive team, initFreeState grants it when the tech's era is
   before the start era, when the handicap lists it as a free tech, or as an AI free tech for a team that is not human
   (CvGame.cpp:805-807), or when the civilization of a player on the team lists it (CvGame.cpp:821). It removes every
   other tech (setHasTech with false, CvGame.cpp:831). The scenario's TECH lines are applied after that
   (HarnessScenario.cpp:201-204), so they are kept. A scenario therefore needs no techs written in for the earlier
   eras.
4. **A Charismatic seat.** One of the starts in 3 with a Charismatic leader (TRAIT_CHARISMATIC,
   iLevelExperienceModifier -25), with units taken past level 2, before and after the experience draft. This tests the
   birth check's (a) part where the two experience rules differ.

## What each state must hold

The map export with build lists (rows of 21 values) and the river crossings; `military` with attacks; every city's
canTrain and canBuild with their production needed; every unit's promotions and promoOptions; the game's speed and
start era (already exported), and the export additions of step 1.

## Cost and order

Open: the time per turn at later eras (the turn time grows with the number of units and cities; P49's runs took 150
turns). The order above puts the cheap runs (1, 3, 4) before the long one (2). After each run, `check.py` runs over the
new states and the README's Checks section is written again from its output.

## Done (2026-12-06)

- **Run 1.** The export additions are in builds play-main23 and play-main24 (DRAFTS.md sections 4 and 8). g10's
  turn-304 snapshot was resumed on a copy (t10) and played to turn 330 with `end` each turn (27 states); copies resumed
  from the turn-300, turn-303 and turn-304 snapshots (t10d, t10c, t10b) settled all 877 old plot differences and all
  21 ambiguous attacks, and confirmed Eretria's day at turn 302.
- **Run 3.** Medieval, Renaissance and Industrial starts, 50 turns each instead of five (emed, eren, eind; 154
  states). Change to the plan: the scenario start gives no era starting units, and the Medieval start with only a scout
  and a settler crashed the mod's AI (CvPlayerAI::AI_unitValue divides by zero, CvPlayerAI.cpp:12048). The scenarios
  add per player the era's iStartingDefenseUnits and iStartingWorkerUnits (CIV4EraInfos.xml). They found a bug in
  check.py (eras compared in name order) and left BUILDING_WEST_POINT and BUILDING_HEROIC_EPIC *open*, which led to
  the highestUnitLevel export.
- **Run 4,** done with a constructed scenario instead of a played one: a Charismatic seat with axemen placed at levels
  1 to 5 around the thresholds (echr), and the same without the game's Python (echrn). Both make the same units ready;
  the experience rule is tested.
- **Constructed scenarios in place of most of run 2.** The scenario format sets terrain, rivers, features and
  improvements per plot, each unit's level, experience, damage and promotions, a city's buildings, religions and holy
  religions, techs, a state religion and civics; war is declared by order. Two of them:
  - ecmb (combat): the seat's two stacks among one defender per plot; the first state after the declaration lists the
    game's odds for 216 attacks. Every combat field but bAmphib now decided some attack's odds, all equal.
  - eera (era rules): Renaissance start with a state religion, a holy city, six world wonders in a city, a colony on a
    second continent, a two-plot island, farms in a chain from a river under TECH_WATERWORKS, an oasis and a permanent
    improvement. It found a rule check.py lacked (a corporation's prerequisite bonus) and tested colony maintenance,
    irrigation chains, world wonders per city, land area size and the state-religion rules of units and promotions.
- All checks equal the game over the 1318 states.

## Still not tested, and why

- No record carries the rule, so it decides nothing in this mod: unit HolyCity, MaxStartEra, ForceObsoleteTech and a
  land iMinAreaSize; building game options, bPrereqReligion and team instances; bNoFreshWater.
- The export cannot show it: bAmphib (no attack of a unit on a transport is listed).
- A scenario could reach it, not yet built: latitude (four Modern buildings), StateReligion with a state religion other
  than the building's, national wonders per city, VictoryPrereq, the Python peak, hill and desert rules, the spy,
  blitz and interception promotion rules (Industrial and later), the civic and game-option rules of UNIT_INQUISITOR,
  bRequiresRiverSide, impassable and city plots.
- A played game is needed: corporations present in cities (the scenario format sets none), and how rules combine over
  a long game (run 2). Its cost is still *open*: the later-era starts took 2 to 50 seconds a turn with 20 players on a
  huge map in their first 50 turns.
