#!/usr/bin/env python3
"""The game's journal: what was true when, what the player believes and on what grounds, the current plan, and a sweep of what
changed. Kept in <game root>/journal.json.

usage:
  journal.py update <play dir> <n>                          record the state's figures (play.sh runs it at every view)
  journal.py believe <play dir> "<text>" --rests "<facts>" --contradicted-if "<condition>"
                                                            add a belief; prints its id (B1, B2, ...)
  journal.py retire <play dir> <id> "<why>"                 a belief no longer held (kept, with the turn and why)
  journal.py plan <play dir> <plan file> [--assumes B1,B2]  the current plan and the beliefs it rests on
  journal.py check <play dir> <n>                           every held belief's condition on state n
  journal.py sweep <play dir> <n>                           what changed since the last sweep (play.sh prints it every 10 turns)
  journal.py show <play dir>

Conditions are Python expressions over: S (the state), pic (picture.Picture), ops (operations.Operations), M (the plot
memory), T (the turn), dist((x, y), (x, y)) (the game's plot distance), and the helpers city(name_or_id), rival(civ),
foreign_cities() (plots of known foreign cities). A condition that is true contradicts its belief; one that fails to
evaluate is reported as an error, never as a contradiction. Example:
  journal.py believe play "site (26,33) is ours to take" --rests "no foreign city within 8 plots at turn 40" \\
      --contradicted-if "any(dist(f, (26, 33)) <= 6 for f in foreign_cities())"
Trajectory, every turn of a view: ours (cities, population, food, hammers, total commerce, research, power, score, techs,
gold) and each met rival's figures the game shows (score, power, cities, techs, attitude, war).
"""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)


def path(play):
    return os.path.join(os.path.dirname(os.path.abspath(play)), 'journal.json')


def load(play):
    p = path(play)
    return json.load(open(p)) if os.path.exists(p) else {'trajectory': {}, 'rivals': {}, 'beliefs': [], 'plan': None, 'sweeps': []}


def save(play, J):
    tmp = path(play) + '.tmp'
    json.dump(J, open(tmp, 'w'), indent=1)
    os.replace(tmp, path(play))


def state(play, n):
    import play_screens as P
    return P.load_state(play, n)


def update(play, n):
    S = state(play, n)
    J = load(play)
    T = str(S['game']['turn'])
    me, cs = S['me'], S['cities']
    J['trajectory'][T] = dict(cities=len(cs), pop=sum(c['pop'] for c in cs), food=sum(c['yieldRate'][0] for c in cs),
                              hammers=sum(c['yieldRate'][1] for c in cs), commerce=me.get('totalCommerce'), research=me['researchRate'],
                              power=me['power'], score=me['score'], techs=len(me['techs']), gold=me['gold'])
    for p in S['players']:
        J['rivals'].setdefault(str(p['id']), {})[T] = dict(civ=p['civ'], score=p['score'], power=p['power'], cities=p['cities'], techs=p['techCount'],
                                                          attitude=p['attitude'], war=p['atWar'])
    save(play, J)
    return J


def context(R, S, play):
    import picture as PIC, operations as OPS, memory as MEM
    pic = PIC.Picture(R, S, play)
    M = MEM.load(play)
    def city(k):
        for c in S['cities']:
            if str(c['id']) == str(k) or k.lower() in c['name'].lower(): return c
        return None
    def rival(civ):
        return next((p for p in S['players'] if civ.upper() in p['civ']), None)
    def foreign_cities():
        fc = {tuple(map(int, k.split(','))) for k in M.get('cities', {})}
        return sorted(fc | {(c['x'], c['y']) for c in S['foreignCities']})
    return dict(S=S, pic=pic, ops=OPS.Operations(R, S, play), M=M, T=S['game']['turn'], dist=pic.sc.dist, city=city, rival=rival,
                foreign_cities=foreign_cities, any=any, all=all, len=len, min=min, max=max, sum=sum, sorted=sorted, abs=abs)


def check(R, play, n, S=None):
    """[(belief, 'contradicted' | 'holds' | 'error: ...')] for every held belief, on state n (or the state S given)."""
    S = S if S is not None else state(play, n)
    J = load(play)
    ctx = None
    out = []
    for b in J['beliefs']:
        if b.get('retired'): continue
        if ctx is None: ctx = context(R, S, play)
        # the names go in as globals: a generator or comprehension in the condition cannot see an eval's locals
        try: res = 'contradicted' if eval(b['contradictedIf'], dict(ctx, __builtins__={})) else 'holds'
        except Exception as ex: res = f'error: {type(ex).__name__}: {ex}'
        out.append((b, res))
    return out


def sweep(R, play, n, every=10):
    """What changed since the last sweep; None if the last was fewer than `every` turns ago."""
    S = state(play, n)
    J = load(play)
    T = S['game']['turn']
    last = J['sweeps'][-1] if J['sweeps'] else None
    if last is not None and T - last['turn'] < every: return None
    L = [f"SWEEP, turn {T}" + (f" (changes since turn {last['turn']})" if last else ' (the first)')]
    tr = J['trajectory']
    if last and str(last['turn']) in tr and str(T) in tr:
        a, b = tr[str(last['turn'])], tr[str(T)]
        L.append('  ours: ' + ', '.join(f"{k} {a.get(k)} -> {b.get(k)}" for k in ('cities', 'pop', 'food', 'hammers', 'commerce', 'research', 'power', 'score', 'techs')))
    met = {str(p['id']) for p in S['players']}
    old = set(last['met']) if last else set()
    if met - old: L.append('  new contacts: ' + ', '.join(f"P{i} {next(p['civ'] for p in S['players'] if str(p['id']) == i)}" for i in sorted(met - old)))
    rank = sorted([(p['score'], str(p['id'])) for p in S['players']] + [(S['me']['score'], 'us')], reverse=True)
    pos = {k: i + 1 for i, (_, k) in enumerate(rank)}
    if last:
        moved = [f"{k} {last['rank'].get(k)} -> {pos[k]}" for k in pos if k in last['rank'] and last['rank'][k] != pos[k]]
        L.append('  score ranks moved: ' + (', '.join(moved) or 'none') + f"; our rank {pos['us']} of {len(pos)}")
    else: L.append(f"  our score rank {pos['us']} of {len(pos)}")
    import memory as MEM
    M = MEM.load(play)
    fc = sorted(M.get('cities', {}))
    newc = [k for k in fc if not last or k not in last['foreignCities']]
    L.append('  foreign cities newly known: ' + (', '.join(newc) or 'none') + f" ({len(fc)} known)")
    techs = set(S['me']['techs'])
    if last: L.append('  techs learned: ' + (', '.join(sorted(t.split('_', 1)[1] for t in techs - set(last['techs']))) or 'none'))
    civ = S['me']['civics']
    if last and civ != last['civics']: L.append('  civics changed: ' + ', '.join(f"{v.split('_', 1)[1]}" for k, v in civ.items() if last['civics'].get(k) != v))
    bad = [(b, r) for b, r in check(R, play, n) if r != 'holds']
    L.append('  beliefs contradicted or failing: ' + (', '.join(f"{b['id']} ({r})" for b, r in bad) or 'none'))
    J['sweeps'].append(dict(turn=T, met=sorted(met), rank=pos, foreignCities=fc, techs=sorted(techs), civics=civ))
    save(play, J)
    return '\n'.join(L)


def text(R, play, S):
    """The digest's journal section, on the state S."""
    J = load(play)
    L = []
    res = check(R, play, None, S)
    L.append('  beliefs: ' + (', '.join(f"{b['id']} {r}" for b, r in res) or 'none recorded'))
    for b, r in res:
        if r != 'holds': L.append(f"    {b['id']} {r.upper()}: {b['text']} (rests on: {b['rests']}; since turn {b['turn']})")
    p = J.get('plan')
    if p:
        st = {b['id']: r for b, r in res}
        L.append(f"  plan: {p['file']} (since turn {p['turn']}); assumes: " + (', '.join(f"{a} {st.get(a, 'retired')}" for a in p['assumes']) or 'nothing recorded'))
    else: L.append('  plan: none recorded (journal.py plan)')
    return '\n'.join(L)


def main():
    a = sys.argv[1:]
    if len(a) < 2: raise SystemExit(__doc__)
    cmd, play = a[0], a[1]
    import play_screens as P
    rec = os.environ.get('PLAYRECORDS', '/root/play/records.json')
    if cmd == 'update': update(play, int(a[2]))
    elif cmd == 'believe':
        txt = a[2]
        rests = a[a.index('--rests') + 1] if '--rests' in a else ''
        cond = a[a.index('--contradicted-if') + 1] if '--contradicted-if' in a else None
        if not cond: raise SystemExit('a belief needs --contradicted-if: what would show it wrong')
        J = load(play)
        ns = sorted(int(m.group(1)) for f in os.listdir(play) for m in [re.match(r'state\.(\d+)\.json$', f)] if m)
        T = state(play, ns[-1])['game']['turn']
        bid = f"B{len(J['beliefs']) + 1}"
        J['beliefs'].append(dict(id=bid, text=txt, rests=rests, contradictedIf=cond, turn=T))
        save(play, J)
        print(bid)
    elif cmd == 'retire':
        J = load(play)
        b = next(b for b in J['beliefs'] if b['id'] == a[2])
        b['retired'] = dict(why=a[3] if len(a) > 3 else '')
        save(play, J)
    elif cmd == 'plan':
        J = load(play)
        ns = sorted(int(m.group(1)) for f in os.listdir(play) for m in [re.match(r'state\.(\d+)\.json$', f)] if m)
        J['plan'] = dict(file=os.path.abspath(a[2]), assumes=(a[a.index('--assumes') + 1].split(',') if '--assumes' in a else []),
                         turn=state(play, ns[-1])['game']['turn'])
        save(play, J)
    elif cmd == 'check':
        for b, r in check(P.Rules(rec), play, int(a[2])): print(f"{b['id']}: {r}: {b['text']}")
    elif cmd == 'sweep':
        t = sweep(P.Rules(rec), play, int(a[2]), every=0)
        print(t)
    elif cmd == 'show':
        print(json.dumps(load(play), indent=1)[:4000])
    else: raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
