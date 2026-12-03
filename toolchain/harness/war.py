#!/usr/bin/env python3
"""The war screen: each foreign city we know as a target, our stacks and ships, with the game's own numbers.

usage: war.py <records.json> <play dir> <n>

TARGETS, per foreign city revealed (nearest to our cities first):
  owner, size, defence % (and without buildings) when seen, the defenders seen on its plot (type, promotions, health,
  fortify turns); whether we are at war with its owner;
  reach: our military groups and ships with the game's path turns to the nearest plot next to it (the state's cityPaths:
  CvSelectionGroup::generatePath as if at war, MOVE_DECLARE_WAR); land plots for land groups, water plots for ships;
  attack: for every unit type we have or can train within 40 turns (army.py's candidates; our own units with their
  promotions and health), the chance to beat the defender the city would put up against it (the one giving us the
  lowest odds, combat.py);
  FORECAST (forecast.py): the chance to take the city with our fighters whose groups reach the plot next to it within
  10 turns, each attacking once, with expected losses and defenders killed; and for the two strongest unit types we can
  train now, the fewest fresh units giving a capture chance of 90% (with their hammers). Defenders are the units that
  can defend the city (combat.can_defend: ships in a land city do not). A city not visible now shows the defenders and defence remembered from the
  last turn its plot was visible (memory.py), with that turn and its age, marked STALE after 3 turns: the odds rest
  on them as they were then.
STACKS: our groups of units (one line per group): plot, units, the slowest unit's moves left/max, cargo of ships and
  what they carry.
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import combat as C
import army as A


STALE = 3      # turns after which remembered defenders are marked stale: a city can train or move in units meanwhile


def nm(c):
    return c['name'].replace('TXT_KEY_CITY_NAME_', '').title()


class War:
    def __init__(self, R, S, play=None):
        self.R, self.S, self.play = R, S, play
        self.C = C.Rules(R)
        self.A = A.Army(R, S, play)
        self.seat = S['game']['seat']
        import memory as MEM
        self.mem = MEM.load(play) if play else {'cities': {}}
        self.age = {}
        self.sc = P.Screens(R, S, None); self.sc.dir = play

    def stacks(self):
        g = {}
        for u in self.S['units']:
            g.setdefault(u.get('group', u['id']), []).append(u)
        return g

    def text(self):
        S, R = self.S, self.R
        L = [f"WAR, turn {S['game']['turn']}: targets and our forces (definitions in war.py; odds per mille from combat.py, the game's formula)."]
        war = {p['id'] for p in S['players'] if p.get('atWar')}
        ours = [(c['x'], c['y']) for c in S['cities']]
        fu = {}
        for u in S.get('foreignUnits', []): fu.setdefault((u['x'], u['y']), []).append(u)
        cand = [c for c in self.A.candidates() if R.rec(c[0]).get('Domain') == 'DOMAIN_LAND' and R.rec(c[0]).get('iCombat') and not R.rec(c[0]).get('bOnlyDefensive')]
        # candidates trainable now, best single-fight strength first (the forecast's 90% count is asked for the first two)
        cand.sort(key=lambda c: (c[4] is not None, -(self.C.attrs(self.A.fresh(c[0]))['base'])))
        mine = {}
        for u in S['units']:
            r = R.rec(u['type'])
            if r.get('Domain') == 'DOMAIN_LAND' and r.get('iCombat') and not r.get('bOnlyDefensive'):
                k = (u['type'], tuple(sorted(u.get('promotions', []))), u.get('damage', 0))
                mine.setdefault(k, []).append(u)
        reach = {}
        for u in S['units']:
            for cx, cy, px, py, t, left in u.get('cityPaths') or []:
                reach.setdefault((cx, cy), []).append((t, u, (px, py), left))
        L.append('\nTARGETS (nearest first)')
        fcs = sorted(S['foreignCities'], key=lambda c: min((self.sc.dist((c['x'], c['y']), o) for o in ours), default=0))
        for c in fcs[:12]:
            xy = (c['x'], c['y'])
            dist = min((self.sc.dist(xy, o) for o in ours), default=0)
            seen = 'size' in c
            T = S['game']['turn']
            mem = self.mem.get('cities', {}).get(f"{xy[0]},{xy[1]}", {})
            if seen:
                ds = [u for u in fu.get(xy, []) if u['owner'] == c['owner'] and C.can_defend(R, u, False)]   # a city is a land plot
                age, info = 0, c
            else:
                # not visible now: the defenders and defence remembered (memory.py), with their age
                ds = [u for u in mem.get('defenders', []) if C.can_defend(R, u, False)] if mem.get('owner') == c['owner'] else []
                age = T - mem['defendersSeen'] if mem.get('defendersSeen') is not None else None
                info = mem
            self.age[xy] = age
            head = f"  P{c['owner']} {nm(c)} {xy}, {dist} plots from our nearest city" + (" [AT WAR]" if c['owner'] in war else '')
            if seen: head += f": size {c['size']}, defence {c.get('defense')}% ({c.get('defenseNoBuildings')}% without buildings), seen now"
            elif age is not None: head += f": NOT VISIBLE; last seen turn {mem['defendersSeen']} ({age} turns ago): size {mem.get('size')}, defence {mem.get('defense')}%" + (' STALE' if age > STALE else '')
            else: head += ': never seen with its defenders'
            L.append(head)
            if age is not None:
                L.append(f"    defenders {'seen' if seen else 'remembered'}: " + (', '.join(self.A.label(u) + (f" fort{u.get('fortifyTurns')}" if u.get('fortifyTurns') else '') for u in ds) or 'none'))
            rr = sorted(reach.get(xy, []), key=lambda x: x[0])
            if rr:
                L.append('    reach: ' + '; '.join(f"{P.short(u['type'])}{'+' + str(u['groupSize'] - 1) if u.get('groupSize', 1) > 1 else ''} {u['id']} {t}t to {pxy}" for t, u, pxy, left in rr[:6]))
            if not ds: continue
            pl = C.plot_of(S, R, xy[0], xy[1], c['owner'])
            if not seen and pl is not None:              # the remembered defence, not the map's (the map has none for a city out of sight)
                pl['city_defense'], pl['city_defense_nb'] = info.get('defense') or 0, info.get('defenseNoBuildings') or 0
            rows = []
            for k, us in mine.items():
                a = dict(us[0], owner=self.seat)
                ps = [self.C.odds(a, d, pl) for d in ds]
                rows.append((f"our {P.short(k[0])}" + (f"[{','.join(P.short(x) for x in k[1])}]" if k[1] else '') + (f" hp{100 - k[2]}" if k[2] else '') + f" x{len(us)}", ps))
            for cd in cand:
                a = self.A.fresh(cd[0])
                ps = [self.C.odds(a, d, pl) for d in ds]
                rows.append((f"new {P.short(cd[0])} (cost {cd[1]}" + (f", {cd[2]}t" if cd[2] is not None else '') + (', LACKS ' + cd[4][:60] if cd[4] else '') + ')', ps))
            rows.sort(key=lambda r: -min(r[1]))
            for name, ps in rows[:6]:
                L.append(f"    {min(ps):4d} vs its best defender: {name}")
            # the assault forecast (forecast.py): our fighters within 10 turns of the plot next to it, each attacking once
            if len(L) < 4000:
                import forecast as FC
                near = {u['group'] for t, u, pxy, left in rr if t <= 10}
                mine10 = [dict(u, owner=self.seat) for u in S['units'] if u.get('group') in near and R.rec(u['type']).get('iCombat')
                          and R.rec(u['type']).get('Domain') == 'DOMAIN_LAND' and not R.rec(u['type']).get('bOnlyDefensive')]
                if mine10:
                    f = FC.assault(self.C, mine10, ds, pl, keep=64)
                    L.append(f"    FORECAST with our {len(mine10)} fighters within 10 turns: capture {f['capture']:.0%}, expected losses {f['attackers_lost']:.1f}, "
                             f"defenders killed {f['defenders_killed']:.1f} of {len(ds)}")
                for cd in [c for c in cand if c[4] is None][:2]:
                    lo, hi, best = 1, 30, None
                    f30 = FC.assault(self.C, [self.A.fresh(cd[0]) for _ in range(30)], ds, pl, keep=64)
                    if f30['capture'] < 0.9: lo = hi + 1             # not even 30 do it: no search
                    while lo <= hi:
                        mid = (lo + hi) // 2
                        f = FC.assault(self.C, [self.A.fresh(cd[0]) for _ in range(mid)], ds, pl, keep=64)
                        if f['capture'] >= 0.9: best, hi = (mid, f), mid - 1
                        else: lo = mid + 1
                    L.append(f"    to reach 90%: " + (f"{best[0]} new {P.short(cd[0])} ({best[0] * cd[1]} hammers; expected losses {best[1]['attackers_lost']:.1f})" if best
                                                      else f"more than 30 new {P.short(cd[0])}"))
        L.append('\nSTACKS (our groups with a fighting unit or a ship; escort: the best of its units as the stack defender, lowest chance to hold on open'
                 ' ground against the attackers seen; siege: its best chance against the best defender of a city seen; collateral: hit points per'
                 ' round of its attacks; army.py roles())')
        for gid, us in self.stacks().items():
            if not any(R.rec(u['type']).get('iCombat') or u.get('cargoSpace') for u in us): continue
            slow = min(us, key=lambda u: u['moves'])
            rl = self.A.roles([dict(u, owner=self.seat) for u in us if R.rec(u['type']).get('iCombat')])
            esc = max((x[2] for x in rl if x[2] is not None), default=None)
            sg = max((x[3] for x in rl if x[3] is not None), default=None)
            col = sum(x[5] for x in rl)
            L.append(f"  group {gid}: {len(us)} unit(s), escort {esc if esc is not None else '-'}%, siege {sg if sg is not None else '-'}%, collateral {col}hp")
            cargo = [u for u in S['units'] if u.get('transport') in {x['id'] for x in us}]
            L.append(f"  group {gid} at ({us[0]['x']},{us[0]['y']}): " + ', '.join(f"{P.short(u['type'])} {u['id']}" + (f" hp{u['hp']}" if u['hp'] < 100 else '') for u in us) +
                     f"; slowest moves {slow['moves']}/{slow['maxMoves']}" + (f"; carries {', '.join(P.short(u['type']) for u in cargo)}" if cargo else '') +
                     (f"; cargo {us[0].get('cargo')}/{us[0].get('cargoSpace')}" if us[0].get('cargoSpace') else '') + (f"; {us[0].get('mission', '')}" if us[0].get('mission') else ''))
        return '\n'.join(L)


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    print(War(P.Rules(rec), P.load_state(d, n), d).text())


if __name__ == '__main__':
    main()
