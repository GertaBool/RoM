#!/usr/bin/env python3
"""Step 1 of the rule map (DESIGN.md section 12): every field of every record type, the DLL member it fills and every
function that reads that member.

usage: fields.py <records.json> <CvGameCoreDLL source dir> <codemap dir> <out dir> [<base Python dir>:<base Python dir>...]

records.json: rulemap/tool/records.py's output (the mod's XML over the base-game layer the game loads).

Each record carries every field its schema declares (research/ai-warfare/tools/xmlread.py).
Members: parsed from the info classes' read functions (CvInfos.cpp and the other Cv*Info*.cpp: `bool CvXInfo::read(`,
readPass2, readPass3). Within a read function, an XML tag is a string literal given to pXML->GetChildXmlValByName,
SetVariableListTagPair, SetToChildByTagName and the like; the member it fills is the m_ member in the same call
(`&m_iCombat, "iCombat"`), or else the first m_ member written after it in the function (`GetChildXmlValByName(szTextVal,
"PrereqTech"); m_iPrereqAndTech = pXML->FindInInfoClass(szTextVal);`, or the arrays filled inside a
SetToChildByTagName block). A field of a record type is looked up in its class's read functions, then in its base
classes' (codemap map/bases.tsv). Record type X is class CvX.
A tag passed to a setter fills the members that setter writes (codemap map/state.tsv; the setter may belong to a base
class): 'setter'. A tag whose next statement writes no member and calls no such setter is kept as 'other'.
Readers: codemap map/state.tsv, the rows reading that member of that class (directly or through an accessor), the read
functions themselves left out. Game readers are the readers outside CvGameTextMgr, CvDLLWidgetData (help text) and the Python
interface wrappers (Cy*): a member read only by them is shown to the player or to Python but applied by no DLL code.

A tag read again into another member is kept with all its members (PrereqBuildingClasses fills the classes, their
override tech and override era). A loader helper with a tag of its own (CvXMLLoadUtility::SetFeatureStruct reads
FeatureStructs) fills every member a read function passes to it ('helper').
A tag kept as text for the third pass (m_aszExtraXMLforPass3) fills the member readPass3() assigns from it.

Classes (DESIGN.md section 6): excluded (art, sound, interface and text record types; text, art, sound, hotkey and
load-order fields), not read by the DLL (no read function names the tag), not a member (the tag fills a setter or a
global), unread (no function reads its member), AI only (every game reader is AI code: CvXAI classes or AI_ functions), python (applied by no DLL game code, read by the mod's Python outside the
screens; codemap map/py_to_cpp.tsv, screens told apart by module name), display only (read only by help text, the
Python wrappers or Python screens), identity (Type, DefineName, Tag: the node itself), define (a GlobalDefines value),
unset
(applied by game code, no record sets a value), edge (applied by game code; its values name records), attribute
(applied by game code; plain values).

Writes <out>/fields.tsv: record type, field, records with a value set, member, how the member was found (call: in the
same call; next: the next member written; block: written in the tag's block; group: the members the block's inner
tags fill; pass3; helper; other), readers, game readers, the first game readers, class,
reason, Python readers, the first Python readers; <out>/defines.tsv: every define, its value, where code names it, the
CvGlobals member caching it and that member's readers;
and <out>/../completeness.tsv: every field that is neither edge, attribute nor excluded, with its reason.
"""
import collections, csv, json, os, re, sys

csv.field_size_limit(10 ** 9)
REC, SRC, CMAP, OUT = sys.argv[1:5]

R = json.load(open(REC))

# ---------------------------------------------------------------- the read functions
def strip_comments(s):
    s = re.sub(r'/\*.*?\*/', lambda m: '\n' * m.group(0).count('\n'), s, flags=re.S)
    return re.sub(r'//[^\n]*', '', s)


def functions(text):
    """{(class, method): body} for the read functions of the file."""
    out = {}
    for m in re.finditer(r'\bbool\s+(Cv\w+)::(read|readPass2|readPass3)\s*\(\s*CvXMLLoadUtility\s*\*\s*\w+\s*\)\s*\{', text):
        i, depth = m.end(), 1
        while depth and i < len(text):
            if text[i] == '{': depth += 1
            elif text[i] == '}': depth -= 1
            i += 1
        out[(m.group(1), m.group(2))] = (text[m.end():i - 1], text[:m.end()].count('\n') + 1)
    return out


READS = {}
for f in sorted(os.listdir(SRC)):
    if f.endswith('.cpp') and f.startswith('Cv'):
        for k, (body, line) in functions(strip_comments(open(os.path.join(SRC, f), encoding='latin-1').read())).items():
            READS.setdefault(k[0], []).append((k[1], f, body, line))

# members each method of an info class writes directly (codemap map/state.tsv): a read function that fills a member
# through its own method (allocateGameTurnInfos) fills what that method writes
METHOD_WRITES = collections.defaultdict(set)
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'state.tsv')), delimiter='\t'):
    if row['access'] == 'write' and row['how'] == 'direct':
        mt = re.match(r'(Cv\w+)::(\w+)\(', row['name'])
        if mt and mt.group(2) not in ('read', 'readPass2', 'readPass3', 'copyNonDefaults', 'reset', 'uninit') \
                and not mt.group(2).startswith('~') and mt.group(1) == row['class']:
            METHOD_WRITES[(mt.group(1), mt.group(2))].add(row['member'])

TAG = re.compile(r'p[Xx][Mm][Ll]->(\w+)\s*\(([^;]*?)"(\w+)"|SetToChildByTagName\s*\([^;]*?"(\w+)"')
MEMBER_IN = re.compile(r'&?\s*(m_\w+)')
WRITE_AFTER = re.compile(r'\b(m_\w+)\s*(?:\[[^\]]*\])*\s*=(?!=)|&\s*(m_\w+)|\b(m_\w+)\s*\.\s*(?:push_back|insert|assign)\b')


class _Shift:
    """A match moved by an offset (for a search started part-way into a string)."""
    def __init__(self, m, off): self.m, self.off = m, off
    def start(self): return self.m.start() + self.off
    def group(self, *a): return self.m.group(*a)


def block_end(body, i):
    """The end of the block a container tag opens: the brace after `if (...SetToChildByTagName(...))`, to its match."""
    j = body.find('{', i)
    if j < 0 or body[i:j].count(';'): return i
    depth, k = 1, j + 1
    while depth and k < len(body):
        if body[k] == '{': depth += 1
        elif body[k] == '}': depth -= 1
        k += 1
    return k


def evidence(body, m, rest, w):
    """(file, tag line, member line, verdict) for a 'next' match. Verdicts: same variable (the member's statement uses
    the variable the tag's value was read into), inside block (a container tag's block holds the write), derived
    variable (a write of the member before the next tag uses a name set from that variable), unchecked."""
    f, line0 = CUR[1], CUR[2]
    at = m.end() + w.start()
    tl, ml = line0 + body[:m.start()].count('\n'), line0 + body[:at].count('\n')
    stmt = body[at:body.find(';', at) + 1]
    var = re.findall(r'&?\s*(\w+)\s*,\s*$', m.group(2) or '')
    if var and var[0] not in ('pXML', 'pXml') and re.search(r'\b' + re.escape(var[0]) + r'\b', stmt):
        return f, tl, ml, 'same variable'
    if m.group(4) and at < block_end(body, m.end()):
        return f, tl, ml, 'inside block'
    if var:
        # one derivation further: names set in a statement that uses the variable (tokens from szTextVal.getTokens,
        # iType = FindInInfoClass(tokens[i])), and every write of the member up to the next tag
        nxt = TAG.search(body, m.end())
        span = body[m.end():nxt.start() if nxt else len(body)]
        names = {var[0]}
        for st in re.split(r'[;{}]', span):
            if any(re.search(r'\b' + re.escape(n) + r'\b', st) for n in names):
                names |= set(re.findall(r'\b([A-Za-z_]\w*)\s*(?:\[[^\]]*\])?\s*=(?!=)', st))
                names |= set(re.findall(r',\s*(\w+)\s*\)', st)) if '.getTokens' in st else set()
        member = w.group(1) or w.group(2) or w.group(3)
        for st in re.split(r';', span):
            if re.search(r'\b' + re.escape(member) + r'\b', st) and any(re.search(r'\b' + re.escape(n) + r'\b', st) for n in names - {member}):
                return f, tl, ml, 'derived variable'
    return f, tl, ml, 'unchecked'


def tag_members(body):
    """{tag: (member, how)} for one read function."""
    out = {}
    for m in TAG.finditer(body):
        tag = m.group(3) or m.group(4)
        args = m.group(2) or ''
        mm = MEMBER_IN.search(args)
        if tag in out:
            # the same tag read again into another member (PrereqBuildingClasses -> the classes, override tech, override era)
            if mm: ALSO[(CUR[0], tag)].add(mm.group(1))
            continue
        if mm:
            out[tag] = (mm.group(1), 'call'); continue
        rest = body[m.end():m.end() + 1500]
        if m.group(4):
            # a container (if (SetToChildByTagName(.., "Tag")) { ... }): the members its block writes, less those an inner
            # tag fills by name; when the block writes none of its own, the container groups its inner tags' members
            # (Rands: iRandApp1..4)
            end = block_end(body, m.end())
            if end > m.end():
                blk = body[m.end():end]
                INNER[CUR[0]].update(t2.group(3) or t2.group(4) for t2 in TAG.finditer(blk))
                inner = [x.group(1) for t2 in TAG.finditer(blk) for x in [MEMBER_IN.search(t2.group(2) or '')] if x]
                own = []
                for x in WRITE_AFTER.finditer(blk):
                    mem = x.group(1) or x.group(2) or x.group(3)
                    if mem not in inner and mem not in own: own.append(mem)
                for x in re.finditer(r'(?<![.>:\w])(\w+)\s*\(', blk):
                    for mem in sorted(METHOD_WRITES.get((CUR[0], x.group(1)), ())):
                        if mem not in inner and mem not in own: own.append(mem)
                mems, how = (own, 'block') if own else (list(dict.fromkeys(inner)), 'group')
                if mems:
                    out[tag] = (mems[0], how)
                    ALSO[(CUR[0], tag)].update(mems[1:])
                    f, line0 = CUR[1], CUR[2]
                    EVID[(CUR[0], tag)] = (f, line0 + body[:m.start()].count('\n'), line0 + body[:end].count('\n'),
                                           'inside block' if how == 'block' else 'inner tags of the block')
                    continue
        # the call's own statement may carry the member after the tag ("Tag", &m_x) or the next statement writes it
        stmt_end = rest.find(';')
        mm = MEMBER_IN.search(rest[:stmt_end]) if stmt_end >= 0 else None
        if mm:
            out[tag] = (mm.group(1), 'call'); continue
        w = WRITE_AFTER.search(rest)
        # a global inside the tag's own call is a size (SetVariableListTagPair(&pszTemp, "Tag", ..., GC.getNumTerrainInfos())),
        # not a target
        # a read of a global (GC.getNumUnitClassInfos()) is a size or a loop bound, never what a tag fills; a setter is
        o = re.search(r'\bset\w+\s*\(', rest[max(stmt_end, 0):])
        if o: o = _Shift(o, max(stmt_end, 0))
        nxt = TAG.search(rest)
        # what the tag fills: the first of a member write, a setter call or a global after it; a plain tag stops at the
        # next tag (it filled nothing of its own); a container tag (SetToChildByTagName) opens a block whose inner tags
        # come before what it fills
        cands = [x for x in (w, o) if x is not None and (m.group(4) or nxt is None or x.start() < nxt.start())]
        if not cands:
            out[tag] = ('', 'other'); continue
        # inside a container block a global is a size (InitList(&m_piPrereqOrTechs, GC.getNUM_OR_TECH_PREREQS(), -1)):
        # the member written in the block is what the tag fills
        first = w if (m.group(4) and w is not None) else min(cands, key=lambda x: x.start())
        if first is w:
            out[tag] = (w.group(1) or w.group(2) or w.group(3), 'next')
            EVID[(CUR[0], tag)] = evidence(body, m, rest, w)
        else:
            out[tag] = (first.group(0).rstrip('( '), 'other')
            f, line0 = CUR[1], CUR[2]
            at = m.end() + first.start()
            stmt = body[at:body.find(';', at) + 1]
            var = re.findall(r'&?\s*(\w+)\s*,\s*$', m.group(2) or '')
            ok = var and re.search(r'\b' + re.escape(var[0]) + r'\b', stmt)
            EVID[(CUR[0], tag)] = (f, line0 + body[:m.start()].count('\n'), line0 + body[:at].count('\n'),
                                   "setter given the tag's variable" if ok else 'unchecked')
    return out


# loader helpers that read a tag of their own (CvXMLLoadUtility::SetFeatureStruct reads "FeatureStructs"): a read
# function's call to one fills the members it passes
HELPER = {}
for f in sorted(os.listdir(SRC)):
    if f.startswith('CvXMLLoadUtility') and f.endswith('.cpp'):
        t = strip_comments(open(os.path.join(SRC, f), encoding='latin-1').read())
        for m in re.finditer(r'\n\w[\w\s\*]*?\bCvXMLLoadUtility::(\w+)\s*\(([^)]*)\)\s*\{', t):
            if 'szRootTagName' in m.group(2) or 'TagName' in m.group(2): continue
            body = t[m.end():m.end() + 4000]
            body = body[:body.find('\n}')] if '\n}' in body else body
            first = re.search(r'SetToChildByTagName\s*\(\s*m_pFXml\s*,\s*"(\w+)"', body)
            # the helper's own tag is the one it opens before any loop; a tag opened inside a loop is an inner one
            loop = re.search(r'\b(for|while)\s*\(', body)
            if first and (loop is None or first.start() < loop.start()): HELPER[m.group(1)] = first.group(1)

ALSO = collections.defaultdict(set)
SETTER_OWNER = {}
INNER = collections.defaultdict(set)
EVID = {}
CUR = ['', '', 0]
TAGS = {cls: {} for cls in READS}
for cls, fs in READS.items():
    for meth, f, body, line in fs:
        CUR[:] = [cls, f, line]
        for t, v in tag_members(body).items():
            if t in TAGS[cls]:
                if v[0].startswith('m_') and v[0] != TAGS[cls][t][0]: ALSO[(cls, t)].add(v[0])
            else: TAGS[cls][t] = v
        for m in re.finditer(r'p[Xx][Mm][Ll]->(\w+)\s*\(([^;"]*)\)\s*;', body):
            if m.group(1) in HELPER:
                mems = re.findall(r'&\s*(m_\w+)', m.group(2))
                if mems:
                    TAGS[cls].setdefault(HELPER[m.group(1)], (mems[0], 'helper'))
                    ALSO[(cls, HELPER[m.group(1)])].update(mems[1:])
for k in list(ALSO):
    ALSO[k].discard(TAGS[k[0]].get(k[1], ('',))[0])

# a tag passed to a setter (setArtDefineTag(szTextVal)) fills what that setter writes: the setter of the class or a base
BASES0 = collections.defaultdict(list)
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'bases.tsv')), delimiter='\t'):
    BASES0[row['class']].append(row['base'])


def setter_members(cls, name, seen=()):
    if METHOD_WRITES.get((cls, name)): return cls, sorted(METHOD_WRITES[(cls, name)])
    for b in BASES0.get(cls, []):
        if b not in seen:
            r = setter_members(b, name, seen + (cls,))
            if r: return r
    return None


for cls, tags in TAGS.items():
    for t, (mem, how) in list(tags.items()):
        if how == 'other' and re.match(r'set\w+$', mem or ''):
            r = setter_members(cls, mem)
            if r:
                owner, mems = r
                tags[t] = (mems[0], 'setter')
                ALSO[(cls, t)].update(mems[1:])
                SETTER_OWNER[(cls, t)] = (owner, mem)

# a tag kept as text until the third pass (m_aszExtraXMLforPass3) fills the member readPass3() assigns from it
PASS3 = {}
for f in sorted(os.listdir(SRC)):
    if f.endswith('.cpp') and f.startswith('Cv'):
        t = strip_comments(open(os.path.join(SRC, f), encoding='latin-1').read())
        for m in re.finditer(r'\bbool\s+(Cv\w+)::readPass3\s*\(\s*\)\s*\{', t):
            a = re.search(r'\b(m_\w+)\s*=\s*GC\.getInfoTypeForString\s*\(\s*m_aszExtraXMLforPass3', t[m.end():m.end() + 3000])
            if a: PASS3[m.group(1)] = a.group(1)
for cls, tags in TAGS.items():
    for t, (mem, how) in list(tags.items()):
        if mem == 'm_aszExtraXMLforPass3' and cls in PASS3: tags[t] = (PASS3[cls], 'pass3')

BASES = collections.defaultdict(list)
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'bases.tsv')), delimiter='\t'):
    BASES[row['class']].append(row['base'])


# the class a record type is stored in: CvGlobals' vectors (std::vector<CvInfoBase*> m_paUnitCombatInfo), else CvX
GLOBAL = {}
for m in re.finditer(r'std::vector<(Cv\w+)\*>\s+m_pa(\w+?)s?;', strip_comments(open(os.path.join(SRC, 'CvGlobals.h'), encoding='latin-1').read())):
    GLOBAL[m.group(2)] = m.group(1)


def lookup(cls, tag, seen=()):
    if tag in TAGS.get(cls, {}): return cls, TAGS[cls][tag]
    for b in BASES.get(cls, []):
        if b in seen: continue
        r = lookup(b, tag, seen + (cls,))
        if r: return r
    return None


# ---------------------------------------------------------------- readers of each member
READERS = collections.defaultdict(set)
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'state.tsv')), delimiter='\t'):
    if row['access'] != 'read': continue
    name = row['name']
    if re.search(r'::(read|readPass2|readPass3|copyNonDefaults|write|copyNonDefaultsReadPass2|reset|uninit)\(|::~|::(Cv\w+)\(.*$', name) and not re.search(r'::(get|is|can|do|AI_|calculate|update|set|change|process)', name): continue
    READERS[(row['class'], row['member'])].add(name)


def game(names):
    return sorted(n for n in names if not n.startswith('CvGameTextMgr::') and not re.match(r'Cy\w+::', n)
                  and not re.search(r'::(get|is)\w*\(', n.split('(')[0] + '(') or n.startswith(('CvUnit::', 'CvCity', 'CvPlayer', 'CvPlot', 'CvTeam', 'CvGame::', 'CvSelectionGroup')))


def accessor(n):
    """A getter of an info class: `CvUnitInfo::getCombat() const` and the like."""
    return re.match(r'Cv\w*Info\w*::(get|is)\w*\(', n) is not None


# ---------------------------------------------------------------- Python readers of each accessor (codemap py_to_cpp)
FNAME = {}
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'functions.tsv')), delimiter='\t'):
    FNAME[row['id']] = f"{row['scope']}::{row['name']}"
PYREAD = collections.defaultdict(set)
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'py_to_cpp.tsv')), delimiter='\t'):
    for i in (row['functions'] or '').split(','):
        if i in FNAME: PYREAD[FNAME[i]].add(f"{row['module']}:{row['caller']}")
# a Python module whose name says it draws a screen, help or options (the split is by name only)
SCREEN_PY = re.compile(r'Pedia|Screen|Interface|Advisor|Help|Text|BUG|Bug|Option|Popup|Dawn|Font|Tooltip|Hover|Score|Widget|'
                       r'Dialog|Info(?:Screen|Panel)|Sevopedia|Credits|Tutorial|Debug|WorldBuilder|Map(?:Finder|Script)?Utils', re.I)


def python_readers(rd):
    out = set()
    for n in rd:
        if accessor(n): out |= PYREAD.get(n.split('(')[0], set())
    return sorted(out)


# ---------------------------------------------------------------- classification
NAMES = set()
for kind, X in R.items():
    for r in (X.values() if isinstance(X, dict) else X):
        if isinstance(r, dict):
            for k in ('Type', 'DefineName', 'Tag'):
                if r.get(k): NAMES.add(r[k])
EXCLUDED_TYPES = {k: 'art, sound, interface or text: no rule' for k in R
                  if re.search(r'Art|Movie|Interface|Color|MainMenu|Concept|Diplomacy|Effect|Hint|Advisor|Cursor|Camera|Thrones|'
                               r'Attachable|Landscape|Water|Sound|Script|Detail|Rough|Forest|Credits|WorldPicker|SpaceShip', k)}
TEXT_FIELD = re.compile(r'^(Description|ShortDescription|Adjective|Civilopedia|Help|Strategy|Pedia|Button|Buttons|ArtDefineTag|'
                        r'MovieDefineTag|Sound|SoundMP|MovieFile|MovieSound|ConstructSound|GrowthSound|CreateSound|TechButton|'
                        r'GenericTechButton|HotKey|bAltDown|bShiftDown|bCtrlDown|iHotKeyPriority|iOrderPriority|bGraphicalOnly|'
                        r'AndDependencyTypes|OrDependencyTypes|bTypeDependency|TextKey|.*Text.*|.*Quote.*|.*Image.*|.*Icon.*|.*Movie.*|.*Sound.*|.*Button.*)$')


def names_record(v):
    if isinstance(v, str): return v in NAMES
    if isinstance(v, list): return any(names_record(x) for x in v)
    if isinstance(v, dict): return any(names_record(k) or names_record(x) for k, x in v.items())
    return False


AI_FN = re.compile(r'::AI_|^Cv\w+AI::')


def classify(kind, fld, how, readers, game_readers, values, py=(), gm=()):
    if kind in EXCLUDED_TYPES: return 'excluded', EXCLUDED_TYPES[kind]
    if fld in ('Type', 'DefineName', 'Tag'): return 'identity', 'the record\'s name: the node itself'
    if kind == 'Define': return 'define', 'read by name (GC.getDefineINT/FLOAT/STRING); each define is a node, its readers in map/defines.tsv'
    if TEXT_FIELD.match(fld): return 'excluded', 'text, art, sound, hotkey or load-order field'
    if how == 'not found': return 'not read by the DLL', 'no read function names the tag'
    if how == 'other': return 'not a member', 'the tag fills a setter or a global'
    if readers == 0: return 'unread', 'its member is read by no function'
    if game_readers == 0:
        rules = [x for x in py if not SCREEN_PY.search(x.split(':')[0])]
        if rules: return 'python', 'applied by no DLL game code; read by the mod\'s Python: ' + ' | '.join(rules[:3])
        if py: return 'display only', 'read only by help text and Python screens: ' + ' | '.join(py[:3])
        return 'display only', 'read only by help text or the Python wrappers'
    if gm and all(AI_FN.search(n) for n in gm) and not [x for x in py if not SCREEN_PY.search(x.split(':')[0])]:
        return 'AI only', 'read only by AI code (the rules never apply it): ' + ' | '.join(gm[:3])
    if not values: return 'unset', 'applied by game code, but no record sets a value: edge or attribute not shown by the values'
    if any(names_record(v) for v in values): return 'edge', 'its values name records'
    return 'attribute', 'plain values'


def ev(owner, fld):
    e = EVID.get((owner, fld))
    return f'{e[0]}:{e[1]} -> {e[2]} {e[3]}' if e else ''


# ---------------------------------------------------------------- the table
os.makedirs(OUT, exist_ok=True)
rows = []
for kind in sorted(R):
    recs = list(R[kind].values()) if isinstance(R[kind], dict) else R[kind]
    fields = collections.OrderedDict()
    vals = collections.defaultdict(list)
    for r in recs:
        if not isinstance(r, dict): continue
        for k, v in r.items():
            if k.startswith('_'): continue
            fields.setdefault(k, 0)
            if v not in (None, '', [], 'NONE', 0, False, '0'): fields[k] += 1; vals[k].append(v)
    cls = 'Cv' + kind if 'Cv' + kind in READS else GLOBAL.get(kind, 'Cv' + kind)
    for fld, nset in fields.items():
        hit = lookup(cls, fld)
        if hit is None:
            rows.append([kind, fld, nset, '', 'not found', 0, 0, '', *classify(kind, fld, 'not found', 0, 0, vals[fld]), 0, '', '']); continue
        owner, (member, how) = hit
        if how == 'other':
            rows.append([kind, fld, nset, f"{owner}: {member or '?'}", 'other', '', '', '', *classify(kind, fld, 'other', 0, 0, vals[fld]), '', '', '']); continue
        mcls = SETTER_OWNER.get((owner, fld), (owner,))[0]  # a setter's members belong to the setter's class
        mems = [member] + sorted(ALSO.get((owner, fld), ()))
        rd = set().union(*(READERS.get((mcls, x), set()) for x in mems))
        gm = sorted(n for n in rd if not accessor(n) and not n.startswith(('CvGameTextMgr::', 'CvDLLWidgetData::', 'CyInfoPythonInterface')) and not re.match(r'Cy\w+::', n))
        py = python_readers(rd)
        rows.append([kind, fld, nset,  ' '.join(f"{mcls}::{x}" for x in mems), how, len(rd), len(gm), ' | '.join(gm[:4]), *classify(kind, fld, how, len(rd), len(gm), vals[fld], py, gm), len(py), ' | '.join(py[:4]), ev(owner, fld)])
# ---------------------------------------------------------------- members: not from XML, dead
# a member of a class that has read functions, filled by no tag: set at load time from other members or during play
FILLED = collections.defaultdict(set)
for cls, tags in TAGS.items():
    for t, (mem, how) in tags.items():
        tc = SETTER_OWNER.get((cls, t), (cls,))[0]
        if mem.startswith('m_'): FILLED[tc].add(mem)
        FILLED[tc].update(ALSO.get((cls, t), ()))
for cls in PASS3: FILLED[cls].add(PASS3[cls])
# who writes each member (codemap map/state.tsv), constructors, destructors, copies and resets left out
WRITERS = collections.defaultdict(list)
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'state.tsv')), delimiter='\t'):
    if row['access'] != 'write': continue
    n = row['name']
    if re.search(r"::~|scalar deleting|::(copyNonDefaults|copyNonDefaultsReadPass2|reset|uninit)\(", n): continue
    mt = re.match(r'(Cv\w+)::(Cv\w+)\(', n)
    if mt and mt.group(1) == mt.group(2): continue
    WRITERS[(row['class'], row['member'])].append((n, row['line']))


def not_from_xml(cls, mem):
    """The kind of a member filled by no tag, from its writers."""
    ws = WRITERS.get((cls, mem), [])
    if ws and all(re.search(r'::read\(FDataStreamBase', n) for n, _ in ws):
        return 'written only from the cache stream', 'read(FDataStreamBase*): the XML never sets it'
    rd = [(n, l) for n, l in ws if re.search(r'::(read|readPass2|readPass3)\(CvXMLLoadUtility', n)]
    if rd:
        return 'written by the read functions without a tag', ', '.join(f'{n.split("(")[0]} line {l}' for n, l in rd[:2])
    if ws:
        return 'written outside the read functions', ' | '.join(sorted({n.split('(')[0] for n, _ in ws})[:3])
    return 'never written', 'keeps its constructor value'


member_rows = []
for row in csv.DictReader(open(os.path.join(CMAP, 'map', 'members.tsv')), delimiter='\t'):
    cls, mem = row['class'], row['member']
    if cls not in READS or cls in ('CvXMLLoadUtility',): continue
    if any(cls == c for c in GLOBAL.values()) or cls.endswith(('Info', 'InfoBase')) or 'Info' in cls:
        rd = READERS.get((cls, mem), set())
        gm = [n for n in game(rd) if not accessor(n)]
        excluded_cls = any(re.search(r'Art|Water|Interface|Color|Sound|Movie|Effect|Landscape|Camera|Cursor|Thrones|Attachable|Detail', cls) for _ in [0])
        if excluded_cls: continue
        if mem not in FILLED[cls] and mem not in ('m_aszExtraXMLforPass3', 'm_szType', 'm_szTextKey'):
            kind, where = not_from_xml(cls, mem)
            member_rows.append(['not from XML: ' + kind, cls, mem, len(rd), len(gm), ' | '.join(gm[:3]), where])
        elif not rd:
            member_rows.append(['dead', cls, mem, 0, 0, '', ''])

# DLL tags of a record type's classes that no field of its records carries (the schema xmlread.py reads lacks them):
# the member keeps its default; inner tags of a container are fields of the container, not of the record
for kind in sorted(R):
    cls = 'Cv' + kind if 'Cv' + kind in READS else GLOBAL.get(kind, 'Cv' + kind)
    if kind in EXCLUDED_TYPES or cls not in TAGS: continue
    flds = set()
    for r in (R[kind].values() if isinstance(R[kind], dict) else R[kind]):
        if isinstance(r, dict): flds |= set(r)
    for t, (mem, how) in sorted(TAGS[cls].items()):
        if t in flds or t in INNER[cls] or not mem.startswith('m_') or TEXT_FIELD.match(t): continue
        rd = READERS.get((cls, mem), set())
        gm = [n for n in game(rd) if not accessor(n)]
        member_rows.append(['tag not in the records', kind, f'{t} -> {mem}', len(rd), len(gm), ' | '.join(gm[:3]), ''])

# ---------------------------------------------------------------- defines: where each is read
src_files = [os.path.join(SRC, f) for f in sorted(os.listdir(SRC)) if f.endswith('.cpp')]
PY = os.path.join(SRC, '..', 'Python')
for dp, dn, fn in os.walk(PY):
    src_files += [os.path.join(dp, f) for f in sorted(fn) if f.endswith('.py')]
# the base game's Python, which the game loads for every module the mod does not ship (BUG binds the base CvGameUtils;
# the base screens): optional 5th argument, the directories in load order separated by ':' (the harness's
# HARNESS_BASE_PYTHON). Modules are found by file name, so a base file is scanned only when neither the mod nor an
# earlier base directory has a file of that name.
BASE_PY = [d for d in (sys.argv[5].split(':') if len(sys.argv) > 5 else []) if d]
_have = {f for p in src_files if p.endswith('.py') for f in [os.path.basename(p)]}
BASE_FILES = set()
for bd in BASE_PY:
    found = []
    for dp, dn, fn in os.walk(bd):
        found += [os.path.join(dp, f) for f in sorted(fn) if f.endswith('.py') and f not in _have]
    _have |= {os.path.basename(f) for f in found}
    BASE_FILES |= {(f, bd) for f in found}
    src_files += found
_base_of = dict(BASE_FILES)
USES = collections.defaultdict(list)
STRINGS = collections.defaultdict(list)   # a define's name as any other string literal: a BUG option's fallback key
                                          # (getBugOptionBOOL(id, default, "NAME")), a getDefineINT(b ? "A" : "B"), a
                                          # Python setDefineINT("NAME") or a constant holding it, the loader's
                                          # SetGlobalDefine("NAME"); comments are not counted
DEFNAMES = {d['DefineName'] for d in (R['Define'].values() if isinstance(R.get('Define'), dict) else R.get('Define', []))
            if isinstance(d, dict) and d.get('DefineName')}
CACHED = {}
for path in src_files:
    for i, line in enumerate(open(path, encoding='latin-1'), 1):
        here = (f"base {os.path.basename(_base_of[path])}/{os.path.relpath(path, _base_of[path])}:{i}" if path in _base_of
                else f"{os.path.relpath(path, os.path.join(SRC, '..'))}:{i}")
        lit = set()
        for m in re.finditer(r'getDefine(?:INT|FLOAT|STRING)\s*\(\s*["\'](\w+)["\']', line):
            USES[m.group(1)].append(here); lit.add(m.group(1))
            c = re.search(r'\b(m_\w+)\s*=\s*getDefine', line)
            if c and path.endswith('CvGlobals.cpp'): CACHED[m.group(1)] = c.group(1)
        code = line.split('#', 1)[0] if path.endswith('.py') else re.sub(r'//.*', '', line)
        for m in re.finditer(r'["\'](\w+)["\']', code):
            if m.group(1) in DEFNAMES and m.group(1) not in lit: STRINGS[m.group(1)].append(here)
with open(os.path.join(OUT, 'defines.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['define', 'value', 'named_at', 'cached_member', 'cached_member_readers', 'first_readers', 'named_as_string'])
    for d in (R['Define'].values() if isinstance(R.get('Define'), dict) else R.get('Define', [])):
        if not isinstance(d, dict) or not d.get('DefineName'): continue
        n = d['DefineName']
        val = next((d[k] for k in ('iDefineIntVal', 'fDefineFloatVal', 'DefineTextVal', 'bDefineBoolVal') if d.get(k) not in (None, '')), '')
        cm = CACHED.get(n, '')
        rd = sorted(READERS.get(('CvGlobals', cm), set())) if cm else []
        st = STRINGS.get(n, [])
        w.writerow([n, val, ' '.join(USES.get(n, [])[:6]) + (' ...' if len(USES.get(n, [])) > 6 else ''), cm, len(rd), ' | '.join(rd[:3]),
                    ' '.join(st[:4]) + (' ...' if len(st) > 4 else '')])
        if not USES.get(n) and not st: member_rows.append(['define named nowhere', 'Define', n, 0, 0, '', ''])
        elif not USES.get(n): member_rows.append(['define named only as a string', 'Define', n, 0, 0, '', ' '.join(st[:2])])

with open(os.path.join(OUT, 'fields.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['record_type', 'field', 'records_set', 'member', 'found', 'readers', 'game_readers', 'first_game_readers', 'class', 'reason', 'python_readers', 'first_python_readers', 'match_evidence'])
    w.writerows(rows)
# completeness: every field that is not an edge or an attribute, with why; a field with values set that no game code applies first
with open(os.path.join(OUT, '..', 'completeness.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['class', 'record_type', 'field', 'records_set', 'member', 'reason'])
    for r in sorted((r for r in rows if r[8] not in ('edge', 'attribute', 'excluded', 'define', 'identity', 'AI only')), key=lambda r: (r[8], -int(r[2] or 0), r[0], r[1])):
        w.writerow([r[8], r[0], r[1], r[2], r[3], r[9]])
    reason = {'not from XML: written by the read functions without a tag': 'filled by no XML tag; the read functions set it from other values',
              'not from XML: written outside the read functions': 'filled by no XML tag; set by other code',
              'not from XML: never written': 'filled by no XML tag and written by nothing: keeps its constructor value',
              'not from XML: written only from the cache stream': 'filled by no XML tag; only the cache loader writes it',
              'tag not in the records': 'the DLL reads this tag but no record carries it (the schema lacks it): the member keeps its default',
              'dead': 'a member filled from XML that no function reads',
              'define named nowhere': 'a define no DLL or Python code names, in a getDefineINT/FLOAT/STRING call or any other string literal: only the game\'s own executable (closed source) can read it, or nothing does',
              'define named only as a string': 'a define named in no getDefineINT/FLOAT/STRING call with a literal name, but as a string literal elsewhere: a BUG option\'s fallback key, a getDefineINT(b ? "A" : "B"), a Python setDefineINT or constant, the loader\'s SetGlobalDefine'}
    for r in sorted(member_rows, key=lambda r: (r[0], r[1], r[2])):
        w.writerow([r[0], r[1], '', '', r[2] if r[1] == 'Define' or ' -> ' in r[2] else f"{r[1]}::{r[2]}",
                    reason[r[0]] + (f" ({r[6]})" if r[6] else '') + (f"; readers {r[3]}, game readers {r[4]}: {r[5]}" if r[3] else '')])
# every field has a class: the map does not claim completeness while one has none (DESIGN.md section 6)
bad = [r for r in rows if not r[8]]
if bad: sys.exit('unclassified fields: ' + ', '.join(f'{r[0]}.{r[1]}' for r in bad))
c = collections.Counter(r[4] for r in rows)
k = collections.Counter(r[8] for r in rows)
print('classes: ' + ', '.join(f'{n} {v}' for n, v in k.most_common()))
print('helpers: ' + ', '.join(f'{k} reads {v}' for k, v in sorted(HELPER.items())))
print('members: ' + ', '.join(f'{n} {v}' for n, v in collections.Counter(r[0] for r in member_rows).most_common()))
print(f"{len(rows)} fields of {len(R)} record types; member found: " + ', '.join(f'{k} {v}' for k, v in c.most_common()))
ap = [r for r in rows if r[8] in ('edge', 'attribute', 'unset', 'python', 'AI only')]
print('applied fields by match evidence: ' + ', '.join(f'{k or "in the same call"} {v}' for k, v in collections.Counter(
    ' '.join(r[12].split()[3:]) if r[12] else ('' if r[4] in ('call', 'helper', 'pass3') else 'none: ' + r[4]) for r in ap).most_common()))
