# How an army’s upgrade estimate affects city spending

Latest-Playable · GitLab commit [391fdda7](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/tree/391fdda70e8f94903976947752a991c86835d883/Assets) · Read-only gameplay review

**The order in which the AI visits its units can change what a city can afford.** The AI reuses the first unit’s estimated price for other units of the same type. In a controlled example this made a 30-gold city purchase pass or fail without changing the treasury, army composition or city. The actual upgrade still uses the individual unit’s price.

These results come from pinned source, XML and controlled C++03 tests. No live save was run. The frequencies below describe the test grid alone. All file references are under Assets, with C++ in CvGameCoreDLL. The findings concern the production source. They do not establish that the codemap executes these rules.

## 1. The first unit can set the estimate for a whole group

[The estimator](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L22881-22990) skips units below the experience threshold, normally zero. For an unseen type it tests higher-valued upgrades for the unit’s role and area, checks the upgrade tree and training in the capital or a nearby city, then averages the qualifying prices, dropping any fraction. For later units of that type, a positive number is reused and −1 skips the unit. A zero average is treated as uncomputed.

Take two same-type units of experience 3, each with one eligible upgrade costing 100 before promotion discounts. A 50% discount makes one price 50. The individual sum is 150.

| First unit examined | Estimate | Error against 150 |
|---|---:|---:|
| Full price | 100 + 100 = 200 | +50, or +33⅓% |
| Half price | 50 + 50 = 100 | −50, or −33⅓% |

More generally, for n units with one eligible price each, the estimate is n × first price when that price is positive. The error is n × (first price − group mean). With 9 full-price units and one half-price unit, the sum is 950. The estimate is 500 or 1,000. A single unusual first unit can have an outsized effect. With multiple choices the individual average is itself a planning approximation.

**Evidence for differing prices.** The [promotion file](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/Units/CIV4PromotionInfos.xml#L657-700) contains 244 discount fields. Of these, 235 are zero, five are 10%, one is 20%, one is 25% and two are 50% (lines 53, 700, 2613, 2847 and 16065–16333). The [Great General](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/Units/CIV4UnitInfos.xml#L64743) grants PROMOTION_LEADER through [the leader action](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvUnit.cpp#L7806-7828). CvInfos.cpp:2828 reads the field. CvUnit.cpp:12801 and 11857–11866 apply and accumulate it. The price of 100 is a test input. The grid uses five distinct field values without assuming every promotion applies to every unit.

- All 25 ordered discount pairs were tested. The 20 unequal pairs disagreed with the individual sum. All five equal pairs matched.
- With equal prices but only one role valuing the upgrade, the estimate was 0 or 200 against an individual total of 100. Role values were controlled inputs. A failed first check can therefore suppress later candidates.
- In a synthetic boundary check, free first then full price gave 100, while full price first gave 200. This checks the zero sentinel. It does not establish a legal 100% promotion combination.

### Which price is used?

[Native pricing](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvUnit.cpp#L7958-8004) starts from [20 plus one gold per positive point of production difference](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/GlobalDefines.xml#L1004-1009), applies AI handicap and era adjustments where applicable, then the owner modifier and the promotion discount. For a nonnegative price P and discount d%, the final step is P − floor(P × d / 100). For example, 51 at 50% becomes 26.

[The XML callback switch](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/PythonCallbackDefines.xml#L165-166) is on. [RoMSettings.xml](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/Config/RoMSettings.xml#L16) registers [RoMGameUtils.py](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/Python/RoMGameUtils.py#L473-495). A nonnegative callback result replaces native pricing. Rapid Prototyping plus Personal Replicators triggers a recalculation, discount and final halving with a zero floor. Otherwise the handler returns −1 for native pricing. The IDs are resolved at lines 224–225. CyPlayerInterface1.cpp:138,160,320 and CyUnitInterface1.cpp:380 expose the bonus, production, owner modifier and unit discount. CyInfoInterface2.cpp:155,158 exposes the two handicap factors. This is a source trace, without an in-game callback log.

## 2. The estimate can decide whether a city finishes production early

[The empire purchase loop](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L506-540) runs [before cities resolve production](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayer.cpp#L3966-3981). It protects the larger of the AI gold target and a reserve for losses. A [city candidate](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L8537-8572) must be legal, in order, cost no population, have more than one finite turn left and fit the surplus. The highest positive score wins, with at most eight purchases or the number of cities, whichever is smaller.

**Worked example.** Six cities, population 33, 128 elapsed turns, Normal speed, 400 total commerce, peace, research enabled, no deficit, no corporate or extra target. The [standard speed](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/GlobalDefines.xml#L77-78) is Marathon. The [speed table](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/GameInfo/CIV4GameSpeedInfo.xml#L76-270) gives 700 and 1,470 calendar turns. Integer division drops fractions at each step.

1. The calendar percentage is floor(100 × 700 / 1,470) = 47.
2. The [base target](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L4173-4294) is 6 × 3 + floor(33 / 3) + floor(128 × 50 / 47) = 18 + 11 + 136 = 165. Normal’s production and research multiplier is 100%.
3. Peace adds half the estimated upgrade cost. Neither [reserve limit](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/GlobalDefinesAlt.xml#L799-804) nor the overall commerce limit binds here.
4. Give the empire 260 gold and one otherwise eligible settler rush costing 30 with four turns left. Its [score](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AIDecisionPolicy.h#L106-112) if affordable is floor(12 × (4 − 1) × 1,000 / 30) = 1,200.

| Estimate source | Gold target | Gold above target | City score | Upgrade budget if starting separately at 260 |
|---|---:|---:|---:|---:|
| Half price first | 215 | 45 | 1,200 | 45 |
| Individual sum for comparison | 240 | 20 | 0 | 20 |
| Full price first | 265 | −5 | 0 | 1 |

The last column holds starting gold fixed for a separate decision. A completed city purchase would reduce available gold. For this example any treasury from 245 through 294 inclusive changes eligibility between the two orders. The two minimum balances are 215 + 30 and 265 + 30. A larger deficit reserve can mask the difference.

**Cross-check.** Across six speeds × peace or war × commerce of 40, 100, 400 or 4,000, changing the estimate from 100 to 200 moved 23 of 48 targets. All 24 low-commerce cases were capped, as was Quick at war with 400 commerce. The 30-gold candidate changed score in two cases, both Normal at peace with commerce 400 or 4,000. The test used the real target calculation and city affordability and score expressions, with upstream eligibility and values supplied. It did not simulate the entire turn.

**Configuration and reachability.** [Four civic entries](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/GameInfo/CIV4CivicInfos.xml#L2001-2354) enable HURRY_GOLD at lines 2001, 2117, 2233 and 2353 (Fiscus, National Debt, National Banking and Planned Allocation). The local base-game file work/inputs/Civ4/XML/GameInfo/CIV4HurryInfo.xml:18–22 sets three gold per adjusted production point. Thus 10 adjusted points cost 30 per [CvCity.cpp](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCity.cpp#L5531-5547). This input is inherited separately from the mod. CvXMLLoadUtilitySet.cpp:817 loads the table. The older formula at CvCityAI.cpp:8817 looks relevant in a call graph, but [line 8774](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L8774-8819) skips it for ordinary AI gold purchases with zero population cost. Forced and emergency purchases have earlier paths.

## 3. An upgrade can take the treasury below its target

The [budget calculation](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L652-666) takes the smaller of the wish list (half the estimate in peace, all at war) and the nonnegative surplus. Financial trouble divides it by three. The minimum is one, explicitly allowing an attempt even with no surplus.

The [four passes](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L674-820) treat terrain-restricted units and certain city defenders as priorities. These first two passes bypass the budget check. The later passes ask whether spending **so far** is below budget. The next price only has to fit the [whole treasury](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvUnit.cpp#L8103-8129). A successful upgrade [deducts the full price](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvUnit.cpp#L8376-8389).

Start with 500, target 460, peace estimate 400 and no financial trouble. The budget is min(200, 40) = 40. Spend 30. Because 30 < 40, another otherwise legal upgrade priced at 100 can proceed. The result is 370 gold, 90 below target. The test ran the budget and final-pass check with assumed payments. It did not spawn game units. This is a soft spending rule. The minimum and priority exceptions may be deliberate.

## 4. The same turn can retain an outdated amount

[The outer cache](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L22881-22887) checks game turn and experience threshold. With two experience-3 units initially priced at 100 each, changing the first discount to 50% left the returned amount at 200. Changing the threshold from 0 to 1 kept both units eligible but recomputed 100. The individual sum was 150. This separates stale data from the first-unit effect.

CvPlayerAI.cpp:330, 19423–19425, 19628–19630 and 22985–22987 cover reset, save/load and storage. [Promotion precedes upgrade budgeting](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L624-666), so an earlier query and later discount change could matter. The test establishes reuse under those conditions. It does not establish how often they coincide in a game or imply save corruption.

## 5. Equal-valued upgrades favor the last candidate

[The selector](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvUnitAI.cpp#L643-689) checks preferred roles first, then broadens the search only if necessary. It selects by value. The estimator takes an average and does not require immediate [movement or territory readiness](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvUnit.cpp#L8131-8159). It therefore cannot predict the actual charge even when every unit is identical.

For three legal candidates of equal best value in one pass, the first becomes the provisional winner. The second has a half chance to replace it. The third has a half chance to replace either. This gives roughly 25%, 25%, 50% in scan order. With uniformly distributed initial 32-bit seeds and two consecutive draws, the exact winning counts are **1,073,741,823 / 1,073,741,825 / 2,147,483,648** out of 4,294,967,296. Two candidates alone split evenly. A tied but ineligible candidate can consume a draw before the eligibility check at lines 669–670.

[The random draw](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvGame.cpp#L9007-9010) uses [CvRandom.cpp](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvRandom.cpp#L53-73), constants at lines 9–11, CvRandom.h:32 and CvGameCoreDLL.h:135. Each step multiplies the seed by 1,103,515,245, adds 12,345 and keeps the low 32 bits. A draw out of two returns the top bit. The odd multiplier visits every output once across all input seeds. For the second candidate to survive, the first draw must be zero and the next one must be one. Counting that transition across the lower 2³¹ states gave 1,073,741,825 by both integer summation and direct enumeration. This assumes no intervening random draws.

Of 373 base mod unit records, 23 declare at least three distinct direct upgrade classes. The [Warrior](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/Units/CIV4UnitInfos.xml#L9717-9730) lists Axeman, Spearman and Light Swordsman. The [class table](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/Units/CIV4UnitClassInfos.xml#L471-552) places Light Swordsman first among these. These are possible branches. No particular three-way tie has been observed in play. Civilization mappings, available technology, role, value and affordability all matter.

## How to verify in a save

Record the first estimator call each turn, threshold, iteration order, type, role, area, discount and each available price. Compare against the target and city reserve before the purchase loop. Record promotion changes and the actual charge on each later pass. For tie checks, record the candidate order, values and existing random draws without consuming new ones. Keep the estimate, individual quotes, chosen price and treasury change separate in any gameplay model.

The companion script reads pinned Git objects. From /workspace run `python3 work/comparison/upgrade-audit.py work/playable` with Git, Python 3 and g++ installed. The second check is in work/comparison/tie-check.cpp. The tests use isolated stand-ins for game state. No production or codemap changes were made.
