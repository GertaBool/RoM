#!/usr/bin/env python3
"""Which view does the player read best: the region picture, the digest, or the screens? Questions whose answers are computed
from the state (and the plot memory) are answered from one view, then scored against the computed key.

usage: viewtest.py make <records.json> <play dir> <n> <out dir>    writes questions.txt and key.json (the key is not to be read
                                                                    before the answers are written) and the three views:
                                                                    region.png, digest.txt, screens.txt
       viewtest.py score <out dir> <answers.txt>                    writes score.json and prints one line per question

answers.txt: one line per question, 'Qn: answer'; 'unknown' when the view does not show it.
Questions (plots are counted as the game counts distance: max(|dx|, |dy|); our capital is the city with the palace):
  Q1  how many of our units stand within 2 plots of our capital (its plot included)?
  Q2  the known foreign city nearest to any of our cities: its plot as x,y
  Q3  how many foreign cities are known?
  Q4  which of the digest's sites has the most food in its best four tiles (its plot as x,y)?
  Q5  how many of our cities have at least one water plot next to them?
  Q6  how many of our cities have no food surplus now?
  Q7  how many foreign units are seen within 5 plots of any of our cities?
  Q8  name one plot of ours (x,y) with a resource and no improvement, or 'none'
  Q9  the size of the largest foreign city known (when last seen)
  Q10 in which of the eight directions (N, NE, E, SE, S, SW, W, NW) from our capital is the nearest unrevealed plot?
"""
import json, math, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import picture as PIC
import render as RD
import memory as MEM

DIRS = ['E', 'NE', 'N', 'NW', 'W', 'SW', 'S', 'SE']


def direction(dx, dy):
    a = math.degrees(math.atan2(dy, dx)) % 360          # y grows upwards (north)
    return DIRS[int(((a + 22.5) % 360) // 45)]


def key(R, S, play):
    pic = PIC.Picture(R, S, play)
    M = pic.map
    dist = pic.sc.dist
    cap = next(((c['x'], c['y']) for c in S['cities'] if c['capital']), None)
    mine = [(c['x'], c['y']) for c in S['cities']]
    foreign = {tuple(map(int, k.split(','))): v for k, v in pic.M.get('cities', {}).items()}
    for c in S['foreignCities']: foreign.setdefault((c['x'], c['y']), {'size': c.get('size')})
    K = {}
    K['Q1'] = sum(1 for u in S['units'] if cap and dist((u['x'], u['y']), cap) <= 2)
    near = sorted((min(dist(f, m) for m in mine), f) for f in foreign) if foreign and mine else []
    K['Q2'] = {'answers': [list(f) for d, f in near if d == near[0][0]]} if near else 'none'
    K['Q3'] = len(foreign)
    sites = pic.sites()
    best = max((s['food4'] for s in sites), default=None)
    K['Q4'] = {'answers': [list(s['xy']) for s in sites if s['food4'] == best]} if sites else 'none'
    def wet(c):
        return any(M.get((c[0] + dx, c[1] + dy), {}).get('kind') == 'w' for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy)
    K['Q5'] = sum(1 for c in mine if wet(c))
    K['Q6'] = sum(1 for c in S['cities'] if c['foodDiff'] <= 0)
    K['Q7'] = sum(1 for u in S['foreignUnits'] if mine and min(dist((u['x'], u['y']), m) for m in mine) <= 5)
    bare = [[p['x'], p['y']] for c in S['cities'] for p in c['plots'] if p.get('owner') == S['game']['seat'] and p.get('bonus') and not p.get('improvement')
            and (p['x'], p['y']) not in mine]
    K['Q8'] = {'answers': bare} if bare else 'none'
    sizes = [v.get('size') for v in foreign.values() if v.get('size') is not None]
    K['Q9'] = max(sizes) if sizes else 'none'
    if cap:
        unrev = []
        for r in range(1, 40):
            ring = [(cap[0] + dx, cap[1] + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if max(abs(dx), abs(dy)) == r]
            ring = [q for q in ring if 0 <= q[0] < S['map']['w'] and 0 <= q[1] < S['map']['h'] and q not in M]
            if ring: unrev = ring; break
        K['Q10'] = {'answers': sorted({direction(q[0] - cap[0], q[1] - cap[1]) for q in unrev})} if unrev else 'none'
    return K


def norm(a):
    a = a.strip().lower().replace(' ', '')
    m = re.findall(r'\(?(-?\d+),(-?\d+)\)?', a)
    return a, [[int(x), int(y)] for x, y in m]


def score_one(k, a):
    raw, pts = norm(a)
    if raw in ('unknown', '?', ''): return 'unknown'
    if isinstance(k, dict):
        ans = k['answers']
        if ans and isinstance(ans[0], list): return 'right' if pts and pts[0] in ans else 'wrong'
        return 'right' if raw.upper() in [x.upper() for x in ans] else 'wrong'
    if k == 'none': return 'right' if raw == 'none' else 'wrong'
    try: return 'right' if int(re.findall(r'-?\d+', raw)[0]) == int(k) else 'wrong'
    except Exception: return 'wrong'


def make(rec, play, n, out):
    R = P.Rules(rec)
    S = P.load_state(play, n)
    os.makedirs(out, exist_ok=True)
    MEM.update(play, n)
    K = key(R, S, play)
    json.dump(dict(state=os.path.abspath(os.path.join(play, f'state.{n}.json')), turn=S['game']['turn'], key=K), open(os.path.join(out, 'key.json'), 'w'), indent=1)
    qs = [l.strip() for l in __doc__.split('Questions (')[1].splitlines() if re.match(r'\s*Q\d+ ', l)]
    open(os.path.join(out, 'questions.txt'), 'w').write('\n'.join(qs) + '\n')
    RD.render(R, S, play, os.path.join(out, 'region.png'))
    open(os.path.join(out, 'digest.txt'), 'w').write(PIC.Picture(R, S, play).digest() + '\n')
    sc = P.Screens(R, S, P.load_state(play, n - 1) if n else None); sc.dir = play
    open(os.path.join(out, 'screens.txt'), 'w').write('\n\n'.join(getattr(sc, x)() for x in ('overview', 'cities', 'sites', 'tiles', 'military', 'world')) + '\n')
    print(f"{out}: questions.txt, key.json (do not read before answering), region.png, digest.txt ({os.path.getsize(os.path.join(out, 'digest.txt'))} bytes), "
          f"screens.txt ({os.path.getsize(os.path.join(out, 'screens.txt'))} bytes)")


def score(out, answers):
    K = json.load(open(os.path.join(out, 'key.json')))['key']
    A = {}
    for l in open(answers):
        m = re.match(r'\s*(Q\d+)\s*:\s*(.*)$', l)
        if m: A[m.group(1)] = m.group(2)
    res = {q: dict(key=k, answer=A.get(q, ''), result=score_one(k, A.get(q, ''))) for q, k in K.items()}
    json.dump(res, open(os.path.join(out, 'score.json'), 'w'), indent=1)
    for q, r in res.items(): print(f"{q}: {r['result']:8s} answer {r['answer']!r}, key {r['key']}")
    n = {x: sum(1 for r in res.values() if r['result'] == x) for x in ('right', 'wrong', 'unknown')}
    print(f"right {n['right']}, wrong {n['wrong']}, unknown {n['unknown']} of {len(res)}")


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'make': make(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5])
    elif len(sys.argv) > 1 and sys.argv[1] == 'score': score(sys.argv[2], sys.argv[3])
    else: raise SystemExit(__doc__)
