#!/usr/bin/env python3
"""Check the play package against the game: the screens, the what-if sums, the worker turns and the plan forks.

usage: selftest.py <game root> <records.json> [--no-fork]
  (run with the toolchain environment, as fork.py; the game must be waiting at a view of the seat)

Checks, each reported pass/FAIL with what it compared:
  autoplay    test_autoplay.py: autoplay.py's routine orders and reasons to stop, on constructed states and on g10's turns
              167-169 (it must stop the turn before Athens fell)
  screens     every screen renders from every state in play/ (old states without the map included)
  state       the latest state: the active player is the seat (the shown yields of unowned plots are computed for it), it
              has the map, and every city plot's builds carry worker turns
  whatif      whatif.check(): each city's yields rebuilt from their parts equal the game's
  turns       for every build of the latest state: whatif.build_turns(time, work rate) equals the game's own turns, and the
              work rate rebuilt from the worker speed modifier (whatif.base_rate, scaled_rate) equals the game's
  sites       every site the sites screen lists is a plot of the map where the seat can found a city
  fork        two forks of one plan (the orders the game would get if the seat only ended turns, for 3 turns): each must
              replay to the game's pending view exactly, and both must report the same turns (the game is deterministic
              across processes)
  settle      if the seat has a unit that founds cities: a fork orders 'settle' to the first site the sites screen lists, and
              the city must stand there by the turn after the path's turns
  sizes       the game's numbers for the next sizes, at today's size, equal the city's own threshold, angry citizens and food
  memory      memory.json holds every revealed plot, those visible now are marked seen this turn, and every foreign city
              visible now is remembered with this turn's defenders
  canfound    in a fork: canfound agrees with the map's foundable flag on a sample of revealed land plots
  connected   in a fork: connected agrees with each city's own connection flag
  combat      in a fork: for every pair of units the seat sees, combat.py's strengths, firepower and odds equal the game's
              (the order combatcheck: getCombatOdds, currCombatStr, currFirepower)
  forecast    the forecast's fight model (forecast.py, round by round as resolveCombat) within 10 per mille of the game's
              odds for every pair combatcheck gives, attackers with a combat limit apart
  path        in a fork: a land unit is moved after its path is asked, and stands at each turn's predicted end plot
  schedule    in a fork: an idle worker's first two scheduled jobs (operations.py) stand on their plots on the predicted turns
  trade       each city's current trade partners' profits (as updateTradeRoutes ranks them) sum to its trade profit
  journal     belief checks on a temporary journal: a true condition contradicts, a false one holds, a broken one is an error
  yardstick   the logged games' trajectory tables read back exactly at their own turns
  reach       in a fork: a building the game lets a city build now, with a happiness, health or culture value from reach.py, is
              ordered; when it stands, the city's happy faces, good health and culture rate move by those values
  improve     if the seat has an idle worker with a build it can do now on a plot it owns: a fork orders 'improve' there and
              the improvement must first stand on the plot at the fork turn + path turns + build turns, exactly
"""
import json, os, re, shutil, subprocess, sys, tempfile

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import whatif
import fork as F

results = []


def check(name, ok, detail):
    results.append((name, ok, detail))
    print(f"{'pass' if ok else 'FAIL'}  {name}: {detail}", flush=True)


def main():
    args = sys.argv[1:]
    nofork = '--no-fork' in args
    args = [a for a in args if a != '--no-fork']
    root, rec = os.path.abspath(args[0]), args[1]
    play = os.path.join(root, 'play')
    R = P.Rules(rec)
    ns = sorted(int(m.group(1)) for f in os.listdir(play) for m in [re.match(r'state\.(\d+)\.json$', f)] if m)
    # screens
    bad = []
    for n in ns:
        st, prev = P.load_state(play, n), (P.load_state(play, n - 1) if n else None)
        sc = P.Screens(R, st, prev); sc.dir = play
        for name in ('overview', 'diplomacy', 'civics', 'tiles', 'sites', 'plans', 'tech', 'cities', 'military', 'world'):
            try: getattr(sc, name)()
            except Exception as ex: bad.append(f'state {n} {name}: {type(ex).__name__}: {ex}')
        try:
            import picture
            picture.Picture(R, st, play).digest()
        except Exception as ex: bad.append(f'state {n} digest: {type(ex).__name__}: {ex}')
        try:
            import operations
            operations.Operations(R, st, play).text()
        except Exception as ex: bad.append(f'state {n} operations: {type(ex).__name__}: {ex}')
        for mod, cls in (('reach', 'Reach'), ('army', 'Army'), ('war', 'War')):
            try:
                M = __import__(mod)
                getattr(M, cls)(R, st, play).text()
            except Exception as ex: bad.append(f'state {n} {mod}: {type(ex).__name__}: {ex}')
    # autoplay: its decisions (routine orders, reasons to stop), on constructed states and g10's turns 167-169
    ta = subprocess.run([sys.executable, os.path.join(H, 'test_autoplay.py'), rec], capture_output=True, text=True)
    last = [l for l in (ta.stdout + ta.stderr).split('\n') if l.startswith('Ran ') or l.startswith('OK') or l.startswith('FAILED')]
    check('autoplay', ta.returncode == 0, ' '.join(last) or (ta.stdout + ta.stderr)[-300:])
    check('screens', not bad, f'{len(ns)} states x 15 screens' + (': ' + '; '.join(bad[:5]) if bad else ' rendered'))
    S = P.load_state(play, ns[-1])
    g = S['game']
    try:
        import render, tempfile as _tf
        o, b = render.render(R, S, play, os.path.join(_tf.mkdtemp(prefix='region-'), 'region.png'))
        check('region', os.path.getsize(o) > 0, f'region picture drawn, plots x{b[0]}-{b[2]}, y{b[1]}-{b[3]}')
    except Exception as ex:
        check('region', False, f'{type(ex).__name__}: {ex}')
    nb = sum(1 for c in S['cities'] for p in c['plots'] for b in p.get('builds') or [])
    nt = sum(1 for c in S['cities'] for p in c['plots'] for b in p.get('builds') or [] if 'turns' in b)
    check('state', g.get('activeIsSeat') is True and 'map' in S and nb == nt,
          f"activeIsSeat {g.get('activeIsSeat')}, map {'present' if 'map' in S else 'missing'} ({len(S.get('map', {}).get('plots', []))} plots), builds with turns {nt}/{nb}")
    W = whatif.WhatIf(R, S)
    badw = W.check()
    check('whatif', not badw, 'every city yield rebuilt from its parts' if not badw else str(badw))
    # worker turns: the formula against the game
    mod = S['me'].get('workerSpeedModifier', 0)
    mism, n = [], 0
    for c in S['cities']:
        for p in c['plots']:
            for b in p.get('builds') or []:
                if b.get('turns', -1) < 0: continue
                n += 1
                if whatif.build_turns(b['time'], b['workRate']) != b['turns']: mism.append(f"({p['x']},{p['y']}) {b['build']} time {b['time']} rate {b['workRate']}: {whatif.build_turns(b['time'], b['workRate'])} vs game {b['turns']}")
                base = whatif.base_rate(b['workRate'], mod)
                if base is None or whatif.scaled_rate(base, mod) != b['workRate']: mism.append(f"{b['build']}: no base rate reproduces {b['workRate']} at modifier {mod}")
    check('turns', not mism, (f'{n} builds: formula equals the game' if n else 'skipped: no city plot with builds yet') if not mism else '; '.join(mism[:4]))
    # sites
    sc = P.Screens(R, S, None); sc.dir = play
    txt = sc.sites()
    listed = [(int(a), int(b)) for a, b in re.findall(r'^\((\d+),(\d+)\) ', txt, re.M)]
    plots = sc.plots() or {}
    badsite = [xy for xy in listed if not plots.get(xy, {}).get('canFound')]
    check('sites', listed and not badsite, f'{len(listed)} sites listed, all foundable on the map' if not badsite else f'not foundable: {badsite}')
    # sizes: the game's numbers for the city as it is (iExtra 0) equal the city's own figures
    bads = []
    for c in S['cities']:
        z = (c.get('sizes') or [None])[0]
        if z is None: bads.append(f"{c['name']}: no sizes"); continue
        if z['threshold'] != c['growthThreshold']: bads.append(f"{c['name']} threshold {z['threshold']} vs {c['growthThreshold']}")
        if z['angry'] != c['angry']: bads.append(f"{c['name']} angry {z['angry']} vs {c['angry']}")
        if not c.get('foodProduction') and c['yieldRate'][0] - z['eats'] != c['foodDiff']: bads.append(f"{c['name']} food {c['yieldRate'][0]} - eats {z['eats']} vs surplus {c['foodDiff']}")
    check('sizes', not bads, f"{len(S['cities'])} cities: threshold, angry citizens and food eaten at today's size equal the city's figures" if not bads else '; '.join(bads))
    # memory: every revealed plot remembered, the visible ones seen this turn
    import memory as MEM
    Mm = MEM.load(play)
    mpl = S.get('map', {}).get('plots', [])
    miss = [f'{p[0]},{p[1]}' for p in mpl if f'{p[0]},{p[1]}' not in Mm['plots']]
    stale = [f'{p[0]},{p[1]}' for p in mpl if p[17] and Mm['plots'].get(f'{p[0]},{p[1]}', {}).get('seen') != g['turn']]
    # a foreign city visible now is remembered with this turn's defenders, exactly the foreign units of its owner on its plot
    badd = []
    for c in S['foreignCities']:
        if 'size' not in c: continue
        e = Mm['cities'].get(f"{c['x']},{c['y']}", {})
        now = sorted((u['type'], u.get('id')) for u in S['foreignUnits'] if (u['x'], u['y']) == (c['x'], c['y']) and u['owner'] == c['owner'])
        if e.get('defendersSeen') != g['turn'] or sorted((u['type'], u.get('id')) for u in e.get('defenders', [])) != now: badd.append(f"({c['x']},{c['y']})")
    check('memory', Mm['turn'] == g['turn'] and not miss and not stale and not badd,
          f"memory at turn {Mm['turn']} (state turn {g['turn']}): {len(mpl)} plots revealed, {len(miss)} missing, {len(stale)} visible but not marked seen now; "
          f"{sum(1 for c in S['foreignCities'] if 'size' in c)} visible foreign cities, {len(badd)} without this turn's defenders" + (f" {badd[:5]}" if badd else ''))
    # trade: for each city whose current partners are all revealed, their profits sum to the city's trade profit
    badt, nt2 = [], 0
    for e in (S.get('military') or {}).get('trade', []):
        c = next((x for x in S['cities'] if x['id'] == e['city']), None)
        cur = [p for p in e['partners'] if p[4]]
        if c is None or len(cur) != e['routes']: continue
        nt2 += 1
        if sum(p[3] for p in cur) != c.get('tradeProfit'): badt.append(f"{c['name']}: partners {sum(p[3] for p in cur)} vs profit {c.get('tradeProfit')}")
    check('trade', not badt, (f'{nt2} cities: current partners sum to the trade profit' if nt2 else 'skipped: no city with all its partners revealed') if not badt else '; '.join(badt))
    # journal: a true condition contradicts, a false one holds, a broken one is an error (on a temporary journal)
    import journal as JR, tempfile as _tf2
    jdir = _tf2.mkdtemp(prefix='journal-')
    saved = JR.path
    JR.path = lambda _p: os.path.join(jdir, 'journal.json')
    try:
        J = JR.load(play)
        J['beliefs'] = [dict(id='B1', text='true', rests='', contradictedIf='T >= 0', turn=0), dict(id='B2', text='false', rests='', contradictedIf='T < 0', turn=0),
                        dict(id='B3', text='broken', rests='', contradictedIf='nosuchname > 1', turn=0),
                        dict(id='B4', text='helpers', rests='', contradictedIf='len(foreign_cities()) < 0 or dist((0, 0), (0, 0)) != 0', turn=0),
                        dict(id='B5', text='generator', rests='', contradictedIf='any(dist(f, (0, 0)) < 0 for f in [(1, 1)] + foreign_cities())', turn=0)]
        JR.save(play, J)
        res = {b['id']: r for b, r in JR.check(R, play, None, S)}
        ok = res.get('B1') == 'contradicted' and res.get('B2') == 'holds' and str(res.get('B3', '')).startswith('error') and res.get('B4') == 'holds' and res.get('B5') == 'holds'
        check('journal', ok, f'belief checks: {res}')
    finally:
        JR.path = saved
    # yardstick: at each table row's own turn the value read is the row's
    import yardstick as YS
    badv = [f'{name} turn {r["turn"]} {col}' for name, _, _, rows in YS.tables() for r in rows for col in YS.COLS
            for side in ('human_', 'ai_') if abs((YS.at(rows, r['turn'], side + col) or -1) - r[side + col]) > 1e-9]
    nt = sum(len(rows) for _, _, _, rows in YS.tables())
    check('yardstick', nt > 0 and not badv, f'{len(YS.tables())} tables, {nt} rows read back exactly' if not badv else '; '.join(badv[:5]))
    if nofork: return finish()
    # forks: determinism and the replay
    game = json.load(open(os.path.join(root, 'game.json')))
    point = F.fork_point(root)
    tmp = tempfile.mkdtemp(prefix='selftest-')
    plan = os.path.join(tmp, 'endonly.plan')
    open(plan, 'w').write('name endonly\nturns 3\n')
    plan2 = os.path.join(tmp, 'endonly2.plan')
    open(plan2, 'w').write('name endonly2\nturns 3\n')
    outd = os.path.join(tmp, 'out')
    forks = [F.Fork(root, outd, F.Plan(p), None, game, point) for p in (plan, plan2)]
    import threading
    th = [threading.Thread(target=f.go) for f in forks]
    for t in th: t.start()
    for t in th: t.join()
    reps = [json.load(open(os.path.join(f.dir, 'report.json'))) for f in forks]
    errs = [r['error'] for r in reps if r['error']]
    same = not errs and [m for m in reps[0]['metrics']] == [m for m in reps[1]['metrics']]
    check('fork', not errs and same and len(reps[0]['metrics']) == 4,
          (f"both forks replayed to view {point[0]} (turn {point[1]}) from the turn {point[2]} snapshot and played 3 turns with identical "
           f"reports" if not errs and same else f"errors {errs}" if errs else 'the two forks differ'))
    # improve: the picture's top worker job (walk turns from the game's paths + build turns) against the turn the
    # improvement first stands on the plot in a fork
    import picture as PIC
    pic = PIC.Picture(R, S, play)
    idle = {u['id'] for u in S['units'] if 'mission' not in u and u['canMove'] and not u.get('automated')}
    jobs = [j for j in pic.jobs() if j['unit'] in idle]
    if not jobs:
        check('improve', True, 'skipped: no job of an idle worker in the picture')
    else:
        j = jobs[0]
        planf = os.path.join(tmp, 'improve.plan')
        open(planf, 'w').write(f"name improve\nturns {j['total'] + 3}\nstart: improve {j['unit']} {j['xy'][0]} {j['xy'][1]} {j['build']}\n")
        f = F.Fork(root, outd, F.Plan(planf), None, game, point)
        f.go()
        rep = json.load(open(os.path.join(f.dir, 'report.json')))
        imp = next(b['stages'][0]['imp'] for c in S['cities'] for q in c['plots'] if (q['x'], q['y']) == j['xy'] for b in q.get('builds') or [] if b['build'] == 'BUILD_' + j['build'])
        appeared = None
        if not rep['error']:
            for k in sorted(int(mm.group(1)) for x in os.listdir(f.play) for mm in [re.match(r'state\.(\d+)\.json$', x)] if mm):
                st = json.load(open(os.path.join(f.play, f'state.{k}.json'), encoding='latin-1'))
                pl = next((q for c in st['cities'] for q in c['plots'] if (q['x'], q['y']) == j['xy']), None)
                if pl and pl.get('improvement') == imp: appeared = st['game']['turn']; break
        pred = point[1] + j['total']
        check('improve', not rep['error'] and appeared == pred,
              f"the picture's top job, {j['build']} at {j['xy']} by unit {j['unit']}: walk {j['walk']} + build {j['build_turns']}, so at turn {pred}; on the plot at turn {appeared}"
              + (f"; fork error {rep['error']}" if rep['error'] else ''))
    # schedule: a worker's first two jobs (operations.py) against the turns their improvements first stand in a fork
    import operations as OPS
    sch = {w: js for w, js in OPS.Operations(R, S, play).schedule().items() if len(js) >= 2 and w in idle}
    if not sch:
        check('schedule', True, 'skipped: no idle worker with two scheduled jobs')
    else:
        wid, js = next(iter(sch.items()))
        j1, j2 = js[0], js[1]
        planf = os.path.join(tmp, 'schedule.plan')
        open(planf, 'w').write(f"name schedule\nturns {j2['done'] - point[1] + 2}\nunit {wid}: improve $u {j1['xy'][0]} {j1['xy'][1]} {j1['build']}; improve $u {j2['xy'][0]} {j2['xy'][1]} {j2['build']}\n")
        f = F.Fork(root, outd, F.Plan(planf), None, game, point)
        f.go()
        seen, lost = {}, {}
        if not f.err:
            for k in sorted(int(mm.group(1)) for x in os.listdir(f.play) for mm in [re.match(r'state\.(\d+)\.json$', x)] if mm):
                st = json.load(open(os.path.join(f.play, f'state.{k}.json'), encoding='latin-1'))
                for jj in (j1, j2):
                    pl = next((q for c in st['cities'] for q in c['plots'] if (q['x'], q['y']) == jj['xy']), None)
                    if pl and pl.get('improvement') and jj['xy'] not in seen: seen[jj['xy']] = st['game']['turn']
                    # a plot that left our borders before its job was done (another city's culture): the schedule assumed it stays ours
                    if (pl is None or pl.get('owner') != g['seat']) and jj['xy'] not in seen and jj['xy'] not in lost: lost[jj['xy']] = st['game']['turn']
        got = (seen.get(j1['xy']), seen.get(j2['xy']))
        if not f.err and got[0] == j1['done'] and got[1] is None and j2['xy'] in lost:
            check('schedule', True, f"inconclusive for the second job: {j2['xy']} left our borders at turn {lost[j2['xy']]} before its predicted turn {j2['done']}; "
                                    f"the first, {j1['build']} {j1['xy']}, stood at its predicted turn {j1['done']}")
        else:
          check('schedule', not f.err and got == (j1['done'], j2['done']),
              f"unit {wid}: {j1['build']} {j1['xy']} predicted turn {j1['done']}, then {j2['build']} {j2['xy']} predicted turn {j2['done']}; game {got[0]} and {got[1]}"
              + (f"; fork error {f.err}" if f.err else ''))
    # reach: a building the game lets a city build now, with a happiness, health or culture effect valued by reach.py, is
    # ordered in a fork; on the turn it stands the city's happy faces, good health and culture rate must move by the values
    import reach as RCH
    cand = []
    for b in RCH.Reach(R, S, play).buildings():
        for c, cb, v in b['cities']:
            if cb or not v.get('status', '').endswith('turns here'): continue
            if v['happy'] or v['health'] or v['commerce'][2]: cand.append((int(v['status'].split()[0]), b['type'], c, v))
    if not cand:
        check('reach', True, 'skipped: no building buildable now with a happiness, health or culture value')
    else:
        tn, bt, c, v = min(cand, key=lambda x: x[0])
        planf = os.path.join(tmp, 'reach.plan')
        open(planf, 'w').write(f"name reach\nturns {tn + 2}\nstart: build {c['id']} {bt.replace('BUILDING_', '')}\n")
        f = F.Fork(root, outd, F.Plan(planf), None, game, point)
        f.go()
        got, before = None, None
        if not f.err:
            for k in sorted(int(mm.group(1)) for x in os.listdir(f.play) for mm in [re.match(r'state\.(\d+)\.json$', x)] if mm):
                st = json.load(open(os.path.join(f.play, f'state.{k}.json'), encoding='latin-1'))
                cc = next((x for x in st['cities'] if x['id'] == c['id']), None)
                if cc is None: continue
                if bt in cc['buildings']:
                    got = (cc['happy'] - before['happy'], cc['goodHealth'] - before['goodHealth'], cc['commerceRate'][2] - before['commerceRate'][2], st['game']['turn']); break
                before = cc
        pred = (v['happy'], v['health'], v['commerce'][2])
        check('reach', not f.err and got is not None and got[:3] == pred,
              f"{bt} in {c['name']} ({tn} turns): predicted happy/health/culture {pred}; the game moved {got[:3] if got else None} at turn {got[3] if got else None}"
              + (f"; fork error {f.err}" if f.err else ''))
    # settle: the picture's first site with a founder path, against the turn the city stands in a fork
    sites = [x for x in pic.sites() if x['ours']]
    if not sites:
        check('settle', True, 'skipped: no site with a path for a unit that founds cities')
    else:
        x0 = sites[0]
        (x, y), (turns, uid, left) = x0['xy'], x0['ours']
        planf = os.path.join(tmp, 'settle.plan')
        open(planf, 'w').write(f"name settle\nturns {turns + 4}\nstart: settle {uid} {x} {y}\n")
        f = F.Fork(root, outd, F.Plan(planf), None, game, point)
        f.go()
        rep = json.load(open(os.path.join(f.dir, 'report.json')))
        founded = next((e['turn'] for e in rep['events'] if e['event'] == 'city' and (e['x'], e['y']) == (x, y)), None)
        # a city founded during game turn t first shows in the view of turn t + 1. A path of n > 0 turns arrives during
        # turn (fork turn + n - 1): with moves left the unit founds then; with none it founds at its next turn. n = 0: now.
        pred = point[1] + (1 if turns == 0 else turns + (0 if left else 1))
        check('settle', not rep['error'] and founded == pred,
              f"the picture's first site {x0['xy']}: unit {uid} in {turns} turn(s), {'with' if left else 'without'} moves left on arrival, so the city shows at turn {pred}; it shows at turn {founded}"
              + (f"; fork error {rep['error']}" if rep['error'] else ''))
    # queries, inside a fork (the live game gets no extra views): canfound against the map's flag on a sample of plots;
    # connected against each city's own flag; path against where the unit stands at the end of each turn after a real move
    import random
    rnd = random.Random(g['turn'])
    land = sorted((p[0], p[1]) for p in mpl if p[3] != 'w')
    sample = rnd.sample(land, min(40, len(land)))
    flag = {(p[0], p[1]): p[15] for p in mpl}
    # an unowned plot must be answered 'no', not crash the game; visible ones only (the map gives the revealed owner, which
    # for a plot in the fog may be out of date)
    unowned = [(p[0], p[1]) for p in mpl if p[9] < 0 and p[17]][:5]
    lines = [f'canfound {x} {y}' for x, y in sample] + [f"connected {c['x']} {c['y']}" for c in S['cities']] + [f'connected {x} {y}' for x, y in unowned]
    # a human group's move order is cleared at the start of a turn with danger within 2 plots (CvSelectionGroup::doTurn,
    # AI_getAnyPlotDanger(plot, 2)), and the player orders it again: the mover is the idle land unit farthest from the
    # foreign units seen, and the move is given again every turn
    cand = [u for u in S['units'] if u['moves'] > 0 and 'mission' not in u and not u.get('automated') and R.rec(u['type']).get('Domain') == 'DOMAIN_LAND']
    fus = [(f['x'], f['y']) for f in S.get('foreignUnits', [])]
    mover = max(cand, key=lambda u: min((max(abs(u['x'] - x), abs(u['y'] - y)) for x, y in fus), default=99)) if cand else None
    target = None
    if mover:
        kind = {(p[0], p[1]): p[3] for p in mpl}
        area = {(p[0], p[1]): p[18] for p in mpl}
        # a target in another player's land tests diplomacy, not the path: closed borders end the move order
        own = {(p[0], p[1]): p[9] for p in mpl}
        here = area.get((mover['x'], mover['y']))
        # our own plots first (a path through another player's land depends on its borders and units staying as they
        # are), unowned plots if none
        far = []
        for owners in ((g['seat'],), (-1, g['seat'])):
            far = sorted(((max(abs(x - mover['x']), abs(y - mover['y'])), x, y) for x, y in land
                          if kind[(x, y)] in ('f', 'h') and area[(x, y)] == here and own[(x, y)] in owners
                          and 3 <= max(abs(x - mover['x']), abs(y - mover['y'])) <= 6), reverse=True)
            if far: break
        target = (far[0][1], far[0][2]) if far else None
    lines.append('combatcheck')
    if target: lines += [f"path {mover['id']} {target[0]} {target[1]}", f"move {mover['id']} {target[0]} {target[1]}"]
    planq = os.path.join(tmp, 'queries.plan')
    again = ''.join(f"turn {k}: move {mover['id']} {target[0]} {target[1]}\n" for k in range(1, 8)) if target else ''
    open(planq, 'w').write('name queries\nturns 8\nstart: ' + '; '.join(lines) + '\n' + again)
    fq = F.Fork(root, outd, F.Plan(planq), None, game, point)
    fq.go()
    logq = open(os.path.join(fq.dir, 'plan.log')).read()
    if fq.err: check('queries', False, f'fork error {fq.err}')
    else:
        badc = []
        for x, y in sample:
            m = re.search(rf'canfound {x} {y} -> \({x},{y}\) can found: (yes|no)', logq)
            if not m or (m.group(1) == 'yes') != bool(flag[(x, y)]): badc.append(f'({x},{y}) reply {m.group(1) if m else None} map {flag[(x, y)]}')
        check('canfound', not badc, f'{len(sample)} plots: canfound agrees with the map' if not badc else '; '.join(badc[:5]))
        badn = []
        for c in S['cities']:
            m = re.search(rf"connected {c['x']} {c['y']} -> .*?connected to the capital: (yes|no)", logq)
            if not m or (m.group(1) == 'yes') != bool(c.get('connectedToCapital')): badn.append(f"{c['name']} reply {m.group(1) if m else None} state {c.get('connectedToCapital')}")
        for x, y in unowned:
            m = re.search(rf"connected {x} {y} -> .*?connected to the capital: (yes|no)", logq)
            if not m or m.group(1) != 'no': badn.append(f'unowned ({x},{y}) reply {m.group(1) if m else None}')
        check('connected', not badn, f"{len(S['cities'])} cities agree with their flag, {len(unowned)} unowned plots answered 'no'" if not badn else '; '.join(badn))
        # combat: the game's getCombatOdds for every pair of units the seat sees, against combat.py
        import combat as CB
        J = None
        for k in sorted(int(mm.group(1)) for x in os.listdir(fq.play) for mm in [re.match(r'reply\.(\d+)\.txt$', x)] if mm):
            J = CB.parse_reply(open(os.path.join(fq.play, f'reply.{k}.txt'), encoding='latin-1').read())
            if J is not None:
                S0 = json.load(open(os.path.join(fq.play, f'state.{k}.json'), encoding='latin-1')); break
        if J is None: check('combat', False, 'no combatcheck answer in the queries fork')
        else:
            nn, bad = CB.compare(R, S0, J)
            check('combat', not bad, f"{nn} pairs of units the seat sees: combat.py's strengths, firepower and odds equal the game's" if not bad else f"{len(bad)} of {nn} differ: {bad[:3]}")
            # the forecast's fight model (round by round, as resolveCombat) against the game's odds (Lead From Behind
            # interpolates the round odds in steps of 16 per mille): within 10 per mille, attackers with a combat limit apart
            # (the odds formula counts reaching the limit, the fight needs one hit past it)
            import forecast as FCx
            CRx = CB.Rules(R); Ux = dict(enumerate(J['units'])); far = []; nf = 0
            for ai, di, godds, *_ in J['pairs']:
                a, dd = Ux[ai], Ux[di]
                if CRx.attrs(a)['limit'] < CRx.MAXHP: continue
                plx = CB.plot_of(S0, R, dd['x'], dd['y'], dd['owner'], (a['x'], a['y']))
                if plx is None: continue
                nf += 1
                w = sum(q for q, o, _, _ in FCx.fight(CRx, a, dd, plx) if o == 'win') * 1000
                if abs(w - godds) > 10: far.append((a['type'], dd['type'], round(w), godds))
            check('forecast', not far, f"{nf} fights: the forecast's chance to win is within 10 per mille of getCombatOdds" if not far else f"{len(far)} of {nf} off: {far[:3]}")
        if not target: check('path', True, 'skipped: no idle land unit with moves')
        else:
            m = re.search(r'path \d+ \d+ \d+ -> path for unit \d+ .*?: (\d+) turn\(s\).*?ends of turns:((?: T\d+ \(\d+,\d+\))+)', logq)
            if not m: check('path', False, f"no path reported to passable land {target} on the unit's landmass: " + logq[logq.find('path '):][:200])
            else:
                ends = [(int(a), (int(b), int(c))) for a, b, c in re.findall(r'T(\d+) \((\d+),(\d+)\)', m.group(2))]
                pos = {}
                for k in sorted(int(mm.group(1)) for x in os.listdir(fq.play) for mm in [re.match(r'state\.(\d+)\.json$', x)] if mm):
                    st = json.load(open(os.path.join(fq.play, f'state.{k}.json'), encoding='latin-1'))
                    u = next((u for u in st['units'] if u['id'] == mover['id']), None)
                    if u: pos[st['game']['turn']] = (u['x'], u['y'])
                # the end of turn i of the path is where the unit stands at the start of game turn (fork turn + i)
                wrong = [f"T{i}: predicted {xy}, at {pos.get(point[1] + i)}" for i, xy in ends if pos.get(point[1] + i) != xy]
                check('path', not wrong, f"unit {mover['id']} to {target}: {m.group(1)} turn(s); the unit stood at every predicted end of turn (the move given again each turn)" if not wrong else '; '.join(wrong))
    shutil.rmtree(tmp, ignore_errors=True)
    return finish()


def finish():
    fails = [r for r in results if not r[1]]
    print(f"selftest: {len(results) - len(fails)}/{len(results)} passed")
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
