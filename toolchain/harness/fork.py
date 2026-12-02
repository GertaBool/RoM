#!/usr/bin/env python3
"""Plan forks: play written plans forward from the play seat's current decision point, each in its own harness, with the
game itself as the model, and compare them turn by turn.

usage: fork.py <game root> <out dir> <plan file>... [--turns N] [--jobs J] [--keep]

Run with the toolchain environment of toolchain/README.md (as newgame.sh). The game root is a folder newgame.sh made (game.json: build, mod, seat, environment; snapshots run.jsonl.t<turn>.*;
play/). For each plan a harness is started in save mode from the latest snapshot at or before the turn of the pending view,
the orders the game already received since that snapshot (play/cmd.<k>.txt) are fed again in order, and the seat's state
reached is compared with the pending view's state (all of it but the events since the last view): equal means the fork
stands exactly where the game stands (else the plan is not run). The game's map in the pending state is needed (play.sh
strips it only from states three views old).
From there the plan gives the orders, one view per turn, for N game turns (default: the plan's 'turns', else 30).

A plan file, one rule per line ('#' starts a comment):
  name <text>
  turns <N>
  <trigger>: <order>; <order>; ...
Triggers:
  start              at the fork point (the pending view)
  turn <k>           at game turn (fork turn + k)
  tech <TECH>        once, at the first view where the seat knows TECH
  new <UNIT> [k]     for every unit of that type that appears after the fork point (with k: only the k-th of them); its
                     orders form the unit's task list, given one at a time whenever the unit is idle (no mission, awake,
                     not automated, moves left); $u = its id
  idle <city>        at every view where that city's queue is empty and no other rule orders it a build in that view
  city <n>           once, when the seat has n cities; $c = the newest city's id
  pop <city> <n>     once, when that city reaches population n
  unit <id>          the task list of a unit that exists at the fork point, given as for 'new' ($u = its id)
Orders are the play seat's orders (README.md, "The play seat"). A city may be named instead of its id (Rome, rome);
$cap is the capital's id; 'research A B C' sets the research queue to A, B, C. An order the game refuses is reported in
the plan's log and, in a task list, skipped.

Outputs in <out dir>/<plan name>/: run folder, plan.log (every order and reply), report.json (per turn: cities, pop,
food/hammers/commerce, techs, gold, score, units; events: cities founded, units built, techs learned). <out dir>/plans.txt
compares the plans; play_screens.py's plans screen shows the latest comparison of the game.
"""
import json, os, re, shutil, subprocess, sys, threading, time

H = os.path.dirname(os.path.abspath(__file__))
REFUSED = re.compile(r'cannot|not allowed|not possible|no path|refuse|unknown|no unit|no city|not a plot|nothing queued|'
                     r'not on the same plot|usage:|deny|not ordered', re.I)


def short(t):
    return t.split('_', 1)[1] if '_' in t else t


def city_key(name):
    return short(name.replace('TXT_KEY_CITY_NAME_', 'X_')).lower()


# ------------------------------------------------------------------ the game folder
def views(play):
    return sorted(int(m.group(1)) for f in os.listdir(play) for m in [re.match(r'view\.(\d+)\.txt$', f)] if m)


def state_turn(play, k):
    p = os.path.join(play, f'state.{k}.json')
    if os.path.exists(p):
        with open(p, encoding='latin-1') as f:
            head = f.read(400)
        m = re.search(r'"turn":(\d+)', head)
        if m: return int(m.group(1))
    m = re.match(r'TURN (\d+)', open(os.path.join(play, f'view.{k}.txt'), encoding='latin-1').readline())
    return int(m.group(1)) if m else None


def fork_point(root):
    """(pending view n, its turn, snapshot turn, first view of the snapshot turn)."""
    play = os.path.join(root, 'play')
    vs = views(play)
    pending = [k for k in vs if not os.path.exists(os.path.join(play, f'cmd.{k}.txt'))]
    if not pending: raise SystemExit('no pending view: the game is not waiting for orders')
    n = max(pending)
    T = state_turn(play, n)
    snaps = sorted(int(m.group(1)) for f in os.listdir(root) for m in [re.match(r'run\.jsonl\.t(\d+)\.game$', f)] if m)
    snaps = [t for t in snaps if t <= T and os.path.exists(os.path.join(root, f'run.jsonl.t{t}.init'))]
    if not snaps: raise SystemExit(f'no snapshot at or before turn {T} in {root}')
    Ts = snaps[-1]
    k0 = min(k for k in vs if state_turn(play, k) == Ts) if any(state_turn(play, k) == Ts for k in vs) else None
    if k0 is None: raise SystemExit(f'no view of the snapshot turn {Ts}')
    return n, T, Ts, k0


# ------------------------------------------------------------------ plans
class Plan:
    def __init__(self, path):
        self.path, self.name, self.turns, self.rules = path, os.path.splitext(os.path.basename(path))[0], None, []
        for i, raw in enumerate(open(path), 1):
            line = raw.split('#', 1)[0].strip()
            if not line: continue
            if line.startswith('name '): self.name = line[5:].strip().replace(' ', '_'); continue
            if line.startswith('turns '): self.turns = int(line[6:]); continue
            if ':' not in line: raise SystemExit(f'{path}:{i}: no trigger (trigger: orders)')
            trig, orders = line.split(':', 1)
            t = trig.split()
            if not t or t[0] not in ('start', 'turn', 'tech', 'new', 'idle', 'city', 'pop', 'unit'): raise SystemExit(f'{path}:{i}: unknown trigger {trig}')
            need = {'start': (1,), 'turn': (2,), 'tech': (2,), 'new': (2, 3), 'idle': (2,), 'city': (2,), 'pop': (3,), 'unit': (2,)}[t[0]]
            if len(t) not in need: raise SystemExit(f'{path}:{i}: trigger {t[0]} takes {" or ".join(str(n - 1) for n in need)} argument(s)')
            self.rules.append(dict(kind=t[0], args=t[1:], orders=[o.strip() for o in orders.split(';') if o.strip()], line=i, done=False))


class Fork:
    def __init__(self, root, out, plan, turns, game, point):
        self.root, self.plan, self.game = root, plan, game
        self.n, self.T, self.Ts, self.k0 = point
        self.turns = turns or plan.turns or 30
        self.dir = os.path.join(out, plan.name)
        self.run = os.path.join(self.dir, 'run')
        self.play = os.path.join(self.run, 'play')
        self.tag = f'fork-{os.getpid()}-{plan.name}.jsonl'
        self.log = []
        self.err = None
        self.seen_units = None
        self.count_new = {}        # unit type -> units of it that appeared after the fork point
        self.tasks = {}            # unit id -> [orders]
        self.metrics, self.events = [], []

    def say(self, s):
        self.log.append(s)

    # the harness
    def start(self):
        g = self.game
        shutil.rmtree(self.dir, ignore_errors=True)
        os.makedirs(self.dir)
        env = dict(os.environ, **g.get('env', {}))
        subprocess.run(['bash', os.path.join(H, 'mkroot.sh'), self.run, g['build'], g['mod']] + (['python'] if g.get('python') else []),
                       check=True, stdout=subprocess.DEVNULL, env=env)
        for ext in ('init', 'game'):
            shutil.copy(os.path.join(self.root, f'run.jsonl.t{self.Ts}.{ext}'), os.path.join(self.run, f'start.{ext}'))
        seat = str(g['seat'])
        env.update(HARNESS_ACTIVE=seat, HARNESS_PLAY=seat, HARNESS_PLAY_DIR='play')
        if g.get('python'): env['HARNESS_PYTHON'] = '1'
        env.pop('HARNESS_SNAPSHOT', None)
        nturns = (self.T - self.Ts) + self.turns + 1
        cmd = f'source "{H}/env.sh"; cd "{self.run}" && exec wine harness.exe save start.init start.game {nturns} {self.tag} 10 > run.log 2>&1'
        self.proc = subprocess.Popen(['bash', '-c', cmd], env=env, start_new_session=True)

    def stop(self):
        subprocess.run(['pkill', '-f', self.tag], stderr=subprocess.DEVNULL)
        try: self.proc.wait(timeout=30)
        except Exception: pass

    def wait_view(self, j, timeout=1800):
        t0 = time.time()
        while not os.path.exists(os.path.join(self.play, f'view.{j}.txt')):
            if self.proc.poll() is not None: return False
            if time.time() - t0 > timeout: return False
            time.sleep(0.2)
        time.sleep(0.1)
        return True

    def send(self, j, lines):
        tmp = os.path.join(self.play, f'cmd.{j}.tmp')
        open(tmp, 'w').write('\n'.join(lines) + '\n')
        os.rename(tmp, os.path.join(self.play, f'cmd.{j}.txt'))

    def state(self, j):
        return json.load(open(os.path.join(self.play, f'state.{j}.json'), encoding='latin-1'))

    # the plan
    def resolve(self, order, S, u=None, c=None):
        cities = {city_key(x['name']): x['id'] for x in S['cities']}
        cap = next((x['id'] for x in S['cities'] if x['capital']), None)
        out = []
        for w in order.split():
            if w == '$u' and u is not None: out.append(str(u))
            elif w == '$c' and c is not None: out.append(str(c))
            elif w == '$cap' and cap is not None: out.append(str(cap))
            elif w.lower() in cities: out.append(str(cities[w.lower()]))
            else: out.append(w)
        words = out
        if words and words[0] == 'research' and len(words) > 2 and 'append' not in words:
            return [f'research {words[1]}'] + [f'research {t} append' for t in words[2:]]
        return [' '.join(words)]

    def orders_for(self, S, first):
        L = []
        turn = S['game']['turn']
        units = {x['id']: x for x in S['units']}
        if self.seen_units is None: self.seen_units = set(units)
        cities_by_key = {city_key(x['name']): x for x in S['cities']}
        for r in self.plan.rules:
            k, a = r['kind'], r['args']
            if k == 'start' and first and not r['done']:
                r['done'] = True
                for o in r['orders']: L += self.resolve(o, S)
            elif k == 'turn' and not r['done'] and turn >= self.T + int(a[0]):
                r['done'] = True
                for o in r['orders']: L += self.resolve(o, S)
            elif k == 'tech' and not r['done'] and ('TECH_' + a[0].upper().replace('TECH_', '')) in S['me']['techs']:
                r['done'] = True
                for o in r['orders']: L += self.resolve(o, S)
            elif k == 'idle':
                c = cities_by_key.get(a[0].lower()) or next((x for x in S['cities'] if str(x['id']) == a[0]), None)
                # not for a city another rule already gives a build or queue order in this view (the queue read is before them)
                ordered = any(isinstance(o, str) and o.split()[:1] in (['build'], ['queue']) and o.split()[1:2] == [str(c['id']) if c else ''] for o in L)
                if c is not None and not c['queue'] and not ordered:
                    for o in r['orders']: L += self.resolve(o, S, c=c['id'])
            elif k == 'city' and not r['done'] and len(S['cities']) >= int(a[0]):
                r['done'] = True
                newest = max(S['cities'], key=lambda x: x['id'])['id']
                for o in r['orders']: L += self.resolve(o, S, c=newest)
            elif k == 'pop' and not r['done']:
                c = cities_by_key.get(a[0].lower())
                if c is not None and c['pop'] >= int(a[1]):
                    r['done'] = True
                    for o in r['orders']: L += self.resolve(o, S, c=c['id'])
        for r in self.plan.rules:
            if r['kind'] == 'unit' and not r['done'] and int(r['args'][0]) in units:
                r['done'] = True
                self.tasks.setdefault(int(r['args'][0]), []).extend(r['orders'])
        for uid, x in units.items():
            if uid in self.seen_units: continue
            self.seen_units.add(uid)
            self.events.append(dict(turn=turn, event='unit', type=x['type'], id=uid))
            k = self.count_new[x['type']] = self.count_new.get(x['type'], 0) + 1
            for r in self.plan.rules:
                if r['kind'] == 'new' and x['type'] == 'UNIT_' + r['args'][0].upper().replace('UNIT_', '') and (len(r['args']) == 1 or int(r['args'][1]) == k):
                    self.tasks.setdefault(uid, []).extend(r['orders'])
        for uid in list(self.tasks):
            x = units.get(uid)
            if x is None: self.tasks.pop(uid); continue
            # no mission and able to move; a fortified or sleeping unit counts (an order wakes it, as for a player)
            idle = 'mission' not in x and x.get('activity') != 'MISSION' and x['canMove'] and not x.get('automated')
            if idle and self.tasks[uid]:
                L.append(('TASK', uid, self.resolve(self.tasks[uid].pop(0), S, u=uid)[0]))
        return L

    def measure(self, S):
        cs = S['cities']
        self.metrics.append(dict(turn=S['game']['turn'], cities=len(cs), pop=sum(c['pop'] for c in cs),
                                 food=sum(c['yieldRate'][0] for c in cs), hammers=sum(c['yieldRate'][1] for c in cs),
                                 commerce=sum(c['yieldRate'][2] for c in cs), surplus=sum(c['foodDiff'] for c in cs),
                                 techs=len(S['me']['techs']), research=S['me']['research'], gold=S['me']['gold'], score=S['me']['score'],
                                 units={t: sum(1 for u in S['units'] if u['type'] == t) for t in sorted({u['type'] for u in S['units']})},
                                 percity=[dict(name=city_key(c['name']), id=c['id'], pop=c['pop'], food=c['food'], foodDiff=c['foodDiff'],
                                               yields=c['yieldRate'], queue=[e['item'] for e in c['queue']]) for c in cs]))

    def go(self):
        try:
            self.start()
            orig = os.path.join(self.root, 'play')
            j = 0
            # replay the orders since the snapshot
            for k in range(self.k0, self.n):
                if not self.wait_view(j): raise RuntimeError(f'the fork stopped before replay view {j}: {self.tail()}')
                shutil.copy(os.path.join(orig, f'cmd.{k}.txt'), os.path.join(self.play, f'cmd.{j}.txt'))
                j += 1
            if not self.wait_view(j): raise RuntimeError(f'the fork stopped before the fork point: {self.tail()}')
            # the seat's whole state must be the game's (the events since the last view depend on the process's history: left out)
            a = json.load(open(os.path.join(orig, f'state.{self.n}.json'), encoding='latin-1'))
            b = self.state(j)
            a.pop('events', None); b.pop('events', None)
            if a != b:
                diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
                raise RuntimeError(f"the fork's state at view {j} differs from the game's state at view {self.n} in {diff}: the fork does not stand where the game stands")
            self.say(f'replayed {self.n - self.k0} order file(s) from the turn {self.Ts} snapshot; the state at view {j} equals the game\'s at view {self.n} (turn {self.T})')
            S = self.state(j)
            techs0 = set(S['me']['techs']); cities0 = {c['id'] for c in S['cities']}; civics0 = dict(S['me']['civics'])
            first = True
            while S['game']['turn'] < self.T + self.turns:
                self.measure(S)
                todo = self.orders_for(S, first)
                first = False
                lines = [x[2] if isinstance(x, tuple) else x for x in todo]
                self.send(j, lines + ['end'])
                if not self.wait_view(j + 1): raise RuntimeError(f'no view {j + 1}: {self.tail()}')
                reply = open(os.path.join(self.play, f'reply.{j}.txt'), encoding='latin-1').read()
                parts = re.split(r'^> ', reply, flags=re.M)[1:]
                for x, rep in zip(todo, parts):
                    o, _, txt = rep.partition('\n')
                    bad = bool(REFUSED.search(txt))
                    self.say(f"T{S['game']['turn']} {'REFUSED ' if bad else ''}{o} -> {txt.strip()[:3000]}")
                j += 1
                S = self.state(j)
                for t in sorted(set(S['me']['techs']) - techs0):
                    self.events.append(dict(turn=S['game']['turn'], event='tech', type=t)); techs0.add(t)
                if S['me']['civics'] != civics0:
                    ch = [short(v) for k, v in S['me']['civics'].items() if civics0.get(k) != v]
                    self.events.append(dict(turn=S['game']['turn'], event='civics', type=' '.join(ch), anarchy=S['me']['anarchyTurns'])); civics0 = dict(S['me']['civics'])
                for c in S['cities']:
                    if c['id'] not in cities0:
                        self.events.append(dict(turn=S['game']['turn'], event='city', type=city_key(c['name']), x=c['x'], y=c['y'])); cities0.add(c['id'])
            self.measure(S)
        except Exception as ex:
            self.err = str(ex)
        finally:
            self.stop()
            open(os.path.join(self.dir, 'plan.log'), 'w').write('\n'.join(self.log) + ('\nERROR ' + self.err if self.err else '') + '\n')
            json.dump(dict(plan=self.plan.name, file=self.plan.path, forkTurn=self.T, forkView=self.n, snapshot=self.Ts, turns=self.turns,
                           error=self.err, refused=sum(1 for x in self.log if x.split(' ', 2)[1:2] == ['REFUSED']),
                           metrics=self.metrics, events=self.events), open(os.path.join(self.dir, 'report.json'), 'w'), indent=1)

    def tail(self):
        try: return open(os.path.join(self.run, 'run.log'), encoding='latin-1').read()[-400:]
        except Exception: return '(no run.log)'


def compare(reports):
    """The plans side by side: every 10 turns and the last, then each plan's events."""
    L = []
    ok = [r for r in reports if not r['error']]
    for r in reports:
        if r['error']: L.append(f"{r['plan']}: NOT RUN: {r['error']}")
    if not ok: return '\n'.join(L)
    T0 = ok[0]['forkTurn']
    L.append(f"PLANS from turn {T0} (game view {ok[0]['forkView']}), the game itself as the model. Per checkpoint: cities, population, total")
    L.append("food/hammers/commerce yields, food surplus, techs known, gold, score.")
    turns = sorted({m['turn'] for r in ok for m in r['metrics']})
    marks = [t for t in turns if (t - T0) % 10 == 0] + ([turns[-1]] if turns and (turns[-1] - T0) % 10 else [])
    w = max(len(r['plan']) for r in ok)
    for t in marks:
        L.append(f"\nturn {t} (+{t - T0})")
        for r in ok:
            m = next((m for m in r['metrics'] if m['turn'] == t), None)
            if m is None: continue
            L.append(f"  {r['plan']:<{w}}  cities {m['cities']} pop {m['pop']:>3}  yields {m['food']}/{m['hammers']}/{m['commerce']}  surplus {m['surplus']:+d}  "
                     f"techs {m['techs']}  gold {m['gold']}  score {m['score']}")
    for r in ok:
        ev = r['events']
        L.append(f"\n{r['plan']}: {r['refused']} refused order(s); events: " +
                 '; '.join(f"T{e['turn']} {e['event']} {e['type'] if e['event'] == 'civics' else short(e['type'])}" + (f" ({e['x']},{e['y']})" if 'x' in e else '')
                           + (f" (anarchy turns left {e['anarchy']})" if e.get('anarchy') else '') for e in ev))
    return '\n'.join(L)


def main():
    args = sys.argv[1:]
    turns, jobs, keep = None, 3, False
    if '--turns' in args: i = args.index('--turns'); turns = int(args[i + 1]); del args[i:i + 2]
    if '--jobs' in args: i = args.index('--jobs'); jobs = int(args[i + 1]); del args[i:i + 2]
    if '--keep' in args: args.remove('--keep'); keep = True
    if len(args) < 3: raise SystemExit(__doc__)
    root, out, files = os.path.abspath(args[0]), os.path.abspath(args[1]), args[2:]
    game = json.load(open(os.path.join(root, 'game.json')))
    point = fork_point(root)
    plans = [Plan(f) for f in files]
    if len({p.name for p in plans}) != len(plans): raise SystemExit('two plans have the same name')
    os.makedirs(out, exist_ok=True)
    forks = [Fork(root, out, p, turns, game, point) for p in plans]
    print(f'fork point: view {point[0]}, turn {point[1]}; snapshot turn {point[2]}; {len(forks)} plan(s), {jobs} at a time', flush=True)
    pending = list(forks)
    running = []
    while pending or running:
        while pending and len(running) < jobs:
            f = pending.pop(0); th = threading.Thread(target=f.go); th.start(); running.append((f, th))
        for f, th in list(running):
            if not th.is_alive():
                running.remove((f, th)); print(f"  {f.plan.name}: {'ERROR ' + f.err if f.err else 'done'}", flush=True)
        time.sleep(1)
    reports = [json.load(open(os.path.join(f.dir, 'report.json'))) for f in forks]
    text = compare(reports)
    open(os.path.join(out, 'plans.txt'), 'w').write(text + '\n')
    plans_dir = os.path.join(root, 'plans')
    os.makedirs(plans_dir, exist_ok=True)
    open(os.path.join(plans_dir, 'latest.txt'), 'w').write(f'(from {out})\n' + text + '\n')
    if not keep:
        for f in forks: shutil.rmtree(f.run, ignore_errors=True)
    print(text)


if __name__ == '__main__':
    main()
