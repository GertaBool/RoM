#!/usr/bin/env python3
"""The code map gate: DLL source is read through recorded code map queries, never line by line.

A query (codemap/tool/requires.py) records the closure of the functions a question starts from in
codemap/queries/index.jsonl. Only the lines of functions in a recorded closure may be read
(method/hooks/claude_codemap_gate.py), and a changed document may cite File.cpp:N only inside such a
function (method/hooks/claude_codemap_stop.py at the end of each turn, check_all.py before a commit).
Lines that belong to no function (declarations, defines, comments between functions) are free.

Records count only for the source commit the map was built from (codemap/skeleton.md), and line numbers
are those of that commit's tree (CODEMAP_SRC, default /root/src/rom/Assets/CvGameCoreDLL). Another
tree's file counts as the same lines only when it has the same number of lines as the map tree's file;
otherwise compare it with the map tree by diff.
"""
import csv, json, os, re, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(REPO, 'codemap', 'map')
QDIR = os.path.join(REPO, 'codemap', 'queries')
INDEX = os.path.join(QDIR, 'index.jsonl')
SRC = os.environ.get('CODEMAP_SRC', '/root/src/rom/Assets/CvGameCoreDLL')
SRC_SUFFIX = ('.cpp', '.h', '.inl')
CITE = re.compile(r'([\w./~-]*/)?\b([A-Za-z_][\w]*\.(?:cpp|h|inl))(?::|,? lines? )(\d+)(?:-(\d+))?')
# after a citation: more line numbers of the same file ("File.cpp:12, 40-44 and 90")
MORE = re.compile(r'(?:,\s*| and |, and )(\d{2,5})(?:-(\d{2,5}))?\b(?!\s*(?:%|turns?|units?|cities|states?|records?|seeds?|games?|techs?|players?))')
# in the same paragraph as a citation: a bare line number in brackets, "(11440)", "(from 11447)", "(lines 3-9)"
FILE = re.compile(r'\b([A-Za-z_]\w*\.(?:cpp|h|inl|py|xml))\b')
BARE = re.compile(r'\((?:from |line |lines )?(\d{3,5})(?:-(\d{3,5}))?\)')


def map_commit():
    """The 12-digit commit codemap/skeleton.md names as the map's source."""
    m = re.search(r'commit `([0-9a-f]{7,40})`', open(os.path.join(REPO, 'codemap', 'skeleton.md')).read(2000))
    return m.group(1)[:12] if m else ''


_F = None


def functions():
    """{id: (scope::sig, file, line, end)} for every function the map defines."""
    global _F
    if _F is None:
        _F = {}
        with open(os.path.join(MAP, 'functions.tsv'), encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
                if r['definition'] != '1' or not r['line'] or not r['end']: continue
                nm = (r['scope'] + '::' if r['scope'] else '') + r['sig']
                _F[int(r['id'])] = (nm, r['file'], int(r['line']), int(r['end']))
    return _F


_BYFILE = None


def by_file():
    """{file basename: sorted [(line, end, id)]}."""
    global _BYFILE
    if _BYFILE is None:
        _BYFILE = {}
        for i, (_, f, a, b) in functions().items():
            _BYFILE.setdefault(f, []).append((a, b, i))
        for v in _BYFILE.values(): v.sort()
    return _BYFILE


def enclosing(base, line):
    """The innermost map function of file `base` that contains `line`, or None."""
    best = None
    for a, b, i in by_file().get(base, ()):
        if a > line: break
        if a <= line <= b and (best is None or a >= functions()[best][2]): best = i
    return best


def records():
    if not os.path.exists(INDEX): return []
    out = []
    for l in open(INDEX, encoding='utf-8'):
        l = l.strip()
        if l:
            try: out.append(json.loads(l))
            except ValueError: pass
    return out


def covered():
    """Function ids in the closures recorded for the map's commit."""
    c = map_commit()
    return {i for r in records() if r.get('commit', '')[:12] == c and os.path.exists(os.path.join(REPO, r.get('listing', '-')))
            for i in r.get('functions', [])}


def is_source(path):
    p = path.replace('\\', '/')
    return p.lower().endswith(SRC_SUFFIX) and ('/cvgamecoredll/' in p.lower() or os.path.basename(p) in by_file())


def same_lines_as_map(path):
    """True when `path` is the map tree's file, or another tree's copy with the same number of lines."""
    m = os.path.join(SRC, os.path.basename(path))
    if os.path.realpath(path) == os.path.realpath(m): return True
    try:
        return sum(1 for _ in open(path, 'rb')) == sum(1 for _ in open(m, 'rb'))
    except OSError:
        return False


def check_lines(base, first, last, cov=None):
    """The functions of `base` holding lines first..last that no recorded closure covers: [(id, name, line, end)]."""
    cov = covered() if cov is None else cov
    out, seen = [], set()
    for a, b, i in by_file().get(base, ()):
        if a > last: break
        if b >= first and i not in cov and i not in seen:
            seen.add(i); out.append((i, functions()[i][0], a, b))
    return out


def query_hint(names):
    q = ' '.join("'%s'" % n.split('(')[0] for n in names[:4])
    return ('python3 codemap/tool/requires.py "<the question you are answering>" --from %s' % q)


# ---------- citations in changed documents ----------

def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True).stdout


def changed_docs():
    """{path: [added lines]} for changed or new .md/.md.in files outside the code map's own tables."""
    out = {}
    names = set(git('diff', '--name-only', 'HEAD').split('\n')) | set(git('ls-files', '--others', '--exclude-standard').split('\n'))
    untracked = set(git('ls-files', '--others', '--exclude-standard').split('\n'))
    for n in sorted(x for x in names if x):
        if not (n.endswith('.md') or n.endswith('.md.in')): continue
        if n.startswith(('codemap/queries/', 'codemap/files/', 'codemap/map/')): continue
        p = os.path.join(REPO, n)
        if not os.path.exists(p): continue
        if n in untracked:
            out[n] = open(p, encoding='utf-8', errors='replace').read().split('\n')
        else:
            d = git('diff', '-U0', 'HEAD', '--', n)
            out[n] = [l[1:] for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]
    return out


def citations(lines):
    """[(text, file, first, last)] cited in lines, read paragraph by paragraph (a blank line ends one)."""
    out, last = [], None
    for l in lines:
        if not l.strip(): last = None; continue
        pos, start_last = 0, last
        for m in CITE.finditer(l):
            pre, base, a = m.group(1) or '', m.group(2), int(m.group(3))
            if pre.startswith(('/', '~')) and not os.path.realpath(os.path.expanduser(pre)).startswith(os.path.realpath(SRC)):
                last = None; continue   # another tree (the base SDK, a build copy): its lines are not the map's
            last = base
            out.append((m.group(0), base, a, int(m.group(4)) if m.group(4) else a))
            k = m.end()
            while True:
                mm = MORE.match(l, k)
                if not mm: break
                out.append((f'{base}:{mm.group(1)}' + (f'-{mm.group(2)}' if mm.group(2) else ''), base, int(mm.group(1)),
                            int(mm.group(2)) if mm.group(2) else int(mm.group(1))))
                k = mm.end()
            pos = k
        # a bare number belongs to the nearest file named before it (cited with a line or not), else to the
        # paragraph's last cited file
        names = [(m.start(), m.group(1)) for m in FILE.finditer(l)]
        for m in BARE.finditer(l):
            before = [n for p0, n in names if p0 < m.start()]
            f = before[-1] if before else start_last
            if not f: continue
            out.append((f'{f}:{m.group(1)}' + (f'-{m.group(2)}' if m.group(2) else '') + ' (bare)', f, int(m.group(1)),
                        int(m.group(2)) if m.group(2) else int(m.group(1))))
        if names: last = names[-1][1]
    return out


def uncited():
    """[(doc, citation, function name, id)] for citations in added document lines inside uncovered functions."""
    cov = covered()
    bad = []
    for doc, lines in changed_docs().items():
        for text, base, a, b in citations(lines):
            if base not in by_file() or b < a or b - a > 2000: continue
            for i, nm, _, _ in check_lines(base, a, b, cov):
                bad.append((doc, text, nm, i))
    return bad


def report(bad):
    seen, lines = set(), []
    for doc, cite, nm, i in bad:
        lines.append(f'  {doc}: {cite} lies in {nm} [{i}], which no recorded code map query covers')
        seen.add(nm)
    return '\n'.join(lines) + '\nRun the query for the question the citation answers, read its listing, and correct the text if it was wrong:\n  ' + query_hint(sorted(seen))


def selftest():
    """The gate must refuse a line inside an uncovered function and pass lines that are covered or in no function."""
    errs = []
    base = next(iter(sorted(by_file())))
    a, b, i = by_file()[base][0]
    if not check_lines(base, a, a, set()): errs.append(f'{base}:{a} inside {functions()[i][0]} not refused without a record')
    if check_lines(base, a, b, {i}): errs.append(f'{base}:{a}-{b} refused although its function is recorded')
    if a > 1 and enclosing(base, a - 1) is None and check_lines(base, a - 1, a - 1, set()):
        errs.append(f'{base}:{a - 1}, outside every function, refused')
    m = CITE.search('see /root/src/sdk-mz/CvGameCoreDLL/CvInfos.cpp:5189 and CvCity.cpp:2258')
    if not m or not (m.group(1) or '').startswith('/'): errs.append('a path naming another tree is not seen in a citation')
    got = sorted((f, a, b) for _, f, a, b in citations(['order (CvPlayerAI.cpp:11432, 11440 and 11885-11887);', 'gives 0 (11445).',
                                                         'CvCity.cpp line 2258, after 12 turns (300 turns)', '', 'alone (4242).',
                                                         'Harness.cpp sets them (lines 243-244); CvUnit.cpp:824 then']))
    want = sorted([('CvPlayerAI.cpp', 11432, 11432), ('CvPlayerAI.cpp', 11440, 11440), ('CvPlayerAI.cpp', 11885, 11887),
                   ('CvPlayerAI.cpp', 11445, 11445), ('CvCity.cpp', 2258, 2258), ('CvCity.cpp', 300, 300),
                   ('Harness.cpp', 243, 244), ('CvUnit.cpp', 824, 824)])
    # "(300 turns)" is no bare number; "(4242)" after a blank line has no file
    want.remove(('CvCity.cpp', 300, 300))
    if got != want: errs.append(f'citations read wrongly: {got} instead of {want}')
    return errs
