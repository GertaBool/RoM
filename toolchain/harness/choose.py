#!/usr/bin/env python3
"""The unit table: every land fighting unit we can train now or within the horizon, judged on its own records, no enemy
needed: each against each, as the game resolves the fight.

usage: choose.py <records.json> <play dir> <n> [horizon turns, default 40] [budget hammers]

UNITS: per type its record: hammers (the game's production needed in our cheapest city; for a type not trainable yet the
  record cost scaled as the trainable ones), strength, moves, first strikes (fixed + chance), withdrawal %, combat class,
  the promotions it is born with (army.free_promotions: the unit's and our traits'; the city's free promotions, the
  state's cityFreePromotions), the promotions its free experience buys (the state's promotionsFromXp: the game's
  CvCity::getProductionExperience and the mod's experience levels), its
  bonuses from the records (city/hills defence and attack, against combat classes, terrain and features), what it lacks.
PROMOTIONS bought with the free experience, chosen per role as a player would, among those the game allows
  (CvUnit::canAcquirePromotion, isPromotionValid: combat type, prerequisite promotions, tech, state religion, no leader
  promotions, the limits on defensive-only units and on withdrawal): as defender on each plot, the one giving the best
  worst case against the attackers with their born promotions; as attacker on each plot, the one giving the best worst
  exchange against the defenders with theirs; one level at a time when the experience buys several.
DUELS, three plots, both sides new units of the pool as we would train them (our traits, our free experience):
  CITY   the defender in our capital's plot as it is (terrain, hills, river, the city's defence now), fortified 5 turns
  OPEN   the defender on flat grassland with no feature, not fortified (a stack in the field)
  HILL   the defender on forest hills, fortified 5 turns (a defended plot in the field)
  Per pair: the attacker's chance to win, per mille (forecast.fight: rounds, first strikes and withdrawal as the game), and
  the exchange: the attacker's expected hammers lost per hammer of defender killed, cost(att) x P(att dies) /
  (cost(def) x P(def dies)); below 1 the attacker trades hammers in its favour. A withdrawal kills nobody and loses nobody.
BUDGET (the battle, not one fight): a city like our capital held by defenders of one type bought with the same hammers
  (the budget: the dearest pool unit's cost x 2 unless given; as many whole units as it buys, promoted as defenders), and for
  each attacker type the fewest units (promoted as attackers) giving a 90% chance to take it and their hammers
  (forecast.assault: each attacker once, the game's choice of defender, damaged survivors fighting on, collateral damage),
  searched up to 40 units.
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
from combat import lst


def ex(v):
    return '>99' if v > 99 else f"{v:.2f}"

PLOTS = {
    'OPEN': dict(terrain='TERRAIN_GRASS', feature=None, hills=False, improvement=None, improvement_friendly=True, is_city=False,
                 water=False, river_crossing=False, amphibious=False),
    'HILL': dict(terrain='TERRAIN_GRASS', feature='FEATURE_FOREST', hills=True, improvement=None, improvement_friendly=True,
                 is_city=False, water=False, river_crossing=False, amphibious=False),
}
FORT = {'CITY': 5, 'OPEN': 0, 'HILL': 5}


def ex_of(CR, a, d, plot, ca, cd):
    w, l = outcome(CR, a, d, plot)
    return (ca * l) / (cd * w) if w > 0 else 1e9


def outcome(CR, a, d, plot):
    win = loss = 0.0
    for p, o, ahp, dhp in FC.fight(CR, a, d, plot):
        if o == 'win': win += p
        elif o == 'loss': loss += p
    return win, loss


class Choose:
    def __init__(self, R, S, play=None, horizon=40, budget=None):
        self.R, self.S, self.budget_h, self.play = R, S, budget, play
        self.A = A.Army(R, S, play, horizon)
        self.CR = C.Rules(R)
        self.seat = S['game']['seat']
        cap = next((c for c in S['cities'] if c.get('capital')), S['cities'][0] if S['cities'] else None)
        self.plots = dict(PLOTS)
        if cap: self.plots = dict(CITY=C.plot_of(S, R, cap['x'], cap['y'], self.seat), **PLOTS)
        self.cap = cap
        self.train = {}
        for c in S['cities']:
            for e in c.get('canTrain', []):
                if e['type'] not in self.train or e['turns'] < self.train[e['type']]['turns']: self.train[e['type']] = e
        self.promos = sorted(k for k in R.recs if k.startswith('PROMOTION_'))
        self.MAXWD = int(R.rec('MAX_WITHDRAWAL_PROBABILITY').get('iDefineIntVal') or 100)
        self.pool = [c for c in self.A.candidates() if c[0].startswith('UNIT_') and R.rec(c[0]).get('Domain') == 'DOMAIN_LAND'
                     and R.rec(c[0]).get('iCombat')]

    def born(self, t):
        u = self.A.fresh(t)
        e = self.train.get(t)
        if e: u['promotions'] = sorted(set(u['promotions']) | set(e.get('cityFreePromotions') or []))
        return u

    def xp_promotions(self, t):
        """(promotions the free experience buys, from the state or assumed): a type not trainable now takes the number of a
        trainable type of its combat class, else of any trainable fighting type."""
        e = self.train.get(t)
        if e and e.get('promotionsFromXp') is not None: return e['promotionsFromXp'], False
        uc = self.R.rec(t).get('Combat')
        same = [x['promotionsFromXp'] for k, x in self.train.items() if x.get('promotionsFromXp') is not None and self.R.rec(k).get('Combat') == uc]
        anyc = [x['promotionsFromXp'] for x in self.train.values() if x.get('promotionsFromXp') is not None]
        return (max(same) if same else max(anyc) if anyc else 0), True

    def options(self, t, have):
        """The promotions a unit of type t holding `have` may take (CvUnit::canAcquirePromotion, ::isPromotionValid)."""
        R, r = self.R, self.R.rec(t)
        uc, techs, rel = r.get('Combat'), set(self.S['me'].get('techs', [])), self.S['me'].get('stateReligion')
        none = (None, '', 'NONE')
        wd = int(r.get('iWithdrawalProb') or 0) + sum(int(R.rec(p).get('iWithdrawalChange') or 0) for p in have)
        out = []
        for name in self.promos:
            q = R.rec(name)
            if name in have or q.get('bLeader'): continue
            if uc not in [e.get('UnitCombatType') for e in lst(q.get('UnitCombats'))]: continue
            if q.get('PromotionPrereq') not in none and q['PromotionPrereq'] not in have: continue
            o1, o2 = q.get('PromotionPrereqOr1'), q.get('PromotionPrereqOr2')
            if o1 not in none and o1 not in have and (o2 in none or o2 not in have): continue
            if q.get('TechPrereq') not in none and q['TechPrereq'] not in techs: continue
            if q.get('StateReligionPrereq') not in none and q['StateReligionPrereq'] != rel: continue
            if r.get('bOnlyDefensive') and (q.get('iCityAttack') or q.get('iWithdrawalChange') or q.get('iCollateralDamageChange')
                                            or q.get('bBlitz') or q.get('bAmphib') or q.get('bRiver') or q.get('iHillsAttack')): continue
            if int(q.get('iWithdrawalChange') or 0) + wd > self.MAXWD: continue
            out.append(name)
        return out

    def pick(self, t, score):
        """The born unit plus the promotions its experience buys, each level the option with the highest score(unit)."""
        u = self.born(t)
        for _ in range(self.xp_promotions(t)[0]):
            opts = self.options(t, u['promotions'])
            if not opts: break
            best = max(opts, key=lambda p: score(dict(u, promotions=u['promotions'] + [p])))
            u = dict(u, promotions=u['promotions'] + [best])
        return u

    def build(self):
        """self.units[(plot, 'att'|'def', type)]: the unit as trained and promoted for that role."""
        cost = {c[0]: c[1] for c in self.pool}
        names = [c[0] for c in self.pool]
        att = [t for t in names if not self.R.rec(t).get('bOnlyDefensive')]
        self.units = {}
        for pn, pl in self.plots.items():
            f = FORT[pn]
            raw = {t: self.born(t) for t in names}
            for t in names:
                def dscore(d, t=t):
                    d = dict(d, fortifyTurns=f)
                    return min((ex_of(self.CR, raw[a], d, pl, cost[a], cost[t]) for a in att), default=0)
                self.units[(pn, 'def', t)] = dict(self.pick(t, dscore), fortifyTurns=f)
            for t in att:
                def ascore(a, t=t):
                    return -max(ex_of(self.CR, a, self.units[(pn, 'def', d)], pl, cost[t], cost[d]) for d in names)
                self.units[(pn, 'att', t)] = self.pick(t, ascore)

    def budget_cached(self, names, att):
        """budget(), remembered in <play dir>/choose_cache.json by what it depends on (the units as promoted, their costs,
        the capital's plot, the budget)."""
        import hashlib, json
        if not self.play: return self.budget(names, att)
        cost = {c[0]: c[1] for c in self.pool}
        key = hashlib.sha1(json.dumps([sorted(cost.items()), sorted((str(k), sorted(v['promotions']), v.get('fortifyTurns', 0)) for k, v in self.units.items()),
                                       sorted((k, str(v)) for k, v in (self.plots.get('CITY') or {}).items()), self.budget_h], sort_keys=True).encode()).hexdigest()
        path = os.path.join(self.play, 'choose_cache.json')
        cache = json.load(open(path)) if os.path.exists(path) else {}
        if key not in cache:
            cache = {key: self.budget(names, att)}
            json.dump(cache, open(path, 'w'))
        return cache[key]

    def budget(self, names, att, MAXN=40, P90=0.9):
        if 'CITY' not in self.plots or not att: return []
        cost = {c[0]: c[1] for c in self.pool}
        B = self.budget_h or 2 * max(cost.values())
        pl = self.plots['CITY']
        L = [f"\nBUDGET {B} hammers of defenders in a city like {self.cap['name'].replace('TXT_KEY_CITY_NAME_', '').title()}: hammers of each attacker type for a 90% capture (units)"]
        L.append('  ' + 'att \\ def'.ljust(14) + ''.join(f"{P.short(t)[:9] + ' x' + str(B // cost[t]) + '=' + str(B // cost[t] * cost[t]) + 'h':>18s}" for t in names))
        for a in att:
            row = []
            for d in names:
                k = B // cost[d]
                if k == 0: row.append('-'.rjust(18)); continue
                ds = [dict(self.units[('CITY', 'def', d)]) for _ in range(k)]
                A0 = self.units[('CITY', 'att', a)]
                f = lambda n: FC.assault(self.CR, [dict(A0) for _ in range(n)], ds, pl, keep=64)['capture']
                if f(MAXN) < P90: row.append(f">{MAXN * cost[a]} (>{MAXN})".rjust(18)); continue
                lo, hi = 1, MAXN
                while lo < hi:
                    mid = (lo + hi) // 2
                    if f(mid) >= P90: hi = mid
                    else: lo = mid + 1
                row.append(f"{lo * cost[a]} ({lo})".rjust(18))
            L.append('  ' + P.short(a)[:14].ljust(14) + ''.join(row))
        return L

    def unit(self, t, fort=0):
        return dict(self.born(t), fortifyTurns=fort)

    def duels(self):
        """{plot: {(att, def): (win, loss, exchange)}}"""
        out = {}
        cost = {c[0]: c[1] for c in self.pool}
        if not hasattr(self, 'units'): self.build()
        for name, pl in self.plots.items():
            D = out[name] = {}
            for ca in self.pool:
                if self.R.rec(ca[0]).get('bOnlyDefensive'): continue
                for cd in self.pool:
                    w, l = outcome(self.CR, self.units[(name, 'att', ca[0])], self.units[(name, 'def', cd[0])], pl)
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
                     + (lambda n: f"; free experience buys {n[0]} promotion(s){' (assumed: not trainable now)' if n[1] else ''}" if n[0] else '')(self.xp_promotions(t))
                     + (f"; {', '.join(bon)}" if bon else '') + (f"; {'only defends; ' if a['onlyDef'] else ''}" if a['onlyDef'] else '')
                     + (f"; LACKS {lacks[:70]}" if lacks else ''))
        D = self.duels()
        names = [c[0] for c in self.pool]
        if any(self.xp_promotions(t)[0] for t in names):
            L.append('\nPROMOTIONS bought with the free experience (per plot, as defender / as attacker)')
            for t in names:
                bp = set(self.born(t)['promotions'])
                row = []
                for pn in self.plots:
                    dd = [P.short(p) for p in self.units[(pn, 'def', t)]['promotions'] if p not in bp]
                    aa = [P.short(p) for p in self.units[(pn, 'att', t)]['promotions'] if p not in bp] if (pn, 'att', t) in self.units else None
                    row.append(f"{pn} {' '.join(dd) or '-'} / {' '.join(aa) or '-' if aa is not None else 'n/a'}")
                L.append(f"  {P.short(t)}: " + '; '.join(row))
        att = [t for t in names if not R.rec(t).get('bOnlyDefensive')]
        cap = self.cap['name'].replace('TXT_KEY_CITY_NAME_', '').title() if self.cap else '-'
        for pn, d in D.items():
            where = {'CITY': f"defender in {cap} as it is, fortified 5", 'OPEN': 'defender on flat grassland, not fortified',
                     'HILL': 'defender on forest hills, fortified 5'}[pn]
            L.append(f"\nDUELS {pn} ({where}): attacker's win per mille / exchange (attacker hammers lost per defender hammer killed)")
            L.append('  ' + 'att \\ def'.ljust(14) + ''.join(f"{P.short(t)[:11]:>13s}" for t in names))
            for a in att:
                L.append('  ' + P.short(a)[:14].ljust(14) + ''.join(f"{round(d[(a, t)][0] * 1000):5d} {ex(d[(a, t)][2]):>6s} ".rjust(13) for t in names))
        L += self.budget_cached(names, att)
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
    b = int(sys.argv[5]) if len(sys.argv) > 5 else None
    print(Choose(P.Rules(rec), P.load_state(d, n), d, h, b).text())


if __name__ == '__main__':
    main()
