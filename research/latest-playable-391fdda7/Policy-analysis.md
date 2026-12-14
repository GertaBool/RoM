# What the AI can see and what it can do

Source references use [Latest-Playable 391fdda7](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/tree/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL). Event numbers refer to the supplied Stage 2 Earth18 seed 1 trace. The controlled examples compile policy code from this checkout and give it artificial inputs. They measure sensitivity. The accompanying harness report separates those results from observed play.

## XML reaches the game. How much control survives?

The live interpreter queried the actual CyGlobalContext. It returned 3 for food per person and 100, 125, 25 and 25 for gold, research, culture and espionage weights. See CyGlobalContextInterface1.cpp:81, CyGlobalContextInterface2.cpp:66 and CyInfoInterface2.cpp:419. In [AI_commerceWeight](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L2112-2136), the DLL reads the same commerce info and immediately takes the smaller of the configured value and 110. This applies to every commerce category. Research is the only one of the four above the ceiling.

| XML research weight | Science today | Science using XML directly | Expand Land today | Expand Land using XML directly |
|---:|---:|---:|---:|---:|
| 100 | 167 | 167 | 83 | 83 |
| 110 | 183 | 183 | 91 | 91 |
| 115 | 183 | 192 | 91 | 95 |
| 125 | 183 | 208 | 91 | 103 |

These are valuations under player 12's recorded economic budgets at events 93400 and 99478. Start with 100 + trunc((budget − 250)/4), giving 167 or 83. Multiply by the base and divide by 100, dropping the fraction. Removing the single ceiling preserves the other adjustments. It does not imply a corresponding percentage change in research production. Player 12's actual research rate was 9 in both recorded states. See CvPlayerAI.cpp:2312–2325 and HarnessScenario.cpp:627. No balance change was applied.

### Broader audit

Across 225 top-level native files and 277 selected Python modules, the lexical scan indexed 8,755 lookup occurrences. The 1,060 rows in bounds.tsv comprise 934 containing a bound in the same statement window, 114 with a nearby bound and 12 with a nearby literal assignment. These are review leads. The scanner can associate unrelated expressions, crosses some control-flow boundaries, can misidentify nested getters and misses aliases, other branches, cached intermediates and copies of a number with no lookup. Its semicolon-based window works best for C++. The 693 indexed define names are a static input. Each active override still needs a source trace and a value sweep.

| Where | What the code does | How to interpret it |
|---|---|---|
| CvPlayerAI.cpp:2174–2176, 2211–2213 | Legendary culture divides the current weight by 50. A 25 input can become zero before later additions. A city at culture level 1 or lower floors the resulting intermediate weight at 800. | Two different branches. Test the surrounding culture levels separately. Early border growth can dominate XML. |
| CvPlayerAI.cpp:17206, 17218–17219 | One evaluation uses twice the civic change delay constrained to 6–500. A timer uses the revolution minimum and delay differently. | Delay 12 is inside the bound. Values 4 and 6 tie in that evaluation. Distinguish the AI planning interval from the legal revolution interval. |
| CvPlayerAI.cpp:19795–19849 | Positive production costs are doubled for event valuation. A cost of −1 substitutes 200 for a unit or 300 for a building before speed scaling. | An unbuildable item needs a value for the event. These substitutes imply a normal cost of 100 or 150. Verify against event rewards. |
| CvUnit.cpp:15565–15576 | Two DCM XML settings at 350 and 5 fall back to those numbers for nonpositive inputs. | Setting zero cannot disable this code. A random range must stay positive. Define a separate off switch if that behavior is wanted. |
| CvCityAI.cpp:10993 and AICityGovernorPolicy.h:52–61, 136 | A good food plot must exceed the XML consumption rate. Three eligibility tests and the term's food gap still use 3. | At population 4, food potential 15 and consumption 4, the fixed test clears a 12 requirement while actual upkeep would be 16. The growth test uses 15 instead of 20. Pass the consumption rate into the context once. |
| CvCityAI.cpp:6209–6214 | Barbarian defender calculations return before the subsequent assignment of 1. | A concrete false positive. This line does not override the barbarian setting. |

Separate unit conversion, legal bounds and tuning. A percentage domain of 0–100 can be necessary. A preference ceiling of 110 needs its own justification. Before moving a coefficient to XML, state the units, which score it changes, a default with a reference case and two input values that should lead to distinguishable behavior. Track the loader value, the value at each transformation and the chosen action separately.

## What a settlement score of 600 buys

The same starting number is in the Beyond the Sword SDK, CvPlayerAI.cpp:21003. Its units are internal plot valuation points. It is not a production cost or a predicted return in turns. [AI_foundValue](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L2579) starts partway through its work at 1,000, applies site-specific advantages and penalties and ordinarily divides the adjusted score by 3 plus the excess bad tiles over a quarter of the city radius, with excess floored at zero. Starting plots have different rules. See lines 2333–3365.

[The minimum](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L24495-24530) uses C = 1 + gold rate + research rate + positive net gold transfers and E = inflated expenses + the magnitude of negative transfers. With integer division, compute S = clamp(100C / max(1, floor(C/4), C − E), 100, 250). Multiply 600 by S/100, truncate, then multiply by the war percentage divided by 100 and truncate again. War pressure is capped at 175%. At C = 100 and E = 50 the peacetime minimum is 1,200. The overall range is 600–2,625.

The shortlist requires strictly more than the minimum (CvPlayerAI.cpp:1310, 24560). With divisor 3, 1,802 becomes 600 and misses. 1,803 becomes 601 and passes. At maximum pressure the raw adjusted score must reach 7,878. Other gates use different comparisons, including a greater-than-or-equal test at CvCityAI.cpp:2030. Keep the short list selective. Record its size separately from all viable alternatives and the number deliverable within the proposed agenda's time limit.

A way to give the minimum economic meaning is to compare matched starts with the same city building a settler or its next best order. Record the turn of founding, lost growth during construction, worker and escort turns, upkeep, net output and first access to resources over the same period. Track the first turn the expansion repays its cost. Test how often each starting score range repays before the next strategic deadline, on held-out maps. Report food, production and commerce separately until their exchange rates have an explicit basis. Do not charge a cost again if it is already incorporated in site scoring.

### Cross-region interference

[City production](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L958-1023) counts the sites the producer can serve. [The existing settler count](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L12190-12199) includes empire-wide active and queued units. In a controlled two-city case with expansion budget 370, solvent finances and peace, the starting allowance is one, with two extra slots, capped by available sites. One site near B gives a cap of one. If A has one commitment, 1 < 1 is false. With two sites reachable from B, the cap rises to two and 1 < 2 passes. That only opens a gate. It does not order production. See also CvCityAI.cpp:2024–2035, 2325–2334 and 3070–3078.

Production queues store the role of the unit. The mission may be assigned later. An area mismatch alone cannot establish that the same site cannot be served by sea. For each suspected incident identify the producing city, queued and active parties, actual mission if known, eligible site set and the first other gate that would have stopped the order. Re-run a matched case with the contested commitment removed before attributing a delay. A missing mission is unknown, never evidence of a free destination.

### Naval priority

[Intent](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AIHierarchyPolicy.h#L53-84) puts floor(naval priority / 4) into logistics. The horizon is clamp(24 − floor(expansion budget/40) − floor(logistics/250), 8, 24). In the recorded switch naval priority rises from 553 to 1,000 and logistics from 650 to 714. Both logistics values contribute 2. The budget changes from 90 to 370, contributing 2 then 9. That explains all seven lost turns, 20 down to 13.

Holding every other final input constant, subtracting the naval increment of 250 − 138 leaves logistics 602. This still gives a 13-turn horizon. The per-turn discount factor changes from 16 to 17. For a score of 1,000 delivered in ten turns the discounted value falls from floor(100000/260) = 384 to floor(100000/270) = 370. A 14-turn route still fails the time check. See AISettlementPolicy.h:54–62, CvUnitAI.cpp:10999–11017 and 17089–17171. The immediate ship calculation adds two boarding and landing turns.

[Naval production](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L1781-1831) uses the priority directly. Weighted mobile demand counts attack units, twice city attackers, half counter units and twice settlers. At demand ten, 553 means a divisor of 5 and two desired assault transports. At 1,000 the divisor is 3 and the target is four. With one coastal city both targets fall to one. The warship branch opens at 600 and is also capped by coastal cities. Danger, finances, availability and earlier choices can stop production. These targets use assault transports and combat ships. The separate settler transport requests at 1612–1621 and 2291–2325 have no direct naval-priority term. A high score is insufficient evidence of an available settler ship.

## Governors, terrain and what could be improved

[Appointment](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L10960-11071) scans the city radius when filling a vacancy or reviewing a term. A tile counts if its assigned working city is this one. It need not currently have a citizen on it. The three potentials are the sums of food, production and commerce from those tiles. A population-four city can therefore receive credit for more tiles than its citizens could work at once. [Selection](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AICityGovernorPolicy.h#L45-124) ranks the eligible specializations deterministically. A strict comparison leaves the earlier enum entry ahead on a tie. A valid incumbent scoring zero or better is retained without comparing its competitors.

| Input | Already represented | What the score misses |
|---|---|---|
| Terrain and resources | Cached yield incorporates terrain, features, hills, rivers and team-visible bonuses. A bonus can also improve the current improvement yield. | The incremental value of connecting the first copy, a duplicate, a strategic requirement or a trade surplus is not individually estimated. A visible water bonus counts as seafood regardless of type. |
| Improvements and civics | Existing irrigation, routes, improvements, technology and relevant player or team yield modifiers can affect the sum. | A mine possible next term, a delayed upgrade or a different civic does not enter as a forecast. |
| Buildings | Effects on river and sea tiles can enter plot yields. Health, happiness and extra route slots affect other fields. | General city conversion multipliers and future buildings do not multiply all plot totals. Commerce potential measures raw commerce, not research after libraries and the slider. |
| Trade | The governor sees route capacity, foreign partners actually present and capital connectivity. | An empty slot can count toward prosperity. Two partners with very different profits can give the same governor inputs. |

Source trail through CvPlot.cpp:6279–6346, 6373–6440, 6450–6610, 6646, CvPlayer.cpp:18427 and CvCity.cpp:4496–4499, 9470–9476, 9697–9714, 12602–12623, 12739. CvCityAI.cpp:12078–12166 adds an indirect resource channel through culture pressure. The worker AI already evaluates future builds, upgrades and connection value in CvCityAI.cpp:11152, 11431, 11488–11524.

For a forecast, take the best legal build the worker can reach and complete during the term. Compare the same city's worked tiles before and after the build, including the citizen displaced by working the new tile. Count the delta only for the remaining turns after completion. For a +2 food improvement finished with eight turns left, the maximum credit is 16 food. If the tile is worked for just three turns it is six before displacement. Subtract the displaced tile's lost output and account for worker time. Apply existing building and civic bonuses once. Value a new connection through the extra health, happiness, trade or unlocked production it actually supplies. Measure actual trade yield separately from unused capacity. Report attainable and realized output side by side.

### What the term review rewards

[Prosperity and review](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AICityGovernorPolicy.h#L127-152) use integer arithmetic. Let Q be 3 × population + food potential + production potential + commerce potential + 6 × route capacity + 4 × health margin + 4 × happiness margin + 20 if connected − 4 × distance maintenance − 20 if in danger. The margins are limited to ±10. The +3 for population here is a valuation coefficient. The source does not establish that this particular 3 is a food requirement.

A population-four connected city with 15 food, 8 production, 12 commerce, two good food tiles, one route and otherwise zero inputs selects Scholar. Its initial Q is 12 + 15 + 8 + 12 + 6 + 20 = 73. The largest of the food, infrastructure and connection gaps is 4. Term length is 20 + floor(4/2) = 22. With the current gap limits a newly calculated term ranges from 20 to 30 turns even though the final clamp permits 40.

Let T be elapsed turns and U be undisturbed turns. If 2U < T, performance is zero. Otherwise first truncate 100 × (Q end − Q start) / T toward zero. Multiply this integer by U/T, truncate again, then limit to ±100.

| Single change at review after 22 turns | Ending Q | Performance | Outcome |
|---|---:|---:|---|
| Four more potential production | 77 | 18 | Scholar retained |
| One extra route slot, still no partner | 79 | 27 | Scholar retained |
| Danger only on review turn | 53 | −85 | Castellan replaces Scholar |
| One less health margin | 69 | −18 | Steward replaces Scholar |
| Population up one | 76 | 13 | Scholar retained |
| Danger once midterm, gone at review and all else equal | 73 | 0 | Scholar retained |

The last comparison shows the importance of timing. One disrupted turn at the end can outweigh almost a whole quiet term. It also shows why the incremental effect of a slot needs to be compared with commerce from an occupied route.

In the boundary test Q falls from 77 to 73. With 11 disrupted turns raw performance is −18, adjusted to −9, and the Scholar is replaced. With 12 disrupted turns there is too little evidence, recorded performance is zero, the Scholar remains and gains a completed term. At zero reputation the evidence factor rises from 25% to 40%. For the Scholar's economy component that is 25 to 40 before empire aggregation. Reputation itself remains zero. If nonzero, the update truncates (3 × old reputation + performance)/4. Term credit stops at five. See [feedback](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AIFeedbackPolicy.h#L22-55).

The grid spans 20–30 elapsed turns, every possible disruption count, and integer changes in Q from −30 through +30. There are 286 duration/disruption pairs × 61 changes = 17,446 cases for a still-eligible Scholar. Of those 8,686 returned zero, including 4,200 with falling Q. In 13,066 cases the incumbent stayed and gained term credit. These are counts in a constructed grid with equal weighting, not a frequency estimate for a game.

**Assessment.** Experience currently measures elapsed service under continued eligibility. It can increase influence when the review had insufficient evidence to judge performance. Whether that is desirable depends on what that influence is supposed to reward. If the intended measure is confidence in results, keep service and observed performance separate, leave reputation unchanged on an inconclusive review and accumulate only the observed portion for confidence. Compare similar undisturbed windows at the start and end to reduce dependence on a one-turn shock. This is a proposed interpretation.

**Emergency response.** While a term is active, danger increments the disruption count and the governor update returns. No temporary replacement and automatic reinstatement appeared in the appointment path. CvCityAI.cpp:12032–12075 can hurry or choose a defender under local pressure, and 8435 onward handles drafting. Other priorities can therefore override ordinary city orders. An acting specialist would require a distinct temporary role, a reason for activation and restoration once pressure clears if the incumbent remains eligible. Count neither a second appointment nor an extra completed term for that interval. Compare defense response time and the cost of abandoned orders before changing current behavior.
