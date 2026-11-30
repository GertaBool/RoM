# Playing the AI as the human, in the harness

A stand-in human (this agent) plays one seat turn by turn through the play seat
(`toolchain/harness/README.md`, "The play seat"; hypothesis H12, prediction P21). The aim is to meet the
opponent AI in live play, as the user does, and note each moment it is blind or miscalculates. Self-play
cannot show this, because both sides share the same weaknesses (`method/docs/mission.md`, section 2).

Sections 1 and 2 describe. Section 3 holds the readings. Section 4 lists what stays open.

## 1. Setup

- **Build.**
  - DLL: GitLab `main` `ede81881b7de` with the harness files (`toolchain/harness/build_dll.sh`), built with
    the play seat. The view's unit-count display was fixed in the source after this build.
  - XML and Python: the mod at the same commit, with the mod's Python running (`HARNESS_PYTHON=1`) and
    the scenario's options exactly as listed. That means Revolution on, barbarians and events off.
- **Game.**
  - The Mediterranean scenario, Standard WorldBuilder map (`med-standard.scn`), from turn 0.
  - Noble, Marathon, seed 20261130.
  - Seat 3 (Greece, start (41,18)) is human; the nine other civilizations are AI.
  - Snapshots every 25 turns (`HARNESS_SNAPSHOT`), so the game can be continued after a rebuild.
- **Game 1** (same settings) was abandoned at turn 242 to fix the seat's tools. Its orders cannot be
  replayed exactly (the research order changed meaning), so game 2 started again from turn 0.
- **What the stand-in sees:** only the seat's view. AI state was read only after the turns described,
  from the harness telemetry (`run.jsonl`: per player and turn, war plans, active operations and agenda).
- **How it plays:**
  - workers and work boats automated (a human option);
  - tiles left to the city governor, except where noted;
  - everything else ordered by hand.

## 2. Game 2, by turn

All figures are from the seat's views of that turn, or from the telemetry where marked.

**Turns 0–109.**
- T0: Athens founded at (41,18). The civics are the scenario's, with Oral Law, whose
  `YieldModifiers` are −25 food, −25 production and −10 commerce per cent (`CIV4CivicInfos.xml`). Athens
  makes 1 hammer and +1 food.
- T19: a goody hut gives Agriculture, which Settlers need (`PrereqTech`, `CIV4UnitInfos.xml`).
- T60: Pottery; Administration changed to Tablets (−10/−10/−10).
- T109: first Settler.

**Turns 116–262: four cities, then six.**
- T116 Sparta (44,21); T172 Corinth (40,23); T222 Argos (38,17); T235 Knossos (42,25).
- T193: the AIs met have 2 to 4 cities and scores of 76 to 115; the seat has 3 cities and score 74.
- T229: Carchemish (Hittite, (44,27)) holds one Javelineer, size 3, defence 0 %.
- T246: a second Javelineer stands next to Carchemish.
- T248: Carchemish belongs to a new player, Assyria (P10, two cities, score 37), created by the
  Revolution mod; four Javelineers in the city.
- T248: Rome has 6 cities and score 205.
- T265: Assyria has a Great General in Carchemish.

**Turn 262: Persia's landing.**
- Persia (P2, score 160, 5 cities) declares war.
- Two Javelineers from a Galley at (43,20) attack Sparta (two Warriors) and take it. One Warrior wins a
  defence (combat events, T262).
- On the plot after the capture: a Great General with the promotion `OPERATION_GENERAL_RAIDER`, the
  badge of the military-operations engine.
- *Telemetry, before T262:* Persia had a war plan from turn 240 or earlier, its agenda was Conquest,
  and its active operations were 0.
- *Telemetry, T263:* 1 active operation.

**Turns 263–293: after the capture.**
- T263: a second Galley arrives with a Spearman.
- T264: an attack on Athens from the sea. Athens' Warriors win two fights and lose one; one wounded
  Warrior is left.
- T264–293: no further Persian attack. The force stays in Sparta: two Galleys, the General, one or two
  Javelineers, two Spearmen.
- Sparta's defence goes from 0 % (T263) to 10 % (T282) and 40 % (T290).
- *Telemetry:* Persia's active operations are 1 from T263 to T274, 0 from T275 to T285, and 1 from
  T286; war plans 1, then 2 from T290; agenda Conquest throughout.
- The seat's peace offers (`AI_considerOffer`) are refused at T262 and T291.
- Research: Metal Casting at T272 (Spearmen); Bronze Working is 85 to 138 turns away at research rates
  of 8 to 12. Persia's Sparta at 40 % defence is out of reach of the seat's Spearmen.
- T291: Mycenae (39,27) and Pharsalos (36,20) founded.
- T293: the seat has 6 cities and score 115; Persia has score 220.

## 3. Readings

**1. Persia planned and carried out a sea landing against the seat's weakest coastal city.**
- *Facts:* T262. The target was Sparta, coastal, held by two Warriors. Persia had a war plan from turn
  240 or earlier, with Conquest as its agenda.
- *Would contradict it:* a war plan against another team in those turns (the telemetry counts plans,
  not their targets).

**2. The General in the landing was most likely created by the operations engine, not earned.**
- *Facts:*
  - At T262 the General carries the operation badge.
  - Persia had no active operation before T262 and one from T263.
  - The engine creates a General with `initUnit`, at no cost, when a player at war has no free one, in
    the city nearest its largest attack-city group (`codemap/guides/core-engines-review.md`, E2). Sparta,
    taken that turn, is such a city.
- *Would contradict it:* a Great General born to Persia from combat experience on T262 (the harness
  does not log unit creation; open).

**3. Persia stopped at the first city, with the seat's capital almost bare.**
- *Facts:*
  - T264: after one attack Athens has one wounded Warrior. Persia does not attack again in 29 turns,
    while its force stays one landing away.
  - The engine ends an operation when it takes its target: when the target city is the player's and
    the army stands within one plot, the operation's record is erased and its General moved into the
    city (`CvPlayerAI.cpp:16654–16691`).
  - The operation counted from T263 did not attack and ended at T275. Another, from T286, has not
    attacked by T293.
- *Would contradict it:* the force being needed to hold Sparta against a threat the AI can see. The
  seat had no unit within reach of Sparta except one Warrior at (47,21).

**4. The early economy is the bottleneck for both sides; the AI is not slower than the stand-in here.**
- *Facts:* the city counts and scores at T193, T248 and T293; Oral Law's −25 %.
- *Would contradict it:* the human of the logged games out-expanding the AIs at the same turns on this
  map. They are the benchmark (`diagnosis-1.md`, "Underlying: the AI's research is half the expert's").

## 4. Open

- **Where the General at T262 came from.** It needs a telemetry record of each unit created (owner,
  type, and whether by `initUnit` in `AI_updateMilitaryOperations`), which is a harness change under a
  registered prediction.
- **What the operations from T263 and T286 targeted, and why they did not attack.** It needs the
  operation records (target, state, roles delivered) in the telemetry. It may tie to E3 (target chosen
  without a path test) and PRE1 (roles never delivered) of the core-engines review.
- **The rest of the game.** It waits at T293 in `/root/play/g2`, with snapshots every 25 turns.
  Continuing it means retaking Sparta or making peace, then the Phalanx (strength 7, Bronze Working,
  copper/iron/obsidian) against Assyria or the Hittites.
