#!/usr/bin/env python3
"""Stage B of the rule map (DESIGN.md section 12): for each question a decision asks of the rules, the record fields,
defines and Python functions the game's own code for that question reads.

usage: questions.py <questions.tsv> <map dir> <codemap dir> <DLL source dir>

A question names the DLL functions that compute its answer (questions.tsv, column functions: Scope::name, every
definition with that name; Scope::name:A-B, only the calls and direct reads on lines A to B of its file, for a rule that
is a few statements inside a larger function). From there, by the code map alone:
- closure: the functions they call, directly or further down, following virtual calls into their overrides
  (codemap query.py), but not into functions that change the game's state (a name starting set, change, do, update,
  init, kill, process, add, remove, ... followed by a capital; those are followed only when declared const), nor into
  text, interface, Python-event, logging or save code. The question's answer is computed inside this closure; the
  effects an action sets off afterwards are not part of it. AI functions (AI_...) are followed only for questions whose
  column follow says ai.
- read: every info member a closure function reads (codemap map/state.tsv, through accessors too), mapped to its XML
  field (map/fields.tsv); the field's class there says whether it is applied.
- fed: every member of the game's state (CvUnit, CvCity, CvPlot, CvPlayer, CvTeam, ...) a closure function reads is
  traced to the statements that write it (state.tsv writes: the member assigned, or its setter called; not the save
  game's read and write). In the value each such statement writes (the right-hand side, or the setter's arguments), an info getter called on an object whose type the statement or the function declares
  (GC.getPromotionInfo(e).getCityAttackPercent(), or a local CvPromotionInfo& k) gives the field that feeds the member
  (PromotionInfo.iCityAttack feeds CvUnit::m_iExtraCityAttackPercent); a getter whose object type cannot be told is
  taken for every info class that has it and marked 'name only', unless a class of the game's state has a method of
  that name too (then it is not taken). A non-info function called in the statement is followed through its own
  closure, one step. A local variable of the writer that the value names (declared there with a scalar or enum type)
  is followed one step: the getters in the statements that assign it count too, marked 'via local <name>'
  (CvCity::updateFeatureHealth sums FeatureInfo getHealthPercent into iNewGoodHealth before writing it). A value
  decided by a loop's control flow (the culture level found by a loop over thresholds) is not traced. A statement that calls a function which writes the member only further down (setHasPromotion for
  a unit's modifiers, called from an event) selects what is applied; it is not taken, as the record it selects carries
  the value and is traced at the setter that writes it. A member no statement feeds from a record is listed as play state: the
  state layer has to supply it (damage, fortify turns, owner). Identifiers, containers and debug flags are left out of
  that list (PLAY_SKIP).
- defines: the GlobalDefines a closure function reads, through a cached GC member (map/defines.tsv) or a literal
  getDefineINT/FLOAT("NAME"), and those named in the value a statement writes to a state member a closure function
  reads (CvPlayer::m_iGreatGeneralsThresholdModifier grows by GREAT_GENERALS_THRESHOLD_INCREASE); a member fed only so
  stays play state, with its defines beside it.
- python: the mod's Python functions a closure function calls (codemap map/cpp_to_py.tsv), each with the switch that
  decides whether the game makes the call: the last USE_..._CALLBACK define named between the start of the calling
  function and the call, with its value (map/defines.tsv; 0 when no record carries it), or 'no switch'.
- family: the role of the entry function the field is reached from first (FAMILY below: requirement, work, combat,
  movement, promotion, free things, replacement and time, unit jobs, production, economy, capture and raids,
  recovery, war weariness, diplomacy, great generals, espionage; AI valuation and effect (processBuilding, processCivics, processTech: they apply a
  record's effects, the consumers read what they write) count only for a field no other reader has). Over all questions a field takes the families of its nearest
  reader (fewest calls from an entry function; a fed field counts one more for the write); a field reached at the same
  depth from entries of two roles has both; the roles of its farther readers are listed beside it.
writes <map dir>/answers.tsv (question, kind read|fed|define|python, record type, field, class, through, function,
family), <map dir>/answer_state.tsv (question, state member, fed from: fields, or 'play'), <map dir>/families.tsv
(every applied field a question uses: its families, the questions, the functions that read it) and QUESTIONS.md next
to questions.tsv.
"""
import collections, csv, os, re, sys

csv.field_size_limit(10 ** 9)
QFILE, MAP, CMAP, SRC = sys.argv[1:5]
sys.path.insert(0, os.path.join(CMAP, 'tool'))
import query as Q   # noqa: E402  (the code map's own loader: functions, calls, virtual calls resolved)

APPLIED = ('edge', 'attribute', 'unset', 'python', 'AI only')
SKIP = re.compile(r'^(CvGameTextMgr|CvDLL|CvEventReporter|CvDllPythonEvents|Cy|CvBugOptions|CvMessage|CvTalkingHead|'
                  r'CvPopup|CvReplay|FDataStream|CvString|CvWString|CvWStringBuffer|CvXMLLoadUtility|CvInitCore)')
MUT = re.compile(r'^(set|change|do|update|init|kill|process|add|remove|create|reset|clear|push|pop|insert|erase|delete|'
                 r'uninit|read|write|join|finish|apply|pick|log|report|cache|move|jump|found|acquire|liberate|raze|'
                 r'disband|convert|spread|trigger|verify|assign|declare|make|give|receive|launch|hurry|conscript|'
                 r'upgrade|promote|pillage|bombard|plunder|scrap|sell|buy|gift|load|unload|group)([A-Z_0-9]|$)')
INFO = lambda c: c.endswith('Info') or c == 'CvInfoBase'


def fname(i): return (Q.F[i]['scope'] + '::' if Q.F[i]['scope'] else '') + Q.F[i]['name']


def follows(i, ai):
    f = Q.F[i]
    if SKIP.match(f['scope']) or f['name'].lower().startswith(('log', 'warlog')): return False
    if f['name'].startswith('AI_') and not ai: return False
    return f['sig'].rstrip().endswith('const') or not MUT.match(f['name'])


CALLS_AT = collections.defaultdict(list)          # caller -> [(line, callee, kind)]
for c in Q.read('calls.tsv'):
    CALLS_AT[int(c['caller'])].append((int(c['line'] or 0), int(c['callee']), c['kind']))
DIRECT_AT = collections.defaultdict(list)         # function -> [(line, class, member)] read directly


def seeds(i, a, b, ai):
    """The functions called on lines a..b of function i (virtual calls with their overrides)."""
    out = set()
    for ln, callee, kind in CALLS_AT[i]:
        if a <= ln <= b:
            for m in [callee] + (sorted(Q.overriders(callee)) if kind == 'virtual' else []):
                if follows(m, ai): out.add(m)
    return out


def closure(entry, ai):
    seen = {i: 0 for i in entry}
    fr = list(entry)
    while fr:
        nf = []
        for a in fr:
            for b in Q.down[a]:
                if b not in seen and follows(b, ai):
                    seen[b] = seen[a] + 1; nf.append(b)
        fr = nf
    return seen


ST = Q.read('state.tsv')
READS = collections.defaultdict(set)              # function -> {(class, member)} read
WRITES = collections.defaultdict(list)            # (class, member) -> state rows writing it
GETTER = collections.defaultdict(set)             # info method name -> {(class, member)} it reads directly
for r in ST:
    i = int(r['function'])
    if r['access'] == 'read':
        if r['how'] == 'direct' and r['line']: DIRECT_AT[i].append((int(r['line']), r['class'], r['member']))
        # an accessor read counts only through a function the closure follows: the code map's accessor rule also
        # passes on what a mutator such as setHasPromotion reads, which is the effect, not the question's answer
        if r['how'] == 'direct' or follows(int(r['via']), True): READS[i].add((r['class'], r['member']))
        if r['how'] == 'direct' and INFO(r['class']) and INFO(Q.F[i]['scope']):
            GETTER[Q.F[i]['name']].add((r['class'], r['member']))
    else:
        WRITES[(r['class'], r['member'])].append(r)

FIELD = collections.defaultdict(list)             # (class, member) -> fields.tsv rows
for r in csv.DictReader(open(os.path.join(MAP, 'fields.tsv')), delimiter='\t'):
    for m in r['member'].split():
        if '::' in m:
            c, mm = m.split('::', 1)
            FIELD[(c, mm)].append(r)
DEF_BY_MEMBER, DEFNAMES = {}, set()
for r in csv.DictReader(open(os.path.join(MAP, 'defines.tsv')), delimiter='\t'):
    if r['cached_member']: DEF_BY_MEMBER[r['cached_member']] = r['define']
    DEFNAMES.add(r['define'])
DEFVAL = {r['define']: r['value'] for r in csv.DictReader(open(os.path.join(MAP, 'defines.tsv')), delimiter='\t')}
PY = collections.defaultdict(list)
_pysrc = {}
for r in Q.read('cpp_to_py.tsv'):
    # the switch that decides whether the game makes the call: the last USE_..._CALLBACK define named between the start
    # of the calling function and the call
    sw = ''
    if r['file'] and r['line']:
        if r['file'] not in _pysrc:
            _pysrc[r['file']] = open(os.path.join(SRC, r['file']), encoding='latin-1').read().split('\n')
        ln, st = int(r['line']), int(Q.F[int(r['caller'])]['line'] or 1)
        # (CvGlobals::getUSE_USE_CANNOT_SPREAD_RELIGION_CALLBACK reads USE_CANNOT_SPREAD_RELIGION_CALLBACK)
        sws = ['USE_' + s for s in re.findall(r'USE_(?:USE_)?(\w+_CALLBACK)', '\n'.join(_pysrc[r['file']][st - 1:ln]))]
        # a define no record carries reads 0: CvGlobals::getDefineINT(name) returns 0 when the name is not loaded
        # (CvGlobals.cpp:3109-3114; USE_CANNOT_CREATE_PROJECT_CALLBACK, which only the DLL names)
        sw = (f'{sws[-1]} = {DEFVAL[sws[-1]]}' if sws[-1] in DEFVAL else f'{sws[-1]} = 0, no record carries it') if sws else 'no switch'
    PY[int(r['caller'])].append(f"{r['python_file'] or r['module']}:{r['python_function']} [{sw}]")
# identifiers, containers and debug flags: state, but not state a rule is about
PLAY_SKIP = re.compile(r'^F|\||::m_[ie]I[Dd]$|::m_aPlayers$|::m_aTeams$|::m_cities$|::m_pMapPlots$|Debug|::m_pUnitInfo$')
NONINFO_METHOD = {f['name'] for f in Q.F.values() if f['scope'] and not INFO(f['scope'])}
BYNAME = collections.defaultdict(list)
for i, f in Q.F.items():
    if f['definition'] == '1': BYNAME[fname(i)].append(i); BYNAME['::' + f['name']].append(i)

_src = {}


def lines(i):
    f = Q.F[i]
    if not f['file'] or not f['line'] or not f['end']: return []
    if f['file'] not in _src:
        _src[f['file']] = open(os.path.join(SRC, f['file']), encoding='latin-1').read().split('\n')
    return _src[f['file']][int(f['line']) - 1:int(f['end'])]


def statements(i, pat):
    """For each match of pat in function i: the value written. pat ends at the setter's '(' (then: its arguments,
    to the matching ')') or at the assignment operator (then: the right-hand side, to the end of the statement)."""
    txt = '\n'.join(lines(i)); out = []
    for m in re.finditer(pat, txt):
        if txt[m.end() - 1] == '(':
            depth, k = 1, m.end()
            while depth and k < len(txt):
                depth += {'(': 1, ')': -1}.get(txt[k], 0); k += 1
            out.append(txt[m.end():k - 1])
        else:
            b = txt.find(';', m.end())
            out.append(txt[m.end():b if b >= 0 else len(txt)])
    return out


def info_type_of(expr, decl):
    """The info class an expression before '.getX(' or '->getX(' stands for, or None."""
    m = re.search(r'get(\w+?)Info\s*\([^()]*(?:\([^()]*\)[^()]*)*\)\s*$', expr)
    if m: return 'Cv' + m.group(1) + 'Info'
    m = re.search(r'(\w+)\s*$', expr)
    if m and m.group(1) in decl: return decl[m.group(1)]
    m = re.search(r'(\w+)\s*\(\s*\)\s*$', expr)   # getUnitInfo() on a unit, getInfo() on a plot's kind
    if m and m.group(1).startswith('get') and m.group(1).endswith('Info'):
        return 'Cv' + m.group(1)[3:]
    return None


def fields_in_statement(fid, s, step):
    """[(record_type, field, class, note)] read in statement s of function fid."""
    decl = {v: c for c, v in re.findall(r'\b(Cv\w+Info)\s*[&*]\s*(\w+)', '\n'.join(lines(fid)))}
    out = []
    for m in re.finditer(r'(\b\w+)\s*\(', s):
        g = m.group(1)
        if g in GETTER:
            pre = s[:m.start()].rstrip()
            cls = info_type_of(pre[:-1] if pre.endswith('.') else pre[:-2] if pre.endswith('->') else '', decl) \
                if pre.endswith(('.', '->')) else None
            if cls is None and (not pre.endswith(('.', '->')) or g in NONINFO_METHOD): continue
            mems = [x for x in GETTER[g] if cls is None or x[0] == cls]
            note = '' if cls and mems else 'name only'
            for x in mems or GETTER[g]:
                for r in FIELD.get(x, ()): out.append((r['record_type'], r['field'], r['class'], note))
        elif step == 0 and g not in ('if', 'for', 'while', 'switch', 'return', 'sizeof'):
            cands = [i for i in BYNAME.get('::' + g, ()) if not INFO(Q.F[i]['scope']) and follows(i, False)]
            if 0 < len(cands) <= 3:
                for i in cands:
                    for j in closure([i], False):
                        for x in READS[j]:
                            if INFO(x[0]):
                                for r in FIELD.get(x, ()): out.append((r['record_type'], r['field'], r['class'], 'via ' + g))
    return out


_feed = {}


def lazy(i):
    """A const function or a getter that fills a member as a cache (CvPlot::area()): not a writer of the game's state."""
    return Q.F[i]['sig'].rstrip().endswith('const') or Q.F[i]['name'].startswith(('get', 'is', 'area'))


def writer_statements(cls, mem):
    """[(function id, value written, function body, scalar locals)] for every statement that writes cls::mem directly or
    through a setter that writes it directly."""
    out = []
    direct = {int(w['function']) for w in WRITES[(cls, mem)] if w['how'] == 'direct'}
    for w in WRITES[(cls, mem)]:
        fid = int(w['function'])
        if SKIP.match(Q.F[fid]['scope']) or Q.F[fid]['name'] in ('read', 'write', 'uninit'): continue
        if lazy(fid): continue
        if w['how'] == 'accessor':
            via = int(w['via'])
            if lazy(via): continue
            pat = r'\b' + re.escape(Q.F[via]['name']) + r'\s*\('
            how = '' if via in direct else 'through ' + Q.F[via]['name']
        else:
            pat = r'\b' + re.escape(mem) + r'\b(?:\s*\[[^\]]*\])*\s*(?:[-+*/|&]?=(?!=)|\+\+|--)'
            how = ''
        if how: continue   # the setter writes the member only further down: it selects, the record it selects
                           # (a promotion) carries the value and is traced on its own
        body = '\n'.join(lines(fid))
        local = set(re.findall(r'\b(?:int|bool|long|float|short|unsigned|[A-Z]\w*Types)\s+(\w+)\s*[=;,)]', body))
        for st in statements(fid, pat): out.append((fid, st, body, local))
    return out


def feeds(cls, mem):
    if (cls, mem) in _feed: return _feed[(cls, mem)]
    out = []
    for fid, s, body, local in writer_statements(cls, mem):
        for x in fields_in_statement(fid, s, 0):
            out.append(x[:3] + (x[3], fname(fid)))
        # one step back through a local variable the value names: its assignments in the same function
        for v in sorted(local & set(re.findall(r'\b([A-Za-z_]\w*)\b', s))):
            for m in re.finditer(r'\b' + v + r'\s*(?:[-+*/|&]?=(?!=))([^;]*);', body):
                for x in fields_in_statement(fid, m.group(1), 1):
                    out.append(x[:3] + (', '.join(n for n in (x[3], 'via local ' + v) if n), fname(fid)))
    _feed[(cls, mem)] = out
    return out


_dfeed = {}


def define_feeds(cls, mem):
    """The defines named in the values written to cls::mem (a literal getDefineINT/FLOAT("NAME"), or GC.getNAME() for a
    define the code caches): CvPlayer::m_iGreatGeneralsThresholdModifier grows by GREAT_GENERALS_THRESHOLD_INCREASE."""
    if (cls, mem) not in _dfeed:
        out = set()
        for fid, s, body, local in writer_statements(cls, mem):
            out |= set(re.findall(r'getDefine(?:INT|FLOAT|STRING)\s*\(\s*"(\w+)"', s))
            out |= {d for d in re.findall(r'\bGC\.get([A-Z][A-Z0-9_]+)\s*\(', s) if d in DEFNAMES}
        _dfeed[(cls, mem)] = sorted(out)
    return _dfeed[(cls, mem)]


def defines_in(i, span=None):
    out = set()
    for (c, m) in (READS[i] if span is None else ()):
        if c == 'CvGlobals' and m in DEF_BY_MEMBER: out.add(DEF_BY_MEMBER[m])
    L = lines(i)
    if span: L = L[span[0] - int(Q.F[i]['line']):span[1] - int(Q.F[i]['line']) + 1]
    for d in re.findall(r'getDefine(?:INT|FLOAT|STRING)\s*\(\s*"(\w+)"', '\n'.join(L)): out.add(d)
    return out


# The family of an edge or attribute (DESIGN.md section 5) is the role of the function whose closure reads it first:
# the entry function of the question it is nearest to. First match wins.
FAMILY = [
    (r'::(canBuild|getBuildTime|getBuildTurnsLeft|workRate|canHaveImprovement)$', 'work'),
    (r'::(canAcquirePromotion|canPromote|experienceNeeded)$', 'promotion'),
    (r'::(getProductionExperience|addProductionExperience)$|^CvUnit::init$', 'free things'),
    (r'::(canUpgrade|upgradeAvailable|upgradePrice)$', 'replacement and time'),
    (r'^CvUnit::can(Found|Spread|SpreadCorporation|Join|Construct|Discover|Trade|GreatWork|GoldenAge|Hurry|Paradrop|'
     r'SeaPatrol|Fortify)$|^CvPlayer::canFound$', 'unit jobs'),
    (r'::(acquireCity|getRevoltTestProbability|doCulture|isOccupation|canPillage|pillage|canPlunder|plunder|'
     r'collectBlockadeGold|isBlockaded|doVictoryInfluence|doPillageInfluence|influencePlots|updatePlotGroupBonus|'
     r'isBonusNetwork|hasBonus)$', 'capture and raids'),
    (r'::(maxMoves|baseMoves|movementCost|flatMovementCost|isEnemyRoute|canMoveInto|visibilityRange|isInvisible|'
     r'cargoSpace|domainCargo|specialCargo|canLoadUnit)$', 'movement'),
    (r'::(healRate|healTurns|canHeal)$|^CvCity::doTurn$', 'recovery'),
    (r'::(canDeclareWar|canChangeWarPeace)$', 'diplomacy'),
    (r'::(changeCombatExperience|greatPeopleThreshold|getGreatGeneralsThresholdModifier|canLead|lead|canGiveExperience|'
     r'giveExperience|getStackExperienceToGive)$', 'great generals'),
    (r'::(canEspionage|espionage|canDoEspionageMission|getEspionageMissionCost|getEspionageMissionBaseCost|'
     r'doEspionageMission|testSpyIntercepted|doEspionagePoints|getEspionageSpending|getEspionagePointsAgainstTeam)$', 'espionage'),
    (r'::(canLoad|canUnload|airRange)$', 'movement'),
    (r'::(isAmphib|canAirAttack|airMaxCombatStr|airCombatDamage|interceptTest|currInterceptionProbability|'
     r'evasionProbability|canAirBomb)$', 'combat'),
    (r'::AI_', 'AI valuation'),
    (r'::(getProductionNeeded|getProductionModifier|getProductionTurnsLeft|getCurrentProductionDifference|canHurry|'
     r'hurryCost|hurryGold|hurryPopulation|getHurryPercentAnger|canConscript|getConscriptUnit|getConscriptPopulation|'
     r'getConscriptPercentAnger|calculateUnitCost|calculateUnitSupply)$', 'production'),
    (r'::(canTrain|canConstruct|canResearch|canDoCivics)$', 'requirement'),
    (r'::(maxCombatStr|currCombatStr|fortifyModifier|cityAttackModifier|cityDefenseModifier|resolveCombat|getCombatOdds|'
     r'firstStrikes|chanceFirstStrikes|immuneToFirstStrikes|withdrawalProbability|combatLimit|getBestDefender|'
     r'isBetterDefenderThan|canDefend|canAttack|isMadeAttack|collateralCombat|collateralDamage|collateralDamageLimit|'
     r'collateralDamageMaxUnits|getCollateralDamageProtection|bombard|canBombard|bombardRate|canBombardAtRanged|'
     r'bombardRanged|airBombCurrRate|changeDefenseModifier|changeDefenseDamage|getBuildingBombardDefense|'
     r'getDefenseModifier|getTotalDefense|getBuildingDefense|getNaturalDefense|defenseModifier|ignoreBuildingDefense|'
     r'canRangeStrike|canRangeStrikeAt|rangeStrike|canAirStrike|airStrike)$', 'combat'),
    (r'WarWeariness|^CvUnit::updateCombat$', 'war weariness'),
    (r'::(processBuilding|processCivics|processTech)$', 'effect'),
    (r'::(getCivicUpkeep|getCivicAnarchyLength|getResearchCost|'
     r'calculateResearchModifier|getResearchTurnsLeft|calculateYield|calculateNatureYield|'
     r'calculateImprovementYieldChange|foodDifference|growthThreshold|happyLevel|unhappyLevel|goodHealth|badHealth|'
     r'getYieldRate|getBaseYieldRate|getCommerceRate|getCommerceFromPercent|getSpecialistCommerce|specialistYield|'
     r'getMaintenanceTimes100|calculateBaseMaintenanceTimes100|updateCultureLevel|getCultureThreshold|'
     r'getGreatPeopleRate|calculateTradeProfit|getTradeRoutes|totalTradeModifier)$', 'economy'),
]


# Readers that are not the rule's consumer: the AI's valuation, and the functions that apply a record's effects to the
# game's state (processBuilding, processCivics, processTech), whose consumers read the members they write. A field takes
# one of these only when no other reader of it is in the questions.
NEUTRAL = ('AI valuation', 'effect')


def family(i):
    n = Q.F[i]['scope'] + '::' + Q.F[i]['name']
    for pat, fam in FAMILY:
        if re.search(pat, n): return fam
    sys.exit(f'no family for entry function {n}: add it to FAMILY')


questions = list(csv.DictReader(open(QFILE), delimiter='\t'))
ans, state_rows, missing = [], [], []
fam_rows = collections.defaultdict(dict)   # (rt, field) -> {depth: {family: [functions, questions, class]}}
summary = []
print(f"{'question':6} {'funcs':>5} {'reach':>5} {'read':>5} {'fed':>5} {'play':>5} {'defs':>5} {'py':>3}")
for q in questions:
    entry, spans, ai = [], {}, q.get('follow', '') == 'ai'
    for n in q['functions'].split():
        m = re.match(r'(.*?):(\d+)-(\d+)$', n)
        ids = [i for i in BYNAME.get(m.group(1) if m else n, [])
               if not m or int(Q.F[i]['line']) <= int(m.group(2)) <= int(Q.F[i]['end'])]
        if not ids: missing.append((q['id'], n))
        for i in ids:
            if m: spans.setdefault(i, []).append((int(m.group(2)), int(m.group(3))))
            else: entry.append(i)
    if not entry and not spans: continue
    depth, origin = {}, collections.defaultdict(set)
    for e in sorted(set(entry) | set(spans)):
        if e in entry: Ce = closure([e], ai)
        else:
            st = set()
            for a, b in spans[e]: st |= seeds(e, a, b, ai)
            Ce = {k: v + 1 for k, v in closure(sorted(st), ai).items()}
            Ce[e] = 0
        for i, d in Ce.items():
            if i not in depth or d < depth[i]: depth[i] = d; origin[i] = {e}
            elif d == depth[i]: origin[i].add(e)
    C = depth
    seen_read, seen_fed, play, defs, py, fdefs = {}, {}, set(), set(), set(), {}
    # in a fixed order (depth, then function id; members and feeds sorted), so that which reader or member a field is
    # listed with does not change from run to run (string hashing differs between runs)
    for i in sorted(C, key=lambda i: (C[i], i)):
        whole = i not in spans or i in entry
        fams = sorted({family(e) for e in origin[i]})
        rd = READS[i] if whole else {(c, mm) for ln, c, mm in DIRECT_AT[i] if any(a <= ln <= b for a, b in spans[i])}
        for x in sorted(rd):
            if INFO(x[0]):
                for r in FIELD.get(x, ()):
                    seen_read.setdefault((r['record_type'], r['field']), (r['class'], fname(i), fams, C[i]))
            elif x[0] not in ('CvGlobals',) and not SKIP.match(x[0]):
                fs = sorted(f for f in feeds(*x) if f[2] in APPLIED)
                fd = define_feeds(*x)
                for dn in fd: fdefs.setdefault(dn, set()).add(f'{x[0]}::{x[1]}')
                if not fs and not PLAY_SKIP.search(f'{x[0]}::{x[1]}'): play.add(f'{x[0]}::{x[1]}' + (f' (defines: {", ".join(fd)})' if fd else ''))
                for rt, fl, cl, note, w in fs:
                    seen_fed.setdefault((rt, fl), (cl, f'{x[0]}::{x[1]} <- {w}' + (f' ({note})' if note else ''), fname(i), fams, C[i] + 1))
                state_rows.append([q['id'], f'{x[0]}::{x[1]}', ' '.join(sorted({f'{a}.{b}' for a, b, *_ in fs}) + ['define:' + dn for dn in fd]) or 'play'])
        if whole: defs |= defines_in(i)
        else:
            for sp in spans[i]: defs |= defines_in(i, sp)
        if whole: py |= set(PY.get(i, ()))
    rows_read = [(k, v) for k, v in sorted(seen_read.items())]
    rows_fed = [(k, v) for k, v in sorted(seen_fed.items()) if k not in seen_read]
    for (rt, fl), (cl, fn, fams, d) in rows_read:
        ans.append([q['id'], 'read', rt, fl, cl, '', fn, ' '.join(fams)])
        if cl in APPLIED:
            for fm in fams:
                fr = fam_rows[(rt, fl)].setdefault(d, {}).setdefault(fm, [set(), set(), cl]); fr[0].add(fn); fr[1].add(q['id'])
    for (rt, fl), (cl, th, fn, fams, d) in rows_fed:
        ans.append([q['id'], 'fed', rt, fl, cl, th, fn, ' '.join(fams)])
        if cl in APPLIED:
            for fm in fams:
                fr = fam_rows[(rt, fl)].setdefault(d, {}).setdefault(fm, [set(), set(), cl])
                fr[0].add(fn + ' via ' + th.split(' <- ')[0]); fr[1].add(q['id'])
    for d in sorted(defs): ans.append([q['id'], 'define', 'Define', d, 'define', '', '', ''])
    for d in sorted(set(fdefs) - defs): ans.append([q['id'], 'define', 'Define', d, 'define', 'feeds ' + ' '.join(sorted(fdefs[d])), '', ''])
    defs = defs | set(fdefs)
    for p in sorted(py): ans.append([q['id'], 'python', 'Python', p, 'python call', '', '', ''])
    nread = sum(1 for k, v in rows_read if v[0] in APPLIED)
    nfed = sum(1 for k, v in rows_fed if v[0] in APPLIED)
    summary.append((q, [x for x in rows_read if x[1][0] in APPLIED], [x for x in rows_fed if x[1][0] in APPLIED],
                    sorted(play), sorted(defs), sorted(py), len(C), len(rows_read) - nread))
    print(f"{q['id']:6} {len(entry) + len(spans):5} {len(C):5} {nread:5} {nfed:5} {len(play):5} {len(defs):5} {len(py):3}")

if missing:
    sys.exit('functions not in the code map: ' + ', '.join(f'{a}: {b}' for a, b in missing))
dedup = {tuple(r) for r in state_rows}
with open(os.path.join(MAP, 'answers.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['question', 'kind', 'record_type', 'field', 'class', 'through', 'function', 'family'])
    w.writerows(ans)
with open(os.path.join(MAP, 'answer_state.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['question', 'state_member', 'fed_from'])
    w.writerows(sorted(dedup))
with open(os.path.join(MAP, 'families.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['record_type', 'field', 'class', 'family', 'depth', 'questions', 'read_by', 'other_families'])
    FAMS = collections.Counter()
    for (rt, fl), byd in sorted(fam_rows.items()):
        ranked = {dd: {fm: v for fm, v in fs.items() if fm not in NEUTRAL} for dd, fs in byd.items()}
        ranked = {dd: fs for dd, fs in ranked.items() if fs} or byd
        d = min(ranked)
        others = sorted({fm for fs in byd.values() for fm in fs} - set(ranked[d]))
        for fm, (fns, qs, cl) in sorted(ranked[d].items()):
            FAMS[fm] += 1
            w.writerow([rt, fl, cl, fm, d, ' '.join(sorted(qs)), ' | '.join(sorted(fns)), ' '.join(others)])


def group(rows):
    by = collections.defaultdict(list)
    for (rt, fl), _ in rows: by[rt].append(fl)
    return '; '.join(f"{rt}: {', '.join(fs)}" for rt, fs in sorted(by.items()))


out = ['# Questions and the rules that answer them', '',
       'Generated by `tool/questions.py` from `questions.tsv`, the code map and `map/fields.tsv`; do not edit. Method: '
       'the docstring of `tool/questions.py`. Per question: the functions named, how many functions their closure '
       'reaches, the applied fields they read, the fields that feed the state members they read (with the member), '
       'the defines, the Python, and the state members no record feeds (the state layer must supply them). Tables: '
       '`map/answers.tsv` (every field with the function that reads it and its family), `map/answer_state.tsv`, '
       '`map/families.tsv`.', '']
area = None
for q, rr, rf, pl, df, py, nc, nex in summary:
    if q['area'] != area:
        area = q['area']; out += [f'## {area}', '']
    out += [f"### {q['id']}. {q['question']}", '',
            f"- functions: {', '.join('`' + n + '`' for n in q['functions'].split())} (closure {nc} functions)",
            f"- read ({len(rr)}): {group(rr) or 'none'}" + (f' (and {nex} fields of no effect on play)' if nex else ''),
            f"- fed ({len(rf)}): " + ('; '.join(f'{rt}.{fl} -> {v[1].split(" <- ")[0]}' for (rt, fl), v in rf) or 'none'),
            f"- defines ({len(df)}): {', '.join(df) or 'none'}",
            f"- python ({len(py)}): {', '.join(py) or 'none'}",
            f"- play state ({len(pl)}): {', '.join(pl) or 'none'}", '']
open(os.path.join(os.path.dirname(QFILE), 'QUESTIONS.md'), 'w').write('\n'.join(out))
multi = sum(1 for byd in fam_rows.values()
            if len({fm for fs in byd.values() for fm in fs} - set(NEUTRAL)) > 1)
print('families:', ', '.join(f'{k} {v}' for k, v in FAMS.most_common()),
      f"; fields with a family: {len(fam_rows)}, read by consumers of two or more roles: {multi}")
