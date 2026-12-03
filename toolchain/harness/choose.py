#!/usr/bin/env python3
"""The unit table: every land fighting unit we can train now or within the horizon, judged on its own records, no enemy
needed: each against each, as the game resolves the fight.

usage: choose.py <records.json> <play dir> <n> [horizon turns, default 40]

UNITS: per type its record: hammers (the game's production needed in our cheapest city; for a type not trainable yet the
  record cost scaled as the trainable ones), strength, moves, first strikes (fixed + chance), withdrawal %, combat class,
  the promotions it is born with (army.free_promotions: the unit's and our traits'; free experience not counted), its
  bonuses from the records (city/hills defence and attack, against combat classes, terrain and features), what it lacks.
DUELS, three plots, both sides fresh units of the pool as we would train them (our traits):
  CITY   the defender in our capital's plot as it is (terrain, hills, river, the city's defence now), fortified 5 turns
  OPEN   the defender on flat grassland with no feature, not fortified (a stack in the field)
  HILL   the defender on forest hills, fortified 5 turns (a defended plot in the field)
  Per pair: the attacker's chance to win, per mille (forecast.fight: rounds, first strikes and withdrawal as the game), and
  the exchange: the attacker's expected hammers lost per hammer of defender killed, cost(att) x P(att dies) /
  (cost(def) x P(def dies)); below 1 the attacker trades hammers in its favour. A withdrawal kills nobody and loses nobody.
PER UNIT, from the duels: as attacker, the exchange against each defender (the worst one named); as defender, the exchange it
  forces on each attacker (the worst one, the lowest, named). One fight each: a damaged survivor fighting again is not
  counted, nor collateral damage, nor the stack's best defender being the one met (war.py's forecast does those).
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import combat as C
import army as A
import forecast as FC


def ex(v):
    return '>99' if v > 99 else f"{v:.2f}"

PLOTS = {
    'OPEN': dict(terrain='TERRAIN_GRASS', feature=None, hills=False, improvement=None, improvement_friendly=True, is_city=False,
                 water=False, river_crossing=False, amphibious=False),
    'HILL': dict(terrain='TERRAIN_GRASS', feature='FEATURE_FOREST', hills=True, improvement=None, improvement_friendly=True,
                 is_city=False, water=False, river_crossing=False, amphibious=False),
}
FORT = {'CITY': 5, 'OPEN': 0, 'HILL': 5}


def outcome(CR, a, d, plot):
    win = loss = 0.0
    for p, o, ahp, dhp in FC.fight(CR, a, d, plot):
        if o == 'win': win += p
        elif o == 'loss': loss += p
    return win, loss


class Choose:
    def __init__(self, R, S, play=None, horizon=40):
        self.R, self.S = R, S
        self.A = A.Army(R, S, play, horizon)
        self.CR = C.Rules(R)
        self.seat = S['game']['seat']
        cap = next((c for c in S['cities'] if c.get('capital')), S['cities'][0] if S['cities'] else None)
        self.plots = dict(PLOTS)
        if cap: self.plots = dict(CITY=C.plot_of(S, R, cap['x'], cap['y'], self.seat), **PLOTS)
        self.cap = cap
        self.pool = [c for c in self.A.candidates() if c[0].startswith('UNIT_') and R.rec(c[0]).get('Domain') == 'DOMAIN_LAND'
                     and R.rec(c[0]).get('iCombat')]

    def unit(self, t, fort=0):
        return dict(self.A.fresh(t), fortifyTurns=fort)

    def duels(self):
        """{plot: {(att, def): (win, loss, exchange)}}"""
        out = {}
        cost = {c[0]: c[1] for c in self.pool}
        for name, pl in self.plots.items():
            D = out[name] = {}
            for ca in self.pool:
                if self.R.rec(ca[0]).get('bOnlyDefensive'): continue
                for cd in self.pool:
                    w, l = outcome(self.CR, self.unit(ca[0]), self.unit(cd[0], FORT[name]), pl)
                    ex = (cost[ca[0]] * l) / (cost[cd[0]] * w) if w > 0 else float('inf')
                    D[(ca[0], cd[0])] = (w, l, ex)
        return out

    def text(self):
        R, S = self.R, self.S
        L = [f"CHOOSE, turn {S['game']['turn']}: our land fighting units trainable now or within {self.A.horizon} turns, judged on their records (definitions in choose.py)."]
        L.append('\nUNITS')
        for t, cost, turns, city, lacks in self.pool:
            r = R.rec(t); a = self.CR.attrs(self.unit(t))
            bon = []
            for k, lab in (('cityDef', 'city def'), ('cityAtt', 'city att'), ('hillsDef', 'hills def'), ('hillsAtt', 'hills att')):
                if a[k]: bon.append(f"{lab} {a[k]:+d}%")
            if a['extra']: bon.append(f"str {a['extra']:+d}%")
            bon += [f"vs {P.short(k)} {v:+d}%" for k, v in a['ucMod'].items() if v]
            bon += [f"att vs {P.short(k)} {v:+d}%" for k, v in a['clsAtt'].items() if v]
            bon += [f"def vs {P.short(k)} {v:+d}%" for k, v in a['clsDef'].items() if v]
            bon += [f"def in {P.short(k)} {v:+d}%" for k, v in list(a['featDef'].items()) + list(a['terrDef'].items()) if v]
            bon += [f"att in {P.short(k)} {v:+d}%" for k, v in list(a['featAtt'].items()) + list(a['terrAtt'].items()) if v]
            L.append(f"  {P.short(t):14s} {cost:4d}h{'' if turns is None else f' {turns}t':>5s}  str {a['base']} mv {r.get('iMoves')} fs {a['fs']}+{a['cfs']}"
                     f" wd {r.get('iWithdrawalProb') or 0}% {P.short(r.get('Combat') or '-')}"
                     + (f"; born with {' '.join(P.short(p) for p in self.unit(t)['promotions'])}" if self.unit(t)['promotions'] else '')
                     + (f"; {', '.join(bon)}" if bon else '') + (f"; {'only defends; ' if a['onlyDef'] else ''}" if a['onlyDef'] else '')
                     + (f"; LACKS {lacks[:70]}" if lacks else ''))
        D = self.duels()
        names = [c[0] for c in self.pool]
        att = [t for t in names if not R.rec(t).get('bOnlyDefensive')]
        cap = self.cap['name'].replace('TXT_KEY_CITY_NAME_', '').title() if self.cap else '-'
        for pn, d in D.items():
            where = {'CITY': f"defender in {cap} as it is, fortified 5", 'OPEN': 'defender on flat grassland, not fortified',
                     'HILL': 'defender on forest hills, fortified 5'}[pn]
            L.append(f"\nDUELS {pn} ({where}): attacker's win per mille / exchange (attacker hammers lost per defender hammer killed)")
            L.append('  ' + 'att \\ def'.ljust(14) + ''.join(f"{P.short(t)[:11]:>13s}" for t in names))
            for a in att:
                L.append('  ' + P.short(a)[:14].ljust(14) + ''.join(f"{round(d[(a, t)][0] * 1000):5d} {ex(d[(a, t)][2]):>6s} ".rjust(13) for t in names))
        L.append('\nPER UNIT (exchange: attacker hammers lost per defender hammer killed; the worst case named)')
        for t in names:
            parts = []
            for pn, d in D.items():
                if t in att:
                    w = max(((d[(t, x)][2], x) for x in names), key=lambda e: e[0])
                    parts.append(f"attacking {pn}: worst {ex(w[0])} vs {P.short(w[1])}")
                f = min(((d[(x, t)][2], x) for x in att), key=lambda e: e[0]) if att else None
                if f: parts.append(f"defending {pn}: worst {ex(f[0])} by {P.short(f[1])}")
            L.append(f"  {P.short(t)}: " + '; '.join(parts))
        return '\n'.join(L)


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    h = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    print(Choose(P.Rules(rec), P.load_state(d, n), d, h).text())


if __name__ == '__main__':
    main()
