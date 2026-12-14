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
