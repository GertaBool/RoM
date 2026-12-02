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
  lowest odds, combat.py), and the expected number of such attacks to beat every defender seen, each fight counted
  alone against a full-health defender (sum of 1/p): a figure for a first count, not a simulation of damage carried
  between fights or of collateral damage. A city not visible now shows its last known defence, without defenders.
STACKS: our groups of units (one line per group): plot, units, the slowest unit's moves left/max, cargo of ships and
  what they carry.
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import combat as C
import army as A


def nm(c):
    return c['name'].replace('TXT_KEY_CITY_NAME_', '').title()


class War:
    def __init__(self, R, S, play=None):
        self.R, self.S, self.play = R, S, play
        self.C = C.Rules(R)
        self.A = A.Army(R, S, play)
        self.seat = S['game']['seat']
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
            ds = [u for u in fu.get(xy, []) if u['owner'] == c['owner'] and R.rec(u['type']).get('iCombat')]
            seen = 'size' in c
            head = f"  P{c['owner']} {nm(c)} {xy}, {dist} plots from our nearest city" + (" [AT WAR]" if c['owner'] in war else '') + \
                   (f": size {c['size']}, defence {c.get('defense')}% ({c.get('defenseNoBuildings')}% without buildings)" if seen else ': not visible now')
            L.append(head)
            if seen:
                L.append('    defenders seen: ' + (', '.join(self.A.label(u) + (f" fort{u.get('fortifyTurns')}" if u.get('fortifyTurns') else '') for u in ds) or 'none'))
            rr = sorted(reach.get(xy, []), key=lambda x: x[0])
            if rr:
                L.append('    reach: ' + '; '.join(f"{P.short(u['type'])}{'+' + str(u['groupSize'] - 1) if u.get('groupSize', 1) > 1 else ''} {u['id']} {t}t to {pxy}" for t, u, pxy, left in rr[:6]))
            if not ds: continue
            pl = C.plot_of(S, R, xy[0], xy[1], c['owner'])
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
            for name, ps in rows[:8]:
                best = min(ps)
                need = sum(1000 / max(1, p) for p in ps)
                L.append(f"    {best:4d} vs its best defender; ~{need:.1f} attacks for the {len(ds)} seen: {name}")
        L.append('\nSTACKS (our groups with a fighting unit or a ship)')
        for gid, us in self.stacks().items():
            if not any(R.rec(u['type']).get('iCombat') or u.get('cargoSpace') for u in us): continue
            slow = min(us, key=lambda u: u['moves'])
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
