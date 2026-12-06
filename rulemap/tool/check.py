#!/usr/bin/env python3
"""Step 3 of the rule map (DESIGN.md section 9): the map's answers against the game's, in saved states.

usage: check.py <map dir> <state.json>...

Checks, each with its rules beside its code below: train (this docstring), promote, build, defense, maintenance, growth,
birth, cost, plot builds, combat.
Each prints how many states it compared, how many agree, every difference with its first state, and its coverage: the
rules that alone decided a result in these states (a wrong rule shows there; the others are not tested by them) and
what was open.

train: for each of our cities in a state, the units the map says the city can train must equal the game's canTrain
list in the state (exported by HarnessPlay.cpp from CvCity::canTrain(eUnit) with the default arguments).

The map side applies the edges and attributes CvCity::canTrain reads, as the code at commit ede81881b7de has them
(written by hand from the code, each rule with its function; the fields are those codemap's closure of canTrain
reads, see README.md):
  CvPlayer::canTrain   the civilization's unit for the class (CivilizationInfo Units, else UnitClassInfo DefaultUnit);
                       iCost != -1; PrereqTech and every TechTypes known; ForceObsoleteTech not known; MaxStartEra >=
                       start era; PrereqGameOption set, NotGameOption not set; PrereqOrCivics: one of their techs known
                       and one of them held; StateReligion = ours; bStateReligion: a state religion; bFound under One
                       City Challenge, bSpy or iEspionagePoints under No Espionage; iMaxPlayerInstances against our
                       units of the class plus train orders of it queued in our cities.
  CvCity::canTrain     not every upgrade path of the unit trainable here (allUpgradesAvailable: a unit whose upgrade
                       classes all lead to units the city can train, directly or further up, is not offered); no
                       ForceObsoleteUnitClasses class (or its upgrades) trainable (isForceObsoleteUnitClassAvailable).
  CvCity::isPlotTrainable  bStateReligion: the city has the state religion; PrereqBuildingClasses held unless the
                       override tech is known or the era reached; PrereqBuilding held unless its special building is
                       not required under our civics.
  CvPlot::canTrain     bPrereqReligion: no religion in the city; PrereqReligion in the city; PrereqCorporation active;
                       bPrereqBonuses: sea units need an adjacent water area with resources, land units an area
                       without; sea units need an adjacent water plot whose area has iMinAreaSize tiles (isCoastalLand),
                       land units a land area of that size. Areas come from the state's map export (area id per plot):
                       an area's size and resources are known when it is closed in the export (every neighbour of its
                       plots exported), and resources only as revealed (CvArea counts hidden ones too: open); HolyCity;
                       BonusType and one of PrereqBonuses in the city (the player's resource list stands in for the
                       city's: reported open where the state marks a city not connected to the capital; a resource a
                       building here blocks, or a corporation gives the city, is not in the state: see city_bonuses).
Not in the state, so not applied and reported as open where they matter: SpecialUnitType validity
(CvGame::isSpecialUnitValid), nukes, inquisition conditions, global and team instance counts.
USE_CAN_TRAIN_CALLBACK and USE_CANNOT_TRAIN_CALLBACK are 0 (map/defines.tsv): Python is not asked.
"""
import collections, csv, json, os, sys

csv.field_size_limit(10 ** 9)
MAP, STATES = sys.argv[1], [x for x in sys.argv[2:] if not x.startswith('--records=')]
# --records=<records.json>: the records the map was built from, for the combat records comparison (last section)
RECORDS = next((x.split('=', 1)[1] for x in sys.argv[2:] if x.startswith('--records=')), None)
NODE, TYPE = {}, {}
for r in csv.DictReader(open(os.path.join(MAP, 'nodes.tsv')), delimiter='\t'):
    NODE[r['node']] = json.loads(r['attributes']); TYPE[r['node']] = r['record_type']
E = collections.defaultdict(lambda: collections.defaultdict(list))
for r in csv.DictReader(open(os.path.join(MAP, 'edges.tsv')), delimiter='\t'):
    E[r['source']][r['field']].append((r['target'], json.loads(r['value']) if r['value'] else None))
# in the game's order (EraTypes: the record's index as the game loaded it); nodes.tsv is sorted by name, which puts
# ERA_FUTURE before ERA_INDUSTRIAL
ERA = sorted((n for n in NODE if TYPE[n] == 'EraInfo'), key=lambda n: NODE[n]['_index'])


def a(n, f, d=None): return NODE.get(n, {}).get(f, d)
def t(n, f): return [x for x, _ in E[n][f]]
def one(n, f): v = t(n, f); return v[0] if v else None


def civ_unit(civ, cls):
    for c, v in E[civ]['Units']:
        if c == cls: return (v or {}).get('also', [None])[0]
    return one(cls, 'DefaultUnit')


def player_fails(S, u, open_):
    """The rules of CvPlayer::canTrain that fail, all of them (empty: the player can train the unit)."""
    f = []
    me, g = S['me'], S['game']
    techs, civics = set(me['techs']), set(me['civics'].values())
    cls = one(u, 'Class')
    if civ_unit(me['civ'], cls) != u: return ['not the civilization\'s unit']
    if a(u, 'iCost', 0) == -1: f.append('iCost -1')
    opts = set(g.get('options', []))
    if 'GAMEOPTION_ONE_CITY_CHALLENGE' in opts and a(u, 'bFound'): f.append('one city challenge')
    if 'GAMEOPTION_NO_ESPIONAGE' in opts and (a(u, 'bSpy') or a(u, 'iEspionagePoints', 0) > 0): f.append('no espionage')
    if one(u, 'PrereqTech') and one(u, 'PrereqTech') not in techs: f.append('PrereqTech')
    if one(u, 'MaxStartEra') and ERA.index(g['startEra']) > ERA.index(one(u, 'MaxStartEra')): f.append('MaxStartEra')
    if one(u, 'ForceObsoleteTech') in techs: f.append('ForceObsoleteTech')
    if one(u, 'PrereqGameOption') and one(u, 'PrereqGameOption') not in opts: f.append('PrereqGameOption')
    if one(u, 'NotGameOption') in opts: f.append('NotGameOption')
    oc = t(u, 'PrereqOrCivics')
    if oc and not any(one(c, 'TechPrereq') in techs for c in oc): f.append('PrereqOrCivics tech')
    if any(x not in techs for x in t(u, 'TechTypes')): f.append('TechTypes')
    if one(u, 'StateReligion') and one(u, 'StateReligion') != me.get('stateReligion'): f.append('StateReligion')
    # class instance limits: ours counted from the state; global and team counts are not in it
    mp = a(cls, 'iMaxPlayerInstances', -1)
    if mp is not None and mp >= 0:
        # CvPlayer::isUnitClassMaxedOut(class, getUnitClassMaking): units of the class plus train orders of it queued
        # in our cities (CvCity::pushOrder counts each queued order); queue items carry the unit's name without UNIT_
        have = sum(1 for x in S['units'] if one(x['type'], 'Class') == cls)
        making = sum(1 for cc in S['cities'] for q in cc.get('queue', [])
                     if one('UNIT_' + str(q.get('item', '')), 'Class') == cls or one(str(q.get('item', '')), 'Class') == cls)
        if have + making >= mp: f.append('player instances')
    if a(cls, 'iMaxGlobalInstances', -1) not in (None, -1) or a(cls, 'iMaxTeamInstances', -1) not in (None, -1):
        open_.add('global or team instance limit')
    if oc and not (set(oc) & civics): f.append('PrereqOrCivics held')
    if a(u, 'bStateReligion') and me.get('stateReligion') in (None, 'NONE'): f.append('bStateReligion: no state religion')
    if one(u, 'Special'): open_.add('special unit validity')
    if a(u, 'iNukeRange', -1) not in (None, -1): open_.add('nukes')
    if a(u, 'bInquisitor'): open_.add('inquisition conditions')
    return f


def areas(S):
    """Per area id in the state's map export: (plots exported, resources seen, closed): closed when every exported
    plot of the area has all its neighbours exported, so the count is the area's size."""
    if '_areas' in S: return S['_areas']
    M = S['map']; P = {(p[0], p[1]): p for p in M['plots']}
    out = {}
    for (x, y), p in P.items():
        n, b, cl = out.get(p[18], (0, 0, True))
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                xx, yy = x + dx, y + dy
                if M.get('wrapX'): xx %= M['w']
                if M.get('wrapY'): yy %= M['h']
                if 0 <= xx < M['w'] and 0 <= yy < M['h'] and (xx, yy) not in P: cl = False
        out[p[18]] = (n + 1, b + (1 if p[6] else 0), cl)
    S['_areas'] = out
    return out


_SCN, PBSCN = {}, collections.Counter()
def scenario_areas(path):
    """The water and land areas of the game's scenario map (game.json 'scenario', PLOT lines: plot type 3 is water), as
    CvMap::calculateAreas forms them: water plots join through their edges only, land plots also through corners (the
    rule that gives every area id of the g10 and g11 exports, 126 areas, with no mismatch). Returns (plot -> area,
    sizes, plot -> water) or None when the game has no scenario. The map export's revealed plots are checked against it
    (scenario_fits) before it is used: a plot's water could change in play (CvGame::doGlobalWarming with GW_MOD_ENABLED,
    Python)."""
    gj = os.path.join(os.path.dirname(os.path.dirname(path)), 'game.json')
    try: scn = json.load(open(gj)).get('scenario')
    except (OSError, ValueError): return None
    if not scn or not os.path.exists(scn): return None
    if scn in _SCN: return _SCN[scn]
    W, BON = {}, {}
    for l in open(scn):
        if l.startswith('PLOT '):
            f = l.split(); W[(int(f[1]), int(f[2]))] = f[3] == '3'
            if len(f) > 7 and f[7] != '-': BON[(int(f[1]), int(f[2]))] = f[7]
    E4 = ((1, 0), (-1, 0), (0, 1), (0, -1)); E8 = E4 + ((1, 1), (1, -1), (-1, 1), (-1, -1))
    comp, size = {}, []
    for s0 in W:
        if s0 in comp: continue
        cid, st, n, w = len(size), [s0], 0, W[s0]
        comp[s0] = cid
        while st:
            x, y = st.pop(); n += 1
            for dx, dy in (E4 if w else E8):
                q = (x + dx, y + dy)
                if q in W and q not in comp and W[q] == w: comp[q] = cid; st.append(q)
        size.append(n)
    nbon = collections.Counter(comp[q] for q in BON)
    _SCN[scn] = (comp, size, W, BON, nbon)
    return _SCN[scn]


def scenario_fits(S, sa):
    """The scenario's areas agree with the export where it shows the map: every revealed plot's water as in the
    scenario, each export area one scenario area and the reverse, and an export area closed in the export of the
    scenario area's size."""
    comp, size, W = sa[:3]
    ida, cida = collections.defaultdict(set), collections.defaultdict(set)
    for p in S['map']['plots']:
        if (p[0], p[1]) not in W or W[(p[0], p[1])] != (p[3] == 'w'): return False
        ida[p[18]].add(comp[(p[0], p[1])]); cida[comp[(p[0], p[1])]].add(p[18])
    if any(len(v) > 1 for v in ida.values()) or any(len(v) > 1 for v in cida.values()): return False
    return all(not cl or size[next(iter(ida[k]))] == n for k, (n, _, cl) in areas(S).items())


def water_areas_next_to(S, c):
    P = {(p[0], p[1]): p for p in S['map']['plots']}
    ids = set()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            p = P.get((c['x'] + dx, c['y'] + dy))
            if p and (dx or dy) and p[3] == 'w': ids.add(p[18])
    return ids


_GFIT, AREASCN = {}, collections.Counter()
def game_scenario(path):
    """For a state without the map export: (the scenario's areas (scenario_areas), resources fit) when the game's states
    that have the export all fit them (scenario_fits; at least one), else None. Areas change only with a plot's water or
    land. Resources fit when every resource those exports show is the scenario's on its plot (resources can still come
    or go between those states: the count is read, not checked, for the turns between)."""
    d = os.path.dirname(path or '')
    if d in _GFIT: return _GFIT[d]
    sa = scenario_areas(path) if path else None
    ok, n, bon_ok = sa, 0, None
    if sa:
        for f in sorted(os.listdir(d)):
            if not (f.startswith('state.') and f.endswith('.json')): continue
            try: T = json.load(open(os.path.join(d, f)))
            except Exception: continue
            if not (T.get('map') or {}).get('plots') or len(T['map']['plots'][0]) < 19: continue
            n += 1
            if not scenario_fits(T, sa): ok = None; break
            # resources: every resource the export shows (revealed) is the scenario's on that plot
            if bon_ok is not False and any(p[6] and sa[3].get((p[0], p[1])) != 'BONUS_' + p[6] for p in T['map']['plots']): bon_ok = False
            elif bon_ok is None: bon_ok = True
    _GFIT[d] = (ok, bool(bon_ok)) if n and ok else None
    return _GFIT[d]


def scenario_sizes_next_to(sa, c):
    """The sizes of the scenario's water areas next to the city's plot, and the size of its land area."""
    comp, size, W = sa[:3]
    ws = {size[comp[(c['x'] + dx, c['y'] + dy)]] for dx in (-1, 0, 1) for dy in (-1, 0, 1)
          if (dx or dy) and W.get((c['x'] + dx, c['y'] + dy))}
    return ws, size[comp[(c['x'], c['y'])]] if (c['x'], c['y']) in comp else None


def coastal(S, c):
    for p in c['plots']:
        if abs(p['x'] - c['x']) <= 1 and abs(p['y'] - c['y']) <= 1 and (p['x'], p['y']) != (c['x'], c['y']):
            if TYPE.get(p.get('terrain')) == 'TerrainInfo' and a(p['terrain'], 'bWater'): return True
    return False


def city_bonuses(S, c):
    """The resources CvCity::hasBonus finds in city c, as far as the state gives them: (set, exact).
    The state's list is the player's (CvPlayer::getNumAvailableBonuses: the capital's plot group, CvPlayer.cpp:5826-5833);
    the city's count is its own plot group's, less a resource a building here blocks, plus corporation resources
    (CvCity::getNumBonuses, CvCity.cpp:11130-11135). The two plot groups are the same only for a city connected to the
    capital. The player's list stands in for every city; for a city the state marks not connected (and every city of a
    player without a capital, whose list is empty) exact is False and the rules it decides are reported open. Taking
    such a resource as present instead offers the unit and then refuses the units it upgrades from (allUpgradesAvailable),
    which made more city states differ (20 against 8). States written before connectedToCapital was exported are taken as
    connected."""
    return {b['bonus'] for b in S['me'].get('bonuses', [])}, c.get('connectedToCapital') is not False


def bonus_fails(cb, one_of, prereqs, f, open_):
    """The resource rules: the bonus `one_of` (rule name, bonus) and one of `prereqs` (each may be empty) in the city's
    resources `cb` (city_bonuses)."""
    if not one_of and not prereqs: return
    bon, exact = cb
    n = len(f)
    if one_of and one_of[1] not in bon: f.append(one_of[0])
    if prereqs and not (set(prereqs) & bon): f.append('PrereqBonuses')
    if not exact and len(f) > n: open_.add('resources of a city not connected to the capital (the player\'s list taken)')


def plot_fails(S, c, u, open_):
    """The rules of CvPlot::canTrain that fail (empty: the plot allows the unit)."""
    f = []
    rel = set(c.get('religions', []))
    bon = city_bonuses(S, c)
    if a(u, 'bPrereqReligion') and rel: f.append('bPrereqReligion')
    if one(u, 'PrereqReligion') and one(u, 'PrereqReligion') not in rel: f.append('PrereqReligion')
    if one(u, 'PrereqCorporation'):   # CvPlot::canTrain: the city's isActiveCorporation (CvPlot.cpp:10319-10324): it has the
        # corporation (exported since play-main23) and the player's corporation is active (not exported: open)
        if 'corporations' in c and one(u, 'PrereqCorporation') not in c['corporations']: f.append('PrereqCorporation')
        else: open_.add('corporation')
    sea = one(u, 'Domain') == 'DOMAIN_SEA'
    if 'map' not in S or not S['map'].get('plots') or len(S['map']['plots'][0]) < 19:
        # an older state without the map export (area ids): coastal from the city's plots, areas open
        if sea and not coastal(S, c): f.append('sea unit, not coastal')
        gs = game_scenario(S.get('_path')); sa = gs[0] if gs else None
        mn = a(u, 'iMinAreaSize', -1)
        if a(u, 'bPrereqBonuses'):
            if sea and gs and gs[1]:
                # CvPlot::canTrain (CvPlot.cpp:10327-10353): a water area next to the city holds a resource (all, hidden too)
                comp, nbon = sa[0], sa[4]; AREASCN['train, resources'] += 1
                if not any(nbon[comp[(c['x'] + dx, c['y'] + dy)]] for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                           if (dx or dy) and sa[2].get((c['x'] + dx, c['y'] + dy))): f.append('bPrereqBonuses')
            else: open_.add('areas (no map export in this state)')
        if mn not in (None, -1) and not sa: open_.add('areas (no map export in this state)')
        elif mn not in (None, -1):
            ws, land = scenario_sizes_next_to(sa, c); AREASCN['train'] += 1
            if sea and not any(z >= mn for z in ws): f.append('iMinAreaSize (water)')
            if not sea and land is not None and land < mn: f.append('iMinAreaSize (land)')
        bonus_fails(bon, one(u, 'BonusType') and ('BonusType', one(u, 'BonusType')), t(u, 'PrereqBonuses'), f, open_)
        return f
    A = areas(S)
    P = {(p[0], p[1]): p for p in S['map']['plots']}
    if a(u, 'bPrereqBonuses'):
        if sea:
            ws = water_areas_next_to(S, c)
            if not any(A[i][1] > 0 for i in ws):
                if any(not A[i][2] for i in ws): open_.add('water area not closed in the export')
                open_.add('resources not yet revealed')
                f.append('bPrereqBonuses')
        else:
            mine = P.get((c['x'], c['y']))
            if mine and A[mine[18]][1] > 0: f.append('bPrereqBonuses')
    mn = a(u, 'iMinAreaSize', -1)
    if sea:
        ws = water_areas_next_to(S, c)
        if not ws: f.append('sea unit, no water next to the city')
        elif mn not in (None, -1) and not any(A[i][0] >= mn for i in ws):
            if all(A[i][2] for i in ws): f.append('iMinAreaSize (water)')
            open_.add('water area size (area not closed in the export)')
    elif mn not in (None, -1):
        mine = P.get((c['x'], c['y']))
        if mine and A[mine[18]][0] < mn:
            if A[mine[18]][2]: f.append('iMinAreaSize (land)')
            else: open_.add('land area size (area not closed in the export)')
    if one(u, 'HolyCity'):   # the city is the religion's holy city (CvPlot.cpp:10410-10412); the export carries it since play-main23
        if 'holyCityOf' not in c: open_.add('holy city')
        elif one(u, 'HolyCity') not in c['holyCityOf']: f.append('HolyCity')
    bonus_fails(bon, one(u, 'BonusType') and ('BonusType', one(u, 'BonusType')), t(u, 'PrereqBonuses'), f, open_)
    return f


def cityplot_fails(S, c, u):
    """The rules of CvCity::isPlotTrainable that fail (empty: the city allows the unit)."""
    f = []
    me = S['me']
    have = set(c.get('buildings', []))
    if a(u, 'bStateReligion') and me.get('stateReligion') not in (None, 'NONE') and me['stateReligion'] not in c.get('religions', []): f.append('bStateReligion: not in the city')
    for bc, v in E[u]['PrereqBuildingClasses']:
        v = v or {}
        rest = v.get('value') if 'value' in v else v
        if rest is not None and not (rest or {}).get('bPrereq', True): continue
        also = v.get('also', [])
        ot = next((x for x in also if TYPE.get(x) == 'TechInfo'), None)
        oe = next((x for x in also if TYPE.get(x) == 'EraInfo'), None)
        if ot and ot in me['techs']: continue
        if oe and ERA.index(me['era']) >= ERA.index(oe): continue
        b = civ_building(me['civ'], bc)
        if b not in have: f.append('PrereqBuildingClasses'); break
    pb = one(u, 'PrereqBuilding')
    if pb and pb not in have:
        sb = one(pb, 'SpecialBuildingType')
        if not sb or not any(sb in t(cv, 'SpecialBuildingNotRequireds') for cv in me['civics'].values()): f.append('PrereqBuilding')
    return f


def civ_building(civ, bc):
    for c, v in E[civ]['Buildings']:
        if c == bc: return (v or {}).get('also', [None])[0]
    return one(bc, 'DefaultBuilding')


def train_fails(S, c, u, open_, memo, ignore_upgrades=False):
    """The rules of CvCity::canTrain that fail, all of them (empty: the city can train the unit)."""
    f = player_fails(S, u, open_)
    if f and f[0] == "not the civilization's unit": return f
    if not ignore_upgrades and all_upgrades(S, c, u, open_, memo, 0): f.append('allUpgradesAvailable')
    f += plot_fails(S, c, u, open_)
    if force_obsolete(S, c, u, open_, memo): f.append('ForceObsoleteUnitClasses')
    f += cityplot_fails(S, c, u)
    return f


def can_train(S, c, u, open_, memo, ignore_upgrades=False):
    key = (u, ignore_upgrades)
    if key in memo: return memo[key]
    memo[key] = False  # cycle guard
    ok = not train_fails(S, c, u, open_, memo, ignore_upgrades)
    memo[key] = ok
    return ok


def all_upgrades(S, c, u, open_, memo, depth):
    """CvCity::allUpgradesAvailable: a unit (not NO_UNIT) when every upgrade path ends in a unit trainable here."""
    if depth > 400: return None
    found = avail = unavail = False
    best = None
    for uc in t(u, 'UnitClassUpgrades'):
        lu = civ_unit(S['me']['civ'], uc)
        if lu:
            found = True
            r = all_upgrades(S, c, lu, open_, memo, depth + 1)
            if r: best, avail = r, True
            else: unavail = True
    if depth > 0:
        if found and avail: return best
        if can_train(S, c, u, open_, memo, ignore_upgrades=True): return u
    elif found and not unavail:
        return best
    return None


def force_obsolete(S, c, u, open_, memo):
    for fc in t(u, 'ForceObsoleteUnitClasses'):
        lu = civ_unit(S['me']['civ'], fc)
        if not lu: continue
        if can_train(S, c, lu, open_, memo, ignore_upgrades=True): return True
        for uc in t(lu, 'UnitClassUpgrades'):
            l2 = civ_unit(S['me']['civ'], uc)
            if l2 and can_train(S, c, l2, open_, memo, ignore_upgrades=True): return True
    return False


UNITS = [n for n in NODE if TYPE[n] == 'UnitInfo']
tot = collections.Counter()
diffs = collections.Counter()
examples = {}
train_sole = collections.Counter(); train_sole_u = collections.defaultdict(set)
TRAIN_RULES = ("not the civilization's unit", 'HolyCity', 'PrereqCorporation', 'iCost -1', 'one city challenge', 'no espionage', 'PrereqTech', 'MaxStartEra', 'ForceObsoleteTech',
               'PrereqGameOption', 'NotGameOption', 'PrereqOrCivics tech', 'TechTypes', 'StateReligion', 'player instances', 'PrereqOrCivics held',
               'bStateReligion: no state religion', 'allUpgradesAvailable', 'bPrereqReligion', 'PrereqReligion', 'sea unit, not coastal', 'bPrereqBonuses',
               'sea unit, no water next to the city', 'iMinAreaSize (water)', 'iMinAreaSize (land)', 'BonusType', 'PrereqBonuses', 'ForceObsoleteUnitClasses',
               'bStateReligion: not in the city', 'PrereqBuildingClasses', 'PrereqBuilding')
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    S['_path'] = path
    for c in S.get('cities', []):
        if 'canTrain' not in c: continue
        game = {x['type'] for x in c['canTrain']}
        open_, memo = set(), {}
        mine = set()
        for u in UNITS:
            if can_train(S, c, u, open_, memo): mine.add(u); continue
            fl = train_fails(S, c, u, set(), memo)
            if len(fl) == 1: train_sole[fl[0]] += 1; train_sole_u[fl[0]].add(u)
        tot['cities'] += 1
        tot['agree' if mine == game else 'differ'] += 1
        for u in mine - game:
            diffs[('map only', u)] += 1; examples.setdefault(('map only', u), (path, c['name'], S['game']['turn'], sorted(open_)))
        for u in game - mine:
            diffs[('game only', u)] += 1; examples.setdefault(('game only', u), (path, c['name'], S['game']['turn'], sorted(open_)))
print(f"train: {tot['cities']} city states; equal {tot['agree']}, different {tot['differ']}")
print(f"  area sizes from the scenario map in states without the map export (game_scenario: the game's states with the export all fit it): {AREASCN['train']} unit decisions by area size, {AREASCN['train, resources']} by the resources of the water areas next to the city (the scenario's, where every resource the game's exports show is the scenario's)")
for (side, u), n in diffs.most_common():
    p, cn, turn, op = examples[(side, u)]
    print(f'  {side:9s} {u:32s} {n:5d}  first: {p} {cn} turn {turn}; open there: {", ".join(op) or "none"}')
print('  rules that alone kept a unit from a city, city states and distinct units: ' + '; '.join(f'{r} {n} ({len(train_sole_u[r])})' for r, n in train_sole.most_common()))
print('  rules that alone decided nothing in these states (not tested): ' + (', '.join(r for r in TRAIN_RULES if not train_sole[r]) or 'none'))


# ---------------------------------------------------------------------------------------------------------------------
# promote: for each of our units whose state lists promotions it may take (promoOptions, exported by HarnessPlay.cpp as
# the promotions p with CvUnit::canPromote(p, -1), only when CvUnit::isPromotionReady()), the map's set must equal the
# game's. A unit with an empty list is either not ready (experience below CvUnit::experienceNeeded, a rule outside this
# check) or ready with no option; those units are counted, not compared.
# Map side, as the code at commit ede81881b7de has it:
#   CvUnit::canPromote          not bLeader (a leader promotion needs a leader unit; the export passes none).
#   CvUnit::canAcquirePromotion not held; PromotionPrereq held; PromotionPrereqOr1 held, or PromotionPrereqOr2 set and
#                               held (only asked when Or1 is set); TechPrereq known; StateReligionPrereq = our state
#                               religion.
#   CvUnit::isPromotionValid    ::isPromotionValid(p, unit type, true); then a spy unit passes; else the promotion's
#                               iWithdrawalChange + the unit's iWithdrawalProb + the withdrawal of its promotions <=
#                               MAX_WITHDRAWAL_PROBABILITY, iInterceptChange + max(0, iInterceptionProbability + held
#                               intercept) <= MAX_INTERCEPTION_PROBABILITY, iEvasionChange + max(0, iEvasionProbability
#                               + held evasion) <= MAX_EVASION_PROBABILITY. (The extra withdrawal, intercept and evasion
#                               are written only by CvUnit::setHasPromotion, and for withdrawal by a change during combat
#                               that is undone in the same call, CvUnit.cpp:5459-5461: the sums over held promotions.)
#   ::isPromotionValid          a spy type with SS_ENABLED 0 fails; one of the type's FreePromotions passes; no Combat
#                               fails; the promotion's UnitCombats must hold the type's Combat; bOnlyDefensive (not spy)
#                               fails iCityAttack, iWithdrawalChange, iCollateralDamageChange, bBlitz, bAmphib, bRiver,
#                               iHillsAttack; bIgnoreTerrainCost fails iMoveDiscountChange; iMoves 1 fails bBlitz; no
#                               collateral (iCollateralDamage, iCollateralDamageLimit or iCollateralDamageMaxUnits 0)
#                               fails iCollateralDamageChange; iInterceptionProbability 0 (not spy) fails
#                               iInterceptChange; PromotionPrereq valid, and one of the Or prereqs valid, by this rule.
# The team's techs stand in as the state's player techs (me.techs). No Python callback is on this path.
DEF = {r['define']: r['value'] for r in csv.DictReader(open(os.path.join(MAP, 'defines.tsv')), delimiter='\t')}
def dint(k): return int(float(DEF[k]))
PROMOS = [n for n in NODE if TYPE[n] == 'PromotionInfo']
def ucombat(p):  # an entry without bUnitCombat (PROMOTION_ANTIBIOLOGICAL's UnitCombatMod children, records.py rereads.tsv) is read by the DLL as a bool from '35' or '20': false in the harness (engine.cpp isTrue), open in the game's exe
    return {x for x, v in E[p]['UnitCombats'] if (v or {}).get('bUnitCombat')}
def free(ut): return {x for x, v in E[ut]['FreePromotions'] if (v or {}).get('bFreePromotion')}


def type_fails(p, ut):
    """The rules of ::isPromotionValid(p, ut, true) that fail, all of them (empty: valid). The code returns at the
    first; the result is the same, and the full list shows which rule alone decided."""
    spy = a(ut, 'bSpy', False)
    if spy and not dint('SS_ENABLED'): return ['spy without SS_ENABLED']
    if p in free(ut): return []
    f = []
    c = one(ut, 'Combat')
    if c is None: f.append('no Combat')
    elif c not in ucombat(p): f.append('UnitCombats')
    if a(ut, 'bOnlyDefensive', False) and not spy and any(a(p, x, 0) for x in ('iCityAttack', 'iWithdrawalChange', 'iCollateralDamageChange', 'bBlitz', 'bAmphib', 'bRiver', 'iHillsAttack')):
        f.append('bOnlyDefensive')
    if a(ut, 'bIgnoreTerrainCost', False) and a(p, 'iMoveDiscountChange', 0): f.append('bIgnoreTerrainCost')
    if a(ut, 'iMoves', 0) == 1 and a(p, 'bBlitz', False): f.append('iMoves 1 and bBlitz')
    if not (a(ut, 'iCollateralDamage', 0) and a(ut, 'iCollateralDamageLimit', 0) and a(ut, 'iCollateralDamageMaxUnits', 0)) and a(p, 'iCollateralDamageChange', 0):
        f.append('no collateral')
    if not a(ut, 'iInterceptionProbability', 0) and not spy and a(p, 'iInterceptChange', 0): f.append('no interception')
    q = one(p, 'PromotionPrereq')
    if q and type_fails(q, ut): f.append('PromotionPrereq not valid')
    o1, o2 = one(p, 'PromotionPrereqOr1'), one(p, 'PromotionPrereqOr2')
    if (o1 or o2) and not ((o1 and not type_fails(o1, ut)) or (o2 and not type_fails(o2, ut))): f.append('Or prereqs not valid')
    return f


def promote_fails(S, u, p):
    """The rules of CvUnit::canPromote(p, -1) for a ready unit that fail, all of them (empty: the unit may take p)."""
    held = set(u.get('promotions', []))
    f = []
    if a(p, 'bLeader', False): f.append('bLeader')
    if p in held: f.append('held')
    q = one(p, 'PromotionPrereq')
    if q and q not in held: f.append('PromotionPrereq')
    o1, o2 = one(p, 'PromotionPrereqOr1'), one(p, 'PromotionPrereqOr2')
    if o1 and o1 not in held and (not o2 or o2 not in held): f.append('PromotionPrereqOr')
    tq = one(p, 'TechPrereq')
    if tq and tq not in S['me'].get('techs', []): f.append('TechPrereq')
    rq = one(p, 'StateReligionPrereq')
    if rq and rq != S['me'].get('stateReligion'): f.append('StateReligionPrereq')
    ut = u['type']
    f += type_fails(p, ut)
    if a(ut, 'bSpy', False): return f
    s = lambda x: sum(a(h, x, 0) for h in held)
    if a(p, 'iWithdrawalChange', 0) + a(ut, 'iWithdrawalProb', 0) + s('iWithdrawalChange') > dint('MAX_WITHDRAWAL_PROBABILITY'): f.append('withdrawal cap')
    if a(p, 'iInterceptChange', 0) + max(0, a(ut, 'iInterceptionProbability', 0) + s('iInterceptChange')) > dint('MAX_INTERCEPTION_PROBABILITY'): f.append('interception cap')
    if a(p, 'iEvasionChange', 0) + max(0, a(ut, 'iEvasionProbability', 0) + s('iEvasionChange')) > dint('MAX_EVASION_PROBABILITY'): f.append('evasion cap')
    return f


PROMOTE_RULES = ('bLeader', 'held', 'PromotionPrereq', 'PromotionPrereqOr', 'TechPrereq', 'StateReligionPrereq', 'spy without SS_ENABLED', 'no Combat',
                 'UnitCombats', 'bOnlyDefensive', 'bIgnoreTerrainCost', 'iMoves 1 and bBlitz', 'no collateral', 'no interception',
                 'PromotionPrereq not valid', 'Or prereqs not valid', 'withdrawal cap', 'interception cap', 'evasion cap')


pt = collections.Counter(); pdiff = collections.Counter(); pex = {}; rules = collections.Counter(); sole = collections.defaultdict(set); cover = collections.defaultdict(set)
seen = set()
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    for u in S.get('units', []):
        if 'promoOptions' not in u: continue
        key = (u['type'], tuple(sorted(u.get('promotions', []))), tuple(sorted(S['me'].get('techs', []))), S['me'].get('stateReligion'), tuple(sorted(u['promoOptions'])))
        if not u['promoOptions']:
            pt['empty'] += 1; continue
        pt['units'] += 1
        if key in seen: pt['repeat'] += 1
        seen.add(key)
        game = set(u['promoOptions'])
        mine = set()
        for p in PROMOS:
            f = promote_fails(S, u, p)
            if not f: mine.add(p)
            elif len(f) == 1: rules[f[0]] += 1; sole[f[0]].add((u['type'], p))
        pt['equal' if mine == game else 'different'] += 1
        cover['unit type'].add(u['type']); cover['civilization'].add(S['me'].get('civ')); cover['promotion offered'] |= game
        cover['turn'].add(S['game']['turn'])
        for p in mine - game: pdiff[('map only', p)] += 1; pex.setdefault(('map only', p), (path, u['type'], u['id'], S['game']['turn']))
        for p in game - mine: pdiff[('game only', p)] += 1; pex.setdefault(('game only', p), (path, u['type'], u['id'], S['game']['turn']))
print(f"promote: {pt['units']} unit states with options ({len(seen)} distinct by type, promotions, techs, religion and options); "
      f"equal {pt['equal']}, different {pt['different']}; {pt['empty']} unit states with an empty list not compared")
for (side, p), n in pdiff.most_common():
    print(f'  {side:9s} {p:32s} {n:5d}  first: {pex[(side, p)]}')
turns = sorted(cover['turn'])
print(f"  coverage: {len(cover['unit type'])} unit types ({', '.join(sorted(cover['unit type']))}); {len(cover['civilization'])} civilizations; "
      f"turns {turns[0] if turns else '-'} to {turns[-1] if turns else '-'}; {len(cover['promotion offered'])} of {len(PROMOS)} promotions offered")
print('  rules that alone kept a promotion from a unit (a wrong rule would show there), unit states and distinct (unit type, promotion): '
      + '; '.join(f'{r} {n} ({len(sole[r])})' for r, n in rules.most_common()))
print('  rules that alone decided nothing in these states (not tested): ' + (', '.join(r for r in PROMOTE_RULES if not rules[r]) or 'none'))

# ready: the unit's promotionReady flag (CvUnit::isPromotionReady, exported since play-main23) against the map's
# CvUnit::testPromotionReady (CvUnit.cpp:12123-12126): experience >= experienceNeeded() and canAcquirePromotionAny()
# (canPromote without the leader test, CvUnit::canAcquirePromotion). experienceNeeded is calculateExperience(level,
# owner), the Python getExperienceNeeded (the games with the flag run the game's Python: game.json python): level^2 + 1,
# plus (that * the player's level experience modifier + 99) / 100 rounded down (Python 2 integer division;
# CvGameUtils.py:402-415 of the game's Python), the modifier the sum of our traits' iLevelExperienceModifier
# (CvPlayer.cpp:320). The flag is stored: the game sets it at the unit's turn (CvUnit::doTurn, CvUnit.cpp:824), at
# birth, after combat and on promotion; a state written later in the turn may hold an older flag.
_SST = {}
def scenario_start_turn(path):
    """The game turn of the GAME line of the scenario the state's game started from (game.json), else None."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(path)))
    if root not in _SST:
        _SST[root] = None
        try:
            scn = json.load(open(os.path.join(root, 'game.json'))).get('scenario')
            for l in open(scn):
                f = l.split()
                if f and f[0] == 'GAME' and len(f) >= 5: _SST[root] = int(f[4]); break
        except Exception: pass
    return _SST[root]


rt = collections.Counter(); rex = []; rcover = collections.Counter()
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    mod = sum(a(tr, 'iLevelExperienceModifier', 0) for tr in S['me'].get('traits', []))
    for u in S.get('units', []):
        if 'promotionReady' not in u: continue
        # a scenario sets a unit's level and experience after its birth test (HarnessScenario.cpp:243-244), and no
        # CvUnit::doTurn has run at the start turn: the flag of such a unit there is the birth test's, with 0 experience
        if (u.get('xp', 0) or u.get('level', 1) > 1) and S['game']['turn'] == scenario_start_turn(path):
            rt['not compared: a unit given experience or levels by the scenario, at its start turn'] += 1; continue
        lv = u.get('level', 1); need = lv * lv + 1
        if mod: need += (need * mod + 99) // 100
        anyp = any(not [x for x in promote_fails(S, u, p) if x != 'bLeader'] for p in PROMOS)
        mine = u.get('xp', 0) >= need and anyp
        rt['units'] += 1; rt['equal' if mine == u['promotionReady'] else 'different'] += 1
        if mine != u['promotionReady'] and len(rex) < 5: rex.append((path, u['type'], u['id'], u.get('xp'), lv, need, anyp, u['promotionReady']))
        rcover['ready' if u['promotionReady'] else 'not ready'] += 1
        if mod: rcover['modifier ' + str(mod)] += 1
        if u.get('xp', 0) >= need and not anyp: rcover['enough experience, no promotion acquirable'] += 1
        if mod and (u.get('xp', 0) >= need) != (u.get('xp', 0) >= lv * lv + 1) and anyp: rcover['decided by the modifier (the harness rule without it gives the other answer)'] += 1
print(f"  ready (promotionReady against experience and canAcquirePromotionAny): {rt['units']} unit states; equal {rt['equal']}, different {rt['different']}; "
      + ', '.join(f'{k} {v}' for k, v in sorted(rcover.items()))
      + ''.join(f'; {k} {v}' for k, v in rt.items() if k.startswith('not compared')))
for e in rex: print('    different:', e)


# ---------------------------------------------------------------------------------------------------------------------
# build: for each of our cities in a state, the buildings the map says the city can build must equal the game's
# canBuild list (exported by HarnessPlay.cpp from CvCity::canConstruct(eBuilding) with the default arguments: not
# bContinue, not bTestVisible, not bIgnoreCost). The map side, as the code at commit ede81881b7de has it:
#   CvPlayer::canConstruct  the civilization's building for the class (CivilizationInfo Buildings, else BuildingClassInfo
#                           DefaultBuilding); PrereqGameOption set, NotGameOption not set; iCost != -1; PrereqTech and
#                           every TechTypes known; not obsolete (ObsoleteTech, or the SpecialBuildingType's ObsoleteTech,
#                           known: CvTeam::processTech); the SpecialBuildingType's TechPrereq known; StateReligion = ours;
#                           iTeamsPrereq <= civilization teams ever alive; VictoryPrereq valid; MaxStartEra >= start era;
#                           class instance limits with the class's queued orders (world: iMaxGlobalInstances against
#                           wonders created, the state's wonders list; team and player: iMaxTeamInstances,
#                           iMaxPlayerInstances + iExtraPlayerInstances against our real buildings of the class); the
#                           special building valid (bValid, or TechPrereqAnyone known); iCitiesPrereq <= our cities;
#                           iLevelPrereq <= our highest unit level; PrereqBuildingClasses: our real buildings of each
#                           class >= the number * (100 + the world size's iBuildingClassPrereqModifier) / 100, times
#                           (our buildings of this class + its queued orders + 1) when the class is not a limited wonder;
#                           the same for classes whose building is obsolete, without the queued orders.
#   CvCity::canConstruct    not already here (CITY_MAX_NUM_BUILDINGS 1); bPrereqReligion: no religion here; bStateReligion:
#                           the state religion here; PrereqReligion here; PrereqCorporation (the city's corporations are not in
#                           the state: taken as none); FoundsCorporation (open);
#                           isValidBuildingLocation: bWater needs bRiver on a river plot, or an adjacent water area of
#                           iMinAreaSize tiles; otherwise the land area has iMinAreaSize tiles and bRiver needs a river
#                           plot; bGovernmentCenter: no government centre here; not in this city's queue; per-city wonder
#                           limits unless bNoLimit (MAX_WORLD_WONDERS_PER_CITY, MAX_TEAM_WONDERS_PER_CITY,
#                           MAX_NATIONAL_WONDERS_PER_CITY); HolyCity (open); Bonus and one of PrereqBonuses (the player's
#                           resources stand in for the city's, as in train); latitude within iMinLatitude..iMaxLatitude;
#                           BuildingClassNeededs: the civilization's building of each class here.
#   USE_CANNOT_CONSTRUCT_CALLBACK 1: RoMGameUtils.cannotConstruct (the harness runs its C++ copy, HarnessRoM.cpp
#                           HH_pyCannotConstruct, the same rules): a building is not offered when a building of its
#                           upgrade line that supersedes it is here (the line lists in RoMGameUtils.py, read here);
#                           BUILDING_OBSERVATORY and BUILDING_COPERNICUS_OBSERVATORY need a peak or hill among the city's
#                           radius plots of our team, Copernicus also neither BUILDING_NEWTONS_UNIVERSITY nor
#                           BUILDING_LEONARDO here; BUILDING_DJENNE needs desert there; zCivics: the building's civic held
#                           (edges python:zCivics.addBuildingPre; a later line for the same building replaces an earlier).
# The state lists real buildings (getNumRealBuilding); free buildings are not in it (open where they matter). The world
# size and the map's latitudes come from the game's scenario (MAP line of <game>/*.scn); where a game has none, a rule
# they change is open unless every world size gives the same answer.
import ast, re as _re
PYDIR_ROM = '/root/src/rom/Assets/Python'


def rom_lines():
    src = open(os.path.join(PYDIR_ROM, 'RoMGameUtils.py'), encoding='latin-1').read()
    def lst(name):
        i = src.index('self.' + name + ' = ['); j = src.index('[', i); d = 0
        for k in range(j, len(src)):
            d += {'[': 1, ']': -1}.get(src[k], 0)
            if d == 0: return ast.literal_eval(src[j:k + 1])
    up, ob = lst('asBuildingUpgradeLine_Upgrade_Name'), lst('asBuildingUpgradeLine_Obsolete_Name')
    sup = collections.defaultdict(set)
    for U, O in zip(up, ob):
        for u_ in U:
            for o_ in O:
                if u_ in NODE and o_ in NODE: sup[o_].add(u_)
    return sup


SUPERSEDED = rom_lines()
ZCIV = {}
for r in csv.DictReader(open(os.path.join(MAP, 'edges.tsv')), delimiter='\t'):
    if r['field'] == 'python:zCivics.addBuildingPre': ZCIV[r['source']] = r['target']
BUILDINGS = [n for n in NODE if TYPE[n] == 'BuildingInfo']
WORLDS = {n: a(n, 'iBuildingClassPrereqModifier', 0) for n in NODE if TYPE[n] == 'WorldInfo'}
_SCN = {}


def scenario(path):
    """(world size, top latitude, bottom latitude) from the MAP line of the game's scenario (<game>/*.scn), or None."""
    g = os.path.dirname(os.path.dirname(path))
    if g not in _SCN:
        _SCN[g] = None
        for f in sorted(os.listdir(g)):
            if not f.endswith('.scn'): continue
            try: txt = open(os.path.join(g, f), encoding='latin-1').read(200000)
            except Exception: continue
            m = _re.search(r'^MAP \d+ \d+ \d+ \d+ (WORLDSIZE_\w+) \S+ \S+ (-?\d+) (-?\d+)', txt, _re.M)
            if m: _SCN[g] = (m.group(1), int(m.group(2)), int(m.group(3))); break
    return _SCN[g]


def bclass(b): return one(b, 'BuildingClass')
def qbuild(item): return 'BUILDING_' + str(item) if 'BUILDING_' + str(item) in NODE else None
def limited(cls): return any(a(cls, f, -1) not in (None, -1) for f in ('iMaxGlobalInstances', 'iMaxTeamInstances', 'iMaxPlayerInstances'))


def build_fails(S, c, b, scn, open_, ctx):
    me, g = S['me'], S['game']
    techs, opts = set(me['techs']), set(g.get('options', []))
    have = set(c.get('buildings', []))
    cls = bclass(b)
    f = []
    # CvPlayer::canConstruct
    if civ_building(me['civ'], cls) != b: return ['not the civilization\'s building']
    if one(b, 'PrereqGameOption') and one(b, 'PrereqGameOption') not in opts: f.append('PrereqGameOption')
    if one(b, 'NotGameOption') in opts: f.append('NotGameOption')
    if a(b, 'iCost', 0) == -1: f.append('iCost -1')
    if one(b, 'PrereqTech') and one(b, 'PrereqTech') not in techs: f.append('PrereqTech')
    if any(x not in techs for x in t(b, 'TechTypes')): f.append('TechTypes')
    sb = one(b, 'SpecialBuildingType')
    if one(b, 'ObsoleteTech') in techs or (sb and one(sb, 'ObsoleteTech') in techs): f.append('obsolete')
    if sb and one(sb, 'TechPrereq') and one(sb, 'TechPrereq') not in techs: f.append('special building TechPrereq')
    if one(b, 'StateReligion') and one(b, 'StateReligion') != me.get('stateReligion'): f.append('StateReligion')
    if a(b, 'iTeamsPrereq', 0) > 1:
        teams = {p.get('team') for p in S.get('players', [])} | {'me'}
        if len(teams) < a(b, 'iTeamsPrereq', 0): open_.add('teams ever alive')
    if one(b, 'VictoryPrereq'):
        if one(b, 'VictoryPrereq') not in g.get('victories', []): f.append('VictoryPrereq')
        else: open_.add('victory countdown')
    if one(b, 'MaxStartEra'):
        if 'startEra' not in g: open_.add('start era (not in this state)')
        elif ERA.index(g['startEra']) > ERA.index(one(b, 'MaxStartEra')): f.append('MaxStartEra')
    count, making = ctx['count'], ctx['making']
    created = ctx['created']
    mg, mt, mp = a(cls, 'iMaxGlobalInstances', -1), a(cls, 'iMaxTeamInstances', -1), a(cls, 'iMaxPlayerInstances', -1)
    if mg not in (None, -1):
        if mg > 1: open_.add('world wonder with more than one instance')
        if created.get(cls, 0) + making[cls] >= mg: f.append('world instances')
    if mt not in (None, -1) and count[cls] + making[cls] >= mt: f.append('team instances')
    if mp not in (None, -1) and count[cls] + making[cls] >= mp + a(cls, 'iExtraPlayerInstances', 0): f.append('player instances')
    if a(b, 'bAllowsNukes', False): open_.add('nukes')
    if sb and not a(sb, 'bValid', False) and one(sb, 'TechPrereqAnyone') not in techs: open_.add('special building validity')
    if len(S['cities']) < a(b, 'iCitiesPrereq', 0): f.append('iCitiesPrereq')
    # CvPlayer::canConstruct: getHighestUnitLevel() < iUnitLevelPrereq (CvPlayer.cpp:7260); the highest level ever reached
    # (CvUnit::setLevel raises it), exported since play-main24; before, the levels of the units alive now only bound it
    if 'highestUnitLevel' in S['me']:
        if a(b, 'iLevelPrereq', 0) > S['me']['highestUnitLevel']: f.append('iUnitLevelPrereq')
    elif a(b, 'iLevelPrereq', 0) > max([u.get('level', 0) for u in S.get('units', [])] or [0]): open_.add('highest unit level')
    # PrereqBuildingClasses, by world size
    pre = [(pc, (v or {}).get('iNumBuildingNeeded', (v or {}).get('value', 0)) if isinstance(v, dict) else v) for pc, v in E[b]['PrereqBuildingClasses']]
    if pre:
        sizes = [scn[0]] if scn else sorted(WORLDS)
        res = set()
        for ws in sizes:
            bad = False
            for pc, n in pre:
                if not isinstance(n, int) or n < 1: continue
                need = n * max(0, WORLDS[ws] + 100) // 100
                need0 = need
                if not limited(cls): need *= count[cls] + making[cls] + 1; need0 *= count[cls] + 1
                if 'GAMEOPTION_ONE_CITY_CHALLENGE' in opts: open_.add('one city challenge')
                pb = civ_building(me['civ'], pc)
                if count[pc] < need: bad = True
                if pb and (one(pb, 'ObsoleteTech') in techs) and count[pc] < need0: bad = True
            res.add(bad)
        if res == {True}: f.append('PrereqBuildingClasses')
        elif len(res) > 1: open_.add('world size (PrereqBuildingClasses)')
    # CvCity::canConstruct
    if b in have: f.append('already here')
    rel = set(c.get('religions', []))
    if a(b, 'bPrereqReligion', False) and rel: f.append('bPrereqReligion')
    if a(b, 'bStateReligion', False) and (me.get('stateReligion') in (None, 'NONE') or me['stateReligion'] not in rel): f.append('bStateReligion')
    if one(b, 'PrereqReligion') and one(b, 'PrereqReligion') not in rel: f.append('PrereqReligion')
    # CvCity::canConstruct: isHasCorporation (CvCity.cpp:2403-2409); the export carries the city's corporations since
    # play-main23; before, taken as none (a corporation reaches a city only once founded)
    if one(b, 'PrereqCorporation'):
        if 'corporations' not in c: f.append('PrereqCorporation (no corporation in the state)')
        elif one(b, 'PrereqCorporation') not in c['corporations']: f.append('PrereqCorporation')
    # a building that founds a corporation (CvCity::canConstruct, CvCity.cpp:2503-2533): refused when the corporation is
    # founded, when the player has no corporations (a civic), and unless the city has one of the corporation's
    # PrereqBonuses (CvCity::hasBonus; taken as the player's bonuses, as for Bonus below); also refused in a city whose
    # headquarters compete (CvCity.cpp:2412-2429). The state carries neither the founded corporations nor the
    # headquarters: with a prerequisite bonus the answer is open
    if one(b, 'FoundsCorporation'):
        if not (set(t(one(b, 'FoundsCorporation'), 'PrereqBonuses')) & city_bonuses(S, c)[0]):
            f.append('FoundsCorporation: no prerequisite bonus')
        else: open_.add('FoundsCorporation')
    mine = next((p for p in c['plots'] if (p['x'], p['y']) == (c['x'], c['y'])), {})
    mn = a(b, 'iMinAreaSize', -1)
    hasmap = 'map' in S and S['map'].get('plots') and len(S['map']['plots'][0]) >= 19
    if a(b, 'bWater', False):
        if not (a(b, 'bRiver', False) and mine.get('river')):
            if not hasmap:
                gs = game_scenario(S.get('_path')); sa = gs[0] if gs else None
                if not coastal(S, c): f.append('water location')
                elif mn not in (None, -1) and mn > 1 and not sa: open_.add('water area size (no map export)')
                elif mn not in (None, -1) and mn > 1:
                    AREASCN['build'] += 1
                    if not any(z >= mn for z in scenario_sizes_next_to(sa, c)[0]): f.append('water location')
            else:
                A, ws = areas(S), water_areas_next_to(S, c)
                if not ws or not any(A[i][0] >= (mn or 0) for i in ws):
                    if not ws or all(A[i][2] for i in ws): f.append('water location')
                    else: open_.add('water area size (area not closed in the export)')
    else:
        if mn not in (None, -1) and mn > 1:
            gs = None if hasmap else game_scenario(S.get('_path')); sa = gs[0] if gs else None
            if not hasmap and not sa: open_.add('land area size (no map export)')
            elif not hasmap:
                AREASCN['build'] += 1
                land = scenario_sizes_next_to(sa, c)[1]
                if land is not None and land < mn: f.append('land area size')
            else:
                A = areas(S); P = {(p[0], p[1]): p for p in S['map']['plots']}
                ar = A[P[(c['x'], c['y'])][18]]
                if ar[0] < mn:
                    if ar[2]: f.append('land area size')
                    else: open_.add('land area size (area not closed in the export)')
        if a(b, 'bRiver', False) and not mine.get('river'): f.append('bRiver')
    if a(b, 'bGovernmentCenter', False) and any(a(h, 'bGovernmentCenter', False) for h in have): f.append('government centre here')
    if any(qbuild(q.get('item')) == b for q in c.get('queue', [])): f.append('in the queue')
    if not a(cls, 'bNoLimit', False):
        kind = lambda x: 'world' if a(x, 'iMaxGlobalInstances', -1) not in (None, -1) else 'team' if a(x, 'iMaxTeamInstances', -1) not in (None, -1) else 'national' if a(x, 'iMaxPlayerInstances', -1) not in (None, -1) else None
        k = kind(cls)
        if k:
            mx = dint({'world': 'MAX_WORLD_WONDERS_PER_CITY', 'team': 'MAX_TEAM_WONDERS_PER_CITY', 'national': 'MAX_NATIONAL_WONDERS_PER_CITY'}[k])
            if mx != -1 and sum(1 for h in have if kind(bclass(h)) == k) >= mx: f.append(k + ' wonders per city')
    if one(b, 'HolyCity'):   # the city is the religion's holy city (CvCity.cpp:2487-2489); the export carries it since play-main23
        if 'holyCityOf' not in c: open_.add('holy city')
        elif one(b, 'HolyCity') not in c['holyCityOf']: f.append('HolyCity')
    bonus_fails(city_bonuses(S, c), one(b, 'Bonus') and ('Bonus', one(b, 'Bonus')), t(b, 'PrereqBonuses'), f, open_)
    if a(b, 'iMaxLatitude', 90) < 90 or a(b, 'iMinLatitude', 0) > 0:
        if scn and scn[1] == 0 and scn[2] == 0:
            if a(b, 'iMinLatitude', 0) > 0: f.append('latitude')
        else: open_.add('latitude')
    for nc in t(b, 'BuildingClassNeededs'):
        nb = civ_building(me['civ'], nc)
        if nb and nb not in have: f.append('BuildingClassNeededs'); break
    # Python: RoMGameUtils.cannotConstruct
    if SUPERSEDED.get(b, set()) & have: f.append('python: superseded by its upgrade line')
    seat = g.get('seat')
    own = [p for p in c['plots'] if p.get('owner') == seat]
    if b in ('BUILDING_OBSERVATORY', 'BUILDING_COPERNICUS_OBSERVATORY'):
        if b == 'BUILDING_COPERNICUS_OBSERVATORY' and have & {'BUILDING_NEWTONS_UNIVERSITY', 'BUILDING_LEONARDO'}: f.append('python: Copernicus with Newton or Leonardo')
        P = {(p[0], p[1]): p for p in S['map']['plots']} if hasmap else {}
        if not any(p.get('hills') or (P.get((p['x'], p['y'])) or [0, 0, 0, ''])[3] == 'p' for p in own):
            if hasmap: f.append('python: no peak or hill')
            else: open_.add('peaks (no map export)')
    if b == 'BUILDING_DJENNE' and not any(p.get('terrain') == 'TERRAIN_DESERT' for p in own): f.append('python: no desert')
    if b in ZCIV and ZCIV[b] not in me['civics'].values(): f.append('python: zCivics civic')
    return f


BUILD_RULE_NAMES = ("not the civilization's building", 'HolyCity', 'PrereqGameOption', 'NotGameOption', 'iCost -1', 'PrereqTech', 'TechTypes', 'obsolete', 'special building TechPrereq', 'StateReligion', 'VictoryPrereq', 'MaxStartEra', 'world instances', 'team instances', 'player instances', 'iCitiesPrereq', 'iUnitLevelPrereq', 'PrereqBuildingClasses', 'already here', 'bPrereqReligion', 'bStateReligion', 'PrereqReligion', 'PrereqCorporation (no corporation in the state)', 'PrereqCorporation', 'water location', 'land area size', 'bRiver', 'government centre here', 'in the queue', 'world wonders per city', 'team wonders per city', 'national wonders per city', 'Bonus', 'PrereqBonuses', 'latitude', 'BuildingClassNeededs', 'FoundsCorporation: no prerequisite bonus', 'python: superseded by its upgrade line', 'python: Copernicus with Newton or Leonardo', 'python: no peak or hill', 'python: no desert', 'python: zCivics civic')
BUILD_RULES = collections.Counter(); bsole = collections.defaultdict(set)
bt = collections.Counter(); bdiff = collections.Counter(); bex = {}; bcover = collections.defaultdict(set); bopen = collections.Counter()
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    S['_path'] = path
    scn = scenario(path)
    if not S.get('cities'): continue
    count = collections.Counter(bclass(h) for cc in S['cities'] for h in cc.get('buildings', []))
    making = collections.Counter(bclass(qbuild(q.get('item'))) for cc in S['cities'] for q in cc.get('queue', []) if qbuild(q.get('item')))
    created = {w['wonder']: 1 for w in S.get('wonders', [])}
    ctx = {'count': count, 'making': making, 'created': created}
    for c in S['cities']:
        if 'canBuild' not in c: continue
        game = {x['type'] for x in c['canBuild']}
        open_ = set(); mine = set()
        for b in BUILDINGS:
            o = set(); fl = build_fails(S, c, b, scn, o, ctx)
            if not fl: mine.add(b); open_ |= o
            elif len(fl) == 1: BUILD_RULES[fl[0]] += 1; bsole[fl[0]].add(b)
            if fl: open_ |= {x for x in o if x.startswith('resources of a city not connected')}   # a refusal that may be wrong
        bt['cities'] += 1; bt['equal' if mine == game else 'different'] += 1
        bcover['civilization'].add(S['me']['civ']); bcover['turn'].add(S['game']['turn']); bcover['offered'] |= game
        bcover['world size'].add(scn[0] if scn else 'unknown'); bcover['era'].add(S['me'].get('era')); bcover['start era'].add(S['game'].get('startEra'))
        for x in open_: bopen[x] += 1
        for b in mine - game: bdiff[('map only', b)] += 1; bex.setdefault(('map only', b), (path, c['name'], S['game']['turn'], sorted(open_)))
        for b in game - mine: bdiff[('game only', b)] += 1; bex.setdefault(('game only', b), (path, c['name'], S['game']['turn'], sorted(open_)))
print(f"build: {bt['cities']} city states; equal {bt['equal']}, different {bt['different']}")
print(f"  area sizes from the scenario map in states without the map export: {AREASCN['build']} building decisions")
for (side, b), n in bdiff.most_common():
    p, cn, turn, op = bex[(side, b)]
    print(f'  {side:9s} {b:36s} {n:5d}  first: {p} {cn} turn {turn}; open there: {", ".join(op) or "none"}')
turns = sorted(bcover['turn'])
print(f"  coverage: {len(bcover['civilization'])} civilizations; the player's eras {', '.join(sorted((x for x in bcover['era'] if x), key=ERA.index))}; start eras {', '.join(sorted((x for x in bcover['start era'] if x), key=ERA.index)) or '-'} ({sum(1 for x in bcover['start era'] if not x) and 'and states without it' or 'all states carry it'}); turns {turns[0] if turns else '-'} to {turns[-1] if turns else '-'}; "
      f"world sizes {', '.join(sorted(bcover['world size']))}; {len(bcover['offered'])} of {len(BUILDINGS)} buildings offered")
print('  rules that alone kept a building from a city, city states and distinct buildings: ' + '; '.join(f'{r} {n} ({len(bsole[r])})' for r, n in BUILD_RULES.most_common()))
print('  open, in city states where the map offered a building with it: ' + ('; '.join(f'{r} {n}' for r, n in bopen.most_common()) or 'none'))
print('  rules that alone decided nothing in these states (not tested): ' + (', '.join(r for r in BUILD_RULE_NAMES if not BUILD_RULES[r]) or 'none'))


# ---------------------------------------------------------------------------------------------------------------------
# defense: for each of our cities, the state's defense and defenseNoBuildings (CvCity::getDefenseModifier(false) and
# (true)) against the map's, as the code at commit ede81881b7de has it:
#   CvCity::getDefenseModifier  0 in occupation; else getTotalDefense * (MAX_CITY_DEFENSE_DAMAGE - damage) /
#                               MAX_CITY_DEFENSE_DAMAGE.
#   CvCity::getTotalDefense     max(building defence (0 for defenseNoBuildings), natural defence) + the player's city
#                               defence modifier.
#   building defence            the sum of iDefense over the city's buildings, obsolete ones included
#                               (CvCity::processBuilding adds it outside the obsolete test).
#   natural defence             the culture level's iCityDefenseModifier.
#   player modifier             the sum of iAllCityDefense over the non-obsolete buildings of all our cities
#                               (CvPlayer::processBuilding; bTeamShare buildings of team mates are open).
# The defence damage is not in the state: a city whose figures differ with no damage is counted as consistent with a
# damage d when one d in 0..MAX_CITY_DEFENSE_DAMAGE gives both figures.
dt = collections.Counter(); dex = []
MAXD = dint('MAX_CITY_DEFENSE_DAMAGE')
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    if not S.get('cities'): continue
    techs = set(S['me']['techs'])
    obs = lambda h: one(h, 'ObsoleteTech') in techs or (one(h, 'SpecialBuildingType') and one(one(h, 'SpecialBuildingType'), 'ObsoleteTech') in techs)
    pm = sum(a(h, 'iAllCityDefense', 0) for cc in S['cities'] for h in cc.get('buildings', []) if not obs(h))
    for c in S['cities']:
        if 'defense' not in c: continue
        dt['cities'] += 1
        both = 'defenseNoBuildings' in c
        dt['with defenseNoBuildings'] += both
        want = (c['defense'], c['defenseNoBuildings']) if both else (c['defense'],)
        if c.get('occupation'):
            dt['occupation'] += 1; dt['equal' if set(want) == {0} else 'different'] += 1; continue
        bd = sum(a(h, 'iDefense', 0) for h in c.get('buildings', []))
        nat = a(c['cultureLevel'], 'iCityDefenseModifier', 0) if c.get('cultureLevel') not in (None, 'NONE') else 0
        tot, tnb = max(bd, nat) + pm, max(0, nat) + pm
        f = lambda T, d: T * (MAXD - d) // MAXD
        got = lambda d: (f(tot, d), f(tnb, d)) if both else (f(tot, d),)
        if 'defenseDamage' in c:   # exported since play-main23: the damage is the game's, not searched for
            dt['with the damage in the state'] += 1; dt['damage above 0'] += c['defenseDamage'] > 0
            if got(c['defenseDamage']) == want:
                dt['equal'] += 1; dt['with buildings above culture'] += bd > nat; dt['with a player modifier'] += pm != 0; dt['with natural defence'] += nat > 0
            else:
                dt['different'] += 1
                if len(dex) < 8: dex.append((path, c['name'], S['game']['turn'], want, got(c['defenseDamage']), sorted(c.get('buildings', [])), c.get('cultureLevel')))
            continue
        if got(0) == want:
            dt['equal'] += 1; dt['with buildings above culture'] += bd > nat; dt['with a player modifier'] += pm != 0; dt['with natural defence'] += nat > 0
        elif any(got(d) == want for d in range(1, MAXD + 1)):
            dt['consistent with damage'] += 1
        else:
            dt['different'] += 1
            if len(dex) < 8: dex.append((path, c['name'], S['game']['turn'], want, got(0), sorted(c.get('buildings', [])), c.get('cultureLevel')))
print(f"defense: {dt['cities']} city states ({dt['with defenseNoBuildings']} with defenseNoBuildings too); equal {dt['equal']}, consistent with a damage the state does not carry {dt['consistent with damage']}, different {dt['different']}")
print(f"  with the defence damage in the state (play-main23 on): {dt['with the damage in the state']} city states, {dt['damage above 0']} with damage above 0")
print(f"  coverage: {dt['with buildings above culture']} equal city states where buildings beat the culture level; {dt['with natural defence']} with a culture-level defence; {dt['with a player modifier']} with a player modifier; {dt['occupation']} in occupation")
for x in dex: print('  different:', x)


# ---------------------------------------------------------------------------------------------------------------------
# maintenance: for each of our cities, the state's maintenance parts (calculateNumCitiesMaintenanceTimes100,
# calculateDistanceMaintenanceTimes100, calculateColonyMaintenanceTimes100), the city's maintenance modifier and its
# maintenance, and the player's two modifiers, against the map's, as the code at commit ede81881b7de has it:
#   player modifiers     maintDistanceModifier, maintNumCitiesModifier: the sums of iDistanceMaintenanceModifier and
#                        iNumCitiesMaintenanceModifier over our civics (CvPlayer::processCivics, their only writer).
#   city modifier        the sum of iMaintenanceModifier over the city's non-obsolete buildings (CvCity::processBuilding).
#   number of cities     100 * (pop + 17) / 18 * world iNumCitiesMaintenancePercent / 100 * handicap
#                        iNumCitiesMaintenancePercent / 100, times our cities (vassal cities: none in these states), at
#                        most handicap iMaxNumCitiesMaintenance * 100, * (100 + player modifier) / 100.
#   distance             per city of ours: 100 * MAX_DISTANCE_CITY_MAINTENANCE * plotDistance * (pop + 7) / 10 * (100 +
#                        player modifier) / 100 * world iDistanceMaintenancePercent / 100 * handicap
#                        iDistanceMaintenancePercent / 100 / maxPlotDistance; the worst of them, at most the best of
#                        those to government centres (bGovernmentCenter buildings).
#   colony               0 under GAMEOPTION_NO_VASSAL_STATES or on the capital's area; else 100 * (pop + 17) / 18 * world
#                        and handicap iColonyMaintenancePercent, times (our cities on the area - 1), squared / 100, at
#                        most handicap iMaxColonyMaintenance * distance / 100.
#   maintenance          (the three + corporations (none in the state)) * max(0, 100 + city modifier) / 100, / 100; 0 in
#                        disorder, in We Love the King Day or at population 0 (the day is not in the state: a city whose parts
#                        agree and whose maintenance is 0 is counted apart when the state rules out the other terms and the
#                        city meets the day's conditions, day_possible; otherwise it is a difference).
# The handicap and world size come from the game's scenario; for a game without one, the (world size, handicap) pairs
# that give every city state of the game are reported.
HANDICAPS = [n for n in NODE if TYPE[n] == 'HandicapInfo']


def seat_handicap(path, seat):
    g = os.path.dirname(os.path.dirname(path))
    for f in sorted(os.listdir(g)):
        if f.endswith('.scn'):
            for line in open(os.path.join(g, f), encoding='latin-1'):
                x = line.split()
                if len(x) > 5 and x[0] == 'PLAYER' and x[1] == str(seat): return x[5]
    return None


def pdist(M, x1, y1, x2, y2):
    dx, dy = abs(x1 - x2), abs(y1 - y2)
    if M.get('wrapX') and dx > M['w'] // 2: dx = M['w'] - dx
    if M.get('wrapY') and dy > M['h'] // 2: dy = M['h'] - dy
    return max(dx, dy) + min(dx, dy) // 2


def day_possible(S, c):
    """Maintenance 0 with the parts above 0: CvCity::updateMaintenance gives 0 only in disorder (occupation, or the
    player's anarchy), at population 0, or in We Love the King Day. The day is not in the state; this is True when the
    state rules out the other terms and the city meets every condition CvCity::doTurn sets the day on, besides its draw
    (rand(WE_LOVE_THE_KING_RAND) < population): population at least WE_LOVE_THE_KING_POPULATION_MIN_POPULATION, no
    angry citizens, health not below 0, no occupation (CvCity.cpp:1347-1358)."""
    return (not c.get('disorder') and not c.get('occupation') and not S['me'].get('anarchy') and c['pop'] > 0
            and c['pop'] >= dint('WE_LOVE_THE_KING_POPULATION_MIN_POPULATION') and not c.get('angry')
            and c.get('goodHealth', 0) - c.get('badHealth', 0) >= 0)


def maint_parts(S, c, ws, hc, area_of):
    me, M = S['me'], S.get('map')
    dm = sum(a(cv, 'iDistanceMaintenanceModifier', 0) for cv in me['civics'].values())
    nm = sum(a(cv, 'iNumCitiesMaintenanceModifier', 0) for cv in me['civics'].values())
    pop = c['pop']
    p = 100 * (pop + 17) // 18 * a(ws, 'iNumCitiesMaintenancePercent', 0) // 100 * a(hc, 'iNumCitiesMaintenancePercent', 0) // 100
    n = min(len(S['cities']) * p, a(hc, 'iMaxNumCitiesMaintenance', 0) * 100) * max(0, nm + 100) // 100
    d = None
    if M and M.get('w'):
        mpd = max(1, pdist(M, 0, 0, M['w'] // 2 if M.get('wrapX') else M['w'] - 1, M['h'] // 2 if M.get('wrapY') else M['h'] - 1))
        worst, best = 0, None
        for o in S['cities']:
            v = 100 * (dint('MAX_DISTANCE_CITY_MAINTENANCE') * pdist(M, c['x'], c['y'], o['x'], o['y']))
            v = v * (pop + 7) // 10 * max(0, dm + 100) // 100 * a(ws, 'iDistanceMaintenancePercent', 0) // 100 * a(hc, 'iDistanceMaintenancePercent', 0) // 100 // mpd
            worst = max(worst, v)
            if any(a(h, 'bGovernmentCenter', False) for h in o.get('buildings', [])): best = v if best is None else min(best, v)
        d = min(worst, best) if best is not None else worst
    col = None
    if 'GAMEOPTION_NO_VASSAL_STATES' in S['game'].get('options', []): col = 0
    elif area_of:
        cap = next((o for o in S['cities'] if o.get('capital')), None)
        if cap and area_of.get((cap['x'], cap['y'])) == area_of.get((c['x'], c['y'])): col = 0
        elif d is not None:
            q = 100 * (pop + 17) // 18 * a(ws, 'iColonyMaintenancePercent', 0) // 100 * a(hc, 'iColonyMaintenancePercent', 0) // 100
            k = (sum(1 for o in S['cities'] if area_of.get((o['x'], o['y'])) == area_of.get((c['x'], c['y']))) - 1) * q
            col = min(k * k // 100, a(hc, 'iMaxColonyMaintenance', 0) * d // 100)
    return n, d, col, dm, nm


mt = collections.Counter(); mex = []; mgame = collections.defaultdict(lambda: None); mstates = collections.defaultdict(int)
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    if not S.get('cities') or 'maintNumCities100' not in S['cities'][0]: continue
    gdir = os.path.dirname(os.path.dirname(path))
    scn = scenario(path); hc = seat_handicap(path, S['game'].get('seat'))
    pairs = [(scn[0], hc)] if scn and hc else [(w, h) for w in WORLDS for h in HANDICAPS]
    # the state's own world size and the seat's handicap (exported since play-main23): used where present
    if S['game'].get('worldSize') and S['game'].get('seatHandicap'):
        sp = (S['game']['worldSize'], S['game']['seatHandicap'])
        if scn and hc: mt['states whose world size and handicap equal the scenario\'s' if sp == (scn[0], hc) else 'states whose world size and handicap differ from the scenario\'s'] += 1
        pairs = [sp]
    hasmap = 'map' in S and S['map'].get('plots') and len(S['map']['plots'][0]) >= 19
    area_of = {(p[0], p[1]): p[18] for p in S['map']['plots']} if hasmap else None
    techs = set(S['me']['techs'])
    obs = lambda h: one(h, 'ObsoleteTech') in techs or (one(h, 'SpecialBuildingType') and one(one(h, 'SpecialBuildingType'), 'ObsoleteTech') in techs)
    mstates[gdir] += 1
    # player modifiers
    _, _, _, dm, nm = maint_parts(S, S['cities'][0], pairs[0][0], pairs[0][1], area_of)
    if 'maintDistanceModifier' in S['me']:
        mt['player states'] += 1
        mt['player equal' if (dm, nm) == (S['me']['maintDistanceModifier'], S['me']['maintNumCitiesModifier']) else 'player different'] += 1
        mt['player nonzero'] += (dm, nm) != (0, 0)
    fits = set()
    for c in S['cities']:
        mt['cities'] += 1
        mod = sum(a(h, 'iMaintenanceModifier', 0) for h in c.get('buildings', []) if not obs(h))
        mt['modifier equal' if mod == c.get('maintModifier') else 'modifier different'] += 1
        mt['modifier nonzero'] += mod != 0
        ok, okparts = set(), set()
        for ws, h in pairs:
            n, d, col, _, _ = maint_parts(S, c, ws, h, area_of)
            if n != c['maintNumCities100']: continue
            if d is not None and d != c['maintDistance100']: continue
            if col is not None and col != c['maintColony100']: continue
            okparts.add((ws, h))
            base = c['maintNumCities100'] + c['maintDistance100'] + c['maintColony100']
            # CvCity::updateMaintenance: 0 in disorder, at population 0 or in We Love the King Day (exported since play-main23)
            tot = 0 if c.get('disorder') or c['pop'] <= 0 or c.get('weLoveTheKingDay') else base * max(0, c['maintModifier'] + 100) // 100 // 100
            if c.get('weLoveTheKingDay'): mt['_day_' + path + c['name']] = 1
            if tot == c['maintenance']: ok.add((ws, h))
            elif c['maintenance'] == 0 and 'weLoveTheKingDay' not in c and day_possible(S, c): ok.add((ws, h)); mt['_zero_' + path + c['name']] = 1
        if d is None: mt['distance not checked (no map size in the state)'] += 1
        if col is None: mt['colony not checked'] += 1
        mt['colony nonzero'] += c['maintColony100'] != 0
        if scn and hc:
            mt['scenario cities'] += 1
            z = mt.pop('_zero_' + path + c['name'], None)
            mt['scenario different' if not ok else 'scenario zero' if z else 'scenario equal'] += 1
            if not ok and len(mex) < 6: mex.append((path, c['name'], S['game']['turn'], c['pop'], c['maintNumCities100'], c['maintDistance100'], c['maintColony100'], c['maintenance'], maint_parts(S, c, scn[0], hc, area_of)[:3]))
        mt.pop('_zero_' + path + c['name'], None)
        if mt.pop('_day_' + path + c['name'], None): mt['in We Love the King Day (the state says so)'] += 1
        fits = ok if not fits and mt.get('_first_' + path) is None else (fits & ok)
        mt['_first_' + path] = 1
    mgame[gdir] = fits if mgame[gdir] is None else (mgame[gdir] & fits)
print(f"maintenance: {mt['cities']} city states. City modifier: equal {mt['modifier equal']}, different {mt['modifier different']} ({mt['modifier nonzero']} non-zero). "
      f"Player modifiers: {mt['player states']} states, equal {mt['player equal']}, different {mt['player different']} ({mt['player nonzero']} non-zero)")
print(f"  with the scenario's world size and handicap: {mt['scenario cities']} city states, parts and maintenance equal {mt['scenario equal']}; parts equal and maintenance 0 out of disorder, where the state rules out every term of updateMaintenance but We Love the King Day and the city meets the day's conditions besides its draw (the day is not in the state: reading, not checked) {mt['scenario zero']}; different {mt['scenario different']}")
print(f"  We Love the King Day in the state (play-main23 on): {mt['in We Love the King Day (the state says so)']} city states in the day; world size and seat handicap in the state: "
      f"equal to the scenario's in {mt['states whose world size and handicap equal the scenario' + chr(39) + 's']} states, different in {mt['states whose world size and handicap differ from the scenario' + chr(39) + 's']}")
for x in mex: print('  different:', x)
print(f"  {mt['colony nonzero']} city states with colony maintenance; distance not checked in {mt['distance not checked (no map size in the state)']}, colony not checked in {mt['colony not checked']}")
for gdir in sorted(mgame):
    if scenario(gdir + '/play/x') and seat_handicap(gdir + '/play/x', 0): continue
    fs = mgame[gdir] or set()
    print(f"  {os.path.basename(gdir)} (no scenario, {mstates[gdir]} states): (world size, handicap) pairs that give every city state: " + (', '.join(f'{w}/{h}' for w, h in sorted(fs)) or 'none'))


# ---------------------------------------------------------------------------------------------------------------------
# growth: for each of our cities, the state's growthThreshold (CvCity::growthThreshold) against the map's, as the code
# at commit ede81881b7de has it (CvPlayer::getGrowthThreshold): (BASE_CITY_GROWTH_THRESHOLD + pop *
# CITY_GROWTH_MULTIPLIER) * the game speed's iGrowthPercent / 100 * the start era's iGrowthPercent / 100; for a player
# the game does not take as human, also * the game handicap's iAIGrowthPercent / 100 * max(0, 100 + its
# iAIPerEraModifier * current era) / 100; at least 1. Whether the harness seat counts as human is not in the state:
# each state is checked both ways and the way that fits is reported.
gt = collections.Counter(); gex = []; gfit = {}; gpops = collections.defaultdict(set)
SPEEDS = [n for n in NODE if TYPE[n] == 'GameSpeedInfo']
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    g = S['game']
    if not S.get('cities') or 'growthThreshold' not in S['cities'][0]: continue
    if 'startEra' not in g or 'speed' not in g:
        gdir = os.path.dirname(os.path.dirname(path)); gt['no start era or speed in the state'] += len(S['cities'])
        for c in S['cities']:
            fit = {(sp, er) for sp in SPEEDS for er in ERA
                   if max(1, (dint('BASE_CITY_GROWTH_THRESHOLD') + c['pop'] * dint('CITY_GROWTH_MULTIPLIER')) * a(sp, 'iGrowthPercent', 0) // 100 * a(er, 'iGrowthPercent', 0) // 100) == c['growthThreshold']}
            gfit[gdir] = fit if gdir not in gfit else gfit[gdir] & fit
            gpops[gdir].add(c['pop'])
        continue
    hc = seat_handicap(path, g.get('seat'))
    for c in S['cities']:
        gt['cities'] += 1
        v = (dint('BASE_CITY_GROWTH_THRESHOLD') + c['pop'] * dint('CITY_GROWTH_MULTIPLIER')) * a(g['speed'], 'iGrowthPercent', 0) // 100 * a(g['startEra'], 'iGrowthPercent', 0) // 100
        human = max(1, v)
        ai = None
        if hc:
            w = v * a(hc, 'iAIGrowthPercent', 0) // 100
            w = w * max(0, a(hc, 'iAIPerEraModifier', 0) * ERA.index(S['me']['era']) + 100) // 100
            ai = max(1, w)
        if c['growthThreshold'] == human: gt['equal as human'] += 1
        elif c['growthThreshold'] == ai: gt['equal as AI'] += 1
        else:
            gt['different'] += 1
            if len(gex) < 6: gex.append((path, c['name'], g['turn'], c['pop'], c['growthThreshold'], human, ai))
        gt['speed ' + g['speed']] += 1; gt['start ' + g['startEra']] += 1
print(f"growth: {gt['cities']} city states; equal as human {gt['equal as human']}, equal as AI {gt['equal as AI']}, different {gt['different']}; "
      f"{gt['no start era or speed in the state']} city states without the start era or speed not checked")
print('  coverage: ' + ', '.join(f'{k} {n}' for k, n in sorted(gt.items()) if k.startswith(('speed ', 'start '))))
for x in gex: print('  different:', x)
for gdir in sorted(gfit):
    print(f"  {os.path.basename(gdir)} (no speed or start era in its states; populations {min(gpops[gdir])} to {max(gpops[gdir])}), taken as human: (speed, start era) pairs that give every city state: "
          + (', '.join(f'{sp}/{er}' for sp, er in sorted(gfit[gdir])) or 'none'))


# ---------------------------------------------------------------------------------------------------------------------
# birth: what a unit gets when it is made, as the code at commit ede81881b7de has it.
# (a) Per unit a city can train, the state's xp, promotionsFromXp and cityFreePromotions (HarnessPlay.cpp, from
#     CvCity::getProductionExperience, calculateExperience and CvCity::isFreePromotion) against the map's:
#   CvCity::getProductionExperience  the city's free experience (iExperience of its non-obsolete buildings) + the
#       player's (iFreeExperience of our civics + iGlobalExperience of our non-obsolete buildings); for a unit with a
#       combat type the city's UnitCombatFreeExperiences for it, less those of the buildings of classes the unit needs
#       (CvPlayer::isBuildingClassRequiredToTrain) when that sum is not 0; the city's DomainFreeExperiences for its
#       domain, with the same deduction; the city's specialists' iExperience; iStateReligionFreeExperience of our civics
#       when the state religion is here; a spy (SS_ENABLED) gets only the combat-type part; at least 0.
#   promotionsFromXp  the levels from 1 while the experience reaches calculateExperience(level), which asks the Python
#       getExperienceNeeded, with no switch: the base game's (CvGameUtils.py 402-415) is level^2 + 1 raised by the
#       player's level experience modifier (iLevelExperienceModifier of our traits), rounded up; the harness answers
#       level^2 + 1 (engine.cpp). Both are computed; the state must equal the harness's.
#   cityFreePromotions  FreePromotion of the city's non-obsolete buildings (CvCity::processBuilding, the only writer)
#       whose UnitCombats hold the unit's combat type.
# (b) Each of our units must hold the promotions CvUnit::init gives: the unit type's FreePromotions, and those of our
#     traits (FreePromotions) for the unit's combat type (FreePromotionUnitCombats); the player's free promotions per
#     combat type or class come only from events (CvPlayer::applyEvent: open unless GAMEOPTION_NO_EVENTS). A unit's
#     other promotions are counted against its level: each level past 1 buys one; a city's free promotions add more, and
#     so do the free promotions of the unit types upgraded into it (CvUnit::convert keeps the old unit's promotions).
_UPFROM = {}


def upfrom(ut):
    """Promotions a unit may carry from the types upgraded into it: CvUnit::convert keeps the old unit's promotions
    (CvUnit.cpp:538), so the free promotions of every unit type whose UnitClassUpgrades lead to this one's class."""
    if not _UPFROM:
        into = collections.defaultdict(set)
        for u in UNITS:
            for uc in t(u, 'UnitClassUpgrades'): into[uc].add(u)
        for u in UNITS:
            seen, todo, out = set(), [one(u, 'Class')], set()
            while todo:
                k = todo.pop()
                for v in into[k]:
                    if v not in seen: seen.add(v); out |= free(v); todo.append(one(v, 'Class'))
            _UPFROM[u] = out
    return _UPFROM.get(ut, set())


def exp_needed(level, mod, harness):
    v = level * level + 1
    if not harness and mod: v += (v * mod + 99) // 100
    return v


bb = collections.Counter(); bbex = []
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    if not S.get('cities') and not S.get('units'): continue
    me = S['me']; techs = set(me['techs'])
    obs = lambda h: one(h, 'ObsoleteTech') in techs or (one(h, 'SpecialBuildingType') and one(one(h, 'SpecialBuildingType'), 'ObsoleteTech') in techs)
    allb = [h for cc in S.get('cities', []) for h in cc.get('buildings', []) if not obs(h)]
    pfree = sum(a(cv, 'iFreeExperience', 0) for cv in me['civics'].values()) + sum(a(h, 'iGlobalExperience', 0) for h in allb)
    srx = sum(a(cv, 'iStateReligionFreeExperience', 0) for cv in me['civics'].values())
    lvmod = sum(a(tr, 'iLevelExperienceModifier', 0) for tr in me.get('traits', []))
    for c in S.get('cities', []):
        have = [h for h in c.get('buildings', []) if not obs(h)]
        for e in c.get('canTrain', []):
            if 'xp' not in e: continue
            u = e['type']; uc, dom = one(u, 'Combat'), one(u, 'Domain')
            x = sum(a(h, 'iExperience', 0) for h in have) + pfree
            req = [civ_building(me['civ'], bc) for bc, v in E[u]['PrereqBuildingClasses']
                   if not ((v or {}).get('also') and any(y in techs or (TYPE.get(y) == 'EraInfo' and ERA.index(me['era']) >= ERA.index(y)) for y in (v or {}).get('also', [])))]
            req = [h for h in req if h and h in c.get('buildings', [])]
            ucx = lambda hs: sum(((vv or {}).get('iExperience', 0) if isinstance(vv, dict) else 0) for h in hs for k, vv in E[h]['UnitCombatFreeExperiences'] if k == uc)
            dmx = lambda hs: sum(((vv or {}).get('iExperience', 0) if isinstance(vv, dict) else 0) for h in hs for k, vv in E[h]['DomainFreeExperiences'] if k == dom)
            if uc:
                if ucx(have): x += ucx(have) - ucx(req)
            if dmx(have): x += dmx(have) - dmx(req)
            x += sum(n * a(sp, 'iExperience', 0) for sp, n in (c.get('specialists') or {}).items())
            if me.get('stateReligion') not in (None, 'NONE') and me['stateReligion'] in c.get('religions', []): x += srx
            if a(u, 'bSpy', False) and dint('SS_ENABLED'): x = ucx(have) if uc else 0
            x = max(0, x)
            lv = lambda harness: next(L for L in range(1, 51) if not (x > 0 and L < 50 and x >= exp_needed(L, lvmod, harness))) - 1
            fp = sorted({one(h, 'FreePromotion') for h in have if one(h, 'FreePromotion') and uc in ucombat(one(h, 'FreePromotion'))})
            bb['entries'] += 1
            ok = (x, lv(True), fp) == (e['xp'], e['promotionsFromXp'], sorted(e['cityFreePromotions']))
            bb['entries equal' if ok else 'entries different'] += 1
            bb['xp > 0'] += x > 0; bb['free promotions'] += bool(fp)
            if lv(True) != lv(False): bb['levels the game gives differently'] += 1
            if not ok and len(bbex) < 6: bbex.append((path, c['name'], u, (e['xp'], e['promotionsFromXp'], e['cityFreePromotions']), (x, lv(True), fp)))
    events = 'GAMEOPTION_NO_EVENTS' in S['game'].get('options', [])
    cityfp = {one(h, 'FreePromotion') for h in allb if one(h, 'FreePromotion')}
    for u in S.get('units', []):
        ut = u['type']; uc = one(ut, 'Combat'); held = set(u.get('promotions', []))
        birth = free(ut) | ({p for tr in me.get('traits', []) if uc in t(tr, 'FreePromotionUnitCombats') for p, v in E[tr]['FreePromotions'] if (v or {}).get('bFreePromotion', True)} if uc else set())
        bb['units'] += 1
        missing = birth - held
        if missing:
            bb['units missing a birth promotion'] += 1
            if len(bbex) < 12: bbex.append((path, ut, u['id'], 'missing', sorted(missing)))
        else: bb['units holding their birth promotions'] += 1; bb['units with birth promotions'] += bool(birth)
        extra = held - birth - (cityfp if uc else set()) - upfrom(ut)
        if len(extra) > max(0, u.get('level', 1) - 1):
            bb['units with more promotions than levels'] += 1
            if len(bbex) < 12: bbex.append((path, ut, u['id'], 'extra', sorted(extra), u.get('level')))
    bb['states without NO_EVENTS (player free promotions open)'] += not events
print(f"birth: (a) {bb['entries']} trainable-unit entries with birth figures; equal {bb['entries equal']}, different {bb['entries different']} "
      f"({bb['xp > 0']} with experience, {bb['free promotions']} with a city free promotion, {bb['levels the game gives differently']} where the base game's "
      f"getExperienceNeeded would give other levels than the harness's)")
print(f"  (b) {bb['units']} unit states: holding their birth promotions {bb['units holding their birth promotions']} ({bb['units with birth promotions']} with any), "
      f"missing one {bb['units missing a birth promotion']}; more promotions than their levels buy {bb['units with more promotions than levels']}; "
      f"{bb['states without NO_EVENTS (player free promotions open)']} states without GAMEOPTION_NO_EVENTS")
for x in bbex: print('  different:', x)


# ---------------------------------------------------------------------------------------------------------------------
# cost: the production a unit or building needs, per entry of canTrain and canBuild that carries it (needed: the
# CvCity::getProductionNeeded the harness exports), against the map's, as the code at commit ede81881b7de has it:
#   CvPlayer::getProductionNeeded(unit)  iCost * (100 + our units of the class * the class's iInstanceCostModifier) /
#       100 * UNIT_PRODUCTION_PERCENT / 100 * the speed's iTrainPercent / 100 * the start era's iTrainPercent / 100
#       (a player not taken as human: also the handicap's AI percents, not applied here: the harness seat counts as
#       human, growth above); + the class's extra cost: for a class whose unit can found a city, the new city's value
#       (new_city_value below; the cost in the XML is 0 for the Settler); the Python getUnitCostMod when above 1: 75 for a
#       missionary under CIVIC_STATE_RELIGION (RoMGameUtils.getUnitCostMod, the harness's HH_pyUnitCostMod); at least 1.
#   CvCity::getProductionNeeded(building)  iCost * BUILDING_PRODUCTION_PERCENT / 100 * the speed's iConstructPercent /
#       100 * the start era's iConstructPercent / 100, at least 1; then the Python getBuildingCostMod when above 1
#       (RoMGameUtils.getBuildingCostMod, the harness's HH_pyBuildingCostMod), the first that applies: 50 for a
#       cathedral while we hold Djenne's class and it is not obsolete; 50 for the obelisk class under CIVIC_FOLKLORE; 75
#       for the Imperium, Corporate and Tribute classes under those civics; the castle class 50 under both
#       CIVIC_HEREDITARY_RULE and CIVIC_FORTIFICATION, 75 under one; 75 for the market class under CIVIC_BARTER.
# The speed and start era come from the state's game; where it has none, the pairs that give every entry of the game
# are reported, as in growth.
CATHEDRALS = {f'BUILDING_{x}_CATHEDRAL' for x in ('JEWISH', 'CHRISTIAN', 'ISLAMIC', 'HINDU', 'BUDDHIST', 'CONFUCIAN', 'TAOIST', 'HELLENIC', 'ZOROASTRIAN', 'EGYPT_MYTH', 'MESOAMERICAN')}
MISSIONARIES = {f'UNIT_{x}_MISSIONARY' for x in ('JEWISH', 'CHRISTIAN', 'HINDU', 'BUDDHIST', 'CONFUCIAN', 'TAOIST', 'ISLAMIC', 'HELLENIC', 'ZOROASTRIAN', 'EGYPT_MYTH', 'NAGUALISM')}


def building_cost_mod(S, b, count, techs):
    cv = S['me']['civics']; cls = bclass(b)
    if b in CATHEDRALS and 'BUILDING_DJENNE' in NODE and count[bclass('BUILDING_DJENNE')] > 0 and one('BUILDING_DJENNE', 'ObsoleteTech') not in techs: return 50
    lead, econ = cv.get('CIVICOPTION_LEADERSHIP'), cv.get('CIVICOPTION_ECONOMY')
    if cv.get('CIVICOPTION_RELIGION') == 'CIVIC_FOLKLORE' and cls == 'BUILDINGCLASS_OBELISK': return 50
    if lead == 'CIVIC_IMPERIUM' and cls in ('BUILDINGCLASS_PUBLIC_TRANSPORTATION', 'BUILDINGCLASS_PERSONAL_RAPID_TRAIN'): return 75
    if econ == 'CIVIC_CORPORATE' and cls in {'BUILDINGCLASS_' + x for x in ('SID_SUSHI_RESTAURANT', 'CEREAL_MILLS_FACTORY', 'STANDARD_ETHANOL_DISTILLERY', 'CREATIVE_CONSTRUCTIONS_OFFICE', 'MINING_INC_SURVEY_OFFICE', 'ALUMINUM_CO_R_AND_D', 'CIVILIZED_JEWELERS_STORE')}: return 75
    if cv.get('CIVICOPTION_TAXATION') == 'CIVIC_TRIBUTE' and cls in ('BUILDINGCLASS_BARRACKS', 'BUILDINGCLASS_GARRISON'): return 75
    if cls == 'BUILDINGCLASS_CASTLE':
        m, f = lead == 'CIVIC_HEREDITARY_RULE', cv.get('CIVICOPTION_MILITARY') == 'CIVIC_FORTIFICATION'
        if m and f: return 50
        if m or f: return 75
    if econ == 'CIVIC_BARTER' and cls == 'BUILDINGCLASS_MARKET': return 75
    return -1


def new_city_value(S, sp, er):
    """CvPlayer::getNewCityProductionValue, set at the player's start as the extra cost of every unit class whose unit
    can found a city (CvPlayer::init, setUnitExtraCost): the civilization's buildings whose FreeStartEra the start era
    reaches, each 100 * its cost / (100 + our traits' ProductionTraits for it), * (100 + NEW_CITY_BUILDING_VALUE_MODIFIER)
    / 100; + ADVANCED_START_CITY_COST * the speed's iGrowthPercent / 100; + per population of a new city
    (INITIAL_CITY_POPULATION + the start era's iFreePopulation) the growth threshold * ADVANCED_START_POPULATION_COST /
    100."""
    me = S['me']; v = 0
    for n in NODE:
        if TYPE[n] != 'BuildingClassInfo': continue
        b = civ_building(me['civ'], n)
        if not b or not one(b, 'FreeStartEra') or ERA.index(er) < ERA.index(one(b, 'FreeStartEra')): continue
        need = max(1, a(b, 'iCost', 0) * dint('BUILDING_PRODUCTION_PERCENT') // 100 * a(sp, 'iConstructPercent', 0) // 100 * a(er, 'iConstructPercent', 0) // 100)
        mod = sum((vv or {}).get('iProductionTrait', 0) for tr in me.get('traits', []) for k, vv in E[b]['ProductionTraits'] if k == tr and isinstance(vv, dict))
        v += 100 * need // max(1, 100 + mod)
    v = v * (100 + dint('NEW_CITY_BUILDING_VALUE_MODIFIER')) // 100
    v += dint('ADVANCED_START_CITY_COST') * a(sp, 'iGrowthPercent', 0) // 100
    for i in range(1, dint('INITIAL_CITY_POPULATION') + a(er, 'iFreePopulation', 0) + 1):
        th = max(1, (dint('BASE_CITY_GROWTH_THRESHOLD') + i * dint('CITY_GROWTH_MULTIPLIER')) * a(sp, 'iGrowthPercent', 0) // 100 * a(er, 'iGrowthPercent', 0) // 100)
        v += th * dint('ADVANCED_START_POPULATION_COST') // 100
    return v


def unit_cost(S, u, sp, er):
    cls = one(u, 'Class')
    n = sum(1 for x in S['units'] if one(x['type'], 'Class') == cls)
    v = a(u, 'iCost', 0) * (100 + n * a(cls, 'iInstanceCostModifier', 0)) // 100 * dint('UNIT_PRODUCTION_PERCENT') // 100
    v = v * a(sp, 'iTrainPercent', 0) // 100 * a(er, 'iTrainPercent', 0) // 100
    if a(civ_unit(S['me']['civ'], cls), 'bFound', False): v += new_city_value(S, sp, er)
    if u in MISSIONARIES and S['me']['civics'].get('CIVICOPTION_RELIGION') == 'CIVIC_STATE_RELIGION': v = v * 75 // 100
    return max(1, v)


def building_cost(S, b, sp, er, count, techs):
    v = a(b, 'iCost', 0) * dint('BUILDING_PRODUCTION_PERCENT') // 100 * a(sp, 'iConstructPercent', 0) // 100 * a(er, 'iConstructPercent', 0) // 100
    v = max(1, v)
    m = building_cost_mod(S, b, count, techs)
    return v * m // 100 if m > 1 else v


ct = collections.Counter(); cex = []; cfit = {}; cmods = collections.Counter()
for path in STATES:
    try: S = json.load(open(path))
    except Exception: continue
    g = S['game']
    if not S.get('cities'): continue
    techs = set(S['me']['techs'])
    count = collections.Counter(bclass(h) for cc in S['cities'] for h in cc.get('buildings', []))
    known = 'speed' in g and 'startEra' in g
    pairs = [(g['speed'], g['startEra'])] if known else [(sp, er) for sp in SPEEDS for er in ERA]
    gdir = os.path.dirname(os.path.dirname(path))
    for c in S['cities']:
        for kind, lst in (('unit', c.get('canTrain', [])), ('building', c.get('canBuild', []))):
            for e in lst:
                if 'needed' not in e: continue
                x = e['type']
                fit = {pr for pr in pairs if (unit_cost(S, x, *pr) if kind == 'unit' else building_cost(S, x, *pr, count, techs)) == e['needed']}
                if kind == 'building' and building_cost_mod(S, x, count, techs) > 1: cmods[x] += 1
                if kind == 'unit' and x in MISSIONARIES and S['me']['civics'].get('CIVICOPTION_RELIGION') == 'CIVIC_STATE_RELIGION': cmods[x] += 1
                if kind == 'unit' and a(one(x, 'Class'), 'iInstanceCostModifier', 0): cmods['instance cost ' + x] += 1
                if known:
                    ct[kind + ' entries'] += 1; ct[kind + (' equal' if fit else ' different')] += 1
                    if not fit and len(cex) < 8: cex.append((path, c['name'], x, e['needed'], unit_cost(S, x, *pairs[0]) if kind == 'unit' else building_cost(S, x, *pairs[0], count, techs)))
                else:
                    ct['entries in states without speed'] += 1
                    cfit[gdir] = fit if gdir not in cfit else cfit[gdir] & fit
print(f"cost: with the state's speed and start era: units {ct['unit entries']} entries, equal {ct['unit equal']}, different {ct['unit different']}; "
      f"buildings {ct['building entries']}, equal {ct['building equal']}, different {ct['building different']}")
for x in cex: print('  different:', x)
print('  entries where a Python cost modifier or an instance cost applied: ' + ('; '.join(f'{k} {n}' for k, n in cmods.most_common()) or 'none'))
for gdir in sorted(cfit):
    print(f"  {os.path.basename(gdir)} (no speed or start era in its states): (speed, start era) pairs that give every entry: " + (', '.join(f'{a_}/{b_}' for a_, b_ in sorted(cfit[gdir])) or 'none'))

# ---------------------------------------------------------------------------------------------------------------------
# plot builds: for each plot of a state's map export that the export gives a build list for (land or water, not a peak
# or a city, owned by no one or by the seat), the improvements the map says the seat's workers can build there today
# must equal the export's list, and each listed build's yield must equal the export's.
#
# The export (HarnessPlay.cpp mapJson) lists every build that makes an improvement, makes no route and makes another
# improvement than the plot's, for which buildNow holds; its yield is calculateNatureYield (without the feature when the
# build removes it) plus calculateImprovementYieldChange for the seat. buildNow is, on the seat's plots,
# CvPlayer::canBuild(plot, build) with the default arguments; on a plot no one owns, the build's PrereqTech and the
# feature's tech (CvBuildInfo::getFeatureTech; CvTeam::isHasTech(NO_TECH) is true), CvPlot::canBuild with bTestVisible
# and CvPlot::canHaveImprovement without bPotential.
#   CvPlayer::canBuild   PrereqTech known; CvPlot::canBuild; the feature's tech known; gold >= iCost x (100 +
#                        inflation) / 100 (inflation and build progress are not in the state: open where iCost > 0).
#   CvPlot::canBuild     (USE_CAN_BUILD_CALLBACK 0) canHaveImprovement(bPotential = bTestVisible); the plot's
#                        improvement not bPermanent, not this one, and its last upgrade (finalImprovementUpgrade) not
#                        this one's last upgrade; without bTestVisible, a plot of another team only for bOutsideBorders
#                        improvements on unowned plots (the seat's own plots pass).
#   CvPlot::canHaveImprovement  not a city; not impassable (peak, or the terrain's or feature's bImpassable); the
#                        improvement's bWater = the plot's; the feature not bNoImprovement; a resource the team sees with
#                        bBonusMakesValid makes it valid at once; bNoFreshWater; bRequiresFlatlands (plot type land:
#                        not hills); bRequiresFeature; then valid by bHillsMakesValid, bFreshWaterMakesValid,
#                        bRiverSideMakesValid, TerrainMakesValids or FeatureMakesValids; bRequiresRiverSide: a cardinal
#                        neighbour across a river without this improvement; PrereqNatureYields against
#                        calculateNatureYield; bRequiresIrrigation without bPotential, unless the plot's team has
#                        bIgnoreIrrigation: isIrrigationAvailable.
#   calculateNatureYield terrain Yields, YieldInfo iHillsChange and iPeakChange, iLakeChange on a lake (water area of at
#                        most LAKE_MAX_AREA_SIZE plots, CvArea::isLake: known when the area is closed in the export,
#                        else from the scenario map when it fits the export, scenario_areas), the seen
#                        resource's YieldChanges, river (the feature's RiverYieldChange, or the terrain's when there is no
#                        feature or it is ignored), HillsYieldChange likewise, the feature's YieldChanges; at least 0.
#   isIrrigationAvailable the plot irrigated, or fresh water, or a neighbour irrigated. A plot is irrigated
#                        (updateIrrigated: the irrigation path finder over isPotentialIrrigation plots) when it is
#                        potential irrigation (a city not on hills, or a bCarriesIrrigation improvement, on a plot of a
#                        team with bIrrigation) and its 8-connected group of such plots holds a fresh-water plot. The
#                        seat's team is taken as the seat alone (its techs are the state's). Plots of other players
#                        (their techs are not in the state) and groups touching plots the export lacks are open.
#   calculateImprovementYieldChange (for the seat) YieldChanges; RiverSideYieldChange on a river side; HillsYieldChange
#                        on hills; IrrigatedYieldChange where irrigation is available; RouteYieldChanges of the plot's
#                        route; the player's improvement yield change (only CvPlayer::processCivic writes it: the held
#                        civics' ImprovementYieldChanges); the team's (only CvTeam::processTech writes it from C++: the
#                        known techs' TechYieldChanges; mod Python never calls CyTeam::changeImprovementYieldChange);
#                        the seen resource's BonusTypeStructs YieldChanges.
# The export is of plots as the seat's team has revealed them: on a plot not visible now the owner, improvement and route
# may have changed since; differences there are counted apart.
YIELDS = [n for n in NODE if TYPE[n] == 'YieldInfo']
YIELDS.sort(key=lambda y: ('YIELD_FOOD', 'YIELD_PRODUCTION', 'YIELD_COMMERCE').index(y))
CARD = ((0, 0, 1), (2, 1, 0), (4, 0, -1), (6, -1, 0))  # (direction bit, dx, dy): north, east, south, west (DirectionTypes)
NEAR = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
IMP_BUILDS = [b for b in NODE if TYPE[b] == 'BuildInfo' and one(b, 'ImprovementType') and not one(b, 'RouteType')]
IRRIGATION_TECHS = {n for n in NODE if TYPE[n] == 'TechInfo' and a(n, 'bIrrigation')}
IGNORE_IRRIGATION_TECHS = {n for n in NODE if TYPE[n] == 'TechInfo' and a(n, 'bIgnoreIrrigation')}


def y3(v):  # a yield list; the XML may stop early (BonusInfo YieldChanges of 2 values), the rest read as 0
    return list(v or []) + [0] * (3 - len(v or []))


def vec(v, key):
    """A yield vector from an edge value: {key: [f, h, c]} or {key: [[f, h, c]]}."""
    x = (v or {}).get(key) or [0, 0, 0]
    if x and isinstance(x[0], list): x = x[0]
    return list(x) + [0] * (3 - len(x))


def final_upgrade(imp):
    seen = 0
    while one(imp, 'ImprovementUpgrade') and seen <= 100: imp = one(imp, 'ImprovementUpgrade'); seen += 1
    return imp


class PlotView:
    """A state's map export, with the derived plot facts the rules read; None stands for open."""
    def __init__(self, S):
        self.S, self.M = S, S['map']
        self.P = {(p[0], p[1]): p for p in self.M['plots']}
        self.seat = S['game']['seat']
        self.techs = set(S['me']['techs'])
        self.civics = set(S['me']['civics'].values())
        self.area = areas(S)
        self._irr = None
        self._why = {}   # why a plot's irrigation is open
        sa = scenario_areas(S['_path']) if S.get('_path') else None
        self.scn = sa if sa and scenario_fits(S, sa) else None
        PBSCN['states the scenario map fits' if self.scn else ('states the scenario map does not fit' if sa else 'states without a scenario')] += 1

    def at(self, x, y):
        if self.M.get('wrapX'): x %= self.M['w']
        if self.M.get('wrapY'): y %= self.M['h']
        if not (0 <= x < self.M['w'] and 0 <= y < self.M['h']): return 'off'
        return self.P.get((x, y))

    def feat(self, p): return 'FEATURE_' + p[4] if p[4] else None
    def ter(self, p): return 'TERRAIN_' + p[2]
    def bonus(self, p): return 'BONUS_' + p[6] if p[6] else None
    def imp(self, p): return 'IMPROVEMENT_' + p[7] if p[7] else None

    def impassable(self, p):
        if p[3] == 'p': return True
        return bool(a(self.feat(p), 'bImpassable')) if self.feat(p) else bool(a(self.ter(p), 'bImpassable'))

    def river_side(self, p): return any(p[20] >> d & 1 for d, _, _ in CARD)

    def lake(self, p):
        if p[3] != 'w': return False
        n, _, closed = self.area[p[18]]
        lim = dint('LAKE_MAX_AREA_SIZE')   # CvArea::isLake (CvArea.cpp:358-361)
        if n > lim: return False
        if closed: return True
        if self.scn is None: return None
        PBSCN['lake decisions from the scenario map'] += 1
        return self.scn[1][self.scn[0][(p[0], p[1])]] <= lim

    def nature(self, p, ignore_feature=False):
        if self.impassable(p): return [0, 0, 0]
        f, tr, b = self.feat(p), self.ter(p), self.bonus(p)
        lake = self.lake(p)
        if lake is None: return None
        out = []
        for i, Y in enumerate(YIELDS):
            v = y3(a(tr, 'Yields'))[i]
            if p[3] == 'h': v += a(Y, 'iHillsChange', 0)
            if p[3] == 'p': v += a(Y, 'iPeakChange', 0)
            if lake: v += a(Y, 'iLakeChange', 0)
            if b: v += y3(a(b, 'YieldChanges'))[i]
            src = tr if (ignore_feature or not f) else f
            if p[5]: v += y3(a(src, 'RiverYieldChange'))[i]
            if p[3] == 'h': v += y3(a(src, 'HillsYieldChange'))[i]
            if f and not ignore_feature: v += y3(a(f, 'YieldChanges'))[i]
            out.append(max(0, v))
        return out

    def irrigated(self):
        """Per plot: True, False or None (open), by updateIrrigated's rule."""
        if self._irr is not None: return self._irr
        has_irr = bool(self.techs & IRRIGATION_TECHS)
        # another player's techs: ours less those we have and they lack, plus those they have and we lack (the state's
        # techsWeHave and techsTheyHave list every such tech, HarnessPlay.cpp); a player not in the state stays open
        theirs = {}
        for q in self.S.get('players', []):
            if 'techsTheyHave' not in q: continue
            ts = (self.techs - {e['tech'] if isinstance(e, dict) else e for e in q.get('techsWeHave', [])}) | \
                 {e['tech'] if isinstance(e, dict) else e for e in q.get('techsTheyHave', [])}
            theirs[q['id']] = bool(ts & IRRIGATION_TECHS)
        pot = {}
        for k, p in self.P.items():
            carrier = (p[16] and p[3] != 'h') or (self.imp(p) and a(self.imp(p), 'bCarriesIrrigation'))
            if not carrier or p[9] == -1: continue
            if p[9] == self.seat: pot[k] = has_irr
            elif p[17] and p[9] in theirs: pot[k] = theirs[p[9]]   # visible now: owner and improvement as they are
            else:
                pot[k] = None
                self._why[k] = "another player's plot not visible now" if p[9] in theirs else 'a plot of a player not in the state'
        irr = {k: False for k in self.P}
        done = set()
        for k0 in pot:
            if k0 in done: continue
            comp, stack, edge = [], [k0], False
            done.add(k0)
            while stack:
                k = stack.pop(); comp.append(k)
                for dx, dy in NEAR:
                    q = self.at(k[0] + dx, k[1] + dy)
                    if q is None: edge = True; continue
                    if q == 'off': continue
                    kk = (q[0], q[1])
                    if kk in pot and kk not in done: done.add(kk); stack.append(kk)
            sure = [k for k in comp if pot[k] is True]
            # irrigated for sure: a group of sure plots holding fresh water (computed over the sure plots alone)
            sub, seen = {}, set()
            for s in sure:
                if s in seen: continue
                g, st = [], [s]; seen.add(s)
                while st:
                    k = st.pop(); g.append(k)
                    for dx, dy in NEAR:
                        q = self.at(k[0] + dx, k[1] + dy)
                        if q in (None, 'off'): continue
                        kk = (q[0], q[1])
                        if kk in pot and pot[kk] is True and kk not in seen: seen.add(kk); st.append(kk)
                wet = any(self.P[k][14] for k in g)
                for k in g: sub[k] = wet
            for k in comp:
                if pot[k] is None: irr[k] = None
                elif sub.get(k): irr[k] = True
                elif edge or any(pot[c] is None for c in comp):
                    irr[k] = None
                    self._why.setdefault(k, 'its group reaches plots not in the export' if edge else "its group holds another player's plot not visible now")
                else: irr[k] = False
        self._irr = irr
        return irr

    def irrigation_available(self, p):
        irr = self.irrigated()
        k = (p[0], p[1])
        if irr[k]: return True
        if p[14]: return True
        why = {self._why.get(k, '?')} if irr[k] is None else set()
        for dx, dy in NEAR:
            q = self.at(p[0] + dx, p[1] + dy)
            if q is None: why.add('a neighbour not in the export'); continue
            if q == 'off': continue
            v = irr[(q[0], q[1])]
            if v: return True
            if v is None: why.add(self._why.get((q[0], q[1]), '?'))
        self.irr_why = why
        return None if why else False

    def can_have(self, p, imp, potential, fails, opens):
        """CvPlot::canHaveImprovement: appends failing rules to fails, open ones to opens."""
        if p[16]: fails.append('city'); return
        if self.impassable(p): fails.append('impassable'); return
        if bool(a(imp, 'bWater')) != (p[3] == 'w'): fails.append('bWater'); return
        f = self.feat(p)
        if f and a(f, 'bNoImprovement'): fails.append('feature bNoImprovement'); return
        b = self.bonus(p)
        if b and any(x == b and (v or {}).get('bBonusMakesValid') for x, v in E[imp]['BonusTypeStructs']): return
        if a(imp, 'bNoFreshWater') and p[14]: fails.append('bNoFreshWater'); return
        if a(imp, 'bRequiresFlatlands') and p[3] != 'f': fails.append('bRequiresFlatlands'); return
        if a(imp, 'bRequiresFeature') and not f: fails.append('bRequiresFeature'); return
        ok = (a(imp, 'bHillsMakesValid') and p[3] == 'h') or (a(imp, 'bFreshWaterMakesValid') and p[14]) \
            or (a(imp, 'bRiverSideMakesValid') and self.river_side(p)) or self.ter(p) in t(imp, 'TerrainMakesValids') \
            or (f and f in t(imp, 'FeatureMakesValids'))
        if not ok: fails.append('nothing makes it valid'); return
        if a(imp, 'bRequiresRiverSide'):
            ok, unk = False, False
            for d, dx, dy in CARD:
                if not p[20] >> d & 1: continue
                q = self.at(p[0] + dx, p[1] + dy)
                if q in (None, 'off'): unk = True; continue
                if self.imp(q) != imp: ok = True
            if not ok:
                if unk: opens.append('river-side neighbour not in the export')
                else: fails.append('bRequiresRiverSide'); return
        need = a(imp, 'PrereqNatureYields')
        if need:
            ny = self.nature(p)
            if ny is None: opens.append('lake (water area not closed in the export)')
            elif any(ny[i] < need[i] for i in range(3)): fails.append('PrereqNatureYields'); return
        team_ignores = p[9] == self.seat and bool(self.techs & IGNORE_IRRIGATION_TECHS)
        if not team_ignores and not potential and a(imp, 'bRequiresIrrigation'):
            ia = self.irrigation_available(p)
            if ia is None: opens.append('irrigation (' + '; '.join(sorted(self.irr_why)) + ')')
            elif not ia: fails.append('bRequiresIrrigation'); return
            elif not p[14]: IRR_CHAIN[p[17]] += 1  # irrigation from an irrigated neighbour, not fresh water

    def plot_can_build(self, p, b, test_visible, fails, opens):
        imp = one(b, 'ImprovementType')
        self.can_have(p, imp, test_visible, fails, opens)
        if fails: return
        cur = self.imp(p)
        if cur:
            if a(cur, 'bPermanent'): fails.append('plot improvement bPermanent'); return
            if cur == imp: fails.append('already there'); return
            if final_upgrade(cur) == final_upgrade(imp): fails.append('same last upgrade'); return

    def feature_tech(self, p, b):
        f = self.feat(p)
        for x, v in E[b]['FeatureStructs']:
            if x == f: return ((v or {}).get('also') or [None])[0]
        return None

    def build_now(self, p, b):
        fails, opens = [], []
        if one(b, 'PrereqTech') and one(b, 'PrereqTech') not in self.techs: fails.append('PrereqTech')
        ft = self.feature_tech(p, b) if self.feat(p) else None
        if ft and ft not in self.techs: fails.append('feature tech')
        if p[9] == self.seat:
            if not fails: self.plot_can_build(p, b, False, fails, opens)
            if not fails and a(b, 'iCost', 0) > 0: opens.append('build cost against gold (inflation, progress)')
        else:
            if not fails: self.plot_can_build(p, b, True, fails, opens)
            if not fails: self.can_have(p, one(b, 'ImprovementType'), False, fails, opens)
        return fails, opens

    def build_yield(self, p, b):
        imp = one(b, 'ImprovementType')
        f = self.feat(p)
        remove = bool(f) and any(x == f and ((v or {}).get('value') or v or {}).get('bRemove') for x, v in E[b]['FeatureStructs'])
        ny = self.nature(p, ignore_feature=remove)
        if ny is None: return None, 'lake'
        y = y3(a(imp, 'YieldChanges'))
        add = lambda v: [y[i] + v[i] for i in range(3)]
        if self.river_side(p): y = add(y3(a(imp, 'RiverSideYieldChange')))
        if p[3] == 'h': y = add(y3(a(imp, 'HillsYieldChange')))
        if a(imp, 'IrrigatedYieldChange'):
            ia = self.irrigation_available(p)
            if ia is None: return None, 'irrigation'
            if ia: y = add(y3(a(imp, 'IrrigatedYieldChange')))
        if p[8]:
            for x, v in E[imp]['RouteYieldChanges']:
                if x == 'ROUTE_' + p[8]: y = add(vec(v, 'RouteYields'))
        for c in self.civics:
            for x, v in E[c]['ImprovementYieldChanges']:
                if x == imp: y = add(vec(v, 'ImprovementYields'))
        for x, v in E[imp]['TechYieldChanges']:
            if x in self.techs: y = add(vec(v, 'TechYields'))
        bn = self.bonus(p)
        if bn:
            for x, v in E[imp]['BonusTypeStructs']:
                if x == bn: y = add(vec(v, 'YieldChanges'))
        return [ny[i] + y[i] for i in range(3)], None


IRR_CHAIN = collections.Counter()
pb = collections.Counter(); pbnear = collections.Counter(); pbdiff = collections.Counter(); pbex = []; pbsole = collections.Counter(); pbsole_b = collections.defaultdict(set)
pbopen = collections.Counter(); pbopen_g = collections.Counter(); pbstates = []
PB_RULES = ['PrereqTech', 'feature tech', 'city', 'impassable', 'bWater', 'feature bNoImprovement', 'bNoFreshWater',
            'bRequiresFlatlands', 'bRequiresFeature', 'nothing makes it valid', 'bRequiresRiverSide', 'PrereqNatureYields',
            'bRequiresIrrigation', 'plot improvement bPermanent', 'already there', 'same last upgrade']
for path in STATES:
    S = json.load(open(path)); S['_path'] = path
    M = S.get('map')
    if not M or not M.get('plots') or len(M['plots'][0]) < 21:
        if M and M.get('plots'): pb['map exports without build lists'] += 1
        continue
    V = PlotView(S)
    pbstates.append(f"{os.path.basename(os.path.dirname(os.path.dirname(path)))}/{os.path.basename(path)} turn {S['game'].get('turn')}")
    for p in M['plots']:
        if p[3] == 'p' or p[16] or p[9] not in (-1, V.seat): continue
        if p[19] is None:  # an export that leaves the builds out where the plot changed since last seen (DRAFTS.md)
            pb['plots changed since last seen, no build list'] += 1; continue
        pb['plots'] += 1
        vis = 'visible' if p[17] else 'not visible'
        game = {'BUILD_' + x[0]: x[1:4] for x in p[19]}
        mine, opened = set(), False
        for b in IMP_BUILDS:
            if one(b, 'ImprovementType') == V.imp(p): continue
            fails, opens = V.build_now(p, b)
            if not fails and opens:
                opened = True
                for o in opens: pbopen[o] += 1; pbopen_g[(o, b in game)] += 1
                if b in game: mine.add(b)  # open: take the game's answer, counted
                continue
            if not fails: mine.add(b)
            if len(fails) == 1 and b not in game: pbsole[fails[0]] += 1; pbsole_b[fails[0]].add(b)
        if vis == 'not visible' and mine:
            # the reading about the plots the game lists nothing on: their owner changed since they were last seen. Such
            # plots should lie nearer foreign cities (whose culture takes them) than the plots where both list builds
            d = min((max(abs(c['x'] - p[0]), abs(c['y'] - p[1])) for c in S.get('foreignCities', [])), default=None)
            pbnear[('the game lists none' if not game else 'the game lists builds', 'no foreign city known' if d is None else ('within 2' if d <= 2 else ('3 or 4' if d <= 4 else '5 or more')))] += 1
        if mine == set(game):
            pb['equal ' + vis] += 1
        else:
            pb['different ' + vis] += 1
            if not game: pb['different, the game lists none, ' + vis] += 1
            if game or vis == 'visible':
                for b in mine - set(game): pbdiff[('map only', vis, b)] += 1
                for b in set(game) - mine: pbdiff[('game only', vis, b)] += 1
            if len(pbex) < 12 and vis == 'visible': pbex.append(f"{path} plot {p[:10]} map only {sorted(mine - set(game))} game only {sorted(set(game) - mine)} fails {[(b, V.build_now(p, b)) for b in sorted(set(game) - mine)]}")
        for b in sorted(mine & set(game)):
            y, why = V.build_yield(p, b)
            if y is None: pb['yield open (' + why + ')'] += 1
            elif y == game[b]: pb['yield equal ' + vis] += 1
            else:
                pb['yield different ' + vis] += 1
                if len(pbex) < 24: pbex.append(f"{path} plot {p[:10]} {b} yield map {y} game {game[b]}")
print(f"plot builds: {len(pbstates)} states with build lists ({'; '.join(pbstates)}); {pb['map exports without build lists']} map exports without them; "
      f"{pb['plots']} plots" + (f" ({pb['plots changed since last seen, no build list']} more the export leaves without a build list: changed since last seen)" if pb['plots changed since last seen, no build list'] else '') + f"; equal {pb['equal visible']} visible and {pb['equal not visible']} not visible, different {pb['different visible']} visible and {pb['different not visible']} not visible")
print(f"  of the different plots not visible now, the game lists no build on {pb['different, the game lists none, not visible']} (the export takes a plot by its owner as last seen, CvPlot::getRevealedOwner, while buildNow tests the owner now: a plot another player has taken since it was last seen gets an empty list; reading, not checked: the owner now is not in the state)")
print(f"  yields of builds both list: equal {pb['yield equal visible']} visible and {pb['yield equal not visible']} not visible, different {pb['yield different visible']} visible and {pb['yield different not visible']} not visible "
      "(the yield counts the route now, CvPlot::getRouteType, the export's route column is the route as last seen), open " + (', '.join(f'{k[12:-1]} {n}' for k, n in pb.items() if k.startswith('yield open')) or '0'))
for k in ('the game lists none', 'the game lists builds'):
    row = {d: pbnear[(k, d)] for d in ('within 2', '3 or 4', '5 or more', 'no foreign city known')}
    print(f"  plots not visible where the map lists builds and {k}, by plot distance to the nearest foreign city known: " + ', '.join(f'{d} {n}' for d, n in row.items()))
print('  lake (a water area of at most LAKE_MAX_AREA_SIZE plots) where the export does not show the whole area: from the scenario map, ' + ', '.join(f'{k} {n}' for k, n in sorted(PBSCN.items())))
for (side, vis, b), n in pbdiff.most_common(): print(f'  {side} ({vis}, where the game lists builds): {b} in {n} plots')
if pbdiff: print('    (on a plot not visible now the improvement column is the one last seen, CvPlot::getRevealedImprovementType, while CvPlot::canBuild tests '
                 'the one there now: BUILD_COTTAGE alone refused on a plot where the game offers other builds fits a cottage-line improvement made since '
                 'it was last seen, "same last upgrade"; reading, not checked)')
for x in pbex: print('  example:', x)
print('  rules that alone kept a build from a plot, plots and distinct builds: ' + '; '.join(f'{r} {n} ({len(pbsole_b[r])})' for r, n in pbsole.most_common()))
print('  rules that alone decided nothing in these states (not tested): ' + (', '.join(r for r in PB_RULES if not pbsole[r]) or 'none'))
print(f"  irrigation by a chain (bRequiresIrrigation met through an irrigated neighbour, not fresh water): {IRR_CHAIN[1]} decisions on visible plots, {IRR_CHAIN[0]} on plots not visible")
print('  open (the game\'s answer taken): ' + ('; '.join(f'{r} {n}' for r, n in pbopen.most_common()) or 'none'))
for r in pbopen: print(f"    {r}: the game offers the build {pbopen_g[(r, True)]}, does not {pbopen_g[(r, False)]}")


# ---------------------------------------------------------------------------------------------------------------------
# combat: the game's odds for each attack the state lists (HarnessPlay.cpp military.attacks: a unit of ours, an enemy
# plot it can reach, getCombatOdds against the plot's getBestDefender, that defender's type and baseCombatStr) must equal
# combat.py's odds (toolchain/harness/combat.py, a port of maxCombatStr, currCombatStr, currFirepower and the
# Lead-From-Behind getCombatOdds) when combat.py reads every record from the map instead of records.json: each record is
# rebuilt from the node's attributes and its edges (an edge becomes an entry {<target type>Type: target, ...its value}),
# the defines from defines.tsv. A wrong or missing combat edge or attribute in the map shows as a difference here.
# The defender: the foreign units of the defender's type on the plot (their promotions, damage and fortify turns are in
# the state); where they differ, the odds of each are computed and the result is equal when one of them gives the game's
# odds and the defender the game chose is not known (counted apart). The plot: combat.py's plot_of from the state's map
# and the foreign city's defence. Barbarians and animals: a defender whose owner is not in the state's player list is open
# (the animal and barbarian bonuses need the owner's kind).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'toolchain', 'harness'))
import combat as COMBAT


class MapRecords:
    """records.json's rec(key), rebuilt from the map; drop: fields left out (for the coverage below)."""
    def __init__(self, drop=frozenset()): self._c, self.drop = {}, drop
    def rec(self, key):
        if key in self._c: return self._c[key]
        if TYPE.get(key) == 'Define' or (key in DEF and key not in NODE):
            r = {'iDefineIntVal': DEF.get(key)}  # a define's value is in defines.tsv, not on its node
        else:
            r = {k: v for k, v in NODE.get(key, {}).items() if k not in self.drop}
            for f, es in E[key].items():
                if f.startswith('python:') or f in self.drop or not es: continue
                if f in ('Combat', 'Class', 'Domain'):
                    r[f] = es[0][0]; continue
                out = []
                for tgt, v in es:
                    ent = {TYPE.get(tgt, '')[:-4] + 'Type': tgt}
                    if isinstance(v, dict) and 'value' in v and 'also' in v: v = v['value']
                    if isinstance(v, dict): ent.update(v)
                    out.append(ent)
                r[f] = out
        self._c[key] = r
        return r


MR = MapRecords()
BARBARIAN_PLAYER = 50
cbbarb = collections.Counter()
cbt = collections.Counter(); cbex = []; cbcover = collections.defaultdict(set); cbcases = []
for path in STATES:
    S = json.load(open(path))
    if not S.get('military') or not S.get('map'): continue
    seat = S['game']['seat']
    hc = seat_handicap(path, seat) or 'HANDICAP_NOBLE'
    CR = COMBAT.Rules(MR, hc)
    known = {p['id'] for p in S['players']} | {seat}
    mine = {u['id']: u for u in S['units']}
    for row in S['military']['attacks']:
        uid, x, y, turns, godds, dtype, dbase = row[:7]
        did = row[7] if len(row) > 7 else None   # the defender's id, in exports that carry it (DRAFTS.md)
        cbt['attacks'] += 1
        if dtype == 'NONE': cbt['no defender'] += 1; continue
        u = mine.get(uid)
        if u is None: cbt['attacker not in the state'] += 1; continue
        # the play seat is human (HH_playInit: SS_TAKEN, updateHuman); it matters only against barbarians and animals
        att = dict(type=u['type'], promotions=u.get('promotions', []), damage=u.get('damage', 0), fortifyTurns=u.get('fortifyTurns', 0),
                   owner=seat, x=u['x'], y=u['y'], human=True)
        cands = [f for f in S['foreignUnits'] if (f['x'], f['y']) == (x, y) and f['type'] == dtype and (did is None or f.get('id') == did)]
        if not cands: cbt['defender not in the state'] += 1; continue
        # a defender of the barbarian player (BARBARIAN_PLAYER = MAX_CIV_PLAYERS, 50: CvDefines.h:47,58) is barbarian; an
        # animal is a unit type with bAnimal (CvUnit::isAnimal reads the unit info). Another owner not in the state is open.
        if any(f['owner'] not in known and f['owner'] != BARBARIAN_PLAYER for f in cands):
            cbt['open: defender owner not a player in the state'] += 1; continue
        if a(dtype, 'iCombat', 0) != dbase: cbt['base strength different'] += 1
        res, case = set(), []
        for f in cands:
            d = dict(type=f['type'], promotions=f.get('promotions', []), damage=f.get('damage', 0), fortifyTurns=f.get('fortifyTurns', 0),
                     owner=f['owner'], x=x, y=y, barbarian=f['owner'] == BARBARIAN_PLAYER, animal=bool(a(f['type'], 'bAnimal', False)))
            if d['barbarian']: cbbarb['barbarian'] += 1; cbbarb['animal'] += d['animal']
            pl = COMBAT.plot_of(S, MR, x, y, f['owner'], (u['x'], u['y']))
            if pl is None: res.add('no plot'); continue
            res.add(CR.odds(att, d, pl)); case.append((att, d, pl))
        if 'no plot' in res: cbt['defender plot not in the export'] += 1; continue
        cbcases.append((hc, case, godds))
        if res == {godds}: cbt['equal'] += 1
        elif godds in res:
            cbt['equal for one of the candidate defenders'] += 1
            # CvUnit::LFBisBetterDefenderThan ranks by the defender's odds (LFBgetDefenderRank), adjusted by a value from
            # its experience, which the state does not give for foreign units: the best defender by odds alone is the
            # candidate the attacker has the lowest odds against
            cbt['  of them, the candidate the attacker has the lowest odds against' if godds == min(res) else '  of them, another candidate'] += 1
        else:
            cbt['different'] += 1
            if len(cbex) < 10: cbex.append(f"{path} {u['type']} {u.get('promotions')} at {u['x']},{u['y']} -> {dtype} at {x},{y}: game {godds}, map {sorted(res, key=str)}")
        cbcover['attacker'].add(u['type']); cbcover['defender'].add(dtype)
        cbcover['promotions'].update(u.get('promotions', [])); [cbcover['promotions'].update(f.get('promotions', [])) for f in cands]
        pl = COMBAT.plot_of(S, MR, x, y, cands[0]['owner'], (u['x'], u['y']))
        for k in ('hills', 'is_city', 'river_crossing', 'amphibious'):
            if pl.get(k): cbcover['plot'].add(k)
        if pl.get('feature'): cbcover['plot'].add(pl['feature'])
print(f"combat (odds with every record read from the map): {cbt['attacks']} attacks listed; equal {cbt['equal']}, equal for one of several candidate defenders "
      f"{cbt['equal for one of the candidate defenders']}, different {cbt['different']}; not compared: " +
      (', '.join(f'{k} {n}' for k, n in cbt.items() if k not in ('attacks', 'equal', 'different', 'equal for one of the candidate defenders') and not k.startswith('  ')) or 'none'))
print(f"  defenders of the barbarian player compared: {cbbarb['barbarian']} (animals {cbbarb['animal']})")
print('  equal for one of several candidates: ' + ', '.join(f'{k.strip()[8:]} {n}' for k, n in cbt.items() if k.startswith('  ')))
# coverage: each field combat.py reads, left out of the map in turn; the attacks whose odds would change are those the
# field decided (a field that changes none is not tested by these states)
CB_FIELDS = ['iCombat', 'iCombatPercent', 'UnitCombatMods', 'UnitClassAttackMods', 'UnitClassDefenseMods', 'DomainMods',
             'FeatureDefenses', 'FeatureAttacks', 'TerrainDefenses', 'TerrainAttacks', 'iCityDefense', 'iCityAttack',
             'iHillsDefense', 'iHillsAttack', 'iFirstStrikes', 'iChanceFirstStrikes', 'iFirstStrikesChange',
             'iChanceFirstStrikesChange', 'bFirstStrikeImmune', 'bImmuneToFirstStrikes', 'iCombatLimit', 'bNoDefensiveBonus',
             'bIgnoreBuildingDefense', 'iDefense', 'iDefenseModifier', 'bRiver', 'bAmphib', 'iKamikazePercent', 'iAnimalCombat']
cbdecided, cbbase = {}, {}
for fld in CB_FIELDS:
    rules, n = {}, 0
    for hc, case, godds in cbcases:
        if hc not in rules: rules[hc] = COMBAT.Rules(MapRecords(frozenset([fld])), hc)
        if hc not in cbbase: cbbase[hc] = COMBAT.Rules(MR, hc)
        if any(rules[hc].odds(*c) != cbbase[hc].odds(*c) for c in case): n += 1
    cbdecided[fld] = n
for x in cbex: print('  different:', x)
print('  fields that decided odds (attacks whose odds change without the field): ' + ('; '.join(f'{k} {n}' for k, n in cbdecided.items() if n) or 'none'))
print('  fields that decided nothing in these states (not tested): ' + (', '.join(k for k, n in cbdecided.items() if not n) or 'none'))
print(f"  coverage: attackers {', '.join(sorted(cbcover['attacker']))}; defenders {', '.join(sorted(cbcover['defender']))}; "
      f"promotions {', '.join(sorted(cbcover['promotions'])) or 'none'}; plots with {', '.join(sorted(cbcover['plot'])) or 'nothing special'}")


# ---------------------------------------------------------------------------------------------------------------------
# combat records: the combat values as combat.py reads them, from the map (MapRecords) and from the records the map was
# built from (records.json, --records=), compared for every unit type alone, every promotion on one carrier unit, every
# terrain, feature and improvement's defence, the handicaps' animal and barbarian bonuses and the combat defines. This
# holds the map's combat data to the records without a game, where no saved attack tested a field; that combat.py's
# rules equal the game's is what the combat check above shows, for the fields it lists as decided.
class JsonRecords:
    def __init__(self, path):
        J = json.load(open(path)); self.r = {}
        for kind, recs in J.items():
            for r in (recs.values() if isinstance(recs, dict) else recs):
                if not isinstance(r, dict): continue
                k = r.get('Type') or r.get('DefineName')
                if k and k not in self.r: self.r[k] = r
    def rec(self, key): return self.r.get(key, {})

if RECORDS:
    RR = JsonRecords(RECORDS)
    crm, crr = COMBAT.Rules(MR), COMBAT.Rules(RR)
    cr = collections.Counter(); crex = []; carry = collections.Counter()
    for k in ('DIE', 'DAMAGE', 'FORT', 'MAXFORT', 'HILLS', 'RIVER', 'AMPHIB', 'MAXHP', 'CITY_BARB'):
        cr['defines ' + ('equal' if getattr(crm, k) == getattr(crr, k) else 'different')] += 1
    for h in (n for n in NODE if TYPE[n] == 'HandicapInfo'):
        A, B = COMBAT.Rules(MR, h), COMBAT.Rules(RR, h)
        same = (A.animal_h, A.animal_ai, A.barb_h, A.barb_ai) == (B.animal_h, B.animal_ai, B.barb_h, B.barb_ai)
        cr['handicaps ' + ('equal' if same else 'different')] += 1
    units = sorted(n for n in NODE if TYPE[n] == 'UnitInfo')
    promos = sorted(n for n in NODE if TYPE[n] == 'PromotionInfo')
    carrier = 'UNIT_WARRIOR'
    for key in [(u, ()) for u in units] + [(carrier, (p,)) for p in promos]:
        # 'NONE' in the records and no edge in the map both mean no type (an animal's or a missionary's Combat)
        norm = lambda d: {k: (None if v == 'NONE' else v) for k, v in d.items()}
        am, ar = norm(crm._attrs(key)), norm(crr._attrs(key))
        if am == ar: cr[('unit types' if not key[1] else 'promotions') + ' equal'] += 1
        else:
            cr[('unit types' if not key[1] else 'promotions') + ' different'] += 1
            if len(crex) < 10: crex.append(f"{key}: " + ', '.join(f'{f} map {am.get(f)} records {ar.get(f)}' for f in sorted(set(am) | set(ar)) if am.get(f) != ar.get(f)))
        src = RR.rec(key[1][0] if key[1] else key[0])
        for f in CB_FIELDS:
            v = src.get(f)
            if v not in (None, 0, False, '', [], {}, 'NONE'): carry[f] += 1
    for kind, fld in (('TerrainInfo', 'iDefense'), ('FeatureInfo', 'iDefense'), ('ImprovementInfo', 'iDefenseModifier')):
        for n in (n for n in NODE if TYPE[n] == kind):
            vm, vr = int(MR.rec(n).get(fld) or 0), int(RR.rec(n).get(fld) or 0)
            cr[f'{kind} {fld} ' + ('equal' if vm == vr else 'different')] += 1
            if vr: carry[fld] += 1
    print('combat records (combat.py reading the map against reading records.json): ' + ', '.join(f'{k} {n}' for k, n in cr.items()))
    print('  records carrying each combat field (a mapping error would show in them): ' + ', '.join(f'{f} {carry[f]}' for f in CB_FIELDS))
    for x in crex: print('  different:', x)
