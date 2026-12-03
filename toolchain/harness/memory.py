#!/usr/bin/env python3
"""The seat's memory of the map: for every plot it has revealed, the turn it was first revealed and last seen, and what it held
when last seen; for every foreign city and unit seen, where and when. The game keeps what a team has revealed but not when;
this file adds the when, so every later reading can say how old its facts are.

usage: memory.py <play dir> <n>      update <game root>/memory.json from state.<n>.json (play.sh runs it at every view)
       memory.py <play dir> show     a summary: plots revealed, plots seen this turn, ages

memory.json:
  turn                    the turn of the last update
  plots   "x,y": {revealed, seen, owner, improvement, route, city, area}   seen = the last turn the plot was visible
                                                                           (null if never visible since the memory began)
  cities  "x,y": {owner, name, size, defense, defenseNoBuildings, seen, defenders: [unit, ...], defendersSeen}
                                                                           foreign cities as last seen: size and
                                                                           defence when the plot was visible, and the
                                                                           units on it then (each as the state gives a
                                                                           foreign unit: owner, type, promotions,
                                                                           damage, fortifyTurns, str), with that turn
  units   "x,y": {seen, units: [[owner, type, strength], ...]}             foreign units on the plot when last seen
A plot's other fields are as the state's map gives them (the revealed improvement, route and owner).
"""
import json, os, re, sys

F = ('x', 'y', 'terrain', 'kind', 'feature', 'river', 'bonus', 'improvement', 'route', 'owner', 'food', 'hammers', 'commerce',
     'coastal', 'fresh', 'canFound', 'city', 'visible', 'area', 'builds', 'riverCross')   # the state's map rows, in order


def path(play):
    return os.path.join(os.path.dirname(os.path.abspath(play)), 'memory.json')


def load(play):
    p = path(play)
    return json.load(open(p)) if os.path.exists(p) else {'turn': None, 'plots': {}, 'cities': {}, 'units': {}}


def update(play, n):
    S = json.load(open(os.path.join(play, f'state.{n}.json'), encoding='latin-1'))
    if 'map' not in S: return None
    M = load(play)
    T = S['game']['turn']
    for raw in S['map']['plots']:
        p = dict(zip(F, raw))            # by position: rows of older states end earlier (no riverCross)
        k = f"{p['x']},{p['y']}"
        m = M['plots'].setdefault(k, {'revealed': T, 'seen': None})
        if p['visible'] or 'owner' not in m:
            m.update(owner=p['owner'], improvement=p['improvement'], route=p['route'], city=p['city'], area=p.get('area'))
        if p['visible']: m['seen'] = T
    for c in S['foreignCities']:
        k = f"{c['x']},{c['y']}"
        e = M['cities'].setdefault(k, {})
        e.update(owner=c['owner'], name=c['name'])
        if 'size' in c:
            e.update(size=c['size'], seen=T, defense=c.get('defense'), defenseNoBuildings=c.get('defenseNoBuildings'))
            # the plot is visible: what stands on it now replaces what was remembered
            e['defenders'] = [dict(u) for u in S['foreignUnits'] if (u['x'], u['y']) == (c['x'], c['y']) and u['owner'] == c['owner']]
            e['defendersSeen'] = T
    vis = {k for k, m in M['plots'].items() if m.get('seen') == T}
    for k in [k for k in M['units'] if k in vis]: del M['units'][k]     # seen again: replaced by what is there now
    for u in S['foreignUnits']:
        k = f"{u['x']},{u['y']}"
        e = M['units'].setdefault(k, {'seen': T, 'units': []})
        e['seen'] = T
        e['units'].append([u['owner'], u['type'], u['str']])
    M['turn'] = T
    tmp = path(play) + '.tmp'
    json.dump(M, open(tmp, 'w'))
    os.replace(tmp, path(play))
    return M


def age(M, x, y, turn=None):
    """Turns since the plot was last seen; None if never seen or not revealed."""
    m = M['plots'].get(f'{x},{y}')
    if not m or m.get('seen') is None: return None
    return (turn if turn is not None else M['turn']) - m['seen']


def show(play):
    M = load(play)
    T = M['turn']
    ages = [T - m['seen'] for m in M['plots'].values() if m.get('seen') is not None]
    never = sum(1 for m in M['plots'].values() if m.get('seen') is None)
    buckets = [(0, 0), (1, 10), (11, 50), (51, 10 ** 9)]
    print(f"memory at turn {T}: {len(M['plots'])} plots revealed, {sum(1 for a in ages if a == 0)} visible now; never seen since the memory began {never}")
    for lo, hi in buckets[1:]:
        print(f"  last seen {lo}-{hi if hi < 10 ** 9 else '...'} turns ago: {sum(1 for a in ages if lo <= a <= hi)}")
    print(f"  foreign cities remembered {len(M['cities'])}, plots with foreign units remembered {len(M['units'])}")


if __name__ == '__main__':
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    if sys.argv[2] == 'show': show(sys.argv[1])
    else: update(sys.argv[1], int(sys.argv[2]))
