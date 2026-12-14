# Rise of Mankind · Latest-Playable

Source audit • 13 December 2026 • [GitLab 391fdda70e8f](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/tree/391fdda70e8f94903976947752a991c86835d883) • [GitHub toolkit](https://github.com/GertaBool/RoM)

**The release branch has its own runtime behavior.** Its first-frame rendering change is absent from main. Its diplomacy code has outgrown two regression assertions. Its civic upgrade arithmetic truncates a real XML bonus. A source comparison alone cannot certify which machine code the game executes. The branch carries a release DLL, and its tree is identical to release commit 842bcc1. The DLL SHA-256 is `db76f333eb8adb25949d28a8916be353aca7f2ce4d01b555e39f268078649b16`. None of the indexed GitHub branch tips contains that exact DLL blob.

## How to use the deliverables

Open **Playable.html** in a browser. Search for `CvGame::updateGraphicsPaging`, `RoMEventManager.onBeginPlayerTurn`, `m_iImprovementUpgradeRateModifier` or `AI_DIPLOMACY_FLAGS`. Files shows dependencies in both directions. Impact follows potential downstream effects. A source link opens the pinned GitLab file for mod code. A hit on a base module belongs to the supplied fallback folders. The graph displays 754 connected or symbol-bearing file nodes, 3,813 file pairs and 113,992 dependency links. Its visual scope is narrower than the database.

Extract **Source-atlas.zip**. The read-only query tool needs Python 3 and its standard library. Run these from the extracted folder.

```sh
python3 explore.py branches
python3 explore.py callers CvPlayer::doTurn
python3 explore.py callees CvGame::updateGraphicsPaging
python3 explore.py event BeginPlayerTurn
python3 explore.py record CIVIC_GUILDS
python3 explore.py field iImprovementUpgradeRateModifier
python3 explore.py incoming Assets/Python/RoMEventManager.py
python3 explore.py links Assets/CvGameCoreDLL/CvPlayer.cpp --limit -1
python3 explore.py settings ModularLoading
python3 explore.py symbol getPlotAreaKm2 --branch claude/settlement-economy
python3 explore.py patch CvGame.cpp --branch fix/wrapped-map-first-render
```

The TSV exports open directly in a spreadsheet. Start with `branches.tsv`, `branch_changes.tsv`, `playable_files.tsv` and `playable_links.tsv`. The latter aggregates 9,403 source/target/rule combinations, including within-file matches, with one example per group. A mapped external call, candidate name, XML record match and compiler call have different evidentiary weight. A missing local target can be provided by the executable or an extension.

## Revision and release comparison

The baseline changed during the audit. The initial 1af5ad7 release shared its C++, Python and XML with 8587217. Current 391fdda adds a new DLL and changes only CvGame.cpp and CvGame.h relative to 1af5ad7. Branch distances below count commits reachable on only one side. File counts compare full tip trees with rename detection disabled.

| GitLab branch | Head | Unique to playable / other | Changed paths | Regression programs passed |
|---|---|---:|---:|---:|
| Latest-Playable | 391fdda70e8f | 0 / 0 | 0 | 31 / 34 |
| main | ede81881b7de | 4 / 9 | 30 | 30 / 34 |
| claude/settlement-economy | d2a8f756c0fd | 10 / 42 | 135 | 34 / 34 |

**Main** diverges at 8587217. It changes the AI, civic, paging, diplomacy and Python paths. Its DLL last changed at df09f82. Fourteen C++ source/header paths subsequently changed. Its XML enables a wider set of switches. Running the shipped binary cannot establish that those later source paths execute. Main's four failing programs concern ratio call counts, two expectations of 127 for a mask set to 1023, and an outdated counteroffer count. [Compare with main](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/compare/391fdda70e8f94903976947752a991c86835d883...ede81881b7de29fbd58f441294e4eddd7ff74f67?straight=true)

**Settlement economy** diverges at 71de0abe. Its 135 differences comprise 81 PrivateMaps paths, 51 Assets paths and three Tools paths. CvMap.cpp:190–205 asks the active script for getPlotAreaKm2, accepts a positive explicit answer, and falls back to a whole-world estimate. CvWBInterface.py:251 and 259 transfer area through scenario data. CyMapInterface.cpp:58–60 exposes three methods. CvMap.cpp:1360–1363 and 1405 cover save state. CvBonusInfo reads GoodUnit and GoodCategory at CvInfos.cpp:17343–17346. These fields also appear in the terrain schema and the bonus catalog. Its checked-in DLL last changed at 1700c4e. The passing suite alone provides no demonstration that the new Python methods are exported by that DLL. [Settlement source](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/tree/d2a8f756c0fd99e6f310a3c05b3aaa2f447cb96e)

## Findings on the playable source

### 1. The new paging path has two independent guards

CvGame::update calls updateGraphicsPaging at line 2180. The latter clears the first-frame marker while the engine initializes, remembers the first subsequent frame counter, and returns during that frame. In graphicsWindowFromCamera the camera and target may refer to another copy of a wrapped world. For each wrapped axis with a positive extent, the code subtracts the same integer multiple of that extent from both points. Their separation stays constant. The translation makes the target comparable to the look-at plot before the visibility window is evaluated. The added members are declared at CvGame.h:684–685 and reset at CvGame.cpp:536–537. [Frame guard](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvGame.cpp#L2527) · [Seam correction](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvGame.cpp#L2756)

GitHub's fix/wrapped-map-first-render patch and the GitLab C++ diff from 1af5ad7 have stable patch ID `d6c359c8dfd1d87374b2c8ac59c624a9d5c19ba1`. This comparison ignores whitespace. The actual release has 45 LF-only lines amid 11,085 CRLF lines in CvGame.cpp and two amid 817 in CvGame.h. The previous release passed the line-ending check. This is the third failing regression on the new tip. Normalize those two files in a dedicated change and verify their whitespace-insensitive diff before rebuilding. [GitHub patch](https://github.com/GertaBool/RoM/blob/6d4f0ff1fbbb002860d971ffcbc083872107929b/fixes/graphics-paging-wrapped-first-render.patch)

### 2. Both diplomacy failures are source assertions

Tools/test_diplomacy_fixes.py searches for a gross two-thirds ratio. The current resource exchange computes each side's benefit from receiving one copy less its cost of surrendering one copy. It proceeds when both net values are nonnegative. A zero-gain side passes this test. Other conditions still govern the final deal. A decision about which policy is intended is needed before changing that expectation. [Exchange logic](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L18914)

Tools/test_ai_diplomacy.py:62–64 expects four occurrences each of goldForValueGap, valueFromGold and saturatingAdd. Counting within AI_counterPropose, up to AI_maxGoldTrade, gives six of each. Its million conversion pairs and overflow boundary checks pass before the textual assertion fails. Behavioral tests should cover both directions, a one-sided loss, zero surplus and insufficient currency. The failure alone cannot establish a bad trade. [Counteroffers](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L9131)

### 3. A configured +50% upgrade modifier can yield no improvement

The selected Vincentz Guilds XML gives CIVIC_GUILDS an iImprovementUpgradeRateModifier of 50. CvInfos.cpp:8142 loads the member. CvPlayer::processCivics at 18328 adds or removes it. CvPlayer::getImprovementUpgradeRate starts with integer 1, multiplies by max(0, 100 + modifier) and divides by 100. With only +50, both the base and modified steps equal 1. With a net −25, the step becomes 0. CvPlot::doImprovementUpgrade adds that integer on eligible turns. This is a source-level arithmetic consequence, conditional on the civic and plot being eligible. Main uses a fractional step and companion time estimate. [Guilds XML](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/Modules/Projects/Vincentz/Guilds/Guilds_CIV4CivicInfos.xml#L30) · [Rate](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayer.cpp#L7932) · [Application](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlot.cpp#L703)

### 4. The callback switch has a spelling mismatch

PythonCallbackDefines.xml:80 declares USE_CANNOT_SPREAD_RELIGION_CALLBACK as 0. CvGlobals.cpp:2983 reads USE_USE_CANNOT_SPREAD_RELIGION_CALLBACK. CvUnit.cpp:6280 and 6347 gate both calls using that cached value. Changing the XML key alone cannot change what this lookup reads. Main corrects the string. The Python dispatch chain also needs checking if this callback is enabled. BugGameUtils defines a default, while the supplied CvGameInterface lacks a direct function of this name. [Lookup](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvGlobals.cpp#L2983) · [Configuration](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/XML/PythonCallbackDefines.xml#L80)

The literal checker also found USE_CANNOT_CREATE_PROJECT_CALLBACK, NUM_UNIT_OR_TECH_PREREQS and ACO_IgnoreBarbFreeWins without a matching selected XML definition. The first gates CvCity.cpp:2638. The others occur in PyHelpers.py:1356 and CvGameCoreUtils.cpp:1036. Runtime defaults, conditional code and option injection need independent checks. The remaining named Python destinations without direct landings are doHeadquarters and cannotSpreadReligion. A missing static match is insufficient evidence of a crash.

## Runtime and configuration map

### Startup and data ownership

The executable hosts the 32-bit DLL and embedded Python, supplies graphics and interface callbacks, and selects maps and asset layers. The DLL owns persistent gameplay state. The Cy wrappers expose it through Boost.Python. Python contributes rules, event reactions, screens, map scripts, profiling and configuration. A change to a Cy method can affect Python callers and the native state that method mutates.

Rise of Mankind.ini sets NoCustomAssets=1, NoCustomArt=1 and ModularLoading=0. The latter selects a custom loader path. CvXMLLoadUtilitySet.cpp:255–301 uses loadModControlArray in the alternate branch. CvXMLLoadUtilitySetMod.cpp builds an ordered directory list from MLF controls. The reconstructed default selection reaches 53 leaf folders and 451 of 471 XML files under Modules. Another 224 XML paths live under Unloaded Modules. MLF controls, absent optional folders, disabled leaves and schemas must be interpreted by purpose. [Loader](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvXMLLoadUtilitySet.cpp#L255)

The fallback model gives the mod priority, then the supplied (2) folders, then (1), with Windows-style case folding and downloaded suffix cleanup. The (2) layer contains the expansion's corporation, espionage and random-event files. This identifies the most plausible order from content. The original game installation was unavailable for independent verification. The model selects 75 additional XML paths. The gameplay XML integrity program accepts 949 documents. Six comment-only README fragments explain six strict parser errors. The full 957-file inventory also includes other README XML paths.

CvXMLLoadUtilitySet.cpp loads named define files and maps record families to info vectors. CvInfos readers convert fields into members. Later modules can merge duplicate IDs through class-specific copyNonDefaults logic. Raw XML matches can therefore include multiple values for one ID. The reconstructed rule layer has 8,157 records across 95 record families. Its gameplay graph contains 4,842 nodes, 28,212 edges and 2,038 classified fields. Of the fields, 167 lack a member match. Six rereads or merge corrections are recorded in rules/rereads.tsv. Array position, defaults, cache streams and subsequent Python code can alter the effective result.

### Turn order and AI

CvGame::update runs frame work. CvGame::doTurn at 6914 advances global systems. Player activation can invoke CvPlayer::doTurn at 12338 or 12406. The begin-player event at 3927 precedes AI_doTurnPre, gold, research, espionage and the city loop at 3980. CvCity::doTurn at 1220 handles growth, culture, production, religion and great people. The player later refreshes trade routes, resolves events, updates histories, runs AI_doTurnPost and posts endPlayerTurn. Event timing matters because the same turn can consume a change in treasury or production. [Player turn](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayer.cpp#L3917) · [City turn](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvCity.cpp#L1220)

CvTeamAI::AI_doWar at 4753 manages team strategy. CvPlayerAI::AI_bestTech at 5123 and AI_doDiplo at 17344 handle research and offers. CvCityAI::AI_chooseProduction at 705 selects local production. Selection groups coordinate orders and CvUnitAI::AI_update at 194 selects behavior by role. CvMap and CvPlot provide geometry, ownership, yields and path inputs. CvPlotGroup represents connected networks. CvDeal maintains continuing agreements. CvGameCoreUtils.cpp:5–13 tests masks from BBAI_AI_Variables_GlobalDefines.xml. Playable has AI_CUNNING_FLAGS=127 and AI_DIPLOMACY_FLAGS=15. Main uses 1023 and 31 and adds AI_ECONOMY_FLAGS=15. Copying a later configuration onto playable cannot provide missing code paths.

### Python and XML routes

* **Events.** CvEventReporter forwards beginPlayerTurn to CvDllPythonEvents. Its postEvent appends engine flags and calls CvEventInterface.onEvent. The entry point forwards to BugEventManager.handleEvent. Config/init.xml loads RoMSettings.xml, which registers RoMEventManager and RoMGameUtils. GameStart and OnLoad initialize IDs. BeginPlayerTurn records both profilers. Applied Economics, obsolescence and active World Bank checks precede a treasury addition of gold // 100 per qualifying city. Construction independently adds gold // 2. For 999 gold these calculations add 9 and 499 respectively, if evaluated separately. [Handler](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/Python/RoMEventManager.py#L281)
* **Rule callbacks.** A cached switch may gate a DLL call into the base CvGameInterface. Its GameUtils object comes from the mod's CvGameInterfaceFile.py, which selects BugGameUtils.getDispatcher(). Config XML supplies plug-ins and overrides. A lookup needs the entry point, dispatch registration, default and native interpretation of the return value.
* **Random events.** CvPlayer.cpp:20246 and 20643 query trigger and event eligibility. Line 21239 invokes the XML-selected callback. CIV4EventInfos.xml:2486 names applyBlessedSea2. The mod implementation begins at line 82 and shadows the base version. [Event implementation](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/Python/EntryPoints/CvRandomEventInterface.py#L82)
* **Dynamic registration.** ReminderEventManager.py:45–50 installs netAddReminder on CvAppInterface. The repaired linker recognizes the assignment and resolves the destination on all three branches. Abandon City has a Ctrl+A shortcut in Config even though StartAbandonCity has no obvious native event producer. BUFFY's missing methods sit inside a guarded capability probe. These cases illustrate why a string search overstates missing links.
* **Settings and presentation.** BUG Config registers handlers. init.xml selects feature XML. RoMSettings.xml defines option keys, defaults and getters. UserSettings can supply persisted values. Screens read the resulting options and Cy state. Text keys connect gameplay records to localized text, and art tags connect records to art definitions. The index covers asset paths, while packed art and animation internals are outside the semantic graph.

## GitHub toolkit and map provenance

All 18 GitHub heads are inventoried against GitHub main. Both main and codemap/latest-playable point to 46291f0, whose skeleton cites 2a8b9a83eb5b. The playable map starts with codemap-accuracy at 00812b9, whose native tables cover 8587217. The GitLab release after that source added the two CvGame changes described above. Assembly line coordinates were translated, five identifiable new native calls were added as source evidence, and the fresh syntax scan preserves getFrameCounter and floor calls. The executable owns getFrameCounter. The archived graph cannot resolve every executable target.

| GitHub branch or family | Actual role in the audit |
|---|---|
| codemap-accuracy | Native calls, virtual dispatch, binding tables, graph renderer and syntax analysis for the playable lineage |
| claude/intelligent-hypatia-c82k41 and fix/wrapped-map-first-render | Same main-oriented map tree. The latter adds the matching paging patch. The former supplies rule extraction, member analysis and harness tools |
| claude/gracious-mayer-n8fdyg | Settlement native map and research. Its Python provenance is mixed, so Python was regenerated from the checkout |
| codemap/pass9-9d903ad and claude/kind-clarke-1lqbgi | Map cites 9d903adf4bd9, which was absent from fetched GitLab branch history |
| feat/ai-transformation, fix/ai-and-paging-pass2, fix/civic-engine-and-ai-pass8, both fix/playstyle-ai-pass9 variants | Patch series and map snapshots. Patch paths are cross-referenced in patch_targets.tsv. A path match alone says nothing about whether a patch was applied |
| chore/env-setup, fix/test-branch-8587217, claude/compassionate-galileo-v7ltum | Environment setup, test evidence and method changes. Claims were checked against current inputs where possible |
| fixes/pedia-localization and tools/civ4-art-studio | Earlier histories already reachable from GitHub main. Art Studio has JavaScript editing and file-format logic, Python helpers and test fixtures |

GitHub's toolchain/build_dll.sh and harness use separate source copies. The harness introduces engine substitutes and instrumentation. Its results would need checking against BTS for executable-dependent behavior. The simulation economy oracle extracts selected native methods and verifies source hashes. SettlementTrainingProfiler writes data used by the training tools under Tools/SettlementModel. The training script uses grouped splits and pairwise logistic regression. The code establishes the logging and offline training paths. It does not establish a trained model controlling production play.

## Evidence and limits

* The local workspace contains work/playable, work/production (main), work/settlement, work/toolkit, work/playable-toolkit and work/archive. Sparse GitLab checkouts contain source and configuration. All tracked paths have Git identities, including media omitted from disk. The GitLab SDK archive was extracted, both Drive SDK packages staged, and 910 base-folder files downloaded with SHA-256 hashes. Local tools include CPython 2.4.6, a Python 3 virtual environment, Tree-sitter, lxml and Universal Ctags. The Windows SDK installers were staged. Wine, the original game executable and a verified native rebuild were unavailable for this audit.
* CPython 2.4 parsed 277 selected modules per branch without errors. Playable has 189 selected mod modules and 88 fallback modules, 6,680 functions/classes and 63,609 call sites. Four old or backup filenames are excluded by import naming. PrivateMaps and tooling are independently indexed. Of 29,090 calls matching DLL method names, 16,801 have a single candidate. Receiver types and dynamically installed handlers can change the target. The 183 archived DLL-to-Python sites have 131 direct or assigned landings. The rest include dynamic names and map scripts.
* The native map has 13,354 definitions, 333 classes/structs, 161 inheritance links, 563 overrides, 3,892 bindings and 81 event names. It carries 150,622 direct calls, 18,657 virtual records, 4,325 address references and 154 unresolved entries. Independent parsing places 11,890 definitions inside a matching named source span. Another 1,033 lack that match, and 431 have no source line. Macros, generated code and partial parser recovery complicate these checks. Updated state extraction gives 3,319 members and 72,642 inferred accesses. All call IDs joined successfully. This verifies graph structure, with execution still untested.
* Repository regression programs include source assertions, extracted C++ tests and mocked Python paths. They ran on all three checkouts. GitHub's 18 simulation contract tests, five Art Studio core groups and patch-check self-test passed. The Windows game and headless gameplay harness were not run. No production edits or remote writes were made.

### Database guide

`comparison` and `comparison_changes` use the requested baseline. The original `refs` and `changes` retain each repository's main-relative metadata. `files` joins by object to `scans`, `symbols`, `calls`, `mentions`, `xml_values`, `xml_ids`, `settings` and supplemental configuration tables. Use `file_symbols`, `file_xml` and `file_mentions` for branch-aware queries. `map_functions` joins `map_calls` through branch and caller/callee IDs. Prefer `live_*` for rebuilt Python tables. `rule_*` describes playable and `main_rule_*` describes main. The XML record graph is a static reconstruction. The raw scanner stores leaf values and attributes, so consult source for nested structure. `unresolved_links` includes external libraries and intentionally absent targets.

The archive includes the scripts as a record of the build. Only explore.py needs the adjacent database alone. Regeneration expects the staged workspace and pinned checkouts. toolkit.patch targets GitHub 74cb2bf and contains the Linux scanner adjustment, dynamic export detection and case-insensitive rule-loader repair. The graph is separately usable offline. Open-source links require network access.
