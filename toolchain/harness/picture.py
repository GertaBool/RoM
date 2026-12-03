#!/usr/bin/env python3
"""The strategic picture of the play seat, Stage B: entities computed from the state, the records and the plot memory, the
graph of their relations, properties derived from that graph, and a digest.

usage: picture.py <records.json> <play dir> <n>     prints the digest of state.<n>.json
       (play_screens.py writes it as the 'digest' screen)

Every figure is the game's (the state) or a sum or comparison of the game's figures; every property has its definition
here. Nothing is weighted by hand: things are compared in the game's own units (turns, food, hammers, commerce).

Entities
  city    potential: the plots its culture claims now (ring 1, at culture distance 1) and at the next level (ring 2), and
          the best yield workable now on each (as it is or after one improvement buildable today); growth: turns to the
          next size (the game's), the first size with an angry citizen and the first with a health penalty (the game's
          numbers with more citizens); limits (definition, every one that applies, in this order):
            production eats the food   the item in production is a food-production item (Worker, Settler): no growth
                                       until it is done (CvCity::foodDifference with isFoodProduction)
            no food surplus            the surplus is 0 or less (not food production)
            angry citizens now         the city has angry citizens (they work no tile and eat); else
            happiness at the next size the next size brings an angry citizen
            health penalty now         more bad health than good now (a food per point); else
            health at the next size    the next size brings more bad health than good
  job     for each unit that builds improvements and each plot of our cities with a build it can do now: walk turns (the
          game's path turns, state 'paths': [x, y, turns, moves left on arrival]), build turns (one worker, the game's), the yield gain of the plot's first stage
          over its yield now, gain per worker turn (gain / (walk + build)), whether the plot is worked, and for a resource
          plot whether it is connected to its city (a resource counts only when connected; a tile's yield counts when
          worked, connected or not)
  site    the sites screen's measures (play_screens.site_rows) and, from the game's paths, the turns of our nearest unit
          that founds cities; the nearest foreign city known (plot memory) in plots
  region  each area (landmass or body of water) with revealed land: land plots revealed, plots where we can found now,
          our cities, foreign cities known
  rival   each player met: score, power, cities, techs (the diplomacy figures the game shows); its cities we know (plot
          memory: size when last seen, how long ago) and the distance of the nearest to our nearest city
Graph: nodes are our cities, our units, sites, resources on our plots, foreign cities and foreign units seen; edges carry
the game's numbers (path turns, connection, the plots two of our cities share, plot distance for foreign units).
Derived properties (definitions):
  contested site     a known foreign city is within 6 plots of the site (its culture or settlers may take it first)
  unconnected        a resource on a plot of ours with an improvement, not connected to its city
  shared tile        a plot in the radius of two or more of our cities
  idle               a unit of ours with moves left, awake, no mission, not automated
  within reach       a foreign unit with combat strength whose plot distance to one of our cities is at most its moves
                     (terrain can slow it, roads can speed it; a flag to look, not a path)
"""
import json, os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import whatif
import memory as MEM


def short(t):
    return P.short(t) if t else ''


class Picture:
    def __init__(self, R, S, play=None):
        self.R, self.S = R, S
        self.sc = P.Screens(R, S, None)
        self.sc.dir = play
        self.M = MEM.load(play) if play else {'turn': None, 'plots': {}, 'cities': {}, 'units': {}}
        self.seat = S['game']['seat']
        self.T = S['game']['turn']
        self.map = self.sc.plots() or {}

    # ------------------------------------------------------------------ entities
    def cities(self):
        out = []
        for c in self.S['cities']:
            rings = {1: [], 2: []}
            for p in c['plots']:
                if (p['x'], p['y']) == (c['x'], c['y']): continue
                d = self.sc.culture_distance(p['x'] - c['x'], p['y'] - c['y'])
                if d not in rings: continue
                mp = self.map.get((p['x'], p['y']))
                best = self.sc.best_now(mp) if mp else ((p['yield'][0], p['yield'][1], p['yield'][2]), None, 0)
                rings[d].append((best[0], (p['x'], p['y']), best[1], p.get('owner') == self.seat))
            for k in rings: rings[k].sort(reverse=True)
            lim = whatif.limits(c) or {}
            limits = []
            if c.get('foodProduction'): limits.append(f"production eats the food ({c['queue'][0]['item'] if c['queue'] else '?'}, {c['queue'][0].get('turns', '?') if c['queue'] else '?'} turns)")
            elif c['foodDiff'] <= 0: limits.append('no food surplus')
            if c['angry'] > 0: limits.append(f"{c['angry']} angry citizen(s) now")
            elif lim.get('firstAngry') == c['pop'] + 1: limits.append('happiness at the next size')
            if c['badHealth'] > c['goodHealth']: limits.append(f"health penalty now ({c['badHealth'] - c['goodHealth']} food)")
            elif lim.get('firstUnhealthy') == c['pop'] + 1: limits.append('health at the next size')
            out.append(dict(id=c['id'], name=P.short(c['name'].replace('TXT_KEY_CITY_NAME_', 'X_')).title(), xy=(c['x'], c['y']), pop=c['pop'],
                            nextSize=c['foodTurns'], firstAngry=lim.get('firstAngry'), firstUnhealthy=lim.get('firstUnhealthy'),
                            limits=limits, ring1=rings[1], ring2=rings[2], city=c))
        return out

    def jobs(self):
        out = []
        cityplots = {}
        for c in self.S['cities']:
            for p in c['plots']:
                if p.get('owner') == self.seat: cityplots.setdefault((p['x'], p['y']), (c, p))
        trade = {}                                # resource -> improvements that make it count (bBonusTrade)
        for t, (kind, r) in self.R.recs.items():
            if kind != 'ImprovementInfo': continue
            bs = r.get('BonusTypeStructs') or []
            while bs and isinstance(bs[0], list): bs = [x for y in bs for x in y]
            for e in bs:
                if isinstance(e, dict) and e.get('bBonusTrade'): trade.setdefault('BONUS_' + e['BonusType'].replace('BONUS_', ''), set()).add(t)
        # plots one of our builders is already on: building there, or walking there (the improve order: move, then build)
        busy = {}
        for u in self.S['units']:
            if not self.R.rec(u['type']).get('iWorkRate'): continue
            if u.get('mission') == 'MISSION_BUILD': busy[(u['x'], u['y'])] = u['id']
            elif u.get('mission') == 'MISSION_MOVE_TO' and 'toX' in u: busy[(u['toX'], u['toY'])] = u['id']
        self.busy = busy
        # at war, no job within 2 plots of an enemy fighter (as operations.orders): a worker there is lost
        war = {p['id'] for p in self.S['players'] if p.get('atWar')} | {50}
        foes = [(f['x'], f['y']) for f in self.S.get('foreignUnits', []) if (f['owner'] in war or f.get('atWar')) and f.get('str', 0) > 0]
        unsafe = lambda xy: any(self.sc.dist(xy, f) <= 2 for f in foes)
        for u in self.S['units']:
            ui = self.R.rec(u['type'])
            if not ui.get('iWorkRate') or ui.get('Domain') != 'DOMAIN_LAND' or u.get('automated'): continue
            # workers only: fighters that can build (camps and tracks, in this mod) stay with their task, as operations.orders keeps them
            if ui.get('DefaultUnitAI') != 'UNITAI_WORKER': continue
            paths = {(q[0], q[1]): q[2] for q in u.get('paths', [])}
            for xy, (c, p) in cityplots.items():
                if xy not in paths or xy == (c['x'], c['y']): continue
                if busy.get(xy, u['id']) != u['id']: continue
                if unsafe(xy): continue
                can = {(b.get('BuildType') if isinstance(b, dict) else b) for b in (ui.get('Builds') or [])}
                for b in p.get('builds') or []:
                    if not b.get('now') or not b.get('stages') or b.get('turns', -1) < 0: continue
                    if can and b['build'] not in can: continue          # the unit's own build list (UnitInfo Builds)
                    st = b['stages'][0]['yield']
                    gain = [st[i] - p['yield'][i] for i in range(3)]
                    if max(gain) <= 0: continue
                    total = paths[xy] + b['turns']
                    bon = p.get('bonus')
                    imps = trade.get(bon, set()) if bon else set()
                    # a job that replaces the improvement making the plot's resource count, or lowers a yield, is a trade-off
                    # food per worker turn cannot rank: flagged, listed after the others, and left out of the schedule
                    drops = bon if bon and p.get('improvement') in imps and b['stages'][0]['imp'] not in imps else None
                    out.append(dict(drops=drops, loss=min(gain) < 0,unit=u['id'], xy=xy, build=b['build'].replace('BUILD_', ''), walk=paths[xy], build_turns=b['turns'], total=total,
                                    now=p['yield'], after=st, gain=gain, perTurn=[g / max(1, total) for g in gain], worked=p.get('worked', False),
                                    city=c['id'], resource=p.get('bonus'), connected=p.get('connected')))
        out.sort(key=lambda j: (bool(j['drops'] or j['loss']), -j['perTurn'][0], -j['perTurn'][1], -j['perTurn'][2], j['total']))
        return out

    def best_jobs(self):
        """jobs() with one line per plot and build: the worker that finishes it soonest."""
        seen, out = set(), []
        for j in sorted(self.jobs(), key=lambda j: (bool(j['drops'] or j['loss']), -j['perTurn'][0], -j['perTurn'][1], -j['perTurn'][2], j['total'])):
            if (j['xy'], j['build']) in seen: continue
            seen.add((j['xy'], j['build']))
            out.append(j)
        return out

    def sites(self):
        rows = self.sc.site_rows()
        founders = [u for u in self.S['units'] if self.R.rec(u['type']).get('bFound')]
        foreign = [tuple(map(int, k.split(','))) for k in self.M.get('cities', {})] + [(c['x'], c['y']) for c in self.S['foreignCities']]
        foreign = sorted(set(foreign))
        out, shown = [], []
        for r in rows:
            if any(self.sc.dist(r['xy'], q) <= 1 for q in shown): continue
            shown.append(r['xy'])
            ours = [(q[2], u['id'], q[3] if len(q) > 3 else None) for u in founders for q in u.get('paths', []) if (q[0], q[1]) == r['xy']]
            near = min(((self.sc.dist(r['xy'], f), f) for f in foreign), default=None)
            out.append(dict(r, ours=min(ours) if ours else None, foreign=near, area=r['p'].get('area')))
            if len(out) >= 10: break
        return out

    def regions(self):
        by = {}
        for xy, p in self.map.items():
            if p['kind'] == 'w' or p.get('area') is None: continue
            e = by.setdefault(p['area'], dict(area=p['area'], land=0, found=0, ours=0, foreign=0))
            e['land'] += 1; e['found'] += p['canFound']
            if p['city']: e['ours' if p['owner'] == self.seat else 'foreign'] += 1
        return sorted(by.values(), key=lambda e: -e['land'])

    def rivals(self):
        mine = [(c['x'], c['y']) for c in self.S['cities']]
        out = []
        for pl in self.S['players']:
            cs = [(tuple(map(int, k.split(','))), v) for k, v in self.M.get('cities', {}).items() if v.get('owner') == pl['id']]
            near = min((self.sc.dist(a, b) for a, _ in cs for b in mine), default=None)
            out.append(dict(id=pl['id'], civ=short(pl['civ']), score=pl['score'], power=pl['power'], cities=pl['cities'], techs=pl['techCount'],
                            attitude=pl['attitude'], war=pl['atWar'], known=[(xy, v.get('size'), None if v.get('seen') is None else self.T - v['seen']) for xy, v in cs], nearest=near))
        return out

    # ------------------------------------------------------------------ graph
    def graph(self):
        nodes, edges = {}, []
        for c in self.S['cities']: nodes[f"city:{c['id']}"] = dict(kind='city', xy=(c['x'], c['y']))
        for u in self.S['units']:
            nodes[f"unit:{u['id']}"] = dict(kind='unit', type=u['type'], xy=(u['x'], u['y']))
            for q in u.get('paths', []): edges.append((f"unit:{u['id']}", f"plot:{q[0]},{q[1]}", 'path', q[2]))
        radius = {}
        for c in self.S['cities']:
            for p in c['plots']:
                radius.setdefault((p['x'], p['y']), []).append(c['id'])
                if p.get('bonus') and p.get('owner') == self.seat:
                    nodes[f"res:{p['x']},{p['y']}"] = dict(kind='resource', bonus=p['bonus'], xy=(p['x'], p['y']), improvement=p.get('improvement'))
                    edges.append((f"res:{p['x']},{p['y']}", f"city:{c['id']}", 'connected', bool(p.get('connected'))))
        for xy, ids in radius.items():
            if len(ids) > 1: edges.append((f"plot:{xy[0]},{xy[1]}", ','.join(f"city:{i}" for i in ids), 'shared', len(ids)))
        for u in self.S['foreignUnits']:
            k = f"foreign:{u['owner']}:{u['type']}:{u['x']},{u['y']}"
            nodes[k] = dict(kind='foreignUnit', owner=u['owner'], type=u['type'], xy=(u['x'], u['y']), str=u['str'], atWar=u['atWar'])
            for c in self.S['cities']:
                edges.append((k, f"city:{c['id']}", 'distance', self.sc.dist((u['x'], u['y']), (c['x'], c['y']))))
        return nodes, edges

    def derived(self):
        nodes, edges = self.graph()
        d = {}
        d['unconnected'] = [(n['bonus'], n['xy']) for k, n in nodes.items() if n['kind'] == 'resource' and n.get('improvement')
                            and any(e[0] == k and e[2] == 'connected' and not e[3] for e in edges)]
        d['shared'] = [(e[0][5:], e[1]) for e in edges if e[2] == 'shared']
        d['idle'] = [(u['id'], short(u['type']), (u['x'], u['y'])) for u in self.S['units']
                     if u['moves'] > 0 and u.get('activity') == 'AWAKE' and 'mission' not in u and not u.get('automated') and u.get('head', True)]
        reach = []
        for k, n in nodes.items():
            if n['kind'] != 'foreignUnit' or n['str'] <= 0: continue
            mv = self.R.rec(n['type']).get('iMoves') or 1
            for e in edges:
                if e[0] == k and e[2] == 'distance' and e[3] <= mv: reach.append((P.short(n['type']), n['owner'], n['xy'], e[1], e[3], n['atWar']))
        d['withinReach'] = reach
        return d

    # ------------------------------------------------------------------ digest
    def digest(self):
        S = self.S
        L = [f"DIGEST, turn {self.T}. Each line: facts in the game's units, with the definitions in picture.py. Open the screens for detail."]
        L.append('\nCITIES (limits, growth, potential)')
        for c in self.cities():
            r1 = ', '.join(f"{y[0]}/{y[1]}/{y[2]}" + (f" {b}" if b else '') for y, xy, b, own in c['ring1'][:4])
            r2 = ', '.join(f"{y[0]}/{y[1]}/{y[2]}" + (f" {b}" if b else '') for y, xy, b, own in c['ring2'][:4])
            L.append(f"  {c['name']} {c['xy']} size {c['pop']}: limits: {'; '.join(c['limits']) or 'none'}; next size "
                     f"{('in %d turns' % c['nextSize']) if c['nextSize'] and c['nextSize'] > 0 else 'never at this surplus'}; first angry at size {c['firstAngry'] or '>' + str(c['pop'] + 5)}, "
                     f"first health penalty at size {c['firstUnhealthy'] or '>' + str(c['pop'] + 5)}")
            L.append(f"    best tiles now, ring 1: {r1 or 'none'}; ring 2: {r2 or 'none'}")
        jobs = self.best_jobs()
        L.append('\nWORKER JOBS (one per plot, its soonest worker; food gained per worker turn first; walk + build turns by the game)')
        if not jobs: L.append('  none: no worker, or no build that raises a tile now')
        for j in jobs[:6]:
            L.append(f"  unit {j['unit']}: {j['build']} at {j['xy']}: {'/'.join(map(str, j['now']))} -> {'/'.join(map(str, j['after']))} in {j['walk']}+{j['build_turns']} turns"
                     f"{' (worked now)' if j['worked'] else ''}" + (f"; DROPS {short(j['drops'])} (replaces the improvement that makes it count)" if j['drops'] else '') +
                     ('; LOWERS a yield' if j['loss'] and not j['drops'] else '') + (f"; resource {short(j['resource'])} {'connected' if j['connected'] else 'NOT connected'}" if j['resource'] else ''))
        L.append('\nSITES (the sites screen\'s four best tiles; our founder\'s path turns; the nearest foreign city known)')
        for s in self.sites()[:6]:
            L.append(f"  {s['xy']} {'coast' if s['p']['coastal'] else 'inland'}{', fresh water' if s['p']['fresh'] else ''}: best four {s['food4']}/{s['ham4']}/{s['com4']}, "
                     f"shared {s['shared']}, unrevealed {s['unrev']}; our founder: {('unit %d in %d turns' % (s['ours'][1], s['ours'][0])) if s['ours'] else 'none with a path'}; "
                     f"foreign city: {('%d plots away at %s' % s['foreign']) if s['foreign'] else 'none known'}" + (' CONTESTED' if s['foreign'] and s['foreign'][0] <= 6 else ''))
        L.append('\nREGIONS (areas with revealed land)')
        for g in self.regions()[:5]:
            L.append(f"  area {g['area']}: {g['land']} land plots revealed, {g['found']} where we can found now, our cities {g['ours']}, foreign cities {g['foreign']}")
        rv = self.rivals()
        L.append('\nRIVALS (met: the figures the game shows; cities from memory)')
        if not rv: L.append('  none met')
        for r in rv:
            L.append(f"  P{r['id']} {r['civ']}: score {r['score']} power {r['power']} cities {r['cities']} techs {r['techs']} {r['attitude']}{' AT WAR' if r['war'] else ''}; "
                     f"known cities {len(r['known'])}, nearest to ours {r['nearest'] if r['nearest'] is not None else '?'} plots")
        L.append('\nOUR UNITS BY PLOT (W builds improvements, S founds cities, M military; distance to our capital in plots)')
        cap = next(((c['x'], c['y']) for c in S['cities'] if c['capital']), None)
        by = {}
        for u in S['units']:
            ui = self.R.rec(u['type'])
            role = 'S' if ui.get('bFound') else ('W' if ui.get('iWorkRate') else 'M')
            by.setdefault((u['x'], u['y']), {}).setdefault(role, 0); by[(u['x'], u['y'])][role] += 1
        L.append('  ' + ('; '.join(f"{xy} {''.join(f'{r}{n}' for r, n in sorted(rs.items()))}" + (f" ({self.sc.dist(xy, cap)})" if cap else '')
                                   for xy, rs in sorted(by.items(), key=lambda kv: self.sc.dist(kv[0], cap) if cap else 0)) or 'none'))
        if cap and 'map' in S:
            L.append('\nFRONTIER (the nearest unrevealed plot from our capital in each direction, in plots)')
            import math
            dirs = ['E', 'NE', 'N', 'NW', 'W', 'SW', 'S', 'SE']
            near = {}
            W, Hh = S['map']['w'], S['map']['h']
            for x in range(W):
                for y in range(Hh):
                    if (x, y) in self.map: continue
                    dxy = self.sc.dist((x, y), cap)
                    dd = dirs[int(((math.degrees(math.atan2(y - cap[1], x - cap[0])) % 360 + 22.5) % 360) // 45)]
                    if dd not in near or dxy < near[dd][0]: near[dd] = (dxy, (x, y))
            L.append('  ' + (', '.join(f"{dd} {near[dd][0]} at {near[dd][1]}" for dd in ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'] if dd in near) or 'the whole map is revealed'))
        if self.sc.dir:
            try:
                import journal
                L.append('\nJOURNAL (journal.py: beliefs checked against this state; the plan and its assumptions)')
                L.append(journal.text(self.R, self.sc.dir, S))
            except Exception as ex: L.append(f'\nJOURNAL unavailable: {type(ex).__name__}: {ex}')
        try:
            import yardstick
            L.append('\n' + yardstick.text(S))
        except Exception as ex: L.append(f'\nYARDSTICK unavailable: {type(ex).__name__}: {ex}')
        d = self.derived()
        L.append('\nATTENTION')
        L.append('  idle units: ' + (', '.join(f"{i} {t} {xy}" for i, t, xy in d['idle']) or 'none'))
        L.append('  unconnected resources: ' + (', '.join(f"{short(b)} {xy}" for b, xy in d['unconnected']) or 'none'))
        L.append('  shared tiles: ' + (str(len(d['shared'])) if d['shared'] else 'none'))
        L.append('  foreign units within their moves of a city: ' + (', '.join(f"{t} of P{o} at {xy} {dd} plots from {c}{' AT WAR' if w else ''}" for t, o, xy, c, dd, w in d['withinReach']) or 'none'))
        ages = [self.T - m['seen'] for m in self.M.get('plots', {}).values() if m.get('seen') is not None]
        if ages: L.append(f"  map memory: {len(self.M['plots'])} plots revealed; seen within 10 turns {sum(1 for a in ages if a <= 10)}, more than 50 turns ago {sum(1 for a in ages if a > 50)}")
        return '\n'.join(L)


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    S = P.load_state(d, n)
    print(Picture(P.Rules(rec), S, d).digest())


if __name__ == '__main__':
    main()
