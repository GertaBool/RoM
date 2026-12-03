#!/usr/bin/env python3
"""The play seat's advisor screens: the seat's full state of a turn (state.<n>.json, written by HH_playState)
rendered together with the rule records (xmlread.py's records.json) into screens a player reads every turn.

usage: play_screens.py <records.json> <play dir> <n>
  writes <play dir>/screens.<n>/{overview,diplomacy,civics,tech,cities,military,world}.txt and prints the overview.
  Items new since state.<n-1>.json are marked "+".

Screens:
  overview   the turn at a glance, then every alert (events, threats, idle units, empty queues, unhappiness,
             starvation, revolution risk, promotions and upgrades ready, new techs/civics/units/buildings in reach,
             trades the AIs would make now), and one line per city
  diplomacy  every player met: attitude and each of its parts, war and pacts, wars between them, power and score
             against ours, civics (their leader's favourite marked), state religion, gold and gold per turn they
             can trade, the techs each side lacks with the AI's denial, open borders, maps and peace
  civics     every civic of every option: held, adoptable now (anarchy alone and upkeep, from the DLL), or the
             missing techs with their cost and turns at the current research rate; and every effect
  tiles      each city's plots: yield now, improvement stages, every build with its yields and worker turns
  sites      every plot where a city can be founded now, by the four best tiles workable now, coast, fresh water, resources
  plans      the latest comparison of written plans played forward by fork.py
  digest     the strategic picture (picture.py): cities' limits and potential, worker jobs, sites, regions, rivals, our units by
             plot, the frontier, attention
  region.png the seat's region as a picture in layers (render.py)
  operations the worker schedule, settler operations and shared tiles (operations.py)
  tech       every tech that can be researched, with turns and all it unlocks; then the major unlocks still
             ahead (civics, the civilization's own units and buildings, religions, wonders) with path and turns
  cities     each city: yields, growth, happiness, health, culture, revolution index, buildings, every plot of
             its radius, specialists, the queue, and the full build menu with turns and what each item does
  military   own units by stack, the threat to each city, every foreign unit seen
  world      religions, world wonders, the players' ranking, foreign cities known
"""
import json
import whatif, os, re, sys, pickle

SKIP = re.compile(r'(Button|Art|Sound|Civilopedia|Help|Strategy|Pedia|Movie|Audio|Hotkey|Icon|Quote|^Description$|^Adjective$|'
                  r'ShortDescription|TextKey|Text$|^_sources$|^_index$|NIF|KFM|Shader|Effect$|Animation|Model|Texture|Scale$|'
                  r'Flag|Flavor|^iAIWeight$|^iAsset$|^iPower$|AIWeight|^fVisibilityPriority$|^iMaxLatitude$|^iMinAreaSize$|'
                  r'^Advisor$|^iGrid|^bGraphicalOnly$|MeshGroup|^FormationType$|^DefaultUnitAI$|^UnitAIs$|^NotUnitAIs$|'
                  r'^iDCMAirbombMission$|^iNukeRange$|^iXPValue|^iTGAIndex$|^Memory|^iAdvancedStartCost|^Type$|^Class$)', re.I)
KEYS = ('Type', 'DefineName', 'Tag')

# The Revolution mod's thresholds (Assets/Config/Revolution.xml, defaults as in Revolution/RevDefs.py): a city joins a
# revolution at JoinRevolutionFrac x InstigateRevolutionThreshold, starts one at the threshold, turns violent at AlwaysViolentThreshold.
def _rev_thresholds(path=os.environ.get('PLAYREVCONFIG', '/root/src/rom/Assets/Config/Revolution.xml')):
    v = {'InstigateRevolutionThreshold': 1000, 'JoinRevolutionFrac': 0.6, 'AlwaysViolentThreshold': 1700}
    try:
        for k in v:
            m = re.search(r'id="%s"[^>]*default="([0-9.]+)"' % k, open(path).read())
            if m: v[k] = float(m.group(1))
    except OSError: pass
    return int(v['InstigateRevolutionThreshold'] * v['JoinRevolutionFrac']), int(v['InstigateRevolutionThreshold']), int(v['AlwaysViolentThreshold'])
REV_JOIN, REV_INSTIGATE, REV_VIOLENT = _rev_thresholds()


def empty(v):
    if v in (None, 0, False, '', 'NONE', '0', 0.0): return True
    if isinstance(v, list): return all(empty(x) for x in v)
    if isinstance(v, dict): return all(empty(x) for x in v.values())
    return False


def compact(v):
    if isinstance(v, list):
        if v and all(not isinstance(x, (list, dict)) for x in v): return '[' + ', '.join(str(x) for x in v) + ']'
        return '; '.join(compact(x) for x in v if not empty(x))
    if isinstance(v, dict): return '{' + ', '.join(f'{k}: {compact(x)}' for k, x in v.items() if not empty(x)) + '}'
    return str(v)


def short(t):
    return t.split('_', 1)[1] if '_' in t else t


class Rules:
    """The rule records, with every record field that names a record (what a tech unlocks)."""
    def __init__(self, path):
        cache = path + '.screens.pickle'
        if os.path.exists(cache) and os.path.getmtime(cache) >= os.path.getmtime(path):
            self.recs, self.refs = pickle.load(open(cache, 'rb'))
            return
        R = json.load(open(path))
        self.recs, self.refs = {}, {}
        for kind, X in R.items():
            for r in (X.values() if isinstance(X, dict) else X):
                t = next((r[k] for k in KEYS if isinstance(r, dict) and r.get(k)), None)
                if t and t not in self.recs: self.recs[t] = (kind, r)
        def walk(v, path, kind, t):
            if isinstance(v, str):
                if v in self.recs and v != t: self.refs.setdefault(v, []).append((kind, t, path))
            elif isinstance(v, list):
                for x in v: walk(x, path, kind, t)
            elif isinstance(v, dict):
                for kk, x in v.items():
                    if kk in KEYS and path == '': continue
                    walk(x, f'{path}.{kk}' if path else kk, kind, t)
        for t, (kind, r) in self.recs.items(): walk(r, '', kind, t)
        pickle.dump((self.recs, self.refs), open(cache, 'wb'))

    def rec(self, t): return self.recs.get(t, (None, {}))[1]

    BOOK = {'CivicInfo': {'CivicOptionType', 'TechPrereq', 'Upkeep', 'iAnarchyLength'},
            'UnitInfo': {'Capture', 'Combat', 'Domain', 'PrereqTech', 'Builds', 'Special', 'iCost', 'iCombat', 'iMoves', 'bMilitarySupport', 'bMilitaryProduction', 'iMinAreaSize', 'iCombatLimit'},
            'BuildingInfo': {'BuildingClass', 'PrereqTech', 'iCost', 'bCenterInCity', 'bNeverCapture', 'iConquestProb', 'ConstructSound', 'ArtDefineTag', 'iMaxLatitude'}}

    def effects(self, t, limit=None, rev=True):
        kind, r = self.recs.get(t, (None, {})); out = []
        book = self.BOOK.get(kind, set())
        for k, v in r.items():
            if SKIP.search(k) or empty(v) or k in book: continue
            if not rev and (k.startswith('iRev') or k.startswith('fRev')): continue
            out.append(f'{k}={compact(v)}')
        if limit and len(out) > limit: out = out[:limit] + [f'... {len(out) - limit} more (pedia.py {t})']
        return '; '.join(out)

    def unlocks(self, tech):
        """What a tech enables, by kind, ignoring art, events and civilizations' own lists."""
        by = {}
        for kind, t, f in self.refs.get(tech, []):
            if kind.endswith('ArtInfo') or kind in ('EventTriggerInfo', 'EventInfo', 'CivilizationInfo', 'HandicapInfo', 'LeaderHeadInfo'): continue
            if SKIP.search(f) or f.endswith('ObsoleteTech') or 'Obsolete' in f: continue
            label = {'UnitInfo': 'units', 'BuildingInfo': 'buildings', 'CivicInfo': 'civics', 'TechInfo': 'leads to',
                     'BuildInfo': 'worker actions', 'BonusInfo': 'resources', 'ReligionInfo': 'religion', 'PromotionInfo': 'promotions',
                     'ProjectInfo': 'projects', 'ImprovementInfo': 'improvements', 'RouteInfo': 'routes', 'CorporationInfo': 'corporations',
                     'SpecialistInfo': 'specialists', 'ProcessInfo': 'processes'}.get(kind, kind)
            if kind == 'BonusInfo': label = 'resources ' + ('revealed' if f == 'TechReveal' else 'tradeable' if f == 'TechCityTrade' else f)
            by.setdefault(label, set()).add(t)
        return by


def load_state(d, n):
    p = os.path.join(d, f'state.{n}.json')
    return json.load(open(p, encoding='latin-1')) if os.path.exists(p) else None


class Screens:
    def __init__(self, rules, st, prev):
        self.R, self.S, self.P = rules, st, prev or {}
        me = st['me']
        self.known = set(me['techs'])
        self.civ = me['civ']
        crec = self.R.rec(self.civ)
        self.disabled = {d['TechType'] for d in (crec.get('DisableTechs') or []) if d.get('bDisableTech')}
        self.myUnits = {u['UnitType'] for u in (crec.get('Units') or []) if u.get('UnitType') not in (None, 'NONE')}
        self.myBuildings = {b['BuildingType'] for b in (crec.get('Buildings') or []) if b.get('BuildingType') not in (None, 'NONE')}
        # research cost: beakers per base cost point, from the turns the game gives for techs in reach
        rate = max(1, me['researchRate']); ratios = []
        for e in me['canResearch']:
            c = self.R.rec(e['tech']).get('iCost') or 0
            if c > 0 and e['turns'] > 0: ratios.append(e['turns'] * rate / c)
        ratios.sort()
        self.mult = ratios[len(ratios) // 2] if ratios else 8.0
        self.rate = rate
        # what each kind of deal needs: the tech whose flag enables it (TechInfo bTechTrading, ...)
        self.tradeTech = {}
        for t2, (kind, r) in self.R.recs.items():
            if kind != 'TechInfo': continue
            for flag, name in (('bTechTrading', 'tech trading'), ('bOpenBordersTrading', 'open borders'), ('bMapTrading', 'map trading'),
                               ('bGoldTrading', 'gold trading'), ('bDefensivePactTrading', 'defensive pacts'), ('bVassalTrading', 'vassals'),
                               ('bPermanentAllianceTrading', 'permanent alliances')):
                if r.get(flag): self.tradeTech.setdefault(name, []).append(t2)

    # ------------------------------------------------------------------ helpers
    def new(self, key, now, before):
        return '+' if self.P and key in now and key not in before else ' '

    def prev_set(self, f):
        try: return set(f(self.P))
        except Exception: return set()

    def tech_path(self, t, memo=None):
        """Cheapest set of unknown techs needed for t, or None if impossible (disabled)."""
        memo = {} if memo is None else memo
        if t in self.known: return frozenset()
        if t in self.disabled: return None
        r = self.R.rec(t)
        if not r: return None
        if t in memo: return memo[t]
        memo[t] = None
        need = {t}
        for a in (r.get('AndPreReqs') or []):
            if a in (None, 'NONE'): continue
            p = self.tech_path(a, memo)
            if p is None: return None
            need |= p
        ors = [o for o in (r.get('OrPreReqs') or []) if o not in (None, 'NONE')]
        if ors:
            best = None
            for o in ors:
                p = self.tech_path(o, memo)
                if p is not None and (best is None or self.cost(p) < self.cost(best)): best = p
            if best is None: return None
            need |= best
        memo[t] = frozenset(need)
        return memo[t]

    def cost(self, techs): return sum(self.R.rec(x).get('iCost') or 0 for x in techs)

    def turns(self, techs): return int(round(self.cost(techs) * self.mult / self.rate))

    def player_name(self, i):
        if i == self.S['game']['seat']: return 'US'
        for p in self.S['players']:
            if p['id'] == i: return f"P{i} {short(p['civ'])}"
        return f'P{i}'

    def unit_line(self, t):
        """Type, strength, moves, first strikes, and the hammers the game asks (production needed, game speed included)."""
        r = self.R.rec(t)
        need = next((e['needed'] for c in self.S['cities'] for e in c.get('canTrain', []) if e['type'] == t), None)
        fs = int(r.get('iFirstStrikes') or 0) + int(r.get('iChanceFirstStrikes') or 0)
        return f"{short(t)} str{r.get('iCombat')} mv{r.get('iMoves')}" + (f" fs{fs}" if fs else '') + (f" {need}h" if need is not None else f" cost{r.get('iCost')}")

    # ------------------------------------------------------------------ screens
    def overview(self):
        S, me, g = self.S, self.S['me'], self.S['game']
        L = []
        sl = me['slider']   # CommerceTypes order: gold, research, culture, espionage
        L.append(f"TURN {g['turn']} (year {g['year']})  {short(me['civ'])} {short(me['leader'])} [{', '.join(short(t) for t in me['traits'])}]  era {short(me['era'])}")
        ranks = sorted([(p['score'], p['id']) for p in S['players']] + [(me['score'], g['seat'])], reverse=True)
        prank = sorted([(p['power'], p['id']) for p in S['players']] + [(me['power'], g['seat'])], reverse=True)
        L.append(f"score {me['score']} (rank {[i for _, i in ranks].index(g['seat']) + 1}/{len(ranks)})  power {me['power']} (rank {[i for _, i in prank].index(g['seat']) + 1}/{len(prank)})  cities {me['cities']} pop {me['population']}")
        L.append(f"gold {me['gold']} ({me['goldRate']:+d}/turn, expenses {me['expenses']})  slider gold {sl[0]} research {sl[1]} culture {sl[2]} espionage {sl[3]}  research {me['researchRate']}/turn")
        L.append(f"researching {short(me['research'])} ({me.get('researchTurns', '-')} turns); queue: {' '.join(short(t) for t in me['researchQueue']) or 'empty'}")
        anarchy = f"  ANARCHY {me['anarchyTurns']} turns" if me['anarchyTurns'] else ''
        L.append('civics: ' + ' '.join(short(v) for v in me['civics'].values()) + f"  (next change in {me['revolutionTimer']}){anarchy}" + ('  GOLDEN AGE' if me['goldenAge'] else '') + f"  state religion {short(me['stateReligion'])}")
        L.append('resources: ' + (' '.join(f"{short(b['bonus'])}x{b['count']}" for b in me['bonuses']) or 'none'))
        A = []
        if S.get('events'): A += ['EVENT ' + e for e in S['events'].strip().split('\n') if e]
        for c in me.get('civicsRefused', []): A.append(f"HOLDS {short(c)}, WHICH THE RULES REFUSE (the game replaces it at the next turn)")
        for c in S['cities']:
            nm = f"{c['name']} ({c['x']},{c['y']})"
            if not c['queue']: A.append(f'{nm}: nothing in production')
            if c['angry'] > 0: A.append(f"{nm}: {c['angry']} angry citizens (happy {c['happy']}, unhappy {c['unhappy']})")
            elif c['happy'] - c['unhappy'] <= 0: A.append(f"{nm}: at the happiness cap (happy {c['happy']}, unhappy {c['unhappy']})")
            if c['badHealth'] > c['goodHealth']: A.append(f"{nm}: unhealthy ({c['goodHealth']}/{c['badHealth']})")
            if c['foodDiff'] < 0: A.append(f"{nm}: STARVING ({c['foodDiff']} food)")
            if c['disorder']: A.append(f'{nm}: disorder')
            if not c.get('connectedToCapital', True): A.append(f"{nm}: NOT CONNECTED to the capital (a route, or coastal/river trade, connects it; the Revolution mod counts it)")
            ri = c['revolutionIndex']
            rt = c.get('revPerTurn', 0)
            if rt > 0 and ri < REV_INSTIGATE: A.append(f"{nm}: revolution index {ri} {rt:+d}/turn: join level ({REV_JOIN}) in {max(0, -(-(REV_JOIN - ri) // rt))} turns, start level ({REV_INSTIGATE}) in {-(-(REV_INSTIGATE - ri) // rt)} turns (order revwatch: the mod's breakdown)")
            if ri >= REV_JOIN: A.append(f"{nm}: revolution index {ri} ({'VIOLENT REVOLT LEVEL' if ri >= REV_VIOLENT else 'can START a revolution' if ri >= REV_INSTIGATE else 'would JOIN a revolution'}; join {REV_JOIN}, start {REV_INSTIGATE}, violent {REV_VIOLENT})")
        threats = self.threats()
        for t in threats:
            if t[3]: A.append('THREAT ' + t[4])
        for u in S['units']:
            if u.get('head', True) and not u.get('automated') and 'mission' not in u and u.get('activity') == 'AWAKE' and u['canMove'] and 'transport' not in u:
                A.append(f"idle: {u['id']} {short(u['type'])} ({u['x']},{u['y']})")
            if u['promoOptions']: A.append(f"promotion ready: {u['id']} {short(u['type'])}: {' '.join(short(p) for p in u['promoOptions'])}")
            for up in u['upgrades']:
                if up['price'] <= me['gold']: A.append(f"upgrade affordable: {u['id']} {short(u['type'])} -> {short(up['to'])} for {up['price']} gold")
        if me['research'] == 'NONE': A.append('no research chosen')
        # new in reach
        nowR = {e['tech'] for e in me['canResearch']}; prevR = self.prev_set(lambda P: [e['tech'] for e in P['me']['canResearch']])
        for t in sorted(nowR - prevR if self.P else []): A.append(f'new tech in reach: {short(t)}')
        nowC = {e['civic'] for e in me['civicsAllowed']}; prevC = self.prev_set(lambda P: [e['civic'] for e in P['me']['civicsAllowed']])
        for c in sorted(nowC - prevC if self.P else []): A.append(f'new civic allowed: {short(c)}: {self.R.effects(c, 6, rev=False)}')
        nowB = {b['type'] for c in S['cities'] for b in c['canBuild']} | {u['type'] for c in S['cities'] for u in c['canTrain']}
        prevB = self.prev_set(lambda P: [b['type'] for c in P['cities'] for b in c['canBuild']] + [u['type'] for c in P['cities'] for u in c['canTrain']])
        for b in sorted(nowB - prevB if self.P else []): A.append(f'new to build: {short(b)}: {self.R.effects(b, 6, rev=False)}')
        nowP = {p['id'] for p in S['players']}; prevP = self.prev_set(lambda P: [p['id'] for p in P['players']])
        for p in sorted(nowP - prevP if self.P else []): A.append(f'new contact: {self.player_name(p)}')
        for p in S['players']:
            ok = [short(t['tech']) for t in p['techsTheyHave'] if t['canTrade'] and t['denial'] == 'OK']
            if ok: A.append(f"{self.player_name(p['id'])} would trade techs: {' '.join(ok)} (they can give {p['goldForTrade']} gold, {p['gptForTrade']}/turn)")
            if not p['atWar'] and not p['openBorders'] and p['openBordersDenial'] == 'OK': A.append(f"{self.player_name(p['id'])} would sign open borders")
            if p['atWar'] and p.get('peaceDenial') == 'OK': A.append(f"{self.player_name(p['id'])} would talk peace")
        L.append('\nALERTS' + ('' if A else ': none'))
        L += ['  ' + a for a in A]
        # What can be done now, every turn: never let an option go unseen
        L.append('\nOPTIONS NOW')
        held = set(me['civics'].values())
        # civics we could switch to now, measured on our empire (civics screen for all of them)
        try:
            W = whatif.WhatIf(self.R, S)
            bad = W.check()
            if bad: L.append('  WARNING: the what-if parts do not reproduce ' + ', '.join(f'{c} {y}' for c, y, g, p in bad))
            now = [r for r in W.all_civics() if r['allowed']]
            now.sort(key=lambda r: (-r['total'][0], -r['total'][1], -r['total'][2]))
            for r in now[:6]:
                d = r['total']
                L.append(f"  civic {short(r['civic'])} instead of {short(r['held'])}: food {d[0]:+d} hammers {d[1]:+d} commerce {d[2]:+d}, "
                         f"happy {sum(r['happy'].values()):+d}, gold {-r['maintenance'] - (r['upkeepDelta'] or 0):+.1f}, anarchy {r['anarchy']}t"
                         + (f"; also {'; '.join(r['other'][:3])}" if r['other'] else ''))
        except Exception as ex:
            L.append(f'  civics what-if unavailable ({ex})')
        units = {}
        for c in S['cities']:
            for u in c['canTrain']: units[u['type']] = min(units.get(u['type'], 999), u['turns'])
        L.append('  units: ' + ', '.join(f"{self.unit_line(u)} {tu}t" for u, tu in sorted(units.items(), key=lambda x: -(self.R.rec(x[0]).get('iCombat') or 0))))
        try:
            # the army screen's city defence in one line: each trainable fighter's lowest chance to hold, fortified in any of
            # our cities, against the foreign attackers seen (combat.py, the game's odds)
            import army as _A, combat as _C
            A = _A.Army(self.R, S, self.dir)
            att = [f[1] for f in A.foreign() if A.C.attrs(f[1])['base'] > 0 and not A.C.attrs(f[1])['onlyDef'] and self.R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
            if att:
                cs = [p for p in (_C.plot_of(S, self.R, c['x'], c['y'], S['game']['seat']) for c in S['cities']) if p]
                hold = {}
                for u in units:
                    r = self.R.rec(u)
                    if not r.get('iCombat') or r.get('Domain') != 'DOMAIN_LAND' or r.get('DefaultUnitAI') in _A.CIVIL: continue
                    d = dict(A.fresh(u), fortifyTurns=5)
                    hold[u] = min(1000 - A.C.odds(a, d, pl) for a in att for pl in cs)
                L.append(f"  city defence now (lowest chance to hold in any of our cities against the {len(att)} kind(s) of foreign attacker seen; army screen): " +
                         ', '.join(f"{short(u)} {h}" for u, h in sorted(hold.items(), key=lambda x: -x[1])))
        except Exception as ex:
            L.append(f'  city defence unavailable ({type(ex).__name__}: {ex})')
        blds = {}
        for c in S['cities']:
            for b in c['canBuild']: blds[b['type']] = min(blds.get(b['type'], 999), b['turns'])
        L.append('  buildings: ' + (', '.join(f'{short(b)} {tu}t' for b, tu in sorted(blds.items())) or 'none'))
        builds = set()
        for u in S['units']:
            for b in (self.R.rec(u['type']).get('Builds') or []):
                bt = b.get('BuildType') if isinstance(b, dict) else None
                if not bt or not b.get('bBuild', True): continue
                br = self.R.rec(bt)
                pre = br.get('PrereqTech')
                if pre not in (None, 'NONE') and pre not in self.known: continue
                fs = br.get('FeatureStructs') or []
                feats = [f for f in ([fs] if isinstance(fs, dict) else fs) if isinstance(f, dict) and f.get('FeatureType')]
                if feats and br.get('ImprovementType') in (None, 'NONE') and br.get('RouteType') in (None, 'NONE'):
                    # a feature action (remove forest...) is possible only for features whose own tech is known
                    ok = [short(f['FeatureType']) for f in feats if f.get('PrereqTech') in (None, 'NONE') or f.get('PrereqTech') in self.known]
                    no = [f"{short(f['FeatureType'])} needs {short(f['PrereqTech'])}" for f in feats if f.get('PrereqTech') not in (None, 'NONE') and f.get('PrereqTech') not in self.known]
                    builds.add(bt if not no else (f"{bt}[{', '.join(no)}]" if not ok else f"{bt}[{', '.join(ok)}; {', '.join(no)}]"))
                else: builds.add(bt)
        L.append('  worker actions available: ' + (', '.join(sorted(short(b) for b in builds)) or 'none (no worker)'))
        L.append('\nCITIES')
        for c in S['cities']:
            q = ' '.join(e['item'] + (f"({e['turns']})" if 'turns' in e else '') for e in c['queue']) or 'EMPTY'
            yr = c['yieldRate']
            L.append(f"  {c['id']} {c['name']} ({c['x']},{c['y']}) pop{c['pop']} food{c['foodDiff']:+d} hammers{yr[1]} commerce{yr[2]} happy{c['happy']}/{c['unhappy']} health{c['goodHealth']}/{c['badHealth']} rev{c['revolutionIndex']}({c.get('revPerTurn', 0):+d}){'' if c.get('connectedToCapital', True) else ' UNCONNECTED'} def{c['defense']}%: {q}")
        L.append('\nUNITS ' + ' '.join(f"{u['id']}:{short(u['type'])}({u['x']},{u['y']}){'*' if u.get('automated') else ''}" for u in S['units']))
        L.append('\nscreens: digest operations reach army choose war region.png diplomacy civics tiles sites plans tech cities military world (files next to this one)')
        return '\n'.join(L)

    def threats(self):
        out = []
        for c in self.S['cities']:
            near = [u for u in self.S['foreignUnits'] if max(abs(u['x'] - c['x']), abs(u['y'] - c['y'])) <= 3 and u['str'] > 0]
            if not near: continue
            mine = [u for u in self.S['units'] if u['x'] == c['x'] and u['y'] == c['y'] and u['str'] > 0]
            by = {}
            for u in near: by.setdefault((u['owner'], u['atWar']), []).append(u)
            parts = [f"{self.player_name(o)}{' AT WAR' if w else ''}: {len(us)} units str {sum(u['str'] for u in us)} ({' '.join(short(u['type']) for u in us)})" for (o, w), us in by.items()]
            danger = any(w for (o, w) in by) or any(len(us) >= 2 for us in by.values())
            out.append((c['name'], len(mine), sum(u['str'] for u in mine), danger,
                        f"{c['name']} ({c['x']},{c['y']}) def{c['defense']}% defenders {len(mine)} str {sum(u['str'] for u in mine)} vs " + '; '.join(parts)))
        return out

    def diplomacy(self):
        S, me = self.S, self.S['me']
        L = [f"DIPLOMACY, turn {S['game']['turn']}: {len(S['players'])} players met. Our power {me['power']}, score {me['score']}."]
        teams = {p['team']: p['id'] for p in S['players']}
        L.append('Deals need a tech on BOTH sides (TechInfo flags):')
        for name, techs in self.tradeTech.items():
            have = [x for x in techs if x in self.known]
            if have: st = 'we have ' + short(have[0])
            else:
                paths = [(self.turns(pp), x) for x in techs for pp in [self.tech_path(x)] if pp is not None]
                st = (f'we need {short(min(paths)[1])} (~{min(paths)[0]} turns at today\'s rate)' if paths else 'impossible for us')
            who = [self.player_name(p['id']) for p in S['players'] if any(x in [q['tech'] for q in p['techsTheyHave']] for x in techs) or (have and not any(x in [q['tech'] for q in p['techsWeHave']] for x in techs))]
            L.append(f'  {name}: {st}; known to have it: {", ".join(who) or "nobody we know"}')
        for p in sorted(S['players'], key=lambda p: -p['score']):
            lead = self.R.rec(p['leader'])
            fav = lead.get('FavoriteCivic')
            L.append(f"\n== {self.player_name(p['id'])} ({short(p['leader'])}, {', '.join(short(t) for t in p['traits'])}) team {p['team']}")
            rel = 'AT WAR' if p['atWar'] else 'peace'
            L.append(f"  {rel}{'  open borders' if p['openBorders'] else ''}{'  defensive pact' if p['defensivePact'] else ''}  willing to talk: {p['willingToTalk']}")
            L.append(f"  attitude {p['attitude']} ({p['attitudeVal']:+d}): " + ', '.join(f'{k} {v:+d}' for k, v in p['attitudeParts'].items() if v))
            wars = [self.player_name(teams.get(t, t)) for t in p['warsWithTeams']]
            L.append(f"  at war with: {', '.join(wars) or 'nobody we know'}  worst enemy: {self.player_name(teams.get(p['worstEnemyTeam'], p['worstEnemyTeam'])) if p['worstEnemyTeam'] >= 0 else 'none'}")
            L.append(f"  score {p['score']}  power {p['power']} ({100 * p['power'] // max(1, me['power'])}% of ours)  cities {p['cities']} pop {p['population']}  era {short(p['era'])}  techs {p['techCount']}  state religion {short(p['stateReligion'])}")
            L.append('  civics: ' + ' '.join(short(c) + ('(FAVOURITE)' if c == fav else '') for c in p['civics'].values()) + (f"  favourite: {short(fav)}{' (we run it)' if fav in me['civics'].values() else ''}" if fav else ''))
            L.append(f"  can trade us: {p['goldForTrade']} gold, {p['gptForTrade']} gold/turn;  open borders: {p['openBordersDenial']}  maps: {p['mapDenial']}" + (f"  peace: {p.get('peaceDenial')}" if p['atWar'] else ''))
            L.append('  techs they have, we lack: ' + (', '.join(f"{short(t['tech'])}[{t['denial'] if t['canTrade'] else 'no'}]" for t in p['techsTheyHave']) or 'none'))
            L.append('  techs we have, they lack: ' + (', '.join(short(t['tech']) + ('' if t['canGive'] else '[no]') for t in p['techsWeHave']) or 'none'))
        L.append('\nOrders: trade <player> give <items> get <items> [dry] (items: gold N, gpt N, tech T, openborders, peace, map, pact, nothing); declare <player>')
        return '\n'.join(L)

    def civics(self):
        """Every civic, measured on our empire as it stands: what switching to it changes (whatif.py), its anarchy and upkeep
        as the game computes them, and what else it does."""
        S, me = self.S, self.S['me']
        held = me['civics']
        try: W = whatif.WhatIf(self.R, S)
        except ValueError as ex: return f'CIVICS: {ex}'
        L = [f"CIVICS, turn {S['game']['turn']}. Next change allowed in {me['revolutionTimer']} turns. Civic upkeep now {me.get('civicUpkeep', '?')} gold/turn."]
        L.append("Each line: what switching to it alone changes, summed over our cities now: food/hammers/commerce per turn (after the cities'")
        L.append("modifiers), happiness by city, maintenance and upkeep in gold per turn, anarchy turns (the game's getCivicAnarchyLength; anarchy")
        L.append("stops all output). Changing several civics at once costs less anarchy than one by one.")
        bad = W.check()
        if bad: L.append('WARNING: the parts do not reproduce these city yields, so the sums are off: ' + '; '.join(f'{c} {y} game {g} parts {p}' for c, y, g, p in bad))
        res = {r['civic']: r for r in W.all_civics()}
        out = whatif.output(S)
        L.append(f"This turn's output that anarchy would stop: food surplus {out[0]}, production {out[1]}, commerce {out[2]}. A set of civics changed")
        L.append("together costs one anarchy: order 'civiccost <CIVIC>...' gives the game's anarchy and upkeep for any set.")
        opts = {}
        for t, (kind, r) in self.R.recs.items():
            if kind == 'CivicInfo': opts.setdefault(r.get('CivicOptionType'), []).append(t)
        for o in sorted(opts):
            L.append(f"\n== {short(o)}: holds {short(held.get(o, '?'))}  ({self.R.effects(held.get(o, ''), rev=False) or 'no effect'})")
            rows = []
            for c in opts[o]:
                if held.get(o) == c: continue
                r = res.get(c)
                if r is None: continue
                t = self.R.rec(c).get('TechPrereq') or 'NONE'
                if r['allowed']: status, order = 'NOW', 0
                else:
                    pth = self.tech_path(t) if t != 'NONE' else frozenset()
                    if pth is None: continue
                    status, order = f"needs {short(t)} (~{self.turns(pth)} turns)", self.turns(pth)
                rows.append((order, -r['total'][0], -r['total'][1], c, r, status))
            for order, _, _, c, r, status in sorted(rows)[:12]:
                d = r['total']
                hp = ', '.join(f"{n.split('_')[-1].title()} {v:+d}" for n, v in r['happy'].items() if v) or '0'
                L.append(f"  {short(c):20s} [{status}] food {d[0]:+d} hammers {d[1]:+d} commerce {d[2]:+d}; happy {hp}; maintenance {r['maintenance']:+.1f}; upkeep {r['upkeepDelta']:+d}; anarchy {r['anarchy']}")
                if r['other']: L.append('      also: ' + '; '.join(r['other'][:8]))
                if r['allowed'] and r['anarchy']:
                    cost = [v * r['anarchy'] for v in out]
                    pay = [f"{n} in {-(-cost[i] // d[i])} turns" for i, n in enumerate(('food', 'hammers', 'commerce')) if d[i] > 0 and cost[i] > 0]
                    L.append(f"      cost of its anarchy alone: {r['anarchy']} turns x this turn's output = food {cost[0]}, hammers {cost[1]}, commerce {cost[2]}"
                             + (f"; the yield gain repays " + ', '.join(pay) if pay else '; no yield gain to repay it'))
                if r.get('workerSpeedDelta'):
                    wt = W.worker_turns(r['workerSpeedDelta'])
                    if wt: L.append('      worker turns (now -> with it): ' + ', '.join(f"{short(b)} ({x},{y}) {a} -> {b2}" for _, x, y, b, a, b2 in wt[:8]))
        return '\n'.join(L)

    def tiles(self):
        """Each city's tiles (ours or unowned): the yield now, the improvement and when it grows, and every build the plot
        allows with the yield of each stage (the game's numbers: nature yield plus the improvement's change under our
        civics and techs, before the city's modifiers) and the worked turns between stages."""
        S = self.S
        L = [f"TILES, turn {S['game']['turn']}. Yields are food/hammers/commerce of the tile itself; the city's modifiers come on top.",
             "Stages grow only while the tile is worked; 'n t' = worked turns to the next stage. Builds marked NOW the workers can do today,",
             "with the turns one worker needs (the game's CvPlot::getBuildTurnsLeft; two workers on one plot add their rates). On a plot not yet",
             "ours, NOW means once it is inside our borders (improvements are built only there; sea units may enter impassable water there)."]
        try: W = whatif.WhatIf(self.R, S)
        except ValueError as ex: return f'TILES: {ex}'

        def fmt(y): return '/'.join(str(v) for v in y)
        def chain(st): return ' -> '.join(f"{short(x['imp'])} {fmt(x['yield'])}" + (f" ({x['turnsToNext']} t)" if 'turnsToNext' in x else '') for x in st)
        for c in S['cities']:
            L.append(f"\n== {c['name']} ({c['x']},{c['y']}) pop {c['pop']}")
            rows = W.tile_rows(c)
            rows.sort(key=lambda p: (not p.get('worked'), -p['yield'][0], -p['yield'][1]))
            for p in rows:
                desc = short(p.get('terrain', '?')) + (' hills' if p.get('hills') else '') + (' river' if p.get('river') else '') + \
                       (' ' + short(p['feature']) if p.get('feature') else '') + (' ' + short(p['bonus']) if p.get('bonus') else '')
                now = f"({p['x']},{p['y']}) {desc}: {fmt(p['yield'])}" + (' WORKED' if p.get('worked') else '') + \
                      ('' if p.get('owner') == S['game']['seat'] else (' (unowned' + self.border_note(c, p['x'], p['y']) + ')' if p.get('owner', -1) < 0 else f" (owned by {self.player_name(p['owner'])})"))
                if p.get('chain'): now += '  ' + chain(p['chain'])
                L.append('  ' + now)
                builds = p.get('builds') or []
                def key(b):
                    st = b.get('stages') or [{'yield': b.get('yieldAfter', [0, 0, 0])}]
                    return (-(st[-1]['yield'][0]), -(st[-1]['yield'][1]), -(st[0]['yield'][0]))
                # every build the workers can do now; of the others, those whose missing techs are within ~100 turns
                near, hidden = [], 0
                for b in builds:
                    if b['now']: near.append((0, b)); continue
                    pth = frozenset()
                    for t in b['needs']:
                        q = self.tech_path(t)
                        if q is None: pth = None; break
                        pth = pth | q
                    if pth is not None and self.turns(pth) <= 100: near.append((self.turns(pth), b))
                    else: hidden += 1
                for tu, b in sorted(near, key=lambda x: (x[0] > 0,) + key(x[1])):
                    tag = (f"NOW, {b['turns']} worker turns" if 'turns' in b else 'NOW') if b['now'] else 'needs ' + ' '.join(short(t) for t in b['needs']) + f' (~{tu} turns)'
                    if b.get('stages'): L.append(f"      {short(b['build'])} [{tag}]{' (removes the feature)' if b.get('removesFeature') else ''}: {chain(b['stages'])}")
                    else: L.append(f"      {short(b['build'])} [{tag}]: tile after {fmt(b.get('yieldAfter', []))}")
                if hidden: L.append(f"      ({hidden} more builds need techs further than ~100 turns)")
        return '\n'.join(L)

    # ------------------------------------------------------------------ map
    MAPF = ('x', 'y', 'terrain', 'kind', 'feature', 'river', 'bonus', 'improvement', 'route', 'owner', 'food', 'hammers', 'commerce',
            'coastal', 'fresh', 'canFound', 'city', 'visible', 'area', 'builds', 'riverCross')
    CROSS = [(dx, dy) for dx in range(-2, 3) for dy in range(-2, 3) if not (abs(dx) == 2 and abs(dy) == 2)]

    def plots(self):
        """The revealed map as {(x, y): plot dict}, or None for a state without it (a DLL before the decision package, or a
        state whose map play.sh stripped); distances then count without wrapping."""
        if getattr(self, '_plots', None) is not None: return self._plots
        M = self.S.get('map')
        if not M:
            self._w = self._h = 10 ** 6; self._wx = self._wy = False
            return None
        self._w, self._h, self._wx, self._wy = M['w'], M['h'], M['wrapX'], M['wrapY']
        # states before the area field (19 entries) have builds last: map them by name either way
        self._plots = {(p[0], p[1]): dict(zip(self.MAPF if len(p) == len(self.MAPF) else self.MAPF[:-2] + ('builds',), p)) for p in M['plots']}
        return self._plots

    def wrap(self, x, y):
        if self._wx: x %= self._w
        if self._wy: y %= self._h
        return (x, y) if 0 <= x < self._w and 0 <= y < self._h else None

    def dist(self, a, b):
        if not hasattr(self, '_wx'): self.plots()
        dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
        if self._wx: dx = min(dx, self._w - dx)
        if self._wy: dy = min(dy, self._h - dy)
        return max(dx, dy)

    @staticmethod
    def culture_distance(dx, dy):
        """CvCity::cultureDistance: max(1, plotDistance), plotDistance = max(dx, dy) + min(dx, dy) / 2. A city's culture claims the
        plots whose culture distance is at most its culture level (CvCity::doPlotCulture)."""
        dx, dy = abs(dx), abs(dy)
        return max(1, max(dx, dy) + min(dx, dy) // 2)

    def culture_levels(self):
        """[(level index, level type, culture threshold at this game speed)] from the records, by index."""
        speed = self.S['game']['speed']
        out = []
        for t, (kind, r) in self.R.recs.items():
            if kind != 'CultureLevelInfo': continue
            thr = next((x['iThreshold'] for x in (r.get('SpeedThresholds') or []) if isinstance(x, dict) and x.get('GameSpeedType') == speed), None)
            out.append((r.get('_index'), t, thr))
        return sorted(out)

    def border_note(self, city, x, y):
        """When an unowned plot of the city comes inside our borders by the city's culture: '' if it reaches it now."""
        need = self.culture_distance(x - city['x'], y - city['y'])
        lv = dict((t, i) for i, t, _ in self.culture_levels()).get(city['cultureLevel'], 0)
        if need <= lv: return ''
        L = {i: (t, thr) for i, t, thr in self.culture_levels()}
        if need not in L: return f'; culture distance {need}: beyond every culture level'
        t, thr = L[need]
        rate = city['commerceRate'][2]
        left = max(0, thr - city['culture'])
        when = f"in ~{-(-left // rate)} turns at +{rate} culture/turn" if rate > 0 else 'no culture now'
        return f"; inside our borders at {short(t)}: culture {city['culture']}/{thr}, {when}"

    @staticmethod
    def best_now(p):
        """The plot's best yield workable now: as it is, or after one improvement the workers can build today; food first,
        then hammers, then commerce. (yield, build or None, worker turns)"""
        best = ((p['food'], p['hammers'], p['commerce']), None, 0)
        for b in p.get('builds') or []:
            y = (b[1], b[2], b[3])
            if y > best[0]: best = (y, b[0], b[4])
        return best

    def site_rows(self):
        """Every plot where the seat can found a city now, measured by its 21 plots as revealed (the sites screen's
        definition): the four best tiles workable now that our cities do not cover (food first), their sums, resources,
        water, shared, foreign and unrevealed plots, tiles of 3+ food. Sorted by the food of the four, then coast, fresh
        water, hammers, commerce."""
        S = self.S
        P = self.plots() or {}
        seat = S['game']['seat']
        own = [(c['x'], c['y']) for c in S['cities']]
        ownRadius = set()
        for c in own:
            for dx, dy in self.CROSS:
                q = self.wrap(c[0] + dx, c[1] + dy)
                if q: ownRadius.add(q)
        rows = []
        for xy, p in P.items():
            if not p['canFound']: continue
            tiles, res, unrev, shared, foreign, water = [], [], 0, 0, 0, 0
            for dx, dy in self.CROSS:
                q = self.wrap(xy[0] + dx, xy[1] + dy)
                if q is None: continue
                t = P.get(q)
                if t is None: unrev += 1; continue
                if t['kind'] == 'w': water += 1
                if t['bonus']: res.append(t['bonus'] + ('' if (dx, dy) != (0, 0) else '(centre)'))
                if (dx, dy) == (0, 0): continue
                if t['owner'] not in (-1, seat): foreign += 1; continue
                if q in ownRadius: shared += 1; continue
                y, b, tu = self.best_now(t)
                tiles.append((y, q, b, t, self.culture_distance(dx, dy)))
            tiles.sort(key=lambda r: r[0], reverse=True)
            top = tiles[:4]
            food4 = sum(r[0][0] for r in top); ham4 = sum(r[0][1] for r in top); com4 = sum(r[0][2] for r in top)
            rows.append(dict(xy=xy, p=p, top=top, food4=food4, ham4=ham4, com4=com4, res=res, unrev=unrev, shared=shared, foreign=foreign,
                             water=water, n3=sum(1 for r in tiles if r[0][0] >= 3)))
        rows.sort(key=lambda r: (r['food4'], r['p']['coastal'], r['p']['fresh'], r['ham4'], r['com4']), reverse=True)
        rows.sort(key=lambda r: (r['food4'], r['p']['coastal'], r['p']['fresh'], r['ham4'], r['com4']), reverse=True)
        return rows

    def sites(self):
        """Every plot where the seat could found a city now (CvPlayer::canFound), described by its 21 plots as revealed:
        the best four tiles workable now (food first), coast, fresh water, river, hills, resources, plots shared with our
        cities or owned by others, plots not yet revealed, and the distance in plots from our cities."""
        S = self.S
        P = self.plots()
        if P is None: return 'SITES: this state has no map (a DLL before the decision package)'
        seat = S['game']['seat']
        L = [f"SITES, turn {S['game']['turn']}: where the seat can found a city now, from the plots revealed. Each site's 21 plots: the four",
             "best tiles workable now (each at its best yield as it is or after one improvement buildable today, food first, before the city's",
             "modifiers), their sums, and what the rest holds. A citizen eats 3 food (FOOD_CONSUMPTION_PER_POPULATION). Sorted by the food of",
             "the four best tiles; a site next to a better one listed is left out. 'unrevealed' plots may hold anything. Tiles our cities",
             "already cover are left out of the four and counted as shared. Improvements count as built once the plot is inside our borders."]
        lv = self.culture_levels()
        if len(lv) > 2:
            L.append(f"A new city's culture claims the plots at culture distance 1 at once ({short(lv[1][1])}) and 'ring2' plots (distance 2) at "
                     f"{short(lv[2][1])}, {lv[2][2]} culture on this speed (CvCity::doPlotCulture, the records' thresholds).")
        own = [(c['x'], c['y']) for c in S['cities']]
        cap = next(((c['x'], c['y']) for c in S['cities'] if c['capital']), own[0] if own else None)
        settlers = [(u['x'], u['y']) for u in S['units'] if self.R.rec(u['type']).get('bFound')]
        rows = self.site_rows()
        shown = []
        for r in rows:
            if any(self.dist(r['xy'], q['xy']) <= 1 for q in shown): continue
            shown.append(r)
            if len(shown) >= 15: break
        if not shown: L.append('\nno plot revealed where a city can be founded now')
        for r in shown:
            p, xy = r['p'], r['xy']
            where = []
            if cap: where.append(f"{self.dist(xy, cap)} from the capital")
            if own: where.append(f"{min(self.dist(xy, c) for c in own)} from our nearest city")
            if settlers: where.append(f"{min(self.dist(xy, u) for u in settlers)} from our nearest settler")
            centre = f"{p['terrain']}{' hills' if p['kind'] == 'h' else ''}{' ' + p['feature'] if p['feature'] else ''}"
            flags = ', '.join(x for x in ('COAST' if p['coastal'] else 'inland', 'river' if p['river'] else '', 'fresh water' if p['fresh'] else 'no fresh water') if x)
            L.append(f"\n({xy[0]},{xy[1]}) {centre}: {flags}; {', '.join(where)}")
            L.append(f"  best four now: food {r['food4']} hammers {r['ham4']} commerce {r['com4']}: " +
                     ', '.join(f"({q[0]},{q[1]}) {y[0]}/{y[1]}/{y[2]}" + (f" {b} {tu}t" if b else '') + (' ring2' if ring > 1 else '') for y, q, b, tu, ring in [(t[0], t[1], t[2], self.best_now(t[3])[2], t[4]) for t in r['top']]))
            L.append(f"  tiles of 3+ food now: {r['n3']}; water plots {r['water']}; resources: {', '.join(r['res']) or 'none seen'}; "
                     f"shared with our cities {r['shared']}, owned by others {r['foreign']}, unrevealed {r['unrev']}")
        return '\n'.join(L)

    def plans(self):
        """The latest comparison of written plans for this game (fork.py), if any."""
        p = os.path.join(self.dir, '..', 'plans', 'latest.txt') if getattr(self, 'dir', None) else None
        if not p or not os.path.exists(p): return 'PLANS: none run for this game yet (fork.py <game root> <out dir> <plan>...)'
        return open(p).read().rstrip()

    def tech(self):
        S, me = self.S, self.S['me']
        L = [f"TECH, turn {S['game']['turn']}: researching {short(me['research'])}; {len(self.known)} known; ~{self.rate}/turn."]
        L.append('known: ' + ' '.join(short(t) for t in sorted(self.known)))
        prevR = self.prev_set(lambda P: [e['tech'] for e in P['me']['canResearch']])
        L.append('\n== Can research now')
        for e in sorted(me['canResearch'], key=lambda e: e['turns']):
            u = self.R.unlocks(e['tech'])
            L.append(f"  {self.new(e['tech'], {x['tech'] for x in me['canResearch']}, prevR)}{short(e['tech'])} ({e['turns']} turns, cost {self.R.rec(e['tech']).get('iCost')})")
            for k in sorted(u):
                items = sorted(u[k])
                if k == 'units': items = [self.unit_line(x) for x in items]
                else: items = [short(x) for x in items]
                L.append(f"      {k}: {', '.join(items)}")
            # the civics it unlocks, measured on our empire now (civics screen)
            try:
                W = whatif.WhatIf(self.R, S)
                for cv in sorted(u.get('civics', [])):
                    r = W.civic(cv)
                    d = r['total']
                    L.append(f"      civic {short(cv)} instead of {short(r['held'])}, on our empire now: food {d[0]:+d} hammers {d[1]:+d} commerce {d[2]:+d}, happy {sum(r['happy'].values()):+d}"
                             + (f"; also {'; '.join(r['other'][:3])}" if r['other'] else ''))
            except ValueError:
                pass
            # what it changes on our tiles: builds it opens on them, and its yield changes to improvements we have
            opened = {}
            for c in S['cities']:
                for p in c['plots']:
                    for b in p.get('builds') or []:
                        if b.get('needs') == [e['tech']] and b.get('stages'):
                            opened.setdefault(short(b['build']), []).append(f"({p['x']},{p['y']}) " + '/'.join(map(str, b['stages'][0]['yield'])))
            for b, where in sorted(opened.items()):
                L.append(f"      on our tiles: {b} possible on {len(where)}: {', '.join(where[:6])}")
            have = {}
            for c in S['cities']:
                for p in c['plots']:
                    if p.get('improvement'): have[p['improvement']] = have.get(p['improvement'], 0) + (1 if p.get('worked') else 0)
            for imp, worked in sorted(have.items()):
                for tc in (self.R.rec(imp).get('TechYieldChanges') or []):
                    if isinstance(tc, dict) and tc.get('PrereqTech') == e['tech']:
                        L.append(f"      our {short(imp)} tiles get {'/'.join(map(str, tc.get('TechYields') or []))} each ({worked} worked)")
        # major unlocks ahead
        L.append('\n== Ahead: civics, our own units and buildings, religions, wonders (path from what we know, turns at the current rate)')
        targets = []
        for t, (kind, r) in self.R.recs.items():
            if kind == 'CivicInfo': targets.append(('civic', t, r.get('TechPrereq')))
            elif kind == 'ReligionInfo': targets.append(('religion', t, r.get('TechPrereq')))
            elif kind == 'UnitInfo' and t in self.myUnits: targets.append(('our unit', t, r.get('PrereqTech')))
            elif kind == 'BuildingInfo' and (t in self.myBuildings or self.R.rec(r.get('BuildingClass') or '').get('iMaxGlobalInstances') == 1): targets.append(('wonder' if t not in self.myBuildings else 'our building', t, r.get('PrereqTech')))
        rows = []
        for kind, t, tech in targets:
            if tech in (None, 'NONE') or tech in self.known: continue
            p = self.tech_path(tech)
            if p is None: continue
            rows.append((self.turns(p), kind, t, tech, p))
        for tu, kind, t, tech, p in sorted(rows)[:60]:
            extra = f" ({self.unit_line(t)})" if kind == 'our unit' else ''
            L.append(f"  ~{tu} turns  {kind} {short(t)}{extra} <- {short(tech)} via {', '.join(short(x) for x in sorted(p))}")
        return '\n'.join(L)

    def cities(self):
        S = self.S
        L = [f"CITIES, turn {S['game']['turn']}"]
        prevB = {}
        for c in (self.P.get('cities') or []): prevB[c['id']] = {b['type'] for b in c['canBuild']} | {u['type'] for u in c['canTrain']}
        for c in S['cities']:
            yr, cr = c['yieldRate'], c['commerceRate']
            L.append(f"\n== {c['id']} {c['name']} ({c['x']},{c['y']}){' CAPITAL' if c['capital'] else ''}  pop {c['pop']}  food {c['food']}/{c['growthThreshold']} ({c['foodDiff']:+d}, grows in {c['foodTurns']})")
            L.append(f"  yields food {yr[0]} hammers {yr[1]} commerce {yr[2]}; gold {cr[0]} research {cr[1]} culture {cr[2]} espionage {cr[3]}; maintenance {c['maintenance']}; trade routes {c['tradeRoutes']}")
            L.append(f"  happy {c['happy']} unhappy {c['unhappy']} angry {c['angry']}; health {c['goodHealth']}/{c['badHealth']}; culture {c['culture']}/{c['cultureThreshold']} ({short(c['cultureLevel'])}); revolution index {c['revolutionIndex']}; defence {c['defense']}%{' DISORDER' if c['disorder'] else ''}")
            lim = whatif.limits(c)
            if lim:
                beyond = lambda v: f"size {v}" if v is not None else f"none up to size {lim['sizes'][-1]['pop']}"
                L.append(f"  next sizes (the game's numbers with more citizens, all else as now): first angry citizen at {beyond(lim['firstAngry'])}; "
                         f"first health penalty at {beyond(lim['firstUnhealthy'])}; " +
                         ', '.join(f"size {x['pop']} needs {x['threshold']} food to grow, eats {x['eats']}" for x in lim['sizes'][:4]))
            L.append(f"  religions: {' '.join(short(r) for r in c['religions']) or 'none'}; buildings: {' '.join(short(b) for b in c['buildings']) or 'none'}; specialists: {c['specialists'] or 'none'}")
            if 'hurry' in c:
                L.append("  hurry now: " + (', '.join(f"{short(h['type'])} ({h['gold']} gold, {h['population']} pop)" for h in c['hurry']) or 'none')
                         + "; specialists that can be added: " + (' '.join(short(x) for x in c.get('specialistsAddable', [])) or 'none')
                         + "; processes: " + (' '.join(short(x) for x in c.get('canMaintain', [])) or 'none'))
            L.append('  queue: ' + (' '.join(e['item'] + (f"({e['turns']})" if 'turns' in e else '') for e in c['queue']) or 'EMPTY')
                     + (f"; production {c['production']}/{c['productionNeeded']}, +{c['productionDiff']}/turn"
                        + (f" (hammers {c['hammersDiff']}, the rest is the food surplus: a food-production item)" if c.get('foodProduction') else '')
                        if 'production' in c and c['queue'] else ''))
            L.append('  plots (x,y food/hammers/commerce, W = worked):')
            for p in sorted(c['plots'], key=lambda p: (-p['worked'], -(p['yield'][0] * 3 + p['yield'][1] * 2 + p['yield'][2]))):
                tags = ' '.join(x for x in (p.get('bonus') and short(p['bonus']), p.get('improvement') and short(p['improvement']), p.get('feature') and short(p['feature']), short(p['terrain']) + ('-hills' if p['hills'] else '') + ('-river' if p['river'] else '')) if x)
                own = '' if p['owner'] == S['game']['seat'] else ('  unowned' if p['owner'] < 0 else f"  owner {self.player_name(p['owner'])}")
                L.append(f"    {'W' if p['worked'] else ' '} ({p['x']},{p['y']}) {p['yield'][0]}/{p['yield'][1]}/{p['yield'][2]} {tags}{own}")
            nb = prevB.get(c['id'])
            L.append('  can train:')
            for u in c['canTrain']:
                need = f", needs {u['needed']}" + (', eats the food surplus' if u.get('food') else '') if 'needed' in u else ''
                L.append(f"    {'+' if nb is not None and u['type'] not in nb else ' '}{self.unit_line(u['type'])} ({u['turns']} turns{need}): {self.R.effects(u['type'], 8, rev=False)}")
            L.append('  can build:')
            for b in c['canBuild']:
                need = f", needs {b['needed']}" if 'needed' in b else ''
                L.append(f"    {'+' if nb is not None and b['type'] not in nb else ' '}{short(b['type'])} ({b['turns']} turns{need}): {self.R.effects(b['type'], 10, rev=False)}")
        return '\n'.join(L)

    def military(self):
        S = self.S
        L = [f"MILITARY, turn {S['game']['turn']}"]
        L.append('\n== Threats (units seen within 3 plots of a city)')
        for t in self.threats(): L.append(('  ! ' if t[3] else '    ') + t[4])
        L.append('\n== Own units by plot')
        plots = {}
        for u in S['units']: plots.setdefault((u['x'], u['y']), []).append(u)
        for (x, y), us in sorted(plots.items()):
            L.append(f'  ({x},{y}):')
            for u in us:
                st = u.get('mission') and short(u['mission']) + (f"->({u.get('toX')},{u.get('toY')})" if 'toX' in u else '') or u.get('activity', '')
                L.append(f"    {u['id']} {short(u['type'])} str{u['str']} hp{u['hp']} mv{u['moves']}/{u['maxMoves']} xp{u['xp']} lvl{u['level']} {st}{' automated' if u.get('automated') else ''}"
                         f"{' promotions: ' + ' '.join(short(p) for p in u['promotions']) if u['promotions'] else ''}"
                         f"{'  READY: ' + ' '.join(short(p) for p in u['promoOptions']) if u['promoOptions'] else ''}"
                         f"{'  upgrade: ' + ' '.join(short(x['to']) + '/' + str(x['price']) for x in u['upgrades']) if u['upgrades'] else ''}")
        L.append('\n== Foreign units seen')
        fp = {}
        for u in S['foreignUnits']: fp.setdefault((u['x'], u['y']), []).append(u)
        for (x, y), us in sorted(fp.items()):
            L.append(f"  ({x},{y}){' in our land' if us[0]['inOurLand'] else ''}: " + ', '.join(f"{self.player_name(u['owner'])}{' WAR' if u['atWar'] else ''} {short(u['type'])} str{u['str']} hp{u['hp']}" for u in us))
        L.append('\nOrders: odds <unit> <x> <y> (the game\'s combat odds against the best defender there)')
        return '\n'.join(L)

    def world(self):
        S, g = self.S, self.S['game']
        L = [f"WORLD, turn {g['turn']}: speed {short(g['speed'])}; options {' '.join(short(o) for o in g['options'])}; victories {' '.join(short(v) for v in g['victories'])}"]
        L.append('\n== Ranking (players we know)')
        rows = sorted([(p['score'], self.player_name(p['id']), p['power'], p['cities']) for p in S['players']] + [(S['me']['score'], 'US', S['me']['power'], S['me']['cities'])], reverse=True)
        for sc, n, pw, ci in rows: L.append(f'  {n}: score {sc}, power {pw}, cities {ci}')
        L.append('\n== Religions')
        for r in S['religions']:
            if r['founded']:
                holy = f"holy city ({r['holyX']},{r['holyY']}) of {self.player_name(r.get('holyOwner', -1))}" if 'holyX' in r else 'holy city not seen'
                L.append(f"  {short(r['religion'])}: founded turn {r['turn']}, {holy}")
            else:
                p = self.tech_path(r['tech']) if r['tech'] not in (None, 'NONE') else None
                L.append(f"  {short(r['religion'])}: not founded; tech {short(r['tech'])}" + (f" (~{self.turns(p)} turns for us)" if p is not None else ' (impossible for us)'))
        L.append('\n== World wonders built')
        for w in S['wonders'] or []: L.append(f"  {short(w['wonder'])}: {self.player_name(w['owner']) if 'owner' in w else 'unknown'}" + (f" at ({w['x']},{w['y']})" if 'x' in w else ''))
        if not S['wonders']: L.append('  none')
        L.append('\n== Foreign cities known')
        for c in S['foreignCities']: L.append(f"  {self.player_name(c['owner'])} {c['name']} ({c['x']},{c['y']})" + (f" size {c['size']} def {c['defense']}%" if 'size' in c else ''))
        return '\n'.join(L)


def main():
    records, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    st = load_state(d, n)
    if st is None: sys.exit(f'no state.{n}.json in {d}')
    prev = None
    for m in range(n - 1, -1, -1):
        prev = load_state(d, m)
        if prev is not None and prev['game']['turn'] < st['game']['turn']: break
    sc = Screens(Rules(records), st, prev)
    sc.dir = d
    out = os.path.join(d, f'screens.{n}')
    os.makedirs(out, exist_ok=True)
    texts = {}
    for name in ('overview', 'diplomacy', 'civics', 'tiles', 'sites', 'plans', 'tech', 'cities', 'military', 'world'):
        texts[name] = getattr(sc, name)()
        open(os.path.join(out, name + '.txt'), 'w').write(texts[name] + '\n')
    try:
        import picture
        texts['digest'] = picture.Picture(sc.R, st, d).digest()
    except Exception as ex:
        texts['digest'] = f'DIGEST unavailable: {type(ex).__name__}: {ex}'
    open(os.path.join(out, 'digest.txt'), 'w').write(texts['digest'] + '\n')
    try:
        import operations
        texts['operations'] = operations.Operations(sc.R, st, d).text()
    except Exception as ex:
        texts['operations'] = f'OPERATIONS unavailable: {type(ex).__name__}: {ex}'
    open(os.path.join(out, 'operations.txt'), 'w').write(texts['operations'] + '\n')
    try:
        import war
        texts['war'] = war.War(sc.R, st, d).text()
    except Exception as ex:
        texts['war'] = f'WAR unavailable: {type(ex).__name__}: {ex}'
    open(os.path.join(out, 'war.txt'), 'w').write(texts['war'] + '\n')
    try:
        import army
        texts['army'] = army.Army(sc.R, st, d).text()
    except Exception as ex:
        texts['army'] = f'ARMY unavailable: {type(ex).__name__}: {ex}'
    open(os.path.join(out, 'army.txt'), 'w').write(texts['army'] + '\n')
    try:
        import choose
        texts['choose'] = choose.Choose(sc.R, st, d).text()
    except Exception as ex:
        texts['choose'] = f'CHOOSE unavailable: {type(ex).__name__}: {ex}'
    open(os.path.join(out, 'choose.txt'), 'w').write(texts['choose'] + '\n')
    try:
        import reach
        texts['reach'] = reach.Reach(sc.R, st, d).text()
    except Exception as ex:
        texts['reach'] = f'REACH unavailable: {type(ex).__name__}: {ex}'
    open(os.path.join(out, 'reach.txt'), 'w').write(texts['reach'] + '\n')
    try:
        import render
        render.render(sc.R, st, d, os.path.join(out, 'region.png'))
    except Exception as ex:
        open(os.path.join(out, 'region.error.txt'), 'w').write(f'{type(ex).__name__}: {ex}\n')
    print(texts['overview'])
    print()
    print(texts['digest'])
    print(f'(screens in {out})')


if __name__ == '__main__':
    main()
