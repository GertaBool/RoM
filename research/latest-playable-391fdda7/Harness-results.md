# What happened in 200 turns of Earth18

**The rebuilt harness reproduced all 201 shared state frames with the additional probes on and off.** This includes the initial frame. Each live campaign reported 200 BeginGameTurn and 200 EndGameTurn events. The random draw logs cover turns 0–2 only and match byte for byte. The match is between the same rebuilt executable and DLL with a recording switch changed. It cannot establish equivalence to the commercial executable.

Start with Earth18.html. Select an empire, a metric and a turn. The lower tables show the full history for that empire. Selecting a governor review moves to the first recorded frame with that appointment. The companion archive contains raw logs, source manifests, verification tools and CSV tables. The frozen and live columns represent two distinct experiments.

## Experimental controls

| Quantity | Frozen Stage 2, inert Python | Latest-Playable, live Python |
|---|---:|---:|
| Game source | 1af5ad7 | 391fdda7 |
| Cities at turns 30, 100, 150, 200 | 18, 18, 30, 52 | 18, 18, 29, 51 |
| First recorded second city | China, turn 103 | China, turn 103 |
| Civilizations ever reaching two cities | 15 | 16 |
| Civilizations ever reaching three cities | 13 | 12 |
| Civilizations represented at turn 200 | 18 | 17 |
| Population at turn 200 | 157 | 154 |
| Research rate at turn 200 | 394 | 401 |
| Expand Land turns / observed civilization-turns | 3,309 / 3,600 (91.9%) | 3,101 / 3,557 (87.2%) |

The frozen 200-turn run also matched the original archive through turn 30 on every common field except wall time. It recorded 486 extra attitude breakdowns. The rebuilt inert check matched the frozen opening on common player fields over turns 0–3. With live Python enabled, some attitude components already differ in the initial frame. The first differences in individual players' numeric summary fields occur on turn 55. Mali has 76 gold instead of 0, and Inca has five technologies instead of four. The builds, script execution and harness configurations vary together in the long comparison. Assigning every difference to Python would require a 200-turn inert control on the rebuilt pair.

The live Python log records the razing of Delhi and player 1 becoming inactive. India's last frame is 157. Joining by row number after that point would assign Chinese observations to India and shift subsequent players. The comparison uses player IDs. Missing turns do not count toward India's agenda totals. The denominator for live play is 18 × 200 − 43 = 3,557. The initial frame is excluded.

Both live runs loaded the same input manifests. The loader made 396 successful XML requests for 358 distinct paths. Of those, 239 were in Modules, 74 in the base mod XML tree, 30 in the BtS fallback and 15 in the original Civilization IV fallback. The startup snapshot records 81 mod Python imports, 14 BtS, 12 original game and 28 library or boot entries with file paths. Later imports and built-in modules without files fall outside the snapshot. See campaign/sources.tsv, xml-bridge.tsv and python-imports.tsv.

## The research weight now has an identifiable caller

The live recording contains 579,280 direct commerce-weight results, including 375,773 research results. It captures the following call sites in the unmodified GitLab source. The counts measure repeated calculations, never independent production decisions.

| Source line | Routine | All types | Research |
|---|---|---:|---:|
| CvCityAI.cpp 5577 | AI_buildingValueThreshold | 120 | 0 |
| CvCityAI.cpp 6044 | AI_processValue | 0 | 0 |
| CvCityAI.cpp 10640 | AI_yieldValue | 431,904 | 338,959 |
| CvPlayerAI.cpp 5905 | AI_techValue | 448 | 112 |
| CvPlayerAI.cpp 13917 | AI_civicValue | 736 | 184 |
| CvPlayerAI.cpp 13984 | AI_civicValue | 146,072 | 36,518 |

England's city 8192 called [AI_yieldValue](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCityAI.cpp#L10640) for research 18 times per turn over turns 4–11. All 72 results on turns 4–7 were 183, and all 72 on turns 8–11 were 91. It passes no city argument to the weight function. Recording the caller's own ID solves the earlier ambiguity. These are fresh observations. The stored historical events still have no caller IDs. The live XML bridge saw 125 before the DLL applied its ceiling. Policy-analysis.md explains the arithmetic. Actual research was 9 at both reviews.

## What settlement decisions looked like

England had 14 cached candidates and two shortlisted plots at turn 8. Expansion budget was 370 per thousand, naval priority 1,000, logistics 714 and horizon 13. The first visible settler order came on frame 82. The unit appeared at 103. Its founding mission pointed to (55,55) at 104 and 105. The target disappeared at 106 and the second city appeared at 107. A later founding mission is evidence of where a unit was heading at that time. A queue entry at 82 has no stored destination in this recording.

Mali spent all 200 turns pursuing land expansion and finished with one city at population one. Its five recorded opening checks show a best land score of 17,108. The required opening population fell from five to three, remaining above one throughout. The empire still shows a queued settler from frame 152. Other production branches exist at CvCityAI.cpp:2327–2334 and 3070–3078. The population requirement only governs this specific opening path. No frame shows a Mali settler on a founding mission. To learn why progress stalled, the next necessary observations are the active order, invested production, food surplus and reason for cancellation or replacement. A high score alone does not establish a viable start.

The national minimum appeared 5,647 times and ranged from 600 to 1,200. 3,107 reads were exactly 600. The opening population check fell short in 124 of 241 evaluations. In 49 of 494 capacity calculations a positive cap was already met while sites remained. Only 17 of 241 opening evaluations had a positive cap already met. Other gates may also have blocked production. Counts include repeated calls. No player held cities in two distinct land areas in the same recorded frame. **There is no direct test of the two-continent interference hypothesis here.** A purpose-built two-area start is necessary.

The census covers 59 distinct owner and settler ID pairs over 475 unit observations. Only 29 pairs ever showed a founding target, across 80 observations. A mission can be assigned and completed between frames. The data cannot establish that the other 30 were idle.

## What governor reviews reward

All 207 reviews reconcile with the previous baseline, the inputs at review and a subsequent recorded term. 174 renewed terms first appeared in the same numbered frame and 33 in the next. The join uses owner, city, term start and baseline Q. The results are in campaign/decomposition.csv. The population, health and other delta columns in that table are changes in Q points. Raw inputs are in context.csv.

* 162 governors stayed. 41 were replaced after negative evaluations. Four were replaced because they lost eligibility despite positive scores.
* 35 scored the maximum of 100. In 24 of those the population stayed constant. Six reached the maximum solely through changes in plot potential among the measured components.
* 30 scored zero. Of those, 26 gained another completed term. No review had more than half of its term disrupted. The insufficient-observation case was replicated in controlled tests only.
* 13 of the 259 appointment or review observations had positive route capacity, including nine with zero trade commerce. That demonstrates a difference between what the formula credits and realized commerce. Zero commerce alone cannot distinguish an empty slot from rounding.

### England's capital, city 8192

At turn 24 the Curator had four disrupted turns, unchanged Q of 77, zero performance and one term of credit. At 48 the city was still population one. Food potential rose from 19 to 36, production from 3 to 8, commerce from 8 to 16. The sum rose by 17 + 5 + 8 = 30. Q became 107. With no disruptions, 100 × 30 / 24 = 125, capped at 100. The assigned water count rose from four to eight. This evaluation rewarded a larger pool of available yields, even though a single citizen could not work them all.

At turn 90 the population had grown from two to three. The three plot totals were unchanged. Health and happiness margins each fell by one. Q changed by 3 − 4 − 4 = −5. The 20-turn raw score was −25. Three disruptions left 17 undisturbed turns, giving trunc(−25 × 17 / 20) = −21. A Castellan replaced the Curator despite zero immediate danger. Culture pressure of 432 exceeded the Castellan threshold of 70. The incumbent was excluded from the replacement ranking.

At 110 the same city lost 32 points of plot potential and gained four points of happiness. Q fell from 131 to 103. The performance floor of −100 applied and a Curator returned. The empire's second city had appeared on frame 107. Reassignment of plots is a plausible contributor. A per-plot ownership history would be needed to distinguish it from damage, border changes or other causes. This sequence is ordinary replacement and reappointment, with experience reset each time. It provides no evidence of an emergency loan or restoration mechanism.

## How to read the evidence

The raw file campaign/decisions.txt is space-delimited. Each line starts with turn and event kind. The remaining fields follow the matching CSV header after turn, except weight, whose raw fields are player, caller city, source line, commerce enum and result. weights.csv groups repeated values. player IDs are zero-based. Commerce 0–3 means gold, research, culture, espionage. Governor 0–8 means Steward, Agriculturalist, Harbormaster, Merchant, Industrialist, Scholar, Curator, Castellan, Colonial. A value of −1 means no appointment. The numbers in a shortlist are plot indices. The frame file records current cached values without asking the AI to recompute them.

The map and seed are fixed. The game options exclude Revolution, random events, barbarians, barbarian civilizations and tech diffusion. Nothing in these tests measures how those systems change the results. The campaign validates the headless recording path for this setup. Gameplay sources, XML and production DLLs were left unchanged.


---

# Rise of Mankind harness comparison and operating notes

The game has an executable and a DLL. The executable normally supplies services the DLL expects. The harness replaces that executable with a small Windows driver. It initializes the DLL, loads the rules, creates or restores the world, advances turns and records observations. Its implementation of pathfinding and XML access is in engine.cpp and xmldom.cpp. Some services such as rendering, sound, user input and networking are simulated or absent. A headless game cannot establish complete equivalence to the retail executable.

The **codemap** indexes relationships between source files. A **recording** observes particular evaluations during one game. The **harness** is the program running that game. The three have separate version histories. A stock game DLL lacks the harness exports that load a scenario, advance the game and write telemetry. The paired harness DLL includes the mod code, harness-specific functions and hooks in a private source copy. Compiling a stock DLL does not build this pair.

## GitHub branch assessment

The 18 remote heads of GertaBool/RoM resolve to four Git tree IDs for toolchain/harness. This compares the bytes at the branch tips. It does not imply that every commit in the history was executed. branches.tsv lists every tip and exact tree ID. Tests below use the selected tree. The other three assessments use source comparison and a check for the APIs in the production headers.

| Tree | Branches | Capabilities and constraints for this game |
|---|---|---|
| [0dbf07a9](https://github.com/GertaBool/RoM/tree/c913979/toolchain/harness) | fixes/pedia-localization and tools/civ4-art-studio | 30 files. Runs scenarios, diagnostics, human-model tests and saves. No graphics test switch in the driver, live Python bridge or governor counts. Direct calls to AI_balanceNoWarProb and AI_stagedForecast require APIs absent from the pinned headers. |
| [947a7535](https://github.com/GertaBool/RoM/tree/46291f0/toolchain/harness) | 13 including main, codemap/latest-playable and codemap-accuracy | 30 files. Adds graphics token checks, camera movement, active seat and define overrides. Same incompatible assumptions in HarnessState.cpp:252,505. The branch name does not select GitLab Latest-Playable automatically. |
| [32d24f0f](https://github.com/GertaBool/RoM/tree/24a108c/toolchain/harness) | claude/gracious-mayer-n8fdyg | 30 files. Guards the optional diplomacy and forecast methods. Includes zoom cycling and MAPSCALE conversion. HarnessScenario.cpp:160–161 calls setPlotAreaKm2, isPlotAreaDeclared and getPlotAreaKm2. Latest-Playable has none. Even scenarios without MAPSCALE encounter these references at compile time. |
| [3db779db](https://github.com/GertaBool/RoM/tree/74cb2bf/toolchain/harness) | claude/intelligent-hypatia-c82k41 and fix/wrapped-map-first-render | 61 files. Selected. Includes the real Python bridge, governor and revolution counts, optional player control, forecasting, automated orders and save tools. The guards in build_dll.sh detect missing diplomacy and forecast APIs. Has no MAPSCALE support or zoom cycling. Earth18.scn has no MAPSCALE line. |

The choice matters for more than the number of features. The selected loader treats the game's scenario options as an explicit list. HARNESS_OPTION_DEFAULTS can restore inheritance of options from XML. The Earth18 file explicitly turns off barbarians, random events, Revolution, barbarian civilizations and tech diffusion. An enabled Python interpreter does not turn these game options back on. Validate the scenario before studying those mechanics.

### Which binary matches which source?

The supplied Stage 2 package pairs harness.exe with a specially instrumented DLL for GitLab 1af5ad70824a8f36a5bf16bf4505774080cf2976. Its executable and DLL expose capabilities of the extended family. That does not establish a GitHub commit for the binary. GitLab's [comparison](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/compare/1af5ad70824a8f36a5bf16bf4505774080cf2976...391fdda70e8f94903976947752a991c86835d883) changes the shipped DLL, CvGame.cpp and CvGame.h. The XML and Python trees are identical. A DLL and its executable can share the same filename and disagree about class layouts or exported functions. Use a matched build for a new native revision.

### What each mode requires

Both modes require the 32-bit process, matching executable and harness DLL, MSVCR71 and MSVCP71, mod Assets/XML, Modules, res and Config, the base XML overlay, a scenario and a writable private run directory. The working compiler environment is build/.civsdk with the VC++ Toolkit 2003, Microsoft Platform SDK and the Beyond the Sword SDK. GNU make, fastdep, Python 3, objdump, llvm-undname and lld-link are used on Linux. The build reuses the established XP Wine, 32-bit QEMU and private display. All prerequisites are local. No boost source was edited.

* Inert mode leaves HARNESS_PYTHON **unset**. Even the string 0 enables the bridge because the test is getenv. Use the small substitute python24.dll and boost_python-vc71-mt-1_32.dll built for the actual import list. HarnessRoM.cpp supplies limited native equivalents for selected Python rules. Its generated tables contain 83 upgrade pairs and four building civic prerequisites. This mode is suitable for the archived comparison.
* Live mode sets HARNESS_PYTHON=1, supplies the SDK's real DLLs, a matching Python 2.4 library, _socket.pyd and the normalized mod, BtS and Civ4 Python directories, plus BUG settings. HarnessPython.cpp:44 onward starts Python and publishes CvPythonExtensions. harness_boot.py imports the game entry points. HarnessRoM.cpp:218,252 guards its mirrors when Python is active. The mod, original data and interpreter distribution stay untouched. Each run has its own copied script and settings trees.

### What was repaired

1. Real Python libraries with the interpreter disabled caused a page fault in python24.dll after the initial frame. This was a mismatched runtime selection. The new launcher chooses both libraries and the mode flag together and clears inherited overrides.
2. The four trees share a stub generator that did not recognize one of the frozen DLL's 53 Boost imports. The extra constructor takes a handle by reference. The adapter copies the referenced pointer and follows the one-argument thiscall cleanup convention. It only affects the substitute DLL. The actual SDK libraries remain unchanged.
3. The Wine environment returned 0x80090017 during Python 2.4's implicit initialization of random. The simulation initializes only the copied library's module-level generator with the experiment's fixed seed 1. This is specific to these runs. It does not replace os.urandom, the DLL random generator or subsequent reseeding by the mod. Other seeds need corresponding launcher support.
4. BUG could not locate its mod INI, settings or Saves directory. InputUtil snapshots key names when imported. The address assigned to an unimplemented font symbol was zero, and init.xml subtracts 25 from HAPPY. The launcher stages the actual settings, local root and Saves directory, supplies _socket for urllib, populates the keyboard constants before import and gives missing built-in glyphs distinct private-use ordinals. These are display stand-ins. They cannot establish rendering correctness.
5. The original build scripts piped compiler errors through grep followed by unconditional success. The patch preserves compiler failures and quotes include paths. The selected build copies sources into the private directory, generates the table and engine headers and uses the SDK's real paths and the production makefile. It never writes the harness DLL over the playable one.
6. main.cpp:51–66 loads XML before the Python startup at 537–547. engine.cpp:57–72 deliberately skips GameFont_GlobalDefines.xml unless specifically enabled. Cache writing is unimplemented (engine.cpp:893–894). Both produce warnings in the supplied run too. The verifier distinguishes these cases from another missing XML file. FXml validation is a stub. A successful parse does not validate the schema. The runner records the actual resolved XML paths separately.
7. For the extended probes, the six AI_commerceWeight expressions are wrapped in a function returning the original integer exactly once. The caller's source line, player, caller city when applicable, type and result are recorded. The call-like text at CvPlayerAI.cpp:13902 lies inside a comment. A city calling the null-city version still has an identifiable caller. A caller is distinct from a later production order. The earlier recording cannot be retroactively assigned IDs.

### Reproducing in the persistent workspace

The kit lives at work/harness-kit, beside work/playable, archive, build, base-xml, inputs and long. Source inputs and proprietary dependencies are not redistributed. The source patch applies to GitHub 74cb2bf0e515167311a0d211c5bb07edd5c721c6. The patched tree is already staged in snapshot/toolchain/harness. To recreate that copy from the GitHub checkout, start with an empty snapshot directory, extract git archive of toolchain/harness and apply harness.patch there. The additional record.py step is performed by build on its private GitLab copy. For a different native commit use a new build directory and update the pin and source anchors after reviewing the diff. Regenerate the DLL, import library, engine stubs, executable and inert imports together. Keep the existing compiled pair and manifests together for replay.

Run these in work/harness-kit with fresh game folder names. The build uses a generated source list and dependency file. The supplied launcher is intentionally specific to Earth18, seed 1, Noble difficulty and Marathon speed.

    bash build
    bash make_stubs
    python3 launch.py example-live live 3 --audit
    python3 launch.py example-control live 3
    python3 verify.py example-live/turns.jsonl example-control/turns.jsonl
    python3 sources.py example-live
    python3 measure.py example-live
    python3 launch.py example-inert inert 3 --audit

The random log comparison covers the first three turns. Frame comparison covers the length of the shorter file. Wall time and explicitly added audit fields are excluded. The short comparison is a regression check, not a determinism proof for a whole campaign.

## Rebuild and validation findings

The chosen branch still used AICivicPolicy::improvementUpgradeTurnsLeft in HarnessPlay.cpp:1461. That function is missing from this game revision. The local adapter follows CvPlot.cpp:4504–4532 using the city's owner rate from CvPlayer.cpp:7932 and the scaled time from CvGame.cpp:4246. A hypothetical improvement starts with zero progress. The current one keeps its progress. clock_test.py checked 132,840 combinations including zero rate by compiling the production method and the new arithmetic with controlled inputs. A zero rate reports remaining work under the production convention. It does not guarantee eventual completion.

A separate tuning issue is visible here. CvPlayer::getImprovementUpgradeRate starts at one, multiplies by max(0,100 + modifier), then divides by 100 using integers. A +50% modifier gives the same one unit per turn as 0%. A −1% modifier gives zero. CvPlot.cpp:703–705 advances progress by exactly that returned amount. The adapter reproduces this behavior. An audit of active civic combinations would be needed to establish how often either case applies.

The production checkout remained clean. The build contained 112 matching source and object names, including eight Harness units. All 58 frozen HH exports are present. The first compilation exposed the obsolete improvement helper. After the fix the executable linked. An edit to the build wrapper while it was running caused a shell error after linking. The saved wrapper passed syntax and cached-build checks. The remaining verification used the actual linked binaries, including two live 200-turn campaigns. A fresh end-to-end rerun of the final wrapper starting with an empty build cache has not been made.

Eight validation tests passed, including bad input and incomplete frame cases. 17 automated order tests passed. Two historical replay tests require missing g10 states and were skipped. The interactive play seat and graphics are not validated by these runs. The DLL file is an instrumented research build. Never deploy it as a production DLL.

The archive is laid out relative to work. Source changes are in harness-kit/harness.patch plus record.py and the build and launch wrappers. Load the external prerequisites in the same relative directories before rebuilding. The saved .civsdk prefix, compiler, SDK, original installer files and runtime remain in the workspace. The intermediate objects are compressed. build validates 493 source, generated and binary hashes before reusing the pair. If it reports a change, prepare a separate clean native directory. For a fresh build allow at least 150 MiB free, plus storage for the campaigns.

To recheck the archived recordings without running Wine, extract the evidence archive and work from its harness-kit directory with Python 3. Use these commands with assertions enabled.

    python3 verify.py campaign/turns.jsonl control200/turns.jsonl
    python3 launch.py campaign live 200 --audit --check
    python3 launch.py control200 live 200 --check
    python3 measure.py campaign
    python3 reviews.py
    python3 trend.py campaign
    python3 compare.py

The source provenance check sources.py additionally needs the installed runtime trees. In the persistent environment use bash launch_pair for another full pair in a newly allocated folder with sufficient free storage. The existing controls and the first campaign remain intact. Each runner uses a private working directory. Inputs are resolved relative to work. The original Stage 2 frozen trace, the new full run of the frozen pair, and the two live runs are different datasets.
