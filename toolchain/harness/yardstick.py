#!/usr/bin/env python3
"""Our figures beside the human's and the median AI's in the logged human games, at the same turn.

usage: yardstick.py <records.json> <play dir> <n>

Sources (read at the time of use, never copied): the trajectory tables of the logged games, figures of the repository's
figure system: research/ai-warfare/study/win.fig.json (game3_trajectory, game4_trajectory) and
research/ai-warfare/games/game5/game.fig.json (trajectory). Each row: turn, cities, commerce, research and power of the
human and of the median AI, every 50th turn (M lines, end of each player's turn). Those games were played on other maps
(game 3 on an 84x46 map at Noble, games 4 and 5 on PAE Europe V Large at Monarch and Noble), all Marathon; they are yardsticks of a strong human game's pace, not targets.
Ours, as the M lines define them (CvGameCoreUtils.cpp, warLogEconomy): cities, total commerce (CvPlayer::
calculateTotalCommerce: gold, research, culture and espionage after modifiers), research rate (calculateResearchRate),
power (getPower). A state without totalCommerce gives no commerce comparison.
Between two of a table's turns the value is interpolated linearly; past its last turn none is given.
"""
import json, os, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..'))
SOURCES = [('game3', 'research/ai-warfare/study/win.fig.json', 'game3_trajectory'),
           ('game4', 'research/ai-warfare/study/win.fig.json', 'game4_trajectory'),
           ('game5', 'research/ai-warfare/games/game5/game.fig.json', 'trajectory')]
COLS = ('cities', 'commerce', 'research', 'power')


def tables():
    out = []
    for name, path, key in SOURCES:
        p = os.path.join(REPO, path)
        if not os.path.exists(p): continue
        f = json.load(open(p))['figures'].get(key)
        if not f: continue
        head = f['head']
        out.append((name, path, key, [dict(zip(head, r)) for r in f['rows']]))
    return out


def at(rows, turn, col):
    """The table's value of col at turn, interpolated between its turns; None outside them."""
    for a, b in zip(rows, rows[1:]):
        if a['turn'] <= turn <= b['turn']:
            if b['turn'] == a['turn']: return a[col]
            return a[col] + (b[col] - a[col]) * (turn - a['turn']) / (b['turn'] - a['turn'])
    return None


def ours(S):
    return dict(cities=len(S['cities']), commerce=S['me'].get('totalCommerce'), research=S['me']['researchRate'], power=S['me']['power'])


def text(S):
    T = S['game']['turn']
    o = ours(S)
    L = [f"YARDSTICK, turn {T}: ours beside the human (H) and the median AI (AI) of the logged human games at the same turn "
         "(their trajectory tables; other maps, Marathon, game 4 at Monarch; linear between their 50-turn rows)"]
    L.append(f"  ours: cities {o['cities']}, commerce {o['commerce']}, research {o['research']}, power {o['power']}")
    for name, path, key, rows in tables():
        vals = []
        for col in COLS:
            if o[col] is None: continue
            h, a = at(rows, T, 'human_' + col), at(rows, T, 'ai_' + col)
            if h is None: vals = None; break
            vals.append(f"{col} H {h:.0f} / AI {a:.0f}")
        L.append(f"  {name}: " + ('; '.join(vals) if vals else f"no row at turn {T} (its last is {rows[-1]['turn']})"))
    return '\n'.join(L)


if __name__ == '__main__':
    sys.path.insert(0, H)
    import play_screens as P
    print(text(P.load_state(sys.argv[2], int(sys.argv[3]))))
