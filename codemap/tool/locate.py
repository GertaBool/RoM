#!/usr/bin/env python3
"""Where a text occurs in the DLL source, by function: the way to search the source under the code map gate.

usage: locate.py <regex> [file glob]

Searches the source of the map's commit (CODEMAP_SRC), comments removed, and prints, for each function holding a match, its
name, id, range and the matching line numbers, and whether a recorded query covers it. It prints no source
text: to read a function, record its closure first (requires.py), which lists every decision in it and in
what it calls. Matches outside any function (declarations, defines, globals) are printed with their text,
since those lines are free to read.
"""
import collections, fnmatch, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'method'))
import codegate  # noqa: E402
from requires import strip_comments  # noqa: E402  (comments removed, so commented-out code never matches)


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    rx, glob = re.compile(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else '*'
    cov, F = codegate.covered(), codegate.functions()
    hits, free, comment = collections.defaultdict(list), [], collections.Counter()
    for fn in sorted(os.listdir(codegate.SRC)):
        if not fn.endswith(codegate.SRC_SUFFIX) or not fnmatch.fnmatch(fn, glob): continue
        raw = open(os.path.join(codegate.SRC, fn), encoding='latin-1').read().split('\n')
        for n, (l, c) in enumerate(zip(raw, strip_comments(raw)), 1):
            if rx.search(l) and not rx.search(c): comment[codegate.enclosing(fn, n)] += 1; continue
            if rx.search(c):
                i = codegate.enclosing(fn, n)
                if i is None: free.append(f'{fn}:{n}: {l.strip()}')
                else: hits[i].append(n)
    for i in sorted(hits, key=lambda i: (F[i][1], F[i][2])):
        nm, f, a, b = F[i]
        print(f"{nm} [{i}] {f}:{a}-{b}  lines {','.join(map(str, hits[i]))}  {'covered' if i in cov else 'NOT COVERED'}")
    for x in free: print('outside any function: ' + x)
    print(f'{sum(map(len, hits.values()))} matches in {len(hits)} functions, {len(free)} outside functions'
          + (f'; {sum(comment.values())} more only in comments (not listed)' if comment else ''))
    unc = [F[i][0] for i in hits if i not in cov]
    if unc: print('to read the uncovered ones: ' + codegate.query_hint(unc))


if __name__ == '__main__':
    main()
