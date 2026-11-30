# The economy's structure, computed from the code

What moves the economy in this mod, derived from the rule records and from formulas read in the DLL source,
and checked against a real game state. Nothing here is simulated: `research/economy/model.py` recomputes every
figure (`python3 research/economy/model.py <records.json> <state.json>`; records from
`research/ai-warfare/tools/xmlread.py`, state from the play seat's `state.<n>.json`). The formulas were read with
comments removed (`codemap/tool/claims.py body <function>`).

Sections 1 and 2 describe. Section 3 holds the readings. Section 4 lists what stays open.

## 1. Formulas and what they give

**Food and growth** (`CvCity::growthThreshold`, defines, `GameSpeedInfo`):
- each citizen eats 3 food (`FOOD_CONSUMPTION_PER_POPULATION`);
- the growth box at size p is (30 + 10p) × 200 % on Marathon: 80, 100, 120, 140, 160, 180 for sizes 1 to 6.

**What a Settler costs** (`CvPlayer::getProductionNeeded` with iCost 0, plus `getUnitExtraCost`, set to
`getNewCityProductionValue`): free Settlement Essentials 26 + the city value 67 × 200 % = 134 + the starting
citizen's growth box 80 × 150 % = 120 = **280 production**. It does not grow with the number of cities. A Settler is
a food unit: its production per turn is the city's hammers plus its whole food surplus
(`CvCity::getProductionDifference`). The same number is 0.93 times the food of growing a city from size 1 to 4.

**The capital's food capacity** (the England game g4c, turn 164, its real tiles, best food first): the centre gives 3; the
best tiles give 7, 6, 5, 5 and then 2 each. Surplus with the p best tiles worked, and turns to fill the box:
size 1 +7 (11), 2 +10 (10), 3 +12 (10), 4 +14 (10), 5 +13 (12), 6 +12 (15), 8 +10 (22), 10 +8 (32), 12 +6 (50).
In that game London stayed at size 3 from turn 104 to 164 while building three Settlers.

**City maintenance** (`CvCity::calculateDistanceMaintenanceTimes100`, `calculateNumCitiesMaintenanceTimes100`):
- number-of-cities part per city: n × 100 (pop + 17)/18 × world 30 % × handicap 70 %, capped at 5 gold, × (100 + civic %);
- distance part per city: 25 × distance to the capital × (pop + 7)/10 × (100 + civic %) × world 80 % × handicap 75 % / 84
  (the largest plot distance of the 64 × 44 map);
- the formula reproduces all four cities of the game (1, 2, 1, 2 gold).

Total for n cities of size 4, at distance 6 from the capital, and what the n-th city adds (gold per turn):

| civics (number-of-cities %, distance %) | n = 4 | 8 | 12 | 16 | the n-th city adds, n = 4 / 8 / 12 / 16 |
|---|---|---|---|---|---|
| Patriarch + Tablets (+40, +20) | 9.3 | 30.4 | 61.8 | 103.5 | 3.6 / 6.2 / 8.8 / 11.4 |
| Oligarchy + Tribute + Slavery + Tablets (+20, +70) | 10.4 | 31.6 | 61.7 | 100.6 | 3.9 / 6.1 / 8.4 / 10.5 |
| Standardized Tablets + Oligarchy (+10, +5) | 7.7 | 24.8 | 49.9 | 83.1 | 3.0 / 5.0 / 7.0 / 9.0 |

**Improvements upgrade with worked time** (`CvPlot::doImprovementUpgrade`, `AICivicPolicy::improvementUpgradeStep`,
`CvGame::getImprovementUpgradeTime`): only a tile that is being worked advances. Progress per worked turn is
(100 + the civic upgrade-rate modifier) / 100; the chain cottage → hamlet → village → town needs 30, 60 and 120 progress
units (UpgradeTime 10, 20, 40 × 300 %), and the stages add 1, 2, 3 and 4 commerce. Civic modifiers: Trade School +100,
Guilds +50, Peasantry +50, Keynesian +30, Assembly +25, Coinage +20, Metals +15, Barter +10.
Commerce added by one continuously worked cottage tile after 100 / 150 / 200 / 250 worked turns: 180 / 330 / 480 / 670 at
the base rate, 220 / 380 / 580 / 780 at +50 %. Hamlet after 30 (20 at +50 %) worked turns, village after 90 (60), town
after 210 (140).

**Peasantry changes the cottage chain** (civic `ImprovementYieldChanges`): a worked grass-river tile (2/0/1) by stage,
food/hammers/commerce:

| stage | without Peasantry | with Peasantry | the worker's food balance (eats 3) |
|---|---|---|---|
| cottage | 2/0/2 (4) | 3/1/1 (5) | −1 vs 0 |
| hamlet | 2/0/3 (5) | 4/2/2 (8) | −1 vs +1 |
| village | 2/0/4 (6) | 4/3/2 (9) | −1 vs +1 |
| town | 2/0/5 (7) | 4/4/3 (11) | −1 vs +1 |

Peasantry needs Agriculture, an upkeep of none and 2 turns of anarchy alone.

**The AI games** (pooled, 200 civilizations, `research/passes-2-8/` runs): the median civilization has 1 city at turn 100,
2 at 150, 3 at 200. Its research is 14 at turn 100, 18 at 150, 31 at 250, 61 at 300 and 119 at 350 (doubling about every 50
turns after 250); production 9 at turn 150 and 177 at 350. Half the variance of the turn-350 output is the start
position and civ (34 to 59 %); within a start, turn-100 values predict nothing (rank correlation −0.1 to +0.2).

## 2. England's start (game g4c, turn 150, played by the AI from there on)

3 cities (sizes 3, 2, 1), 2 hammers each, research 19, gold 1. The AI median at turn 150 is 2 cities, population 6, 9
hammers, research 18.

## 3. Readings

**1. Time on worked tiles is the scarce input.** A town needs 210 worked turns; research and production in the AI games
double every 50 turns only after turn 250, which is when cottages begun around turn 100 reach hamlet and village.
- *Facts:* the upgrade rule and times above; the AI curves above.
- *Would contradict it:* the AI curves bending earlier than the first cottages could mature, or a civilization's output
  rising without a rise in improved worked tiles. The telemetry has no per-tile counts; open.

**2. Peasantry removes the food constraint on the cottage economy and is worth more raw yield at every stage.**
With it a worked cottage-chain tile feeds its worker from the hamlet stage on (+1) and yields 8 to 11 against 5 to 7,
paid in commerce (research costs ×6 on Marathon). It was available from turn 40 in the England game and not used.
- *Facts:* the table above; Peasantry's upgrade-rate bonus (+50 %) stacks with the chain.
- *Would contradict it:* commerce, not food and hammers, being the binding input in the first 150 turns (then −1 to −2
  commerce per tile would cost more than it returns), or a happiness or health cap binding before food does (section 4).

**3. The n-th city's maintenance (3.6 gold at 4 cities, 6.2 at 8, 11.4 at 16) means a city must earn that before it
pays.** A size-1 city with its centre tile and one worked tile makes about 2 hammers and 2 to 3 commerce. Expansion is
therefore an investment that is under water at first and pays through its own tiles' clocks.
- *Facts:* the maintenance table; the Settler cost; the AI's flat first 150 turns.
- *Would contradict it:* a new city's net output being positive within 30 turns in play.

**4. Civics matter through the clock and through maintenance more than through their headline.** Standardized Tablets
with Oligarchy saves 5.6 gold a turn at 8 cities against Patriarch with Tablets; the three-civic package (Oligarchy,
Tribute, Slavery) saves nothing on maintenance (the distance modifiers sum to +70 %).
- *Facts:* the maintenance table.

**5. A Settler costs about as much as growing a size-3 city to size 6,** and both draw on the same surplus; which is worth
more depends on the tile list (food specials) and the maintenance already paid.
- *Facts:* 280 against 80 + 100 + 120 = 300.

## 4. Open

- **Happiness and health caps** were not read: a city's size may stop at them before food does. Without them reading 2
  is a statement about food only.
- **Hammer and commerce values:** the exchange rate between a hammer and a commerce (buildings, wonders, research cost)
  decides whether Peasantry's yield shift is a gain; not computed.
- **Buildings** (granary, harbour, library, market: costs and effects against these figures) not computed.
- The six experiments registered as P26 to P31 (a Settler, gold, citizens, workers, a technology, a civic package, each
  against nothing, from a saved state) were withdrawn: each follows from the formulas above.
