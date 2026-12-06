#!/usr/bin/env python3
"""Claude Code Stop hook: a turn does not end while a changed document cites DLL source no query covers.

Every File.cpp:N (or :N-M) in the added lines of a changed or new .md / .md.in must lie outside every
function, or inside a function of a closure recorded with codemap/tool/requires.py (method/codegate.py).
Otherwise the stop is blocked and the reason lists the citations and the query to run; Claude continues,
records the closure, reads its listing, and corrects the text where the code says otherwise.

It can always be satisfied by recording the closure of the cited function. Only if the same citations are
blocked 5 times in a row (the query tool cannot run, e.g. the map's source tree is missing) does it let that
turn end, saying so; the count then starts again, and check_all.py still refuses the commit. If the hook itself fails, the turn ends and the failure is printed.
"""
import json, os, sys

ROOT = os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'method'))
STATE = os.path.join(ROOT, '.claude', 'codemap-stop-state.json')


def main():
    try:
        json.load(sys.stdin)
        import codegate as g
        bad = g.uncited()
        key = [list(x) for x in sorted(set((d, c) for d, c, _, _ in bad))]   # as JSON stores it
        try: st = json.load(open(STATE))
        except (OSError, ValueError): st = {}
        n = st.get('n', 0) + 1 if bad and st.get('key') == key else (1 if bad else 0)
        try: json.dump({'key': key, 'n': n}, open(STATE, 'w'))
        except OSError: pass
        if not bad: sys.exit(0)
        if n > 5:
            try: json.dump({'key': key, 'n': 0}, open(STATE, 'w'))   # one turn ends; the next is blocked again
            except OSError: pass
            print(json.dumps({'systemMessage': 'code map gate: the same uncovered citations were blocked 5 times; the turn ends with them '
                                               'unchecked:\n' + g.report(bad)}))
            sys.exit(0)
        print(json.dumps({'decision': 'block', 'reason': 'code map gate: changed documents cite source no recorded query covers.\n' + g.report(bad)}))
    except SystemExit:
        raise
    except Exception as e:
        sys.stderr.write(f'code map stop gate failed ({type(e).__name__}: {e}); the turn ends\n')
    sys.exit(0)


if __name__ == '__main__':
    main()
