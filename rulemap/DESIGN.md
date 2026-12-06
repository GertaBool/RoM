# Rule map: design

A map of the game's rules: every unit, tech, building, promotion, improvement, resource, civic and the rest as a node,
every relation between them as a typed edge with its value, each edge tied to the DLL code that applies it. It is the
code map's idea applied to the game's content: questions about what a unit can do, what it needs, what counters it or
what a tech opens are answered by traversing the map, not by a screen scanning the records for the fields its author
thought of.

This note is the design. What is built, and what it found, is in `README.md`; what comes next is section 12.

## 1. The problem it solves

The play package's screens each read the XML records their own way: `army.fieldable`, `army.candidates`,
`army.free_promotions`, `reach.py`, the promotion options in `units.py`, the job lists in `picture.py` and
`operations.py`. Each looks at the fields its author chose. A field nobody chose is silently absent, and the screen
looks complete anyway.

Seen in game 11 (Sparta):
- the Javelineer's `Builds` (camps and tracks) appeared on no screen; the job lists took builders to be units the game
  files as workers (`DefaultUnitAI` `UNITAI_WORKER`);
- new units were priced without the promotions they are born with (the unit's `FreePromotions`, the trait's
  `FreePromotions` for its combat class), until `army.free_promotions` was written;
- withdrawal ignored the promotions' `iWithdrawalChange` until `forecast.py` was corrected;
- units were compared on strength per hammer, one number, where a unit's worth is the set of jobs it can do.

The common fault: the rules a decision rests on were whatever fields a person remembered. The code map removed the
same fault for the DLL's code: every function and call is in it, read from the compiler's output, and what is missing is
stated. The rule map does that for the game's rules.

## 2. What the code map does that this copies

From `codemap/README.md`:
- read from the ground truth (the compiler's output), so every call is a call the compiler made;
- complete, and says so (`completeness.tsv`);
- stored as tables of edges (`map/*.tsv`) with a query tool (`tool/query.py`) for traversal;
- claims are checked against it (`tool/claims.py`), not trusted.

The rule map takes the same four properties: read from the records and the code that reads them; every field of every
record type accounted for; tables of nodes and edges with a query tool; claims checked against it and against the game.

## 3. Sources

1. **The records.** `research/ai-warfare/tools/xmlread.py` reads every XML file against its own XDR schema, in the
   DLL's load order (Assets/XML, then the modules their MLF files load, merged as the DLL's `copyNonDefaults` does), and
   writes `records.json`. `tool/records.py` runs it on the mod's XML laid over the base-game XML the harness's game
   loads (a file the mod does not ship comes from the base game), so record types only the base game defines
   (HurryInfo, UpkeepInfo, ...) are in it: per record type, every record with every field its schema declares, typed, absent ones null.
   This is the node set and the raw field values. `play_screens.Rules` already loads it and keeps `refs`: every field
   value that names another record. That is an untyped reference graph; the rule map types it.
2. **The DLL's reading of each field.** Each info class's `read(CvXMLLoadUtility*)` in `CvInfos.cpp` (and the other
   `Cv*Info` readers) names the XML tag next to the member it fills:
   `pXML->GetChildXmlValByName(&m_iWithdrawalProbability, "iWithdrawalProb")`,
   `pXML->SetVariableListTagPair(&m_pbBuilds, "Builds", ...)`. Parsing these calls gives tag -> member for every field
   the DLL reads.
3. **Who uses each member.** The code map's `map/state.tsv` lists every function that reads or writes a member, with
   reads through an accessor resolved (`m_iWithdrawalProbability` is read by `CvUnitInfo::getWithdrawalProbability`,
   and through it by `getCombatOddsSpecific`, `CvGameTextMgr::setUnitHelp`, ...). Tag -> member -> readers gives, for
   every XML field, the code that applies it.
4. **Rules in Python.** Some rules are not in the XML: the mod's `CvGameUtils` callbacks (`RoMGameUtils.py`:
   `cannotConstruct`, `cannotDoCivic`; `zCivics.py`: `cannotDoCivic`, `cannotTrainUnit`, `cannotConstructBuilding`),
   mirrored for the harness in `HarnessRoM.cpp`. Each becomes an edge of its own kind, sourced to the Python function.
5. **Constants in the code.** Rules written into the DLL as constants (the code map's `hardcoded.md`) are nodes or edge
   values sourced to the function and line.
6. **Defines.** `GlobalDefines` values (`MAX_WITHDRAWAL_PROBABILITY`, `COMBAT_DAMAGE`, ...) are nodes; an edge that
   uses one names it.

## 4. Nodes

One node per record of every gameplay record type (`UnitInfo`, `UnitClassInfo`, `TechInfo`, `BuildingInfo`,
`BuildingClassInfo`, `PromotionInfo`, `ImprovementInfo`, `BuildInfo`, `BonusInfo`, `CivicInfo`, `CivicOptionInfo`,
`TraitInfo`, `LeaderHeadInfo`, `CivilizationInfo`, `UnitCombatInfo`, `TerrainInfo`, `FeatureInfo`, `RouteInfo`,
`ReligionInfo`, `CorporationInfo`, `SpecialistInfo`, `ProjectInfo`, `ProcessInfo`, `HurryInfo`, `EraInfo`, `Define`,
...). Art, interface, text and sound record types are listed and left out, each with that reason, so the exclusion is
visible.

A node keeps its scalar fields (cost, strength, moves, work rate, ...) as attributes, each attribute also tied to the
DLL readers of its member.

## 5. Edges

An edge: `source node, edge type, target node, value, field, member, readers`. The field and member say where it comes
from; the readers say what applies it. Edge types follow what the fields mean in the DLL; the list is completed by the
classification step (section 6), not fixed in advance. The first set:

| family | edge types (examples of fields) |
|---|---|
| requirement | needs tech (`PrereqTech`, `TechTypes`), needs one of techs, needs resource (`BonusType`), needs one of resources (`PrereqBonuses`), needs building (`PrereqBuilding`), needs religion, needs corporation, needs civic, needs a Python rule to allow it (section 3.4) |
| replacement and time | obsoleted by tech (`ObsoleteTech`), upgrades to class (`UnitClassUpgrades`), civilization's own unit or building for a class (`CivilizationInfo` `Units`, `Buildings`), class default (`DefaultUnit`, `DefaultBuilding`) |
| work | unit can build (`Builds`), build makes improvement (`ImprovementType`), build makes route, build needs tech, build time (`iTime`), improvement yields, improvement upgrades to, improvement yield change with tech, resource made usable by improvement (`bBonusTrade`) |
| combat | unit belongs to combat class (`Combat`), unit modifier against combat class (`UnitCombatMods`), against unit class (`UnitClassAttackMods`, `UnitClassDefenseMods`), against domain (`DomainMods`), terrain and feature attack and defence, city and hills attack and defence, first strikes, withdrawal, collateral (and its limits), bombard, combat limit, defends only, first-strike immunity |
| promotion | promotion applies to combat class (`UnitCombats`), promotion needs promotion (`PromotionPrereq`), needs one of (`PromotionPrereqOr1`, `Or2`), needs tech, needs state religion, promotion gives each combat modifier above (the same edge types, on the promotion) |
| free things | unit born with promotion (`FreePromotions`), trait gives promotion to combat class (`FreePromotions`, `FreePromotionUnitCombats`), building gives promotion in its city (`FreePromotion`), civic, building or trait gives free experience (`iFreeExperience`, `iGlobalFreeExperience`, per combat class or domain), level experience modifier (`iLevelExperienceModifier`) |
| economy | building and civic yield and commerce changes and modifiers, happiness, health, maintenance, upkeep, trade routes, specialists, food kept, production modifiers (unit or building, by resource: `BonusProductionModifiers`), hurry kinds a civic allows |
| state of play | leader has trait, civilization has leader, era of tech, tech leads to tech |

## 6. Completeness

As the code map states what it found by which method, the rule map accounts for every field:
- each field of each record type is **classified**: an edge type, a node attribute, or excluded with a reason (art,
  text, sound, interface);
- each field is matched to its DLL member through the readers (section 3.2); a field the DLL never reads is listed as
  **unread** (it has no effect, whatever its value), a member with no field as **not from XML**;
- each member is matched to its readers (section 3.3); a member nothing reads is listed as **dead**;
- a field not yet classified fails the build: the map does not claim to be complete while it is not.

The report (`rulemap/completeness.tsv`) is the first output, before any query is written. It is what would have shown
`UnitInfo.Builds` as an edge the screens never used.

## 7. The game state as a layer

The map is the rules; a game's state says which parts are open to whom. A layer, computed per state, marks for us and
for each player met:
- techs known (ours from the state; a rival's as the diplomacy figures show: ours less those it lacks, plus those it has
  that we lack), so a node is open, or blocked by the edges still unmet;
- resources connected, buildings in each city, civics held, state religion, traits;
- per unit we hold: its promotions, experience, the promotions it may take.

"What can Pericles field" is then the unit nodes open to him through his tech set and his civilization's
replacements, not a function written for that question. Where the layer cannot know something (a rival's resources, the
buildings in its cities) the query says so.

## 8. Queries

Like `codemap/tool/query.py`, one tool, each query a traversal:
- `can <unit>`: every job the unit can do: its builds (with the improvements and yields), its combat edges (classes it
  has bonuses against, terrain), what it founds, carries, spreads; its upgrades; its free promotions;
- `counters <unit>`: every unit and promotion with a bonus against its combat class or unit class, and every terrain
  or feature that favours its opponents;
- `needs <node>`: the requirement path (techs, resources, buildings, Python rules), with the state layer: what is met,
  what is missing, and the research turns from the tech screen's figures;
- `opens <tech>`: every node the tech opens or changes (units, buildings, builds, improvement yields, civics, promotions,
  resources revealed), directly and one step on;
- `promotions <unit>`: the promotions it may take now and later, with their effects;
- `field <player>`: the units the player can field now, through the state layer;
- `claim <statement>`: checks a stated rule ("the Javelineer cannot build", "Spearmen get +50% against mounted")
  against the map's edges, as `codemap/tool/claims.py` checks claims about code.

Screens then ask the map instead of reading records: `units.py`, `army.py`, `reach.py`, `picture.py` and
`operations.py` move onto it one at a time, each checked to give the same answers or better ones, with the differences
explained.

## 9. Checking it against the game

The map is read from the records and the code; the game is the judge:
- **requirements**: for every city in a test state, the units and buildings the map says are open must equal the game's
  `canTrain` and `canConstruct` lists in the state (the harness exports both); every difference is a missing edge or a
  missing Python rule;
- **promotions**: the promotions the map says a unit may take must equal the game's `promoOptions` for our units;
- **free promotions and experience**: a newly built unit's promotions and experience must equal what the map predicts
  from its unit, trait, city and civics (the state's `promotionsFromXp`, `cityFreePromotions`, and the unit itself);
- **builds**: the builds the map gives a unit on a plot must equal the plot's buildable list for that unit;
- **combat**: `combat.py` already equals the game on thousands of pairs; it reads its modifiers from the map instead of
  from fields it names, and must still equal the game.

These run in `tool/check.py` over saved states (README.md, Checks); they are not part of `selftest.py`.

## 10. Files

As built (README.md lists each tool's inputs and outputs):

```
rulemap/
  DESIGN.md            this note
  README.md            what is built, how to run it, what it found
  QUESTIONS.md         the questions of stage B, with their sources
  RUNPLAN.md, DRAFTS.md  the run plan of stage C8 and the gated code it needs
  questions.tsv        the question list
  tool/records.py      records.json (with files.json, rereads.tsv, layers.tsv) from the mod's XML over the base game's
  tool/fields.py       tag -> member -> readers, the classification -> map/fields.tsv, map/defines.tsv, completeness.tsv
  tool/extract.py      records + fields (+ zCivics.py's requirements) -> map/nodes.tsv, map/edges.tsv
  tool/questions.py    questions -> map/families.tsv, answers.tsv, answer_state.tsv
  tool/check.py        the checks of section 9 against saved states
  map/                 nodes, edges, fields, defines, families, answers, answer_state (.tsv)
  completeness.tsv     unread, not-from-XML, dead, unset and define entries
```

Not built yet: `tool/query.py`, the queries of section 8 (stage D9).

The extractor runs on a source commit of the mod and the code map of the same commit, as the code map does; the
tables are committed with the commit they came from.

## 11. Limits

- It gives structure, not judgement: which job matters comes from the plan and the game.
- Where a field's meaning is in code too intricate to classify by its readers alone, the edge carries its readers and
  the classification is written by hand, marked as such, and checked against the game where section 9 can.
- Python rules and hard-coded constants need their own extraction; until they are in, every query that could depend on
  them says so.
- A rival's resources and city buildings are hidden from a player; the state layer can only say what they would need.

## 12. Plan

The map exists to answer the questions decisions rest on: the war AI's decisions (mission.md, decision areas; G2 asks
for a written rule chain, data -> mechanics -> correct decision, per decision) and the play screens' choices (what to
build, with which unit, for which job). The plan therefore runs from those questions to the parts of the map they need,
and holds each part to the game before anything is built on it. Completeness stays a property of the map (section 6),
but work on the map is ordered by the questions, not by field count.

Built so far (README.md): records with the base-game layer, every field classified (fields.tsv, completeness.tsv),
nodes and edges, the questions with their fields and families, and ten checks against the saved states, all equal to
the game where the states carry what the rule needs, but exercised almost only in the Ancient and Classical eras.

### Stage A: make what is built trustworthy

No new features until these hold. Done: the results are in README.md (What it holds, Found while building it). The
counts in this stage are those found when the plan was written, before the work; the tables now hold the results
(`map/fields.tsv`, `completeness.tsv`).

1. **Member matches checked against the code.** Every field whose member was found by the 'next' method (173 applied
   fields, 149 of them edges) gets the source lines of its tag and of the member write, and a test: the write uses the
   value the tag was read into (the same local variable, or the member in the same block). Fields that fail are fixed
   or marked by hand with the reason. Done when no applied field rests on an unchecked match.
2. **Completeness without holes.** `completeness.tsv` also lists: the DLL tags with no field in the records (30, among
   them UnitInfo bCanBeRebel, iGroupSize: always at their default), and each of the 127 members filled by no tag sorted
   into derived at load (with the code that sets it), set in play, or missed by the parser (then fixed:
   CvHandicapInfo::m_piGoodies through its buffer).
3. **AI-only fields apart.** A field whose game readers are all AI code (113: leader personality, AI weights, the
   Revolution index fields) gets its own class, so that a rules query never mixes them in and a decision-area study can
   ask for them on purpose.
4. **Zero-valued edges.** An edge whose side values change nothing (13 now) is kept as an attribute, not an edge.

### Stage B: the questions, each with its source

Done: `questions.tsv`, `tool/questions.py`, `QUESTIONS.md`; results in README.md (Questions).

5. **Question list.** For each decision area in mission.md order (siege, defence, war timing and preparation, campaign
   rhythm, formations, raids) and for the play screens (units, army, reach, picture, operations), the questions it asks
   of the rules, each written with the record fields and the DLL functions that answer it, from the map. Example for
   siege: which units bombard, at what rate (iBombardRate), what ignores building defence, what defence a city has from
   its culture level and buildings, how fast it recovers. Example for unit choice: every job a unit can do (builds,
   combat bonuses, founding, carrying), what it upgrades to and when it leaves the build list (allUpgradesAvailable),
   the promotions it is born with and can take. A question no map part answers is listed with what is missing.
6. **Edge families for the fields those questions use,** assigned from the code that reads each field (requirement,
   replacement and time, work, combat, promotion, free things, economy), each assignment citing the function. The
   rest keep their field names until a question needs them.

### Stage C: hold those parts to the game

7. **Checks from the saved states,** for the parts stage B uses, in the order the questions need them:
   promotions a unit may take (the state's promoOptions), promotions and experience a new unit is born with
   (promotionsFromXp, cityFreePromotions, the units themselves), builds per plot (the map export's build lists),
   combat modifiers (combat.py reads them from the map and must still equal the game's odds), buildings a city can
   construct (canBuild). Each check reports, with the result, how much of its rule the states exercised (unit, building
   or promotion types that decided a result, eras, civilizations), so an equal result over a narrow slice is not read
   as proof.
   Done: every check named here, and beside them city defence, maintenance, the growth threshold and the production
   cost (`check.py`; results and coverage in README.md, Checks). Combat runs `toolchain/harness/combat.py` with every
   record read from the map, and leaves out each combat field in turn to find the ones the states test. All equal the
   game where the state carries what the rule needs; what they do not carry is *open* in README.md.
8. **States that exercise the rest.** The saved states are almost all Ancient era with five civilizations. Rules never
   exercised are listed per check. Getting states that exercise them needs a game run: one run plan (scenario, eras,
   civilizations, what each state must contain) goes to the user for approval; no game is run before that. The plan is
   `RUNPLAN.md`; the export additions it needs are drafted in `DRAFTS.md`.

### Stage D: use it

9. **query.py** with the queries the stage B questions need, and only those first: can, needs, opens, promotions,
   counters; then the state layer (section 7) for ours and for each rival met, with what a rival's state hides marked.
10. **Screens onto the map, one at a time,** units.py first (unit choice by jobs), then army, reach, picture,
    operations. Each is compared with its current output, and every difference is explained before the switch.
11. **Rule chains for the decision areas.** For P1 diagnosis, each decision area's rule chain is written from map
    queries (data -> mechanics -> correct decision), every link citing its edge, field, member and reader.

### Open, outside the stages

- Games whose build is not recorded (g5 and the earlier ones) are kept out of any check that has to follow the source
  commit.
- The 58 defines no DLL, mod or base-game Python code names (completeness.tsv): only the closed-source executable could
  read them. 51 are about display; for the 7 that name rule values (README.md), whether the executable reads them is
  *open*. The 88 named only inside another string are read, if at all, through a built name.
