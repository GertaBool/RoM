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
        return '\n'.join(L)


def short(t):
    return P.short(t) if t else ''


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    print(Operations(P.Rules(rec), P.load_state(d, n), d).text())


if __name__ == '__main__':
    main()
