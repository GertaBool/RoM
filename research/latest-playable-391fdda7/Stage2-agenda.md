# Player 12 changed strategy on turn 8

The frozen Stage 2 Earth18 recording (seed 1, 30 turns) captures a real change of agenda. Two different questions follow. Why did the AI switch? What changed when it did? The first can be answered at the score comparison. The second can be answered through the returned research weight. The selected production order remains unknown.

The companion script compares Git objects for CvPlayerAI.cpp, CvCityAI.cpp, AIFeedbackPolicy.h and AICityGovernorPolicy.h. All four match between 1af5ad7, Latest-Playable 391fdda7 and the local working files. The trace belongs to 1af5ad7. Shared code makes its arithmetic relevant to Latest-Playable. It does not show that the same game state arose there.

## The switch

Sequence numbers below refer to evidence/acceptance-trace.jsonl inside the frozen archive. The first line is a header. Player numbers are raw IDs.

| Review | Sites | Land | Science | Required to displace Science | Result | Research calls before next review |
|---|---:|---:|---:|---:|---|---|
| 93,400 on turn 4 | 1 | 860 | 751 | 902 | Science | 72 at weight 183 |
| 99,478 on turn 8 | 2 | 1,040 | 751 | 902 | Expand Land | 72 at weight 91 |

Both reviews report Science as the old agenda, no emergency, no bad-start directive and no financial trouble. In each, land has the highest raw score. The margin is max(150, floor(751 × 12 / 100)) = 150. Equality preserves the incumbent, so 901 still loses. See [the comparison and state writes](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L4788-4819) and Assets/XML/GlobalDefinesAlt.xml:859–864.

The [strategic snapshot](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L4446) takes the size of the city-site list. The [land formula](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L4595-4628) awards 180 per site up to four. The extra site accounts for exactly the 180-point increase. All eight other scores stayed fixed. The remaining land terms sum to 680 at each review. Individual inputs could have offset one another. The trace does not identify a plot or report every component. Holding the other terms fixed and reducing the turn 8 count to one gives 860 and retains Science.

The switch also changes the next comparison. At review 100,794 on turn 12, land is the incumbent at 1,040. A challenger needs 1,191 because floor(1,040 × 12 / 100) = 124 and the minimum remains 150. If land fell back to 860 with Science still at 751, land would remain the agenda. The same scores on turn 4 kept Science. A model needs the previous agenda.

## What the city AI can see

[Research starts at 125 and is capped at 110](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L2112-2136). The [economy adjustment](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L2312-2325) applies to eligible AI research. C++ truncates signed division toward zero.

| Agenda | Economy allocation | Adjustment | Returned weight |
|---|---:|---:|---:|
| Science | 520 | 100 + trunc(270 / 4) = 167% | floor(110 × 167 / 100) = 183 |
| Expand Land | 180 | 100 + trunc(−70 / 4) = 83% | floor(110 × 83 / 100) = 91 |

Both windows have 18 research evaluations per turn. The weight fell by 92 / 183 = 50.27%. Nothing in that calculation measures research output, slider position or technologies completed.

All 144 calls have game_object = −1. The recorder in recording-source/CvPlayerAI.cpp:2333–2335 uses −1 for a null city pointer. This excludes the two direct calls passing this in CvCityAI.cpp:5577 and 6044. It leaves [city yield valuation](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L10636-10654), technology valuation (CvPlayerAI.cpp:5905) and civic valuation (13902, 13917, 13984) among possible callers. There is no caller ID. The 144 evaluations cannot be assigned to any one of these paths from the event record.

For a concrete example inside AI_yieldValue, take 100 hundredths of research, base value 7 (CvCityAI.cpp:10235), exchange factor 100 and no emphasis. The contribution at line 10653 is floor(weight × 100 × 7 × 100 / 1,000,000). That is 12 before the switch and 6 after. Later food, production and commerce adjustments still apply. These are illustrative inputs.

## Why two sites do not imply two settlers

The empire counts entries in [m_aiAICitySites](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L24860-24916). The city separately checks the area, adjacency and ability to deliver a settler from its plot (CvCityAI.cpp:958, 971). For a solvent empire the [additional settler allowance](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L986-1023) is max(0, trunc((expansion budget − 100) / 120)). Science gives zero extra slots from 90. Expand Land gives two from 370.

For one city with two deliverable sites and no adverse war, the initial limit is min(floor((1 + 1) / 2), 2) = 1. Adding two and applying the site cap gives 2. With one deliverable site both agendas allow 1. [The early settler branch](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L2024-2035) also checks danger, affordability, producer, population, existing commitments, site quality and workers. A player-level opportunity and a city-level build order are distinct observations.

## Can governor advice explain the switch?

The answer is no for removing the direct governor score adjustment at turn 8 while holding the existing state fixed. [Each recommendation](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AIFeedbackPolicy.h#L22-55) has magnitude at most 100 per component, multiplied by evidence up to 1 and quality up to 1.5. [Averaging cities](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L4678-4703) keeps every component within ±150. The score calculation subtracts a neutral budget from each agenda budget, multiplies by the five signals, divides each product by 100 and divides the total by 10. Truncation can only reduce each individual absolute contribution.

| Agenda | Absolute deviations from neutral (180,250,200,100,50) | Maximum absolute adjustment |
|---|---|---:|
| Expand Land | 40 + 70 + 20 + 270 + 0 = 400 | 400 × 150 / 1,000 = 60 |
| Science | 0 + 270 + 40 + 10 + 0 = 320 | 320 × 150 / 1,000 = 48 |

Removing that adjustment leaves land at least 980 and Science at most 799. The smallest remaining lead is 181, still above 150. Every other agenda was at most 591 and the helper caps any adjustment at 120. No other candidate could take first place. This argument says nothing about a world where governors had never influenced cities on earlier turns.

There is evidence of a smaller feedback effect later. At event 62,439, turn 0, the city probe reports governor 6, Curator, for city 8192. At reviews 122,211 and 128,564, turns 24 and 28, the nine scores change by (−2, 0, 0, 0, 0, −1, −2, +1, +5) in enum order (CvPlayerAI.h:19–28).

Compiling the original policy headers and evaluating a single Curator with reputation zero gives the following adjustments.

| Completed terms | Survive | Recover | Land | Maritime | Consolidate | Power spike | Conquest | Science | Culture |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | −2 | 1 | 0 | 0 | 1 | −2 | −2 | 1 | 9 |
| 1 | −4 | 1 | 0 | 0 | 1 | −3 | −4 | 2 | 14 |

The difference matches all nine observed changes. The first term increases evidence from 250 to 400 per thousand. The [term calculation](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/AICityGovernorPolicy.h#L134-151) permits 20–30 turns given its bounded inputs. [The city review](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L10960-11071) updates reputation and tenure, and resets both when replacing the governor. This is a plausible explanation. The recording lacks the roster, individual terms, reputation and pre-feedback scores at both reviews. The exact match cannot establish that the Curator completed a term.

## What Stage 2 knows

In codemap/map, decisions.tsv records the review gate, ranking, overrides, retention and persistence. expressions.tsv contains e_agenda_score_expand_land, e_weight_commerce_cap and e_weight_economy_agenda. It marks e_agenda_governor_additions as structural. unresolved_semantics.tsv explicitly identifies u_agenda_feedback_helpers. The governor calculation above examines that existing boundary.

The persistence probe records the result after selection. A skipped review has no persistence event. The commerce probe records the return value. Neither records a candidate plot's competing yields or the order eventually pushed. The narrow missing evidence for this case is the governor signal at each review, the call site for each weight, and the local candidate comparison with its selected action. These would answer three separate questions.

From /workspace run `python3 work/comparison/agenda-follow.py` with the original inputs, Git and g++. The companion output lists the observed windows and the controlled header computations. No changes were made to the game, codemap or recording.
