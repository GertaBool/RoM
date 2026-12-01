#!/usr/bin/env python3
"""Write a game's guide: the play package's guide (GUIDE.md next to this file) after a section on this game's setup, read
from the game's first state, its scenario and the mod's records.

usage: guide.py <game root> <records.json>
Writes <game root>/GUIDE.md. The setup section holds only what the seat's player can know at the start: the game's
options and victories, speed and difficulty, the map's size, the number of players, the seat's civilization, leader,
traits (with their effects as the records give them), free techs, its own units and buildings, and the start.
"""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P


def main():
    root, rec = sys.argv[1], sys.argv[2]
    R = P.Rules(rec)
    S = json.load(open(os.path.join(root, 'play', 'state.0.json'), encoding='latin-1'))
    G = json.load(open(os.path.join(root, 'game.json')))
    g, me = S['game'], S['me']
    scn = open(G['scenario'], encoding='latin-1').read().splitlines()
    nplayers = sum(1 for l in scn if l.startswith('PLAYER '))
    mp = next((l.split() for l in scn if l.startswith('MAP ')), None)
    short = P.short
    L = [f"# Game guide: {os.path.basename(root)}", '',
         "This file has two parts: the setup of this game (what the seat's player knows at the start), then the play package's",
         "guide, the same for every game. Read both before the first order.", '',
         '## This game', '',
         f"- Scenario: `{G['scenario']}` (checked against the mod by check_scenario.py before the start)",
         f"- Seat: player {g['seat']}, {short(me['civ'])}, led by {short(me['leader'])}",
         f"- Speed {short(g['speed'])}, difficulty {short(G['handicap'])}, game seed {G['seed']}",
         f"- Map: {mp[1]} x {mp[2]} plots" + (f", {short(mp[5])}, {short(mp[6])}, {short(mp[7])}" if mp and len(mp) > 7 else '') +
         f"; wraps east-west: {S['map']['wrapX']}, north-south: {S['map']['wrapY']}" if mp and 'map' in S else f"- Map: {mp}",
         f"- Players: {nplayers} (the seat meets them in play; the diplomacy screen lists those met)",
         f"- Options: {', '.join(short(o) for o in g['options']) or 'none'}",
         f"- Victories: {', '.join(short(v) for v in g['victories'])}", '',
         '### Traits (effects as the records give them)', '']
    for t in me['traits']:
        L.append(f"- {short(t)}: {R.effects(t, rev=False) or 'no effect in the records'}")
    civ = R.rec(me['civ'])
    L += ['', '### Our civilization', '',
          f"- Free techs: {', '.join(short(x['TechType']) for x in (civ.get('FreeTechs') or []) if isinstance(x, dict))}",
          f"- Own units: {', '.join(short(x['UnitType']) + ' (for ' + short(x['UnitClassType']) + ')' for x in (civ.get('Units') or []) if isinstance(x, dict) and x.get('UnitType') not in (None, 'NONE')) or 'none'}",
          f"- Own buildings: {', '.join(short(x['BuildingType']) + ' (for ' + short(x['BuildingClassType']) + ')' for x in (civ.get('Buildings') or []) if isinstance(x, dict) and x.get('BuildingType') not in (None, 'NONE')) or 'none'}",
          f"- Disabled techs: {', '.join(short(x['TechType']) for x in (civ.get('DisableTechs') or []) if isinstance(x, dict)) or 'none'}",
          '', '### Start', '']
    for u in S['units']:
        L.append(f"- {short(u['type'])} at ({u['x']},{u['y']}), id {u['id']}")
    L.append(f"- Plots revealed at the start: {len(S['map']['plots']) if 'map' in S else 'unknown'}")
    L.append(f"- Starting civics: {', '.join(short(v) for v in me['civics'].values())}")
    L.append(f"- Known techs: {', '.join(short(t) for t in me['techs'])}")
    L += ['', '---', '']
    L.append(open(os.path.join(H, 'GUIDE.md')).read())
    open(os.path.join(root, 'GUIDE.md'), 'w').write('\n'.join(L) + '\n')
    print(f"guide written: {os.path.join(root, 'GUIDE.md')}")


if __name__ == '__main__':
    main()
