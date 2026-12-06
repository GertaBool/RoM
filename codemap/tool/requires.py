#!/usr/bin/env python3
"""What the code requires for a question: the closure of the functions it starts from, with every branch.

usage: requires.py "<question>" --from F [F ...] [--depth N] [--callers N] [--print N]

  question   what the query is meant to answer, in words (recorded with it)
  --from     the functions the question starts from: an id, Scope::name, or a regex matching one
  --depth    how many calls down to follow (default 2); the functions at the cut that call further are
             listed as not expanded, with how many functions lie below them, so nothing is left out unseen
  --callers  how many calls up to follow as well (default 0)
  --print    print at most N lines of the listing (default 400), but always the starting functions' decisions
             (up to 600 lines); the whole listing is always written

For every function of the closure, in breadth-first order: its range in the source of the map's commit and
every line that decides something (if, else, switch, case, loops, return, the ternary), conditions spanning
lines joined, comments removed; then what it calls. The listing goes to codemap/queries/<time>-<slug>.md and
the closure to codemap/queries/index.jsonl, which the code map gate reads (method/codegate.py): only the lines
of functions in a recorded closure can be read, and only they can be cited in a changed document.
"""
import argparse, collections, datetime, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'method'))
import codegate  # noqa: E402

_argv, sys.argv = sys.argv, sys.argv[:1]
sys.path.insert(0, HERE)
import query  # noqa: E402  (the call graph: down, up, with virtual calls followed into overrides)
sys.argv = _argv

KEY = re.compile(r'^\s*(?:\}\s*)?(if|else\s+if|else|switch|case|default|while|for|do|return|throw|goto|break|continue)\b')


def strip_comments(lines):
    out, block = [], False
    for l in lines:
        s, i, res = l, 0, ''
        while i < len(s):
            if block:
                j = s.find('*/', i)
                if j < 0: i = len(s); break
                block, i = False, j + 2
            elif s.startswith('/*', i): block, i = True, i + 2
            elif s.startswith('//', i): break
            elif s[i] == '"':
                j = i + 1
                while j < len(s) and s[j] != '"': j += 2 if s[j] == '\\' else 1
                res += s[i:j + 1]; i = j + 1
            else: res += s[i]; i += 1
        out.append(res.rstrip())
    return out


def decisions(path, a, b):
    """[(line number, text)] of the deciding lines of path's lines a..b, conditions over several lines joined."""
    try: src = open(path, encoding='latin-1').read().split('\n')
    except OSError: return [(0, f'(source not readable: {path})')]
    body = strip_comments(src[a - 1:b])
    out, k = [], 0
    while k < len(body):
        t = body[k]
        if KEY.match(t) or re.search(r'\?[^:;]*:', t):
            text, depth, n = t.strip(), t.count('(') - t.count(')'), k
            while depth > 0 and n + 1 < len(body) and n - k < 8:
                n += 1; text += ' ' + body[n].strip(); depth += body[n].count('(') - body[n].count(')')
            out.append((a + k, re.sub(r'\s+', ' ', text)))
            k = n + 1
        else: k += 1
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('question'); ap.add_argument('--from', dest='start', nargs='+', required=True)
    ap.add_argument('--depth', type=int, default=2); ap.add_argument('--callers', type=int, default=0)
    ap.add_argument('--print', dest='nprint', type=int, default=400)
    a = ap.parse_args()
    if len(a.question.split()) < 3: sys.exit('requires.py: say what the query is meant to answer, in words')
    commit = codegate.map_commit()
    head = subprocess.run(['git', '-C', codegate.SRC, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    if not head.startswith(commit):
        sys.exit(f'requires.py: {codegate.SRC} is at {head[:12] or "?"}, the map at {commit}; set CODEMAP_SRC to a checkout of {commit}')
    dirty = subprocess.run(['git', '-C', codegate.SRC, 'status', '--porcelain', '--', '.'], capture_output=True, text=True).stdout
    if any(l[3:].endswith(codegate.SRC_SUFFIX) for l in dirty.split('\n') if l):
        sys.exit(f'requires.py: {codegate.SRC} has changed source files; the map describes {commit} as committed')

    F, name = query.F, query.name
    starts = []
    for s in a.start:
        try: starts.append(query.resolve(s))
        except re.error as e: sys.exit(f'requires.py: {s!r} is not a valid name or regex ({e}); give an id or Scope::name')
    depth, parent, order = {}, {}, []
    dq = collections.deque()
    for s in starts: depth[s] = 0; parent[s] = None; order.append(s); dq.append(s)
    while dq:
        x = dq.popleft()
        if depth[x] >= a.depth: continue
        for y in query.down[x]:
            if y not in depth: depth[y] = depth[x] + 1; parent[y] = x; order.append(y); dq.append(y)
    up_depth = {}
    if a.callers:
        dq = collections.deque(starts)
        for s in starts: up_depth[s] = 0
        while dq:
            x = dq.popleft()
            if up_depth[x] >= a.callers: continue
            for y in query.up[x]:
                if y not in up_depth and y not in depth: up_depth[y] = up_depth[x] + 1; parent[y] = x; order.append(y); dq.append(y)

    def below(i):   # every function reachable from i
        seen, st = {i}, [i]
        while st:
            for y in query.down[st.pop()]:
                if y not in seen: seen.add(y); st.append(y)
        return len(seen) - 1
    cut = [i for i in order if i in depth and depth[i] == a.depth and any(y not in depth for y in query.down[i])]

    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    slug = re.sub(r'[^a-z0-9]+', '-', a.question.lower()).strip('-')[:60]
    out = os.path.join(codegate.QDIR, f'{stamp}-{slug}.md')
    os.makedirs(codegate.QDIR, exist_ok=True)
    L = [f'# Query: {a.question}', '',
         f'From {", ".join(name[s] for s in starts)}; callees to depth {a.depth}' + (f', callers to depth {a.callers}' if a.callers else '') +
         f'. Source: {codegate.SRC} at {commit} (the map\'s commit). {len(order)} functions.', '']
    if cut:
        L.append(f'Not expanded (calls below depth {a.depth}): ' + '; '.join(f'{name[i]} [{i}] ({below(i)} below)' for i in cut))
        L.append('')
    plain = []
    for i in order:
        r = F[i]
        defined = r['definition'] == '1' and r['line'] and r['end']
        dec = decisions(os.path.join(codegate.SRC, r['file']), int(r['line']), int(r['end'])) if defined else []
        rel = f'depth {depth[i]}' if i in depth else f'caller, {up_depth[i]} up'
        if not any(not t.startswith('return') for _, t in dec) and i not in starts:
            # no branch: a getter, a constructor, plumbing, or a function outside the DLL; listed compactly below
            plain.append(f"{name[i]} [{i}] " + (f"{r['file']}:{r['line']}-{r['end']}" if defined else 'not in the DLL') + f' ({rel})')
            continue
        via = f', from {name[parent[i]]}' if parent[i] is not None else ''
        L.append(f"## {name[i]} [{i}] {r['file']}:{r['line']}-{r['end']} ({rel}{via})")
        for n, t in dec: L.append(f'    {n}: {t}')
        calls = [name[y] for y in query.down[i]]
        if calls: L.append('    calls: ' + '; '.join(calls))
        L.append('')
    if plain:
        L.append('## Also in the closure, with no branch (getters, plumbing, functions outside the DLL)')
        L += ['    ' + x for x in plain]
    open(out, 'w', encoding='utf-8').write('\n'.join(L))
    rec = dict(time=stamp, question=a.question, start=[name[s] for s in starts], depth=a.depth, callers=a.callers,
               commit=commit, functions=sorted(order), listing=os.path.relpath(out, REPO))
    with open(codegate.INDEX, 'a', encoding='utf-8') as f: f.write(json.dumps(rec) + '\n')
    # the starting functions' decisions are always printed: the listing is what the question is answered from
    floor = max((k for k, l in enumerate(L) if l.startswith('## ') and any(f'[{s}]' in l for s in starts)), default=0)
    while floor < len(L) and L[floor].strip(): floor += 1
    shown = L[:max(a.nprint, min(floor + 1, 600))]
    print('\n'.join(shown))
    if len(L) > len(shown): print(f'\n... {len(L) - len(shown)} more lines in {os.path.relpath(out, REPO)}')
    print(f'\nrecorded: {len(order)} functions -> {os.path.relpath(out, REPO)}')


if __name__ == '__main__':
    main()
