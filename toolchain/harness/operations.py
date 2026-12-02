#!/usr/bin/env python3
"""Operations of the play seat, Stage D: a worker schedule, settler operations and shared tiles, from the state's game
numbers (path turns, build turns, city yields) with the rules written here.

usage: operations.py <records.json> <play dir> <n>      prints the three

Worker schedule
  Jobs are the picture's (picture.jobs: a build a worker can do now on a plot of our cities that raises the plot's yield),
  one per plot (its best). Each worker starts where it stands; it takes, of the jobs left, the one with the most food
  gained per turn of walk and build (then hammers, then commerce), walks there (the game's path turns: from where it
  stands, the unit's own 'paths'; from a job plot, the state's 'routes' between job plots, for a two-move unit), builds
  (the game's turns for one worker), and is free at the end; the worker free soonest chooses next. The turn a job is done
  is the fork turn + the walk and build turns of that job and of every job before it in the worker's list (the
  improvement stands in the view of that turn; the self-test checks this in a fork).
Settler operations
  For each city that can train a Settler: its turns (the game's, with the food surplus a food-production item takes),
  then for each of the picture's sites the path turns from the city (state 'routes', citySites) and the turn the city
  would show: settler turns + path turns + 1 if the path is 0 turns, else + path turns or one more (a settler that arrives
  without moves left founds at its next turn; the moves left on arrival are not known before the settler exists).
Military (the state's 'military'; visible plots only)
  Attack options: each of our units that can attack, against every visible plot within 6 plots holding units or a city of
  a team at war with us that the game's pathfinder reaches with the attack flag: the path turns and the game's odds
  (getCombatOdds) against the defender it would meet now (getBestDefender). City defence: each city's best defender and the
  odds of every visible foreign unit that can attack within 4 plots if it attacked now (units at peace measured as if).
Trade
  Each city's partners as CvCity::updateTradeRoutes ranks them (calculateTradeProfit; cities whose plot we have revealed),
  current ones marked; one more route would take the best partner not current, its yield = profit x the player's trade
  yield modifier / 100. What gives routes: techs, civics and buildings with iTradeRoutes (records), with turns.
Shared tiles
  For each plot of ours in the radius of two or more of our cities and worked by one of them (A): A without it works its
  best free tile instead (the most food, then hammers; free: owned by us, belonging to A (CvPlot::getWorkingCity: only that
  city can work a plot), not worked, not a city, with a yield); a city B that does not work it would work it instead of
  its worked tile with the least food (then hammers). Each city's food is (base food + change) x its food modifier / 100
  (CvCity::getYieldRate), its surplus that minus what it eats (unchanged: the same citizens), its turns to grow
  (threshold - food stored) / surplus. The orders, as the game takes them (CvCity::alterWorkingPlot): B 'work' on its
  dropped tile (the citizen becomes a specialist), B 'work' on the shared plot twice (the first passes the plot to B and
  takes it from A, the second works it with that citizen), A 'work' on its free tile (A's freed citizen works it).
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import picture as PIC


def grow_turns(c, surplus):
    if surplus <= 0: return None
    return -(-(c['growthThreshold'] - c['food']) // surplus)


class Operations:
    def __init__(self, R, S, play=None):
        self.R, self.S = R, S
        self.pic = PIC.Picture(R, S, play)
        self.T = S['game']['turn']
        rt = S.get('routes') or {}
        self.rt = rt
        self.jp = [tuple(p) for p in rt.get('jobPlots', [])]
        self.idx = {p: i for i, p in enumerate(self.jp)}

    def plot_turns(self, a, b):
        if a == b: return 0
        i, j = self.idx.get(a), self.idx.get(b)
        if i is None or j is None: return None
        t = self.rt['jobTurns'][i][j]
        return None if t < 0 else t

    def schedule(self, horizon=60):
        jobs = {}
        for j in self.pic.jobs():
            if j['drops'] or j['loss']: continue          # trade-offs (picture.jobs) are the player's call, not scheduled
            if j['xy'] in self.pic.busy: continue          # a builder is already on it (building, or walking there to build)
            key = j['xy']
            if key not in jobs or (j['gain'][0], j['gain'][1], j['gain'][2]) > (jobs[key]['gain'][0], jobs[key]['gain'][1], jobs[key]['gain'][2]): jobs[key] = j
        builds = {key: (j['build'], j['build_turns'], j['gain'], j['now'], j['after']) for key, j in jobs.items()}
        workers = {}
        for u in self.S['units']:
            ui = self.R.rec(u['type'])
            if not ui.get('iWorkRate') or ui.get('Domain') != 'DOMAIN_LAND' or u.get('automated') or 'transport' in u: continue
            workers[u['id']] = dict(at=(u['x'], u['y']), t=0, first=True, paths={(q[0], q[1]): q[2] for q in u.get('paths', [])}, jobs=[])
        left = dict(builds)
        while left and workers:
            wid = min(workers, key=lambda w: (workers[w]['t'], w))
            w = workers[wid]
            if w['t'] >= horizon: break
            best = None
            for xy, (b, bt, gain, now, after) in left.items():
                walk = w['paths'].get(xy) if w['first'] else self.plot_turns(w['at'], xy)
                if walk is None: continue
                tot = walk + bt
                key = (gain[0] / tot, gain[1] / tot, gain[2] / tot, -tot)
                if best is None or key > best[0]: best = (key, xy, walk, b, bt, gain, now, after)
            if best is None: w['t'] = horizon; continue
            _, xy, walk, b, bt, gain, now, after = best
            w['t'] += walk + bt
            w['jobs'].append(dict(xy=xy, build=b, walk=walk, build_turns=bt, done=self.T + w['t'], now=now, after=after))
            w['at'], w['first'] = xy, False
            del left[xy]
        return {wid: w['jobs'] for wid, w in workers.items()}

    def settlers(self):
        out = []
        sites = {r['xy']: r for r in self.pic.sc.site_rows()}
        cs = {e['city']: e['sites'] for e in self.rt.get('citySites', [])}
        for c in self.S['cities']:
            st = next((u for u in c['canTrain'] if u['type'] == 'UNIT_SETTLER'), None)
            if st is None: continue
            rows = []
            for x, y, t in cs.get(c['id'], []):
                if (x, y) not in sites: continue
                lo = st['turns'] + (1 if t == 0 else t)
                rows.append(dict(xy=(x, y), path=t, earliest=self.T + lo, latest=self.T + lo + (0 if t == 0 else 1), site=sites[(x, y)]))
            rows.sort(key=lambda r: (-r['site']['food4'], r['earliest']))
            out.append(dict(city=c['id'], name=c['name'], settlerTurns=st['turns'], sites=rows))
        return out

    def shared(self):
        S, seat = self.S, self.S['game']['seat']
        cities = {c['id']: c for c in S['cities']}
        radius = {}
        for c in S['cities']:
            for p in c['plots']:
                radius.setdefault((p['x'], p['y']), []).append((c['id'], p))
        worked_any = {xy for xy, lst in radius.items() if any(p.get('worked') for _, p in lst)}
        centres = {(c['x'], c['y']) for c in S['cities']}
        out = []
        for xy, lst in radius.items():
            if len(lst) < 2 or xy in centres: continue
            a = next(((cid, p) for cid, p in lst if p.get('worked')), None)
            if a is None or a[1].get('owner') != seat: continue
            A, tile = cities[a[0]], a[1]['yield']
            free = [p for p in A['plots'] if p.get('owner') == seat and not p.get('worked') and p.get('workingCity', A['id']) == A['id']
                    and (p['x'], p['y']) not in worked_any and (p['x'], p['y']) not in centres and p['yield'] != [0, 0, 0]]
            rep = max(free, key=lambda p: (p['yield'][0], p['yield'][1]), default=None)
            dA = (rep['yield'][0] if rep else 0) - tile[0]
            for cid, p in lst:
                if cid == a[0]: continue
                B = cities[cid]
                bw = [q for q in B['plots'] if q.get('worked') and (q['x'], q['y']) != (B['x'], B['y'])]
                worst = min(bw, key=lambda q: (q['yield'][0], q['yield'][1]), default=None)
                if worst is None: continue
                dB = tile[0] - worst['yield'][0]
                def surplus(c, d):
                    food = (c['baseYield'][0] + d) * c['yieldModifier'][0] // 100
                    return food - (c['yieldRate'][0] - c['foodDiff']) if not c.get('foodProduction') else None
                sa, sb = surplus(A, dA), surplus(B, dB)
                out.append(dict(xy=xy, tile=tile, A=A['id'], B=cid, Areplacement=(rep['x'], rep['y']) if rep else None, Bdrops=(worst['x'], worst['y']),
                                Anow=A['foodDiff'], Aafter=sa, Bnow=B['foodDiff'], Bafter=sb,
                                Agrow=(grow_turns(A, A['foodDiff']), grow_turns(A, sa) if sa is not None else None),
                                Bgrow=(grow_turns(B, B['foodDiff']), grow_turns(B, sb) if sb is not None else None)))
        return out

    def military(self):
        """Attack options (each of our units against each enemy plot it reaches: path turns, the game's odds) and city
        defence (our best defender against every foreign unit that can attack within 4 plots), from the state's military."""
        M = self.S.get('military') or {}
        att = sorted(M.get('attacks', []), key=lambda a: (-a[4], a[3]))
        return att, M.get('defence', [])

    def trade(self):
        """Per city: its routes, its partners as the game ranks them (current marked), the profit of one more route (the
        best partner not current) and its trade yield at the player's trade yield modifier; and what gives routes
        (records: TechInfo, BuildingInfo, CivicInfo iTradeRoutes) with when."""
        M = self.S.get('military') or {}
        tym = self.S['me'].get('tradeYieldModifiers', [0, 0, 100])
        out = []
        for e in M.get('trade', []):
            c = next((x for x in self.S['cities'] if x['id'] == e['city']), None)
            if c is None: continue
            nxt = next((p for p in e['partners'] if not p[4]), None)
            out.append(dict(city=c['id'], name=c['name'], routes=e['routes'], profit=c.get('tradeProfit'), partners=e['partners'],
                            next=nxt, nextYield=[nxt[3] * m // 100 if m > 0 else 0 for m in tym] if nxt else None))
        sc = self.pic.sc
        src = []
        for t, (kind, r) in self.R.recs.items():
            n = r.get('iTradeRoutes') or 0
            if n <= 0 or kind not in ('TechInfo', 'BuildingInfo', 'CivicInfo'): continue
            if kind == 'TechInfo':
                if t in sc.known: continue
                pth = sc.tech_path(t)
                if pth is None: continue
                src.append((sc.turns(pth), f"tech {P.short(t)} +{n} (~{sc.turns(pth)} turns)"))
            elif kind == 'CivicInfo':
                if t in self.S['me']['civics'].values(): continue
                allowed = any(a['civic'] == t for a in self.S['me']['civicsAllowed'])
                pre = r.get('TechPrereq'); pth = sc.tech_path(pre) if pre not in (None, 'NONE') else frozenset()
                if pth is None: continue
                src.append((0 if allowed else sc.turns(pth), f"civic {P.short(t)} +{n} ({'allowed now' if allowed else '~%d turns' % sc.turns(pth)})"))
            else:
                now = [(c['name'], b['turns']) for c in self.S['cities'] for b in c['canBuild'] if b['type'] == t]
                if now: src.append((min(x[1] for x in now), f"building {P.short(t)} +{n} per city (can build now, fewest {min(x[1] for x in now)} turns)")); continue
                cls = r.get('BuildingClass')
                if t not in sc.myBuildings and any(b in sc.myBuildings for b, (k2, r2) in [(x, self.R.recs[x]) for x in sc.myBuildings] if r2.get('BuildingClass') == cls): continue
                pre = r.get('PrereqTech'); pth = sc.tech_path(pre) if pre not in (None, 'NONE') else None
                if pth is None or not pth: continue
                if sc.turns(pth) <= 150: src.append((sc.turns(pth), f"building {P.short(t)} +{n} per city (needs {P.short(pre)}, ~{sc.turns(pth)} turns; its other needs not checked)"))
        src.sort()
        return out, [x for _, x in src[:10]]

    def text(self):
        L = [f"OPERATIONS, turn {self.T} (rules in operations.py; path turns for {short(self.rt.get('type', 'no two-move unit'))} "
             f"{self.rt.get('unit', '')}, the game's)"]
        L.append('\nWORKER SCHEDULE (jobs in order; the turn each is done)')
        sch = self.schedule()
        if not sch: L.append('  no worker')
        for wid, jobs in sch.items():
            L.append(f"  unit {wid}: " + ('; '.join(f"{j['build']} {j['xy']} {'/'.join(map(str, j['now']))}->{'/'.join(map(str, j['after']))} walk {j['walk']} build {j['build_turns']}, done turn {j['done']}" for j in jobs[:6]) or 'no job it can reach'))
        L.append('\nSETTLER OPERATIONS (Settler turns; then for the best sites, path turns and the turn the city would show)')
        st = self.settlers()
        if not st: L.append('  no city can train a Settler')
        for e in st:
            L.append(f"  city {e['city']}: Settler in {e['settlerTurns']} turns; " + ('; '.join(f"{r['xy']} path {r['path']}, city at turn {r['earliest']}" + (f"-{r['latest']}" if r['latest'] != r['earliest'] else '') for r in e['sites'][:4]) or 'no site within 8 plots with a path'))
        L.append('\nSHARED TILES (moving a worked tile to another of our cities: food surplus and turns to grow, now -> after)')
        sh = self.shared()
        if not sh: L.append('  none')
        for e in sh:
            L.append(f"  {e['xy']} {'/'.join(map(str, e['tile']))}: city {e['A']} works it (surplus {e['Anow']} -> {e['Aafter']}, grows in {e['Agrow'][0]} -> {e['Agrow'][1]} turns, "
                     f"takes {e['Areplacement']}); city {e['B']} (surplus {e['Bnow']} -> {e['Bafter']}, grows in {e['Bgrow'][0]} -> {e['Bgrow'][1]} turns, drops {e['Bdrops']})")
        att, dfn = self.military()
        L.append('\nATTACK OPTIONS (by enemy plot: the best odds of any of our units against the defender it would meet now, and the soonest arrival)')
        if not att: L.append('  none: no enemy unit or city within 6 plots of a unit that can attack (or not at war)')
        by = {}
        for a in att: by.setdefault((a[1], a[2]), []).append(a)
        for xy, lst in sorted(by.items(), key=lambda kv: (-max(a[4] for a in kv[1]), min(a[3] for a in kv[1]))):
            best = max(lst, key=lambda a: (a[4], -a[3])); soon = min(lst, key=lambda a: (a[3], -a[4]))
            L.append(f"  {xy}: defender {short(best[5])} (str {best[6]}); best odds {best[4] / 10:.1f}% (unit {best[0]}, {best[3]} turn(s)); "
                     f"soonest unit {soon[0]} in {soon[3]} turn(s) at {soon[4] / 10:.1f}%; {len(lst)} of our units reach it")
        L.append('\nCITY DEFENCE (our best defender; each foreign unit within 4 plots and its odds if it attacked now)')
        for e in dfn:
            th = sorted(e['threats'], key=lambda x: -x[5])
            L.append(f"  city {e['city']}: defender {short(e['defender'])} (str {e['defenderStr']}); " +
                     ('; '.join(f"{short(x[1])} of P{x[0]} at ({x[2]},{x[3]}){' AT WAR' if x[4] else ''}: {x[5] / 10:.1f}%" for x in th[:5]) or 'no foreign attacker within 4 plots'))
        tr, src = self.trade()
        L.append('\nTRADE (routes; the best partners as the game ranks them, * current; one more route would bring)')
        for e in tr:
            ps = ', '.join(f"{'*' if p[4] else ''}P{p[0]} ({p[1]},{p[2]}) {p[3]}" for p in e['partners'][:4]) or 'no partner in our trade network'
            nx = f"one more route: ({e['next'][1]},{e['next'][2]}) profit {e['next'][3]}, yield {'/'.join(map(str, e['nextYield']))}" if e['next'] else 'no partner left for one more route'
            L.append(f"  city {e['city']}: {e['routes']} route(s), profit {e['profit']}; partners {ps}; {nx}")
        L.append('  more routes from: ' + ('; '.join(src) or 'nothing within reach'))
        return '\n'.join(L)


def short(t):
    return P.short(t) if t else ''


def danger(S, sc, xy, radius=2):
    """Foreign units of players we are at war with (and barbarians) within radius plots of xy."""
    war = {p['id'] for p in S['players'] if p.get('atWar')} | {50}
    return [u for u in S.get('foreignUnits', []) if (u['owner'] in war or u.get('atWar')) and sc.dist((u['x'], u['y']), xy) <= radius
            and u.get('str', 0) > 0]


def orders(R, S, play):
    """The improve order of each idle builder's first scheduled job (no mission, able to move, not automated). At war: no
    job on a plot within 2 plots of an enemy fighter, and an idle worker that close goes to our nearest city instead."""
    out = []
    O = Operations(R, S, play)
    sc = O.pic.sc
    for u in S['units']:
        if R.rec(u['type']).get('DefaultUnitAI') != 'UNITAI_WORKER' or 'mission' in u or not u['canMove'] or u.get('automated'): continue
        if u.get('activity') not in (None, 'AWAKE'): continue
        if danger(S, sc, (u['x'], u['y'])) and not any((c['x'], c['y']) == (u['x'], u['y']) for c in S['cities']):
            c = min(S['cities'], key=lambda c: sc.dist((c['x'], c['y']), (u['x'], u['y'])))
            out.append(f"move {u['id']} {c['x']} {c['y']}")
    moved = {int(o.split()[1]) for o in out}
    # first: resources on our plots that do not count yet. The improvement that makes them count (bBonusTrade) if it is
    # missing and buildable now, else the cheapest route build we can do (they count only when connected by route)
    trade = {}
    for t, (kind, r) in R.recs.items():
        if kind != 'ImprovementInfo': continue
        bs = r.get('BonusTypeStructs') or []
        while bs and isinstance(bs[0], list): bs = [x for y in bs for x in y]
        for e in bs:
            if isinstance(e, dict) and e.get('bBonusTrade'): trade.setdefault(e['BonusType'], set()).add(t)
    known = set(S['me']['techs'])
    routes = sorted((int(r.get('iTime') or 0), t) for t, (k, r) in R.recs.items() if k == 'BuildInfo' and r.get('RouteType') not in (None, 'NONE')
                    and (r.get('PrereqTech') in (None, 'NONE') or r.get('PrereqTech') in known))
    O.pic.jobs()                                    # fills O.pic.busy
    busy = set(O.pic.busy)
    need = []
    for c in S['cities']:
        for p in c['plots']:
            if not p.get('bonus') or p.get('owner') != S['game']['seat'] or p.get('connected') or (p['x'], p['y']) in busy: continue
            if (p['x'], p['y']) == (c['x'], c['y']) or danger(S, sc, (p['x'], p['y'])): continue
            mp = (sc.plots() or {}).get((p['x'], p['y'])) or {}
            imps = trade.get(p['bonus'], set())
            b = None
            if imps and p.get('improvement') not in imps:
                b = next((bd['build'] for bd in p.get('builds', []) if bd.get('now') and bd.get('stages') and bd['stages'][0]['imp'] in imps), None)
            elif routes and not mp.get('route'): b = routes[0][1]     # a plot with a route that still does not count: not a route problem
            if b: need.append(((p['x'], p['y']), b.replace('BUILD_', '')))
    for xy, b in need:
        idle = [u for u in S['units'] if R.rec(u['type']).get('DefaultUnitAI') == 'UNITAI_WORKER' and 'mission' not in u and u['canMove']
                and not u.get('automated') and u.get('activity') in (None, 'AWAKE') and u['id'] not in moved]
        if not idle: break
        w = min(idle, key=lambda u: sc.dist((u['x'], u['y']), xy))
        out.append(f"improve {w['id']} {xy[0]} {xy[1]} {b}"); moved.add(w['id'])
    for wid, js in O.schedule().items():
        if wid in moved: continue
        js = [j for j in js if not danger(S, sc, j['xy'])]
        u = next((x for x in S['units'] if x['id'] == wid), None)
        if u is None or 'mission' in u or not u['canMove'] or u.get('automated') or not js: continue
        # workers only, and awake: a fighter that can build camps, or a unit the player put to sleep or fortified, stays put
        if R.rec(u['type']).get('DefaultUnitAI') != 'UNITAI_WORKER' or u.get('activity') not in (None, 'AWAKE'): continue
        j = js[0]
        out.append(f"improve {wid} {j['xy'][0]} {j['xy'][1]} {j['build']}")
    return out


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    if len(sys.argv) > 4 and sys.argv[4] == 'orders':
        print('\n'.join(orders(P.Rules(rec), P.load_state(d, n), d)))
        return
    print(Operations(P.Rules(rec), P.load_state(d, n), d).text())


if __name__ == '__main__':
    main()
