#!/usr/bin/env python3
"""Check claims about the DLL against the code map, without reading files by hand.

usage: claims.py sites <callee> [caller]     every call site of <callee> (all overloads): caller, file, line
       claims.py reach <from> <to> [depth]   a shortest call path from one function to another, or "none"
       claims.py body <function> <regex> [n] lines of <function> matching <regex>, with n lines around them,
                                             comments removed (state.py's strip), so code inside /* */ never matches
A function is Scope::name exactly (every overload is taken). The source is the RoM checkout in ROM_SRC
(default /root/src/rom), the one the map was built from.

Why: a claim such as "X reaches Y", "Z is called from 40 places" or "the test at line N is live" is a question
about the call graph or about code with comments removed. Answering it from the map's calls.tsv (with call
lines) and from function spans in functions.tsv keeps commented-out code and silent cut-offs out of the answer.
Two findings of the first reviews were read from commented-out blocks (ai-perception-review.md M2,
passes-2-8-review.md 7.3, AI_neededDefenders); this tool cannot make that mistake.
"""
import collections, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import query as Q
import state

SRC = os.path.join(os.environ.get('ROM_SRC', '/root/src/rom'), 'Assets', 'CvGameCoreDLL')
F, down, up = Q.F, Q.down, Q.up
sites = collections.defaultdict(list)   # (caller, callee) -> call lines
for c in Q.read('calls.tsv'):
    sites[(int(c['caller']), int(c['callee']))].append(int(c['line'] or 0))


def qn(i):
    r = F[i]
    return (r['scope'] + '::' if r['scope'] else '') + r['name']


def ids(q):
    """Every definition whose Scope::name is q."""
    h = [i for i in F if qn(i) == q and F[i]['definition'] == '1']
    if not h: sys.exit(f'no definition named {q}')
    return h


def call_sites(callee, caller=None):
    out = []
    for b in ids(callee):
        for a in sorted(set(up[b]), key=qn):
            if caller and qn(a) != caller: continue
            for ln in sorted(sites[(a, b)]) or [0]:
                out.append((qn(a), F[a]['file'], ln))   # line 0: a virtual call reaching this override
    return out


def reach(a, b, depth=8):
    tgt = set(ids(b))
    prev = {s: None for s in ids(a)}
    frontier = list(prev)
    for _ in range(depth):
        nxt = []
        for n in frontier:
            for m in down[n]:
                if m in prev: continue
                prev[m] = n
                if m in tgt:
                    p = [m]
                    while prev[p[-1]] is not None: p.append(prev[p[-1]])
                    return [qn(x) for x in reversed(p)]
                nxt.append(m)
        frontier = nxt
    return None


_text = {}


def body(q, pat=None, ctx=0):
    out = []
    for i in ids(q):
        r = F[i]
        if r['file'] not in _text:
            _text[r['file']] = state.strip(open(os.path.join(SRC, r['file']), encoding='latin-1').read()).split('\n')
        L = [(k + 1, _text[r['file']][k]) for k in range(int(r['line']) - 1, int(r['end'])) if _text[r['file']][k].strip()]
        keep = set()
        for j, (n, l) in enumerate(L):
            if pat is None or re.search(pat, l): keep.update(range(max(0, j - ctx), min(len(L), j + ctx + 1)))
        out += [(r['file'], L[j][0], L[j][1].rstrip()) for j in sorted(keep)]
    return out


def main():
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'sites':
        s = call_sites(*args[:2])
        for c, f, ln in s: print(f'{c}\t{f}:{ln}')
        n = [x for x in s if x[2]]
        print(f'{len(n)} call sites with a line, in {len({c for c, _, _ in n})} functions; '
              f'{len(s) - len(n)} callers without a line (a binding or a virtual call reaching this override)')
    elif cmd == 'reach':
        p = reach(args[0], args[1], int(args[2]) if len(args) > 2 else 8)
        print(' -> '.join(p) if p else 'none')
    elif cmd == 'body':
        # the code map gate (method/codegate.py): a function's lines are shown only once its closure is recorded
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'method'))
        import codegate
        unc = [qn(i) for i in ids(args[0]) if i not in codegate.covered()]
        if unc:
            sys.exit(f'claims.py body: {unc[0]} lies in no recorded code map query. Record the question first:\n  '
                     + codegate.query_hint(unc))
        for f, n, l in body(args[0], args[1], int(args[2]) if len(args) > 2 else 0): print(f'{f}:{n}\t{l}')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
