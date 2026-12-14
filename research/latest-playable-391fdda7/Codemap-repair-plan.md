# Codemap repair plan for Latest-Playable

13 December 2026 · Implementation backlog and acceptance criteria

**Goal.** Given a gameplay question, show which source and settings apply, which alternatives exist, what can change the result and which claims still require a runtime observation. Keep production gameplay untouched. A static possibility, a computed example and an observed game event must remain distinguishable.

**Baseline.** Production [391fdda70e8f94903976947752a991c86835d883](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/tree/391fdda70e8f94903976947752a991c86835d883), local toolkit parent 08332b7921ccfe4fe1a719f561773fef1129c0df. Paths below start in RoM/codemap unless marked Assets. Remeasure before applying to another revision. The tracked map is older than the local verified/ snapshot. The latter is untracked and contains tools absent from the tracked build. The frozen stage-2 archive, recorder inputs, numeric IDs and old HTML must remain identifiable as separate artifacts. A fresh clone currently cannot reproduce the entire verified package using tool/build.sh alone.

## What changed in this pass

The tracked extractor now retains every distinct binding ID for a matching Python attribute call. The new audit checks binding IDs, call multiplicity, counts, candidate identities, resolution inventory and missing lists. It accepts an older blank list for diagnosis and rejects it in strict mode. A build check runs after linking. Regeneration used the previously captured Latest-Playable scans in an isolated directory. The historical tables, verified snapshot, offline HTML and game tree were left intact.

| Input | Python calls | Rows matching an exposed name | Empty lists before | Omitted ID entries |
|---|---:|---:|---:|---:|
| Tracked historical map | 62,270 | 28,386 | 2,968 | 20,679 |
| Latest-Playable verified map | 63,609 | 29,090 | 3,010 | 20,864 |
| Recreated Latest-Playable candidate table | 63,609 | 29,090 | 0 | 0 |

The 20,864 entries count repetitions across sites. Of 3,010 affected rows, the receiver analysis already labels 2,247 C++, 140 Python and six executable. Only 617 carry the unresolved label. The graph comparison changed Python-to-C++ name-match edges from 2,114 to 3,860 (+1,746), with all other edge-category counts unchanged and 25,510 nodes in both runs. Equal counts do not prove identical edge identities. Keep speculative links out of confirmed impact totals.

**Important rebuild exception.** Re-running the basic linker reproduced the corrected candidate file byte for byte. The Python call and event tables matched. One reverse callback differed at cpp_to_py.tsv row 137. CvMessageData.cpp:1172 invokes netAddReminder. Assets/Python/Contrib/ReminderEventManager.py:45 defines it and line 50 assigns it to CvAppInterface. The basic linker misses this assignment. verified/tool/asset_map.py:557–564 supplies a name and literal lines. verified/map/py_module_exports.tsv already has evidence for the assignment. Preserve that evidence in the consolidated build.

## Work sequence

P0 protects data and prevents misleading results. P1 makes whole gameplay paths explainable. P2 validates and publishes the result. The estimates below are planning ranges for one engineer, excluding game sessions and unbounded reverse engineering of executable internals.

### P0.1 · Reproducible build and safe publication · 3–5 days

- Inventory the tracked tools, verified/tool, frozen recorder and external workspace scripts under work/atlas. Identify the producer and consumers of each TSV, HTML, JSON and recording. Bring reviewed source and tests under version control. Do not depend on untracked directories or paths printed in the analysis logs.
- Replace the live map deletion at tool/build.sh:24 with a new staging directory. Make each producer accept explicit input and output roots. Pin the source commit, dirty delta, actual DLL hash, original SDK, compiler flags, XP Wine prefix configuration, Python 2.4, base-game overlays, selected modules, schema version and generator revision. Keep proprietary installers and private paths out of the release.
- Before building, compare gensourcelist output, project source list and actual compilation units. Separate generated _codemap_types.cpp and precompiled-header work from production coverage. Check space and write access before touching outputs. Existing local free space was about 154 MiB during this review. Retain the installed prerequisites.
- Use relative paths plus content hashes. Build a manifest last, validate it, then switch a single current pointer. Keep one previous complete build for rollback. A failure at any step must leave the previous map usable.
- **Exit test:** two clean builds in different paths produce matching normalized tables. Interrupt after native extraction and verify the previous HTML, queries and manifest still agree. Reject a mismatched DLL, changed base XML, mixed branch or missing required table. Test recording identity separately from production identity.

### P0.2 · Stable identities and graph evidence · 4–6 days, after P0.1

- Keep local numeric IDs for compatibility. Use build ID plus compiler symbol and signature for native identity. Include translation unit for internal linkage. Distinguish Python module, qualified name and declaration location. Store file hash, source span and occurrence ordinal for each call. Repeated identical text on one line needs independent identities.
- Evidence from py_calls.tsv and py_resolved.tsv shows 1,843 occurrences beyond the first per module/caller/name/attribute/line key. 106 keys mix resolution statuses. verified/tool/graph.py:88–113 uses a set of unresolved locations, which cannot distinguish those occurrences. Add the ordinal at scan time and propagate it through every join. Never assign the first matching row on ambiguity.
- Replace the single label per node pair in graph.py:76–146 with an edge table keyed by source, destination, site, relation and evidence. Keep a derived adjacency index. Separate direct calls, possible virtual targets, guesses by name, registration, data flow, event delivery and observed dispatch. Preserve direction explicitly. Default queries and impact reports should exclude name-only guesses and show their count separately.
- **Exit test:** exercise same-line calls with different receivers, overloads, identical names in different modules, multiple edge types between one pair, and a missing map table. No Cartesian multiplication, lost evidence or silent empty graph. Compare complete sorted edge tuples across CLI, exports and HTML. Validate every crosswalk symbol against both builds.

### P0.3 · Native coverage and Python dispatch · 6–10 days, after P0.2

- Reconcile 13,999 native records, 173,609 call/reference rows, 3,892 Python exposure rows and 3,867 source binding rows by symbol and declaration. Different counts alone cannot establish missing bindings. Account individually for 37 definitions previously unmatched to compiled object symbols. Keep templates, generated functions and linker elimination distinct. Verify all 2,447 exported functions on this pin.
- Triage unresolved.tsv by mechanism. There are 107 function-pointer rows, 38 virtual deletions and nine ambiguous virtual calls. Follow assignments, object types, base classes and override sets. Preserve an external boundary for engine callbacks. Keep unresolved sets explicit when no unique target is justified.
- Keep the new extractor and strict audit in the unified builder. Resolve Python 2.4 aliases, constructors, return types, imports and conditional assignments. Preserve the 4,149 unresolved calls, 777 cpp-only and 626 py-only in separate review queues. Inventory 9,643 executable calls as external boundaries. Do not invent their internal behavior. Prioritize calls reaching economy, combat, diplomacy and event effects.
- For all 183 native-to-Python sites, store dispatch module, configuration gate, BUG registration order, handler type, default return, fallback and side effects. Current labels comprise 130 direct, 50 dynamic, one assigned, one native fallback and one disabled. Replace hard-coded assignment locations with scanned exports and import/registration conditions. Preserve the dynamic choice if assignments conflict.
- **Exit test:** move the reminder definition, change its assignment and disable its registration separately. The target must move or become conditional accordingly. For CvUnit.cpp:7958–8004 follow PythonCallbackDefines.xml:165–166, Config/RoMSettings.xml:16 and RoMGameUtils.py:473–495. Check disabled, missing prerequisites, −1, zero and positive returns. Prove zero terminates dispatch. Keep listener execution distinct from return-value selection.

### P0.4 · Effective XML and define values · 5–8 days, after P0.1–2

- Model base-game lookup, mod replacement, module controls, nested loading, schema choice, inheritance and per-field merge order. Each value needs source, original string, parsed type, default, override chain and active condition. Record absent, shadowed, ignored, disabled and invalid separately. Avoid treating duplicate record names as errors by default.
- Audit 1,207 XML inventory rows, 285 duplicate-report rows and 289 module folder rows. The folder labels are 52 loaded, nine nested controls, 227 absent and one invalid (Holy Wars/Christianity). Compare loader implementation to each label. Verify inherited CIV4HurryInfo.xml:18–22 against CvXMLLoadUtilitySet.cpp:817 and CvCity.cpp:5531–5547.
- Reconcile all 59,199 XML references. Current labels include 58,878 resolved, 272 engine wildcards and 49 exceptions (21 building defaults, 21 legacy art styles, four improvements, two art/audio fallbacks and one ERA_INDUSTRIA at Civ4CityLSystem.xml:5597). For 6,532 code references classify 124 missing and 18 dynamic prefixes with reason and effect. Separate actual game-data mistakes from loader assumptions. Four missing define lookups include ACO_IgnoreBarbFreeWins, USE_USE_CANNOT_SPREAD_RELIGION_CALLBACK, USE_CANNOT_CREATE_PROJECT_CALLBACK and NUM_UNIT_OR_TECH_PREREQS. Determine fallback, activation and reachable callers before attributing gameplay effects.
- Replace literal-only discovery in verified/tool/asset_map.py:431 and first-string selection in the syntax pipeline with argument expression traversal. [CvPlayerAI.cpp:4257–4263](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/blob/391fdda70e8f94903976947752a991c86835d883/Assets/CvGameCoreDLL/CvPlayerAI.cpp#L4257-4263) uses a conditional argument. Both names appear in xml_defines.tsv, only WAR appears in defines_used.tsv, and neither appears in code_xml_references.tsv. Track the condition with each alternative. Keep genuinely computed strings unresolved with the expression.
- **Exit test:** resolve WAR to 3 and PEACE to 1 at GlobalDefinesAlt.xml:799–804. Toggle one at a time in a temporary fixture and check that only the corresponding branch changes before caps. Swap module order, disable a parent and remove a base file. Show how each effective value was chosen or why it is unknown.

### P1.1 · Arithmetic, control flow and saved state · 7–12 days, after P0.2–4

- Extend semantic_specs.json and semantic_overlay.py with typed inputs, ordered operations, conditions, returns and effects. Retain operand order, C++ signed integer division toward zero, Python 2 division rules, integer widths, clamping, short-circuit evaluation and random draws. Mark overflow uncertainty rather than silently using arbitrary precision.
- Keep the 25,379 field_access rows and 72,642 state rows separate by extraction method and direct versus propagated access. Track owner, lifetime, aliases, initialization, invalidation and stream read/write order. Link cached results to the inputs actually checked by the program and those omitted from the key.
- The current overlay has 30 decisions, 179 nodes, 73 expressions and 32 parameters. verified/tool/integrity.py checks selected agenda formulas and a model hash. A hash detects change but cannot validate unchanged assumptions. Add an independent source-derived fixture or a documented unsupported reason for every expression.
- **Exit test:** mutate a comparison, divide in another order, remove a reset, change a configuration default and swap two serialization fields in isolated fixtures. Require the relevant test to fail without relying only on a changed hash. Show the first differing intermediate result, source line and input.

### P1.2 · Gameplay investigations and outstanding semantics · 7–12 days, after P1.1

Use the following vertical tests before expanding by subsystem. Preserve the actual game behavior, including undesirable results. Alternative rules belong in separately labelled experiments.

1. **Upgrades and city purchases.** Trace promotion XML → CvInfos.cpp:2828 → CvUnit.cpp:12801, 8002 → CvPlayerAI.cpp:22881–22990 → AI_goldTarget → AI_doGoldHurry → CvCityAI.cpp:8537–8572. Keep the estimate, treasury target, eligible budget, selected price and actual deduction distinct. Reproduce the 100/200 order effect against an individual sum of 150, targets 215/265, score 1,200/0 and the 23 of 48 target changes. Preserve both cache levels. Test a 40 budget with payments of 30 and 100. Distinguish bypassed priority passes and the earlier continue at CvCityAI.cpp:8774. Reproduce the three-way tie distribution only under the documented equal-value assumptions.
2. **Treasury to commerce.** Reuse guides/gameplay-evidence and gameplay-follow-up.md. Trace raw, adjusted and overridden reserves through research and slider changes. Separate peace with a war plan from actual war. Exercise equality, a one-increment difference, zero treasury and early agenda skip. Check the existing 2,700-row grid by configuration and variation.
3. **Tile improvement.** Distinguish elapsed turns from eligible worked turns. Expose disorder, work status, speed rounding, transition and resulting yield. Check an interrupted improvement and a speed change with the same accumulated work.
4. **Close or bound all 14 explicit unknowns** in verified/map/unresolved_semantics.tsv. Keep one test and disposition per ID. The groups below use the existing IDs without their u_ prefix.

| IDs | Required evidence |
|---|---|
| agenda_feedback_helpers, agenda_runtime_reach, weights_final_choice | Expand governor and doctrine helpers. Follow the review gate to actual production or commerce choices. |
| operation_native_divergence, operation_rng_and_missions | Compare planner and native selection on identical state. Preserve mission order and every consumed draw. |
| assault_actual_combat, assault_consumers | Follow estimates into consumers and separate execution outcomes from forecasts. |
| attitude_cache_invalidation, war_declaration | Track invalidation events and the transition from evaluated target through plan to declaration. |
| trade_resource_helpers, trade_overflow_context | Resolve quantities, scarcity and arithmetic bounds with extreme-value fixtures. |
| offer_caller_effects, counter_inventory_order, counter_political_guard | Verify caller-side effects, permutation sensitivity, vetoes and acceptance thresholds. |

**Exit test:** each case must allow a reader to reconstruct the answer from the displayed values and source. Every unsupported step must be visible. A resolved issue requires a regression test. A bounded unknown retains its reason and the observation required to settle it.

### P2.1 · Explorer, recorder and release · 5–9 days, after the first complete vertical test

- Generate CLI, impact reports and HTML from the same validated graph. verified/tool/explorer.py currently attaches to prebuilt base.html. Rebuild the base from the same manifest. Show revision, configuration, active branch, source range, call occurrence, fallback and evidence type. Add filters for inferred possibilities and executable boundaries. Compare builds by symbol and source span. Display removed, added, moved and ambiguous mappings.
- Preserve stage-2 recorder schema and original recordings. Record a separate instrumented build identity with source, mod settings, save, seed, event sequence and before/after values. Reject truncated or mixed streams. Compare controls with recording enabled and disabled. Do not consume extra RNG draws. Without a matching runtime, expose only static or controlled evidence.
- Run a clean-room offline smoke test of search, reverse lookup, links, filtering, history, keyboard navigation and an unreachable result. Compare sorted IDs and evidence with CLI output. Validate the archive after extraction in a new location. Publish a manifest, residual issue ledger, compatible schema versions and rollback instructions.
- **Release gate:** no unexplained dropped rows, dangling IDs, broken source anchors, cross-build numerical joins, unreported dynamic edges or priority-one regressions. All baseline counts have explicit deltas. Track unresolved evidence separately from confirmed defects. Do not claim exhaustive gameplay coverage from green tests.

## Execution and verification

The seven work packages total **37–62 engineering days** by simple addition. Re-estimate after the clean build and the first complete gameplay test. Runtime availability and discoveries in the executable can extend the schedule. Start with P0.1, then P0.2. Native/Python and XML work can proceed independently after stable IDs. Add tests and update the issue ledger with each change.

Run from RoM/codemap with Python 3. The verified directory and recorder inputs are local prerequisites. Use a fresh output path for export.

```sh
python3 -BI tests/test_candidates.py
python3 -BI tool/audit_candidates.py map
python3 -BI tool/audit_candidates.py verified/map --export /tmp/rom-candidates-new.tsv
python3 -B verified/tests/test.py ../../work/playable ../../work/rec1
```

For strict verification, stage copies of the input tables, substitute only the exported py_to_cpp.tsv and run the auditor with --strict on that directory. The old map should fail strict mode. The repaired one should pass. Compare the actual linker output with the export and preserve any unrelated differences. Do not use the current full build in the live checkout until its destructive replacement step is isolated.

This pass verified the linker using saved scans, six candidate regression tests, candidate audit on two generations, isolated graph counts and the recorder fixture. It did not recompile the DLL, run the game, regenerate the public explorer or deploy the corrected tables.
