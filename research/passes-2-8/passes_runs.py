#!/usr/bin/env python3
"""The figures of the P18 and P19 harness runs: c08a472 (before pass 2) against ede81881b7de (GitLab main).

usage: passes_runs.py <registry.fig.json> <runs root> [civics root] [records.json] [python runs root]
  python runs root: <root>/{c08a472,main,eco_no2}/s<seed>, P18's seeds played with the mod's Python running
  (HARNESS_PYTHON=1) and the scenario's options exactly as listed (Revolution on).
  records.json: xmlread.py of GitLab main's Assets (the civics XML is the same at c08a472), for the civics' XML effects.
  civics root: <root>/{c08a472,main,eco_no2}/s<seed>, P18's seeds replayed with HARNESS_SNAPSHOT=175,250,349
  and each snapshot loaded in save mode (st<turn>.jsonl.state0.json holds every player's civics).
  The switch variants (if present): <root>/VAR/<variant>/s<seed>, GitLab main's DLL with the mod's
  AI_CUNNING_FLAGS or AI_ECONOMY_FLAGS changed (VARIANTS below), on P18's seeds.
  runs root: <root>/P18/{a,b}/s<seed> and <root>/P19/{a,b}/s<seed>, each with run.jsonl and run.log
  (toolchain/harness telemetry). P18 arm a and P19 arm b are c08a472; P18 arm b and P19 arm a are main
  (method/mission/register.json). Figures pool the 20 runs of each commit, except the test of P18,
  which uses P18's own runs as the ledger does.
Reads only: telemetry fields agenda, trouble, plans, ops and gov of every AI player on every turn record,
the ms of every turn record, and the RESULT line of run.log. Writes the registry (method/figlib.py).
"""
import glob, json, os, statistics, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'method'))
from figlib import Registry
from stats import rank_welch

GOV = ['Steward', 'Agriculturalist', 'Harbourmaster', 'Merchant', 'Industrialist', 'Scholar', 'Curator', 'Castellan',
       'Colonial']
AGENDA = ['Survive', 'Recover', 'Expand land', 'Expand maritime', 'Consolidate', 'Power spike', 'Conquest', 'Science',
          'Culture']
COMMITS = {'c08a472': [('P18', 'a'), ('P19', 'b')], 'main': [('P18', 'b'), ('P19', 'a')]}
WHO = 'every AI player of the Mediterranean scenario (10 players, all AI)'
TURN = 'turns 1 to 350, Marathon'
END = 'turn 350 (400 AD), Marathon'
VARIANTS = [('both', 'cunning 127, economy 0: every switch of passes 3 to 8 off'),
            ('cun127', 'cunning 127: bits 128, 256 and 512 off'), ('eco0', 'economy 0: bits 1, 2, 4 and 8 off'),
            ('cun_no128', 'cunning 895: bit 128 off (staged threat)'), ('cun_no256', 'cunning 767: bit 256 off (coalition)'),
            ('cun_no512', 'cunning 511: bit 512 off (tactical)'), ('eco_no1', 'economy 14: bit 1 off (building lines)'),
            ('eco_no2', 'economy 13: bit 2 off (civics)'), ('eco_no4', 'economy 11: bit 4 off (governor specialisation)'),
            ('eco_no8', 'economy 7: bit 8 off (technology and corporations)')]


def outcome(d):
    """A game's outcome at its last turn record: per player and summed over every player alive (revolutions add players)."""
    L = [json.loads(l) for l in open(os.path.join(d, 'run.jsonl'))]
    hdr, T = L[0], [x for x in L[1:] if 't' in x]
    civ = {p['id']: p['civ'].replace('CIVILIZATION_', '').title() for p in hdr['players']}
    last = T[-1]
    # every player alive at the last turn: the starting ten and any a revolution created (named by id)
    P = {p['id']: p for p in last['p']}
    for i in P:
        civ.setdefault(i, 'Player %d' % i)
    ev = {'found': 0, 'capture': 0, 'razed': 0, 'war': 0}
    for x in T:
        for e in x.get('ev') or []:
            for k in ev:
                if k in e and (k != 'war' or isinstance(e['war'], list)): ev[k] += 1
    leader = max(P, key=lambda i: P[i]['score'])
    g = dict(turn=last['t'], winner=last['winner'], alive=sum(1 for p in P.values() if p['cities'] > 0), leader=civ[leader],
             civs={civ[i]: p for i, p in P.items()}, **ev)
    for k in ('score', 'cities', 'pop', 'land', 'techs'):
        g[k] = sum(p[k] for p in P.values())
    return g


def turn_records(d):
    return [json.loads(l) for l in open(os.path.join(d, 'run.jsonl')) if l.startswith('{"t"')]


def main():
    out, root = sys.argv[1], sys.argv[2]
    dirs = {c: sorted(d for p, a in arms for d in glob.glob(os.path.join(root, p, a, 's*'))) for c, arms in COMMITS.items()}
    inputs = [os.path.join(d, f) for ds in dirs.values() for d in ds for f in ('run.jsonl', 'run.log')]
    recs = sys.argv[4] if len(sys.argv) > 4 else None
    R = Registry(out, inputs + ([recs] if recs else []), records=json.load(open(recs)) if recs else None)
    src = 'toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py'
    S = {}
    for c, ds in dirs.items():
        s = dict(runs=len(ds), done=0, pt=0, plans=0, ops=0, trouble=0, gov=[0] * 10, agenda=[0] * 9, secs=[])
        for d in ds:
            s['done'] += int('RESULT' in open(os.path.join(d, 'run.log'), errors='replace').read())
            recs = turn_records(d)
            s['secs'].append(sum(r.get('ms', 0) for r in recs) / 1000.0)
            for r in recs:
                for p in r.get('p', []):
                    if 'gov' not in p: continue
                    s['pt'] += 1
                    s['plans'] += int(p['plans'] > 0)
                    s['ops'] += p['ops']
                    s['trouble'] += p['trouble']
                    s['gov'] = [x + y for x, y in zip(s['gov'], p['gov'])]
                    if 0 <= p['agenda'] < 9: s['agenda'][p['agenda']] += 1
        S[c] = s
    cs = list(COMMITS)
    for c in cs:
        R.fig(f'runs_{c}', S[c]['runs'], 'runs', WHO, TURN, src)
        R.fig(f'done_{c}', S[c]['done'], 'runs', WHO, 'turn 350', src + ': runs whose run.log has the RESULT line')
        R.fig(f'pt_{c}', S[c]['pt'], 'turns', WHO, TURN, src + ': player-turn records with the new fields')
        R.fig(f'secs_median_{c}', round(statistics.median(S[c]['secs']), 1), 'seconds', 'the harness run',
              TURN, src + ': sum of the turn records\' ms, median over the runs')
    pct = lambda x, n: round(1000.0 * x / n, 1) if n else 0
    R.result_table('state', ['measure'] + cs,
                   [['player-turns under a war plan'] + [pct(S[c]['plans'], S[c]['pt']) for c in cs],
                    ['player-turns in financial trouble'] + [pct(S[c]['trouble'], S[c]['pt']) for c in cs],
                    ['active operations, summed over player-turns'] + [pct(S[c]['ops'], S[c]['pt']) for c in cs]],
                   'per mille', WHO, TURN, src + ': per mille of player-turns (operations: per thousand player-turns)',
                   over=['player-turns under a war plan', 'player-turns in financial trouble',
                         'active operations, summed over player-turns'],
                   n=sum(S[c]['pt'] for c in cs))
    R.result_table('agenda', ['agenda'] + cs,
                   [[AGENDA[i]] + [pct(S[c]['agenda'][i], sum(S[c]['agenda'])) for c in cs] for i in range(9)],
                   'per mille', WHO, TURN, src + ': per mille of player-turns with an agenda', over=AGENDA,
                   n=sum(sum(S[c]['agenda']) for c in cs))
    R.result_table('governor', ['governor'] + cs,
                   [[GOV[i]] + [pct(S[c]['gov'][i], sum(S[c]['gov'][:9])) for c in cs] for i in range(9)],
                   'per mille', 'every AI city with a governor', TURN, src + ': per mille of city-turns with a governor',
                   over=GOV, n=sum(sum(S[c]['gov'][:9]) for c in cs))
    p18a = [sum(r.get('ms', 0) for r in turn_records(d)) / 1000.0 for d in sorted(glob.glob(os.path.join(root, 'P18', 'a', 's*')))]
    p18b = [sum(r.get('ms', 0) for r in turn_records(d)) / 1000.0 for d in sorted(glob.glob(os.path.join(root, 'P18', 'b', 's*')))]
    t, df, p, A = rank_welch(p18a, p18b)
    R.fig('p18_p', round(p, 4), 'share', 'the harness run', TURN,
          'method/stats.py rank_welch on P18 arm a (c08a472) against arm b (main), seconds per run', n=len(p18a) + len(p18b))
    R.fig('p18_A', round(A, 2), 'share', 'the harness run', TURN,
          'Vargha-Delaney A of P18 arm a over arm b (probability that a run of c08a472 takes longer)', n=len(p18a) + len(p18b))

    # Outcomes: every game, the same seed under both commits side by side
    games = {c: {os.path.basename(d) + ' ' + os.path.basename(os.path.dirname(os.path.dirname(d))): outcome(d) for d in ds}
             for c, ds in dirs.items()}
    keys = sorted(games['c08a472'])
    for c in cs:
        R.fig(f'nowin_{c}', sum(1 for g in games[c].values() if g['winner'] < 0), 'runs', WHO, END,
              src + ': games with no winner at their last turn (winner -1)')
        R.fig(f'allalive_{c}', sum(1 for g in games[c].values() if g['alive'] == 10), 'runs', WHO, END,
              src + ': games in which all ten civilizations still hold a city')
    srcg = src + ': last turn record, summed over the ten civilizations; events counted over the game'
    for m, unit, label in (('cities', 'cities', 'cities'), ('found', 'cities', 'cities founded'), ('pop', 'citizens', 'population'),
                           ('land', 'distinct plots', 'land plots'), ('score', 'game score', 'score'), ('techs', 'techs', 'techs known'),
                           ('war', 'war declarations', 'war declarations'), ('capture', 'cities', 'cities captured'),
                           ('razed', 'cities', 'cities razed')):
        rows = [[k] + [games[c][k][m] for c in cs] for k in keys]
        R.result_table(f'game_{m}', ['game (seed, prediction)'] + cs, rows, unit, WHO, END, srcg + f': {label}',
                       over=keys, n=len(keys) * 2)
        R.fig(f'below_{m}', sum(1 for k in keys if games['main'][k][m] < games['c08a472'][k][m]), 'runs', WHO, END,
              srcg + f': games in which main has less {label} than c08a472 on the same seed', n=len(keys))
        R.fig(f'above_{m}', sum(1 for k in keys if games['main'][k][m] > games['c08a472'][k][m]), 'runs', WHO, END,
              srcg + f': games in which main has more {label} than c08a472 on the same seed', n=len(keys))
        for c in cs:
            R.fig(f'med_{m}_{c}', statistics.median(games[c][k][m] for k in keys), unit, WHO, END, srcg + f': {label}, median over the games')
    R.result_table('game_leader', ['game (seed, prediction)'] + cs, [[k] + [games[c][k]['leader'] for c in cs] for k in keys],
                   'category', WHO, END, src + ': the civilization with the highest score at the last turn', over=keys, n=len(keys) * 2)
    # Per civilization: median over the games, and in how many games main is below c08a472
    civs = sorted(games['c08a472'][keys[0]]['civs'])
    for m, unit, label in (('cities', 'cities', 'cities'), ('score', 'game score', 'score'), ('pop', 'citizens', 'population')):
        rows = []
        for cv in civs:
            pr = [(games['c08a472'][k]['civs'][cv][m], games['main'][k]['civs'][cv][m]) for k in keys
                  if cv in games['c08a472'][k]['civs'] and cv in games['main'][k]['civs']]
            rows.append([cv, statistics.median(a for a, _ in pr), statistics.median(b for _, b in pr),
                         sum(1 for a, b in pr if b < a), sum(1 for a, b in pr if b > a), len(pr)])
        R.result_table(f'civ_{m}', ['civilization', 'c08a472 (median)', 'main (median)', 'games main lower', 'games main higher', 'games'],
                       rows, unit, 'each civilization', END, src + f': {label} at the last turn; the last three columns count games',
                       over=civs, n=len(keys) * 2)
    # The switch variants on P18's seeds
    vdirs = {v: sorted(glob.glob(os.path.join(root, 'VAR', v, 's*'))) for v, _ in VARIANTS}
    if all(len(ds) == 10 for ds in vdirs.values()):
        base = {'c08a472': os.path.join(root, 'P18', 'a'), 'main': os.path.join(root, 'P18', 'b')}
        seeds = sorted(os.path.basename(d) for d in glob.glob(os.path.join(base['c08a472'], 's*')))
        O = {k: {s: outcome(os.path.join(v, s)) for s in seeds} for k, v in base.items()}
        for v, _ in VARIANTS: O[v] = {s: outcome(os.path.join(root, 'VAR', v, s)) for s in seeds}
        names = ['c08a472', 'main'] + [v for v, _ in VARIANTS]
        desc = dict(VARIANTS, **{'c08a472': 'the commit before pass 2, its own XML', 'main': 'GitLab main, its own XML (cunning 1023, economy 15)'})
        for m, unit, label in (('cities', 'cities', 'cities'), ('score', 'game score', 'score'), ('pop', 'citizens', 'population')):
            rows = [[n, desc[n], statistics.median(O[n][s][m] for s in seeds),
                     sum(1 for s in seeds if O[n][s][m] < O['c08a472'][s][m])] for n in names]
            R.result_table(f'var_{m}', ['arm', 'what it is', f'{label} (median)', 'games below c08a472'], rows, unit, WHO, END,
                           src + f': {label} at the last turn, summed over the civilizations; P18 seeds, ten games per arm',
                           over=names, n=len(names) * len(seeds))
        # War plans and operations per arm: which switch sets the extra war plans, which removes operations
        def game_state(d):
            pt = plans = ops = 0
            for r in turn_records(d):
                for p in r.get('p', []):
                    if 'gov' not in p: continue
                    pt += 1; plans += int(p['plans'] > 0); ops += p['ops']
            return pt, plans, ops
        G = {k: {s: game_state(os.path.join(v, s)) for s in seeds} for k, v in base.items()}
        for v, _ in VARIANTS: G[v] = {s: game_state(os.path.join(root, 'VAR', v, s)) for s in seeds}
        share = lambda n, s, i: 1000.0 * G[n][s][i] / G[n][s][0] if G[n][s][0] else 0
        rows = []
        for n in names:
            pt = sum(G[n][s][0] for s in seeds)
            rows.append([n, desc[n], pct(sum(G[n][s][1] for s in seeds), pt),
                         sum(1 for s in seeds if share(n, s, 1) < share('main', s, 1)),
                         pct(sum(G[n][s][2] for s in seeds), pt),
                         sum(1 for s in seeds if share(n, s, 2) > share('main', s, 2))])
        R.result_table('var_state', ['arm', 'what it is', 'player-turns under a war plan (per mille)',
                                     'games with fewer war-plan turns than main', 'active operations (per thousand player-turns)',
                                     'games with more operations than main'], rows, 'per mille', WHO, TURN,
                       src + ': per mille of player-turns over the ten games of each arm; the game columns compare each '
                       'game with main on the same seed (counts of games)', over=names, n=len(names) * len(seeds))
        inputs_extra = [os.path.join(root, 'VAR', v, s, f) for v, _ in VARIANTS for s in seeds for f in ('run.jsonl', 'run.log')]
        for p in inputs_extra: R.inputs[os.path.abspath(p)] = __import__('figlib').sha(p)

    # Civics and economy, from the replays with snapshots (same games: the replays reproduce them exactly)
    if len(sys.argv) > 3:
        croot = sys.argv[3]
        carms = ['c08a472', 'main', 'eco_no2']
        cdirs = {a: sorted(glob.glob(os.path.join(croot, a, 's*'))) for a in carms}
        same = 0
        refs = {'c08a472': os.path.join(root, 'P18', 'a'), 'main': os.path.join(root, 'P18', 'b'), 'eco_no2': os.path.join(root, 'VAR', 'eco_no2')}
        fin = lambda d: [(q['cities'], q['score']) for q in turn_records(d)[-1]['p']]
        for a in carms:
            for d in cdirs[a]:
                same += int(fin(d) == fin(os.path.join(refs[a], os.path.basename(d))))
                for f in ('run.jsonl', 'st250.jsonl.state0.json', 'st349.jsonl.state0.json'):
                    R.inputs[os.path.abspath(os.path.join(d, f))] = __import__('figlib').sha(os.path.join(d, f))
        R.fig('replays_same', same, 'runs', WHO, END, src + ': replays whose last turn matches the original game, every civilization\'s cities and score', n=sum(len(v) for v in cdirs.values()))
        for t in (250, 349):
            share = {}
            for a in carms:
                cnt, tot = {}, 0
                for d in cdirs[a]:
                    for pl in json.load(open(os.path.join(d, f'st{t}.jsonl.state0.json')))['players']:
                        if 'civics' not in pl: continue
                        tot += 1
                        for c in pl['civics']: cnt[c] = cnt.get(c, 0) + 1
                share[a] = (cnt, tot)
            civs = ['CIVIC_SLAVERY', 'CIVIC_PEASANTRY', 'CIVIC_COASTAL', 'CIVIC_PASTORAL', 'CIVIC_AGRICULTURAL']
            rows = [[c] + [round(1000.0 * share[a][0].get(c, 0) / max(1, share[a][1]), 1) for a in carms] for c in civs]
            R.result_table(f'civics_{t}', ['civic', 'c08a472', 'main', 'main, economy bit 2 off'], rows, 'per mille',
                           'every civilization alive', f'turn {t}, Marathon',
                           src + ': per mille of civilizations holding the civic (save-mode state dump of the snapshot)', over=civs,
                           n=sum(share[a][1] for a in carms), xml='CivicInfo', xml_vals=civs)
        for key, label in (('gr', 'gold per turn'), ('prod', 'production per turn'), ('rr', 'research per turn')):
            rows = []
            for t in (200, 250, 300, 349):
                row = [f'turn {t}']
                for a in carms:
                    vals = []
                    for d in cdirs[a]:
                        x = next(r for r in turn_records(d) if r['t'] == t)
                        vals.append(sum(q[key] for q in x['p']))
                    row.append(statistics.median(vals))
                rows.append(row)
            R.result_table(f'rate_{key}', ['turn', 'c08a472', 'main', 'main, economy bit 2 off'], rows, 'yield per turn', WHO,
                           'turns 200, 250, 300, 349', src + f': {label} summed over the civilizations, median over the games',
                           over=[f'turn {t}' for t in (200, 250, 300, 349)], n=sum(len(v) for v in cdirs.values()))

    # The same comparison with the mod's Python running and Revolution on
    if len(sys.argv) > 5:
        proot = sys.argv[5]
        parms = ['c08a472', 'main', 'eco_no2']
        pd = {a: sorted(glob.glob(os.path.join(proot, a, 's*'))) for a in parms}
        for a in parms:
            for d in pd[a]:
                for f in ('run.jsonl', 'run.log', 'python.log'):
                    R.inputs[os.path.abspath(os.path.join(d, f))] = __import__('figlib').sha(os.path.join(d, f))
        PO = {a: {os.path.basename(d): outcome(d) for d in pd[a]} for a in parms}
        pseeds = sorted(PO['c08a472'])
        perr = sum(open(os.path.join(d, 'python.log'), errors='replace').read().count('python error') for a in parms for d in pd[a])
        R.fig('py_runs', sum(len(v) for v in pd.values()), 'runs', WHO, END, src + ': games played with the mod\'s Python')
        R.fig('py_done', sum(int('RESULT' in open(os.path.join(d, 'run.log'), errors='replace').read()) for a in parms for d in pd[a]), 'runs', WHO, END, src + ': of them, games that reached their result line')
        R.fig('py_errors', perr, 'runs', 'the harness run', TURN, src + ': "python error" lines in the python.log of every game (each is one failed call)')
        names = {'c08a472': 'c08a472', 'main': 'main', 'eco_no2': 'main, economy bit 2 off'}
        def revsum(d):
            return sum(q['rev'][0] for q in turn_records(d)[-1]['p'] if 'rev' in q)
        alive = lambda g: g['alive']
        for m, unit, label, f in (('cities', 'cities', 'cities', None), ('found', 'cities', 'cities founded', None),
                                  ('pop', 'citizens', 'population', None), ('score', 'game score', 'score', None),
                                  ('techs', 'techs', 'techs known', None), ('war', 'war declarations', 'war declarations', None),
                                  ('capture', 'cities', 'cities captured', None)):
            rows = [[names[a], statistics.median(PO[a][x][m] for x in pseeds),
                     sum(1 for x in pseeds if PO[a][x][m] < PO['c08a472'][x][m])] for a in parms]
            R.result_table(f'py_{m}', ['arm', f'{label} (median)', 'games below c08a472'], rows, unit, WHO, END,
                           src + f': {label} at the last turn, summed over the players; mod\'s Python running, Revolution on; P18 seeds',
                           over=[names[a] for a in parms], n=sum(len(v) for v in pd.values()))
        rows = [[names[a], statistics.median(PO[a][x]['alive'] for x in pseeds),
                 sum(1 for x in pseeds if PO[a][x]['alive'] < PO['c08a472'][x]['alive'])] for a in parms]
        R.result_table('py_alive', ['arm', 'players holding a city (median)', 'games below c08a472'], rows, 'runs', WHO, END,
                       src + ': players holding a city at the last turn (revolutions can add players); P18 seeds',
                       over=[names[a] for a in parms], n=sum(len(v) for v in pd.values()))
        rows = []
        for t in (200, 250, 300, 349):
            row = [f'turn {t}']
            for a in parms:
                row.append(statistics.median(sum(q['gr'] for q in next(r for r in turn_records(d) if r['t'] == t)['p']) for d in pd[a]))
            rows.append(row)
        R.result_table('py_gold', ['turn'] + [names[a] for a in parms], rows, 'yield per turn', WHO, 'turns 200, 250, 300, 349',
                       src + ': gold per turn summed over the players, median over the games; mod\'s Python running', over=[r[0] for r in rows],
                       n=sum(len(v) for v in pd.values()))
    R.save()


if __name__ == '__main__':
    main()
