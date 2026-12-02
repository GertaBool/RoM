#!/usr/bin/env python3
"""The army screen: every unit we can train now or within the horizon, judged by role against the units we actually
see, with the game's own combat odds (combat.py, a port of the DLL's, checked pair by pair against getCombatOdds).

usage: army.py <records.json> <play dir> <n> [horizon turns, default 40]

Roles, each a table of candidate units (fresh: no promotions, full health) against the foreign units seen:
  CITY DEFENCE   the candidate fortified (5 turns, the maximum) in each of our cities, attacked by each kind of
                 foreign land unit seen (its own promotions and health): the defender's chance to hold, per mille
  FIELD ATTACK   the candidate attacking each foreign land unit seen outside cities, on its plot (no river crossing
                 assumed): the attacker's chance to win
  CITY ATTACK    the same against the best defender seen in each foreign city (the one giving us the lowest odds)
Each row: cost in hammers (the cheapest city's production needed) and turns there, moves, first strikes, what it lacks
(tech with turns, a resource, a building), then the odds. A unit's chance for one hammer is not combined into a score:
the table gives both.
Unit kinds seen are grouped by owner, type, promotions, health and fortify turns; every foreign unit the state lists
counts, at war or not.
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import combat as C


CIVIL = ('UNITAI_MERCHANT', 'UNITAI_MISSIONARY', 'UNITAI_WORKER', 'UNITAI_SETTLE', 'UNITAI_WORKER_SEA', 'UNITAI_SPY', 'UNITAI_EXECUTIVE')


def short(t):
    return P.short(t) if t else '-'


class Army:
    def __init__(self, R, S, play=None, horizon=40):
        self.R, self.S, self.play, self.horizon = R, S, play, horizon
        self.C = C.Rules(R)
        self.seat = S['game']['seat']
        self.sc = P.Screens(R, S, None); self.sc.dir = play

    def candidates(self):
        """[(type, cost, turns, city name, lacks or None)] for land and sea military units: trainable now (cheapest city),
        then those reach.py lists within the horizon."""
        out, seen = [], set()
        for c in self.S['cities']:
            for e in c.get('canTrain', []):
                r = self.R.rec(e['type'])
                if not r.get('iCombat') or e.get('food') or r.get('DefaultUnitAI') in CIVIL: continue
                prev = next((o for o in out if o[0] == e['type']), None)
                if prev is None or e['turns'] < prev[2]:
                    if prev: out.remove(prev)
                    out.append((e['type'], e['needed'], e['turns'], c['name'].replace('TXT_KEY_CITY_NAME_', '').title(), None))
                seen.add(e['type'])
        # the game's production needed per record cost (game speed): applied to units not trainable yet
        scale = next((e['needed'] / self.R.rec(e['type'])['iCost'] for c in self.S['cities'] for e in c.get('canTrain', [])
                      if self.R.rec(e['type']).get('iCost')), 1)
        try:
            import reach
            for u in reach.Reach(self.R, self.S, self.play, self.horizon).units():
                if u['type'] in seen or not self.R.rec(u['type']).get('iCombat') or self.R.rec(u['type']).get('DefaultUnitAI') in CIVIL: continue
                lacks = '; '.join(x for x in ([f"techs {','.join(u['need'])} ~{u['turns']}t"] if u['need'] else []) + [u['resource'], u['building']] if x)
                out.append((u['type'], int(round(u['cost'] * scale)), None, None, lacks or 'the game refuses it now'))
        except Exception as ex:
            out.append(('reach unavailable', 0, None, None, f'{type(ex).__name__}: {ex}'))
        return out

    def fresh(self, t, owner=None):
        return dict(type=t, promotions=[], damage=0, fortifyTurns=0, owner=self.seat if owner is None else owner)

    def foreign(self):
        """Foreign units seen, grouped: [(key, unit dict, count, plots)]."""
        g = {}
        for u in self.S.get('foreignUnits', []):
            r = self.R.rec(u['type'])
            if not r.get('iCombat'): continue
            k = (u['owner'], u['type'], tuple(sorted(u.get('promotions', []))), u.get('damage', 0), u.get('fortifyTurns', 0))
            g.setdefault(k, [dict(u, promotions=list(k[2])), 0, []])
            g[k][1] += 1; g[k][2].append((u['x'], u['y']))
        return [(k, v[0], v[1], v[2]) for k, v in g.items()]

    def label(self, u, n=1):
        p = ','.join(short(x) for x in u.get('promotions', []))
        return f"P{u['owner']} {short(u['type'])}" + (f"[{p}]" if p else '') + (f" hp{100 - u.get('damage', 0)}" if u.get('damage') else '') + (f" x{n}" if n > 1 else '')

    def upgrades(self):
        """[(unit, to, price, hold now, hold after)] for every upgrade the game offers, sorted by the gain in the lowest chance to
        hold against the land attackers seen (each unit in its own plot, fortify turns as they are)."""
        att = [f[1] for f in self.foreign() if self.C.attrs(f[1])['base'] > 0 and not self.C.attrs(f[1])['onlyDef'] and self.R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
        if not att: return []
        out = []
        for u in self.S['units']:
            for up in u.get('upgrades', []):
                pl = C.plot_of(self.S, self.R, u['x'], u['y'], self.seat)
                if pl is None: continue
                d = dict(u, owner=self.seat); d2 = dict(d, type=up['to'])
                if self.C.attrs(d2)['base'] == 0: continue
                h1 = min(1000 - self.C.odds(a, d, pl) for a in att) if self.C.attrs(d)['base'] else 0
                h2 = min(1000 - self.C.odds(a, d2, pl) for a in att)
                out.append((u, up['to'], up['price'], h1, h2))
        out.sort(key=lambda x: -(x[4] - x[3]))
        return out

    def roles(self, units):
        """[(label, moves, escort, siege, bombard, annihilator, blitz, withdraw, counters, countered_by)] for each unit dict
        given (a fresh candidate or one of ours with its promotions). Every figure is a game quantity, not a blend:
          escort      lowest chance (%) to hold as a stack's defender on open grassland, not fortified, against each foreign
                      land attacker seen
          siege       average chance (%) to win against the best defender seen in each foreign city (its own plot)
          bombard     iBombardRate: city defence removed per turn
          annihilator the most hit points one attack's collateral damage takes off a stack: units hit x damage %
                      (iCollateralDamageMaxUnits x iCollateralDamage, down to iCollateralDamageLimit)
          blitz       average chance (%) to win against the foreign land units seen outside cities, on their plots
          withdraw    iWithdrawalProb (%)
          counters    the unit's +% against unit types (UnitCombatMods, UnitClassAttackMods)
          countered_by foreign unit types seen with a +% against this unit's type"""
        S, R = self.S, self.R
        F = self.foreign()
        fcity = {(c['x'], c['y']): c for c in S['foreignCities']}
        att = [f[1] for f in F if self.C.attrs(f[1])['base'] > 0 and not self.C.attrs(f[1])['onlyDef'] and R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
        field = [(f[1], f[3][0]) for f in F if R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND' and not any(xy in fcity for xy in f[3])]
        cities = {}
        for f in F:
            for xy in f[3]:
                if xy in fcity: cities.setdefault(xy, []).append(f[1])
        open_plot = dict(terrain='TERRAIN_GRASS', feature=None, hills=False, improvement=None, is_city=False, water=False, river_crossing=False, amphibious=False)
        out = []
        for u in units:
            r = R.rec(u['type']); A = self.C.attrs(u)
            if A['base'] == 0: continue
            d = dict(u, fortifyTurns=0)
            esc = min((1000 - self.C.odds(a, d, open_plot) for a in att), default=None)
            sg = []
            for xy, ds in cities.items():
                pl = C.plot_of(S, R, xy[0], xy[1], ds[0]['owner'])
                if pl and not A['onlyDef']: sg.append(min(self.C.odds(u, x, pl) for x in ds))
            bl = []
            for x, xy in field:
                pl = C.plot_of(S, R, xy[0], xy[1], x['owner'])
                if pl and not A['onlyDef']: bl.append(self.C.odds(u, x, pl))
            col = int(r.get('iCollateralDamage') or 0) * int(r.get('iCollateralDamageMaxUnits') or 0) if r.get('iCollateralDamage') else 0
            cnt = [f"+{v}% {short(k)}" for k, v in A['ucMod'].items() if v > 0] + [f"+{v}% {short(k)}" for k, v in A['clsAtt'].items() if v > 0]
            by = sorted({short(x['type']) for x in att if self.C.attrs(x)['ucMod'].get(A['combat'], 0) > 0 or self.C.attrs(x)['clsAtt'].get(A['cls'], 0) > 0})
            out.append((u, int(r.get('iMoves') or 0), None if esc is None else esc // 10, (sum(sg) // len(sg) // 10) if sg else None,
                        int(r.get('iBombardRate') or 0), col, (sum(bl) // len(bl) // 10) if bl else None, int(r.get('iWithdrawalProb') or 0), cnt, by))
        return out

    def text(self):
        S = self.S
        cand = self.candidates()
        land = [c for c in cand if self.R.rec(c[0]).get('Domain') == 'DOMAIN_LAND']
        F = self.foreign()
        L = [f"ARMY, turn {S['game']['turn']}: units by role against the foreign units we see, with the game's combat odds (combat.py)."
             " Candidates fresh (no promotions, full health); per mille."]
        def row(c, odds=''):
            t, cost, turns, city, lacks = c
            r = self.R.rec(t); A = self.C.attrs(self.fresh(t))
            info = f"str {A['base']} mv {r.get('iMoves')}" + (f" fs {A['fs']}" + (f"+{A['cfs']}" if A['cfs'] else '') if A['fs'] or A['cfs'] else '') + \
                   (f" city def +{A['cityDef']}%" if A['cityDef'] else '') + (f" city att +{A['cityAtt']}%" if A['cityAtt'] else '') + \
                   (f" collateral {r['iCollateralDamage']}" if r.get('iCollateralDamage') else '') + (f" withdraw {r['iWithdrawalProb']}%" if r.get('iWithdrawalProb') else '')
            where = f"cost {cost}" + (f", {turns}t in {city}" if turns is not None else '') + (f"; LACKS {lacks}" if lacks else '')
            return f"  {short(t):16s} {odds:28s} {info}; {where}"
        # city defence
        att = [f for f in F if self.C.attrs(f[1])['base'] > 0 and not self.C.attrs(f[1])['onlyDef'] and self.R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
        att.sort(key=lambda f: -self.C.max_str(f[1]))
        L.append('\nCITY DEFENCE (fortified 5 turns in the city; chance to hold against each attacker seen, strongest first)')
        if not att: L.append('  no foreign attacking land unit seen')
        else:
            heads = att[:6]
            L.append('  attackers seen: ' + '; '.join(f"{chr(65 + i)} = {self.label(f[1], f[2])}" for i, f in enumerate(heads)))
            cs = [(c, C.plot_of(S, self.R, c['x'], c['y'], self.seat)) for c in S['cities']]
            cs = [(c, pl) for c, pl in cs if pl]
            L.append('  each cell: the lowest chance to hold against those attackers; cities: ' +
                     ', '.join(f"{c['name'].replace('TXT_KEY_CITY_NAME_', '').title()} ({c.get('defense', 0)}%)" for c, _ in cs))
            rows = []
            for cd in land:
                d = dict(self.fresh(cd[0]), fortifyTurns=5)
                if self.C.attrs(d)['base'] == 0: continue
                cells = [min(1000 - self.C.odds(f[1], d, pl) for f in heads) for c, pl in cs]
                rows.append((sum(cells), cd, cells))
            rows.sort(key=lambda x: -x[0])
            for _, cd, cells in rows: L.append(row(cd, 'hold ' + ' '.join(str(x) for x in cells)))
        # field and city attack
        fcity = {(c['x'], c['y']): c for c in S['foreignCities']}
        targets_f = [f for f in F if not any(xy in fcity for xy in f[3]) and self.R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
        L.append('\nFIELD ATTACK (chance to win against each foreign land unit seen outside cities, on its plot)')
        if not targets_f: L.append('  no foreign land unit seen outside cities')
        else:
            heads = sorted(targets_f, key=lambda f: -self.C.max_str(f[1]))[:6]
            L.append('  targets: ' + '; '.join(f"{chr(65 + i)} = {self.label(f[1], f[2])} at {f[3][0]}" for i, f in enumerate(heads)))
            rows = []
            for cd in land:
                a = self.fresh(cd[0])
                if self.C.attrs(a)['base'] == 0 or self.C.attrs(a)['onlyDef']: continue
                o = []
                for f in heads:
                    pl = C.plot_of(S, self.R, f[3][0][0], f[3][0][1], f[1]['owner'])
                    o.append(self.C.odds(a, f[1], pl) if pl else None)
                rows.append((sum(x or 0 for x in o), cd, o))
            rows.sort(key=lambda x: -x[0])
            for _, cd, o in rows: L.append(row(cd, 'win ' + ' '.join(f"{chr(65 + i)}{x}" for i, x in enumerate(o))))
        L.append('\nCITY ATTACK (chance to win against the best defender seen in each foreign city: the one giving us the lowest odds)')
        cities = {}
        for f in F:
            for xy in f[3]:
                if xy in fcity: cities.setdefault(xy, []).append(f[1])
        if not cities: L.append('  no defender seen in a foreign city (visible foreign cities: ' + str(sum(1 for c in S['foreignCities'] if 'size' in c)) + ')')
        else:
            heads = sorted(cities.items())[:6]
            L.append('  cities: ' + '; '.join(f"{chr(65 + i)} = P{fcity[xy]['owner']} {fcity[xy]['name'].replace('TXT_KEY_CITY_NAME_', '').title()} {xy} defence {fcity[xy].get('defense', '?')}%, {len(ds)} unit(s)"
                                             for i, (xy, ds) in enumerate(heads)))
            rows = []
            for cd in land:
                a = self.fresh(cd[0])
                if self.C.attrs(a)['base'] == 0 or self.C.attrs(a)['onlyDef']: continue
                o = []
                for xy, ds in heads:
                    pl = C.plot_of(S, self.R, xy[0], xy[1], ds[0]['owner'])
                    o.append(min(self.C.odds(a, d, pl) for d in ds) if pl else None)
                rows.append((sum(x or 0 for x in o), cd, o))
            rows.sort(key=lambda x: -x[0])
            for _, cd, o in rows: L.append(row(cd, 'win ' + ' '.join(f"{chr(65 + i)}{x}" for i, x in enumerate(o))))
        L.append('\nROLES (game quantities, % unless marked; definitions in army.py roles(); - = nothing seen to measure against)')
        L.append(f"  {'unit':28s} mv escort siege bomb annihil blitz wdraw  counters / countered by")
        ours = {}
        for u in self.S['units']:
            if self.R.rec(u['type']).get('iCombat'): ours.setdefault((u['type'], tuple(sorted(u.get('promotions', [])))), []).append(u)
        pool = [(f"our {short(k[0])}" + (f"+{len(k[1])}p" if k[1] else '') + f" x{len(v)}", dict(v[0], owner=self.seat)) for k, v in ours.items()]
        pool += [(f"new {short(c[0])}" + ('' if c[4] is None else '*'), self.fresh(c[0])) for c in cand]
        rows = self.roles([u for _, u in pool])
        names = {id(u): nmx for nmx, u in pool}
        f = lambda x: '-' if x is None else str(x)
        for u, mv, esc, sg, bomb, col, bl, wd, cnt, by in rows:
            L.append(f"  {names[id(u)][:28]:28s} {mv:2d} {f(esc):>6s} {f(sg):>5s} {bomb:4d} {col:6d}hp {f(bl):>5s} {wd:5d}  {', '.join(cnt) or '-'} / {', '.join(by) or '-'}")
        L.append('  (* not trainable now: see the lists above for what it lacks)')
        L.append('\nUPGRADES (each upgrade the game offers, the unit with its promotions in its plot: lowest chance to hold against the attackers seen, now and after; gold)')
        ups = self.upgrades()
        if not ups: L.append('  none offered, or no foreign attacker seen')
        for u, to, price, h1, h2 in ups: L.append(f"  {u['id']} {short(u['type'])} at ({u['x']},{u['y']}) -> {short(to)}: hold {h1} -> {h2} for {price} gold")
        sea = [c for c in cand if self.R.rec(c[0]).get('Domain') == 'DOMAIN_SEA']
        if sea:
            L.append('\nSHIPS (cargo, moves, strength)')
            for c in sea:
                r = self.R.rec(c[0])
                L.append(row(c) + (f"; cargo {r.get('iCargo')} {short(r.get('SpecialCargo')) if r.get('SpecialCargo') not in (None, 'NONE') else (short(r.get('DomainCargo')) if r.get('DomainCargo') not in (None, 'NONE') else '')}" if r.get('iCargo') else ''))
        return '\n'.join(L)


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    h = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    print(Army(P.Rules(rec), P.load_state(d, n), d, h).text())


if __name__ == '__main__':
    main()
