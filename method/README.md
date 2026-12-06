# method/: checks, figure system and prediction gate

Everything that decides whether a commit may go in lives here. It needs only `git` and `python3`.

| Path | What it does |
|---|---|
| `setup.sh` | Enables the method in a clone: git hooks, self-tests, ledger check. Safe to rerun |
| `config.json` | Paths and limits: what is gated, what counts as method, the document roots, the stall and depth limits, the minimum runs |
| `check_all.py` | Every check before a commit: figure-system self-test, every template renders and matches, registries reproduce, `UNCHECKED` lists only shrink, the ledger self-test and check, the statistics self-test, the patch check |
| `patchcheck.py` | Refuses a source patch (`fixes/*.patch`) that changes the line endings of three or more lines of a file; run by `check_all.py` |
| `tests/e2e_gate.sh` | The gate end to end in a scratch clone: commits that must pass or be refused, each for the expected reason; run by hand after a change to the gate |
| `figlib.py`, `docs.py` | The figure system: registries refuse figures without unit, actor, turn and source; templates may not type numbers |
| `ledger.py` | The prediction register, evaluator and commit gate (rules in its docstring) |
| `variables.py` | This project's essential variables, as hashed functions (war logs, harness runs) |
| `stats.py`, `exper.py` | The rank-based Welch test in pure Python (checked against SciPy where installed), and its command line |
| `hooks/` | `pre-commit` (all checks), `commit-msg` (the gate), `claude_precommit.py` (the Claude Code Bash hook) |
| `mission/` | `register.json`, `variables.json`, `late-links.json` (all append-only) and `evidence/<P>/` |
| `docs/` | The framework (`framework.md.in`), the analysis protocol and the mission |

Old paths under `research/ai-warfare/tools/` forward here, so analysis tools, recorded registry
commands and old command lines keep working.

## In a new session or clone

`sh method/setup.sh`. The SessionStart hook in `.claude/settings.json` runs it, and the PreToolUse
hook runs `check_all.py` before any `git commit` the session issues, whatever its flags. The analysis
toolkit (`toolchain/analysis/setup.sh`) is separate: `check_all.py` uses it only to reproduce
registries whose inputs exist on the machine.

## Working with the gate

1. **Register before you build.** Append a prediction to `mission/register.json`: its `line`, the
   `hypotheses` it rests on, the `variable` (from `mission/variables.json`), the `evidence` kind,
   the `claim` and the `change`. A runs claim gives `direction` (`a<b` or `a>b` for a difference, `a<=b` or `a>=b` for
   no worse), `alpha`,
   `min_effect` (Vargha-Delaney A), `min_n` and `seat`. A games claim gives `turn`, `handicap`,
   `requires_snapshot`, `op`, `reference` (`[game, war log sha256, value]`) and `min_n`. A prediction
   on a non-essential variable names the prediction it `serves`.
2. **Commit with a trailer.** `Serves: P7` for code, tools, builds, patches or evidence;
   `Method: <reason>` for anything in `method/`, `.claude/` or the forwarders. A build's
   `provenance.json` lists `"serves"`.
3. **Collect evidence with the prediction's seeds.** `ledger.py seeds P7 40` prints them; run the
   harness with `HARNESS_RESEED=<seed>` into directories named `s<seed>`, then
   `ledger.py collect P7 a <seat> <dirs>` (and `b` for the baseline). For a logged game:
   `ledger.py game P7 <WarLog.log> <name>`. Commit the evidence with `Serves: P7`.
4. **Read the ledger.** `ledger.py evaluate` writes `mission/ledger.json`, a dated report. Gate
   decisions never read it; they evaluate live.
5. **Withdraw, do not edit.** Append `{"id": "W1", "type": "withdrawal", "of": "P7", "reason": ...}`.
   After evidence exists, a withdrawal counts as not corroborated.
6. **A missed trailer** is linked in `mission/late-links.json` (commit, what it served, why), never
   repaired by rewriting history. The ledger counts late links.

## The code map gate: DLL source is read through the code map

Source read a few lines at a time, found by grep, gives claims about one line while the conditions around it
go unseen (the record of this: `fixes/carrier-unitai-tag/README.md`, the AI_unitValue entry corrected in
`rulemap/README.md`). The gate makes the closure come first.

1. **Ask.** `python3 codemap/tool/requires.py "<question>" --from <functions> [--depth N] [--callers N]`
   lists every function in the closure with every deciding line (if, switch, case, loops, return), names the
   functions at the cut with how much lies below them, and records the closure in
   `codemap/queries/index.jsonl` (the listing beside it). It always prints the starting functions' decisions.
   `codemap/tool/locate.py <regex>` finds which functions hold a text (comments removed), without printing
   source.
2. **Read** (`method/hooks/claude_codemap_gate.py`, PreToolUse on Read, Grep, Bash, Write and Edit).
   - The Read tool reads DLL source only inside the functions of a recorded closure, or outside every function.
     Another tree's file counts only when it has as many lines as the map tree's.
   - Grep over a folder holding, below or above source (a worktree too) is refused.
   - Bash is refused by default once a command segment touches source: only verbs that print no contents pass
     (ls, wc, the checksums, rm and mkdir, cp and mv into a source tree or build folder, git apply/status/diff
     and the other plumbing, diff between trees, `sed -i`, the repo's own tools under `codemap/tool/`,
     `toolchain/` and `method/`). `bash -c`, `$(...)`, backticks, xargs, `find -exec`, loops over source
     names and interpreter code (`python -c`, heredocs, script files) are unpacked and checked as commands.
     Variables assigned in the command are expanded. Interpreter code that names source may edit it (it
     writes and calls no print); otherwise it is refused. A diff against nothing (`/dev/null`, `-N`, the empty
     tree) and `git show rev:file`, `git grep`, `git log -L` in a source repository are refused.
   - The game's rule XML (anything under an `Assets/XML` or `Assets/Modules` tree, any `.xml` under `/root/`,
     and the folders above such a tree) is read only through the resolved records:
     `research/ai-warfare/tools/xmlread.py <Assets dir> <out dir>` writes `records.json` as the DLL loads the
     files, and `toolchain/harness/pedia.py` reads it. Read, Grep (unless its glob or type names other files),
     Bash verbs that print contents, interpreter code that opens the files and copies outside a game tree are
     refused. A retry that narrows the path, glob or tool to get past a refusal is the same read and is refused
     too (the record of this: a refused grep over the mod's Assets re-run over `Assets/XML` alone, 2026-12-06).
   - `claims.py body` shows only functions of a recorded closure.
   - The records themselves (`codemap/queries/`) are written only by `requires.py`: Write, Edit and Bash
     writes there are refused, and a record whose listing file is missing does not count.
   - If the hook fails, a call that looks like it reaches source is refused and any other is allowed, with
     the failure shown.
3. **Claim** (`method/hooks/claude_codemap_stop.py`, Stop; `check_all.py` check 7 before a commit). Every
   citation in the added lines of a changed document must lie in a recorded closure or outside every
   function; a turn does not end, and a commit is refused, until it does. Citations are `File.cpp:N`,
   `File.cpp:N-M`, `File.cpp line N`, the lists after one (`File.cpp:12, 40-44 and 90`) and, in the same
   paragraph, line numbers in brackets (`(11440)`, `(from 11447)`). A count in brackets in such a paragraph
   is read as a line too; write it with its unit outside the brackets or in another paragraph. A path naming
   another tree (the base SDK, a build copy) is not the map's and is not checked.

`method/hooks/test_codemap_gate.py` holds the calls the gate must refuse and those it must let through;
`check_all.py` runs it. Records count for the map's commit only (`codemap/skeleton.md`); the source tree is
`CODEMAP_SRC` (default `/root/src/rom/Assets/CvGameCoreDLL`), which `requires.py` checks is at that commit
and unchanged.

What it does not stop: a determined workaround (code that builds a path from pieces, a copy made by a tool it
does not know, `exec` of generated text). It is built against habit, not against an adversary: every route
it knows of that prints source lines outside a recorded closure is refused, and a new one found is added to
its tests.

## Edge cases it handles

- **Evidence before the claim:** run seeds come from the SHA-256 of the prediction's own text.
- **Tuning on the test:** once evidence exists, only evidence commits may serve the prediction.
- **Changing the question:** registered entries are append-only; a variable's code is hashed.
- **Unrelated work under a prediction:** a prediction names its paths when registered; commits
  serving it may touch nothing else, and a whole gated root is refused as a scope.
- **Escaping a failing line:** a prediction's line is its hypotheses' line, so leaving a line needs
  new hypotheses, which the human confirms.
- **Switching the gate off:** a deleted register is an error; a bypassed hook is caught by the
  history audit at the next check; a moved register is followed through `legacy_register_dirs`.
- **Whitewashing a violation:** a late link repairs a commit only if the commit then keeps every
  rule; otherwise it is acknowledged, and its lines stall until a decision.
- **Commits elsewhere:** the Claude hook checks connector commits (GitLab) against the same rules
  before they are made; a build's provenance names its patch, whose message serves the same
  predictions.
- **Which DLL played a game:** the war log names its build, and a games claim can require builds.
- **Too few games:** decisions from fewer than `min_games_state` games are anecdotes and do not
  move a line's state.
- **Detours:** a non-essential variable needs a chain to an essential one within `max_depth`; a
  line with `stall_commits` code commits since its last decision accepts only evidence.
- **Degeneration:** two failed predictions in a row block a line until evidence or a new line.
- **Old or unfit games:** a game counts only if logged from turn 0 to the claim's turn, at its
  handicap, with turn-start lines when required, and not as one of its references. Logs are
  hashed, not the databases rebuilt from them.
- **Silent skips:** `check_all.py` names the registries it could not reproduce on the machine, and
  the ledger counts evidence rows whose source is not there to verify.
- **A stale ledger:** a committed ledger would change the history it summarises, so the gate never
  reads it.

## What stays a judgment, and where it is made

The gate cannot compute whether a prediction is new, whether its paths fit the change, whether a
hypothesis is a genuinely new core, or whether a method change is sound. These go to the human:
the Claude hook asks before any commit that adds register entries or changes method files, and
lists what changes. A commit made outside Claude Code (by hand) is held to every rule but this one;
its author is then the judge. A `Method:` commit can still change the checks themselves; each one
is listed per prediction in the report (`method_changes_since_registration`).

## In another project

Copy `method/`, edit `config.json` (gated and method paths, document roots, analysis Python),
replace `variables.py` with that project's variables, start with empty files in `mission/`, add the
two hooks of `.claude/settings.json`, and run `sh method/setup.sh`.
