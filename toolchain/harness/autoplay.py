#!/usr/bin/env python3
"""Supervised turns: ends turns for the play seat one at a time, gives the routine orders a player gives without thinking,
and stops as soon as something needs the player.

usage: autoplay.py <play dir> <turns> [order...]        the orders are given with the first turn's routine orders
       autoplay.py <play dir> goto <unit> <x> <y>       remember a destination: the unit's group is ordered there again
                                                        each turn its move order was cancelled, until it arrives
(run with PLAYRECORDS set or the default /root/play/records.json, as play.sh)

Routine orders, each turn (functions orders_for and their parts):
  workers      operations.orders: each idle worker's job (resources that do not count first, then the schedule; at war
               no job near an enemy fighter, a worker that close goes to our nearest city)
  queues       a city with nothing in production: up to four of the buildings the game lets it build, cheapest first
               (not the Palace, not the Slave Market: -2 happiness); never a unit: with no building left the loop stops
               (which unit, if any, is the player's choice from what it must answer)
  promotions   a unit with a promotion ready: the next Combat promotion offered, else the first offered
  borders      open borders with every player the overview says would sign
  trades       for each player that would trade: each of the techs it would give ([OK] on the diplomacy screen) for each
               tech of ours it lacks and that can be traded; the game takes the first it accepts
  moves        each remembered destination (autoplay.json) whose unit is idle and not there: the move again
Stops after the turn (function stop_reasons) when:
  - the state's events hold a combat, a declaration of war, a city captured or lost, or a unit killed
  - our number of cities changed
  - a city of ours would fall to the enemies that can reach it next turn with a chance above 5% (army.Army.defence)
  - gold falls with less than 10 turns of runway
  - a remembered destination is reached
  - a city has nothing in production after the routine orders (no building left to queue)
  - a tech was learned (its civics, buildings, units and builds are choices for the player)
  - a unit is idle (awake, no mission, can move, not automated, not carried) that no routine order covers: land workers
    get their jobs, a unit with a remembered destination its move; any other (a new Workboat, Settler or fighter) stops
  - the harness did not answer (play.sh: HARNESS EXITED, or no new view)
Prints one line per turn: turn, gold and its change, research, and why it stopped.
"""
import json, os, re, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P

THRESHOLD = 0.05
RUNWAY = 10
SKIP_BUILDINGS = {'BUILDING_PALACE', 'BUILDING_SLAVE_MARKET'}


def latest(play):
    ns = [int(m.group(1)) for f in os.listdir(play) for m in [re.match(r'state\.(\d+)\.json$', f)] if m]
    return max(ns) if ns else None


def memfile(play):
    return os.path.join(os.path.dirname(os.path.abspath(play)), 'autoplay.json')


def load_goals(play):
    p = memfile(play)
    return json.load(open(p)) if os.path.exists(p) else {'goals': {}}


def save_goals(play, G):
    json.dump(G, open(memfile(play), 'w'), indent=1)


# ------------------------------------------------------------------ routine orders
def queue_orders(R, S, refused=None):
    """refused: {city id (str): [item, ...]} the game refused before (autoplay.json); they are not offered again."""
    out = []
    refused = refused or {}
    for c in S['cities']:
        if c['queue']: continue
        no = set(refused.get(str(c['id']), []))
        bs = [b['type'].replace('BUILDING_', '') for b in sorted(c['canBuild'], key=lambda b: b['turns'])
              if b['type'] not in SKIP_BUILDINGS and b['type'].replace('BUILDING_', '') not in no][:4]
        if bs: out.append(f"build {c['id']} " + ' '.join(bs))
    return out


def promotion_orders(S):
    out = []
    for u in S['units']:
        opts = u.get('promoOptions') or []
        if not opts: continue
        pick = next((o for o in opts if o.startswith('PROMOTION_COMBAT')), opts[0])
        out.append(f"command {u['id']} PROMOTION {pick}")
    return out


def border_orders(overview):
    return [f"openborders {m.group(1)}" for m in re.finditer(r'P(\d+) \w+ would sign open borders', overview)]


def trade_orders(diplomacy, limit=60):
    out = []
    for blk in re.split(r'\n(?=== P\d+ )', diplomacy):
        m = re.match(r'== P(\d+) ', blk)
        if not m: continue
        head = blk.split('\n', 2)
        if any('war' in l.lower() and 'at war with' not in l.lower() and 'peace' not in l.lower() for l in head[1:2]): continue
        they = re.search(r'techs they have, we lack: (.*)', blk); we = re.search(r'techs we have, they lack: (.*)', blk)
        if not they or not we: continue
        want = [t.split('[')[0] for t in they.group(1).split(', ') if t.endswith('[OK]')]
        give = [t for t in we.group(1).split(', ') if t and '[' not in t]
        out += [f"trade {m.group(1)} give tech {g} get tech {w}" for w in want for g in give]
    return out[:limit]


def note_refused(replies, G):
    """Remember each build item the game refused, per city: '> build <city> ...' followed by '<ITEM> cannot be built'."""
    city = None
    for l in replies.split('\n'):
        m = re.match(r'> build (\d+) ', l)
        if m: city = m.group(1); continue
        if city and 'cannot be built' in l:
            for it in re.findall(r'(\w+) cannot be built', l): G.setdefault('refused', {}).setdefault(city, []).append(it)
        if l.startswith('> '): city = None


def move_orders(S, G):
    """The move again for each remembered destination whose unit is idle (no mission) and not there."""
    out = []
    units = {str(u['id']): u for u in S['units']}
    for uid, (x, y) in list(G['goals'].items()):
        u = units.get(uid)
        if u is None: continue
        if (u['x'], u['y']) != (x, y) and 'mission' not in u and u['canMove']: out.append(f"move {uid} {x} {y}")
    return out


def orders_for(R, S, play, G):
    import operations as OPS
    n = latest(play)
    ov = open(os.path.join(play, f'screens.{n}', 'overview.txt')).read() if os.path.exists(os.path.join(play, f'screens.{n}', 'overview.txt')) else ''
    dp = os.path.join(play, f'screens.{n}', 'diplomacy.txt')
    dip = open(dp).read() if os.path.exists(dp) else ''
    return OPS.orders(R, S, play) + queue_orders(R, S, G.get('refused')) + promotion_orders(S) + border_orders(ov) + trade_orders(dip) + move_orders(S, G)


# ------------------------------------------------------------------ when to stop
EVENT_STOP = re.compile(r'combat|declared war|WAR:|captured|razed|destroyed|killed|lost', re.I)


def view_events(text):
    """The EVENTS section of a view's text (builds before play-main21 wrote the state's events empty: the view clears them first)."""
    if 'EVENTS\n' not in text: return ''
    body = text.split('EVENTS\n', 1)[1]
    return '\n'.join(l for l in body.split('\n') if l.startswith('T') or l.startswith('  T'))


def stop_reasons(R, prev, S, play, G, defence=None, viewtext=''):
    """Why the player must look now (empty: carry on)."""
    out = []
    ev = S.get('events') or ''
    ev = ev if isinstance(ev, str) else '\n'.join(map(str, ev))
    ev = ev or view_events(viewtext)
    hits = [l for l in ev.split('\n') if EVENT_STOP.search(l)]
    if hits: out.append('events: ' + ' | '.join(hits[:4]))
    if prev is not None and len(prev['cities']) != len(S['cities']):
        out.append(f"cities {len(prev['cities'])} -> {len(S['cities'])}")
    me = S['me']
    if prev is not None and prev['me'].get('techs') is not None and me.get('techs') is not None:
        new = sorted(set(me['techs']) - set(prev['me']['techs']))
        if new: out.append('new tech: ' + ' '.join(P.short(t) for t in new))
    for c in S['cities']:
        if not c.get('queue'): out.append(f"{c['name'].replace('TXT_KEY_CITY_NAME_', '').title()}: nothing in production")
    rate = me.get('goldRate')
    if rate is not None and rate < 0 and me['gold'] / -rate < RUNWAY:
        out.append(f"gold {me['gold']} at {rate}/turn: {me['gold'] // -rate} turns left")
    units = {str(u['id']): u for u in S['units']}
    for uid, (x, y) in list(G['goals'].items()):
        u = units.get(uid)
        if u is None: out.append(f"unit {uid} with a destination is gone"); G['goals'].pop(uid)
        elif (u['x'], u['y']) == (x, y): out.append(f"unit {uid} reached ({x},{y})"); G['goals'].pop(uid)
    for u in S['units']:
        if (u.get('head', True) and not u.get('automated') and 'mission' not in u and u.get('activity', 'AWAKE') == 'AWAKE'
                and u.get('canMove') and 'transport' not in u and str(u['id']) not in G['goals']
                and R.rec(u['type']).get('DefaultUnitAI') != 'UNITAI_WORKER'):
            out.append(f"idle: {u['id']} {P.short(u['type'])} ({u['x']},{u['y']})")
    if defence is not None:
        for c, h, att, mine, pf, need in defence:
            if h == 1 and pf > THRESHOLD:
                out.append(f"{c['name'].replace('TXT_KEY_CITY_NAME_', '').title()} falls next turn with {pf:.0%} to {len(att)} attacker(s)"
                           + (f": needs {need[1]} {P.short(need[0])}" if need and need[1] else ''))
    return out


def defence_of(R, S, play):
    import army
    return [d for d in army.Army(R, S, play).defence(THRESHOLD, horizon=(1,))]


# ------------------------------------------------------------------ the loop
def play_turn(play, orders):
    env = dict(os.environ, PLAYDIR=play)
    r = subprocess.run(['bash', os.path.join(H, 'play.sh')] + orders + ['end'], capture_output=True, text=True, env=env, timeout=3600)
    return r.stdout


def main():
    play = sys.argv[1]
    rec = os.environ.get('PLAYRECORDS', '/root/play/records.json')
    R = P.Rules(rec)
    G = load_goals(play)
    if sys.argv[2] == 'goto':
        G['goals'][sys.argv[3]] = [int(sys.argv[4]), int(sys.argv[5])]
        save_goals(play, G); print(f"unit {sys.argv[3]}: destination ({sys.argv[4]},{sys.argv[5]}) remembered"); return
    turns, extra = int(sys.argv[2]), sys.argv[3:]
    for i in range(turns):
        n = latest(play)
        S = P.load_state(play, n)
        if not os.path.exists(os.path.join(play, f'screens.{n}', 'overview.txt')):
            subprocess.run(['python3', os.path.join(H, 'play_screens.py'), rec, play, str(n)], capture_output=True)
        orders = orders_for(R, S, play, G) + (extra if i == 0 else [])
        out = play_turn(play, orders)
        note_refused(out, G)
        refused = [l for l in out.split('\n') if re.search(r'cannot|refus|not possible|no path|unknown', l, re.I) and 'cannot give item' not in l]
        m = latest(play)
        if 'HARNESS EXITED' in out or m == n:
            print(f"STOP: the harness did not answer (view {n})"); print(out[-800:]); break
        S2 = P.load_state(play, m)
        vt = open(os.path.join(play, f'view.{m}.txt'), encoding='latin-1').read() if os.path.exists(os.path.join(play, f'view.{m}.txt')) else ''
        why = stop_reasons(R, S, S2, play, G, defence_of(R, S2, play), vt)
        save_goals(play, G)
        me = S2['me']
        print(f"turn {S2['game']['turn']}: gold {me['gold']} ({me.get('goldRate'):+d}), research {me.get('researchRate')}"
              + (f"; {len(refused)} order(s) refused" if refused else '') + (f"; STOP: {'; '.join(why)}" if why else ''))
        if why: break


if __name__ == '__main__':
    main()
