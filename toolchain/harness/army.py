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


def free_promotions(R, S, t, owner):
    r = R.rec(t)
    out = [e['PromotionType'] for e in (r.get('FreePromotions') or []) if isinstance(e, dict)]
    traits = S['me'].get('traits', []) if owner == S['game']['seat'] else next((p.get('traits', []) for p in S['players'] if p['id'] == owner), [])
    for tr in traits:
        q = R.rec(tr)
        if r.get('Combat') in [e['UnitCombatType'] for e in (q.get('FreePromotionUnitCombats') or []) if isinstance(e, dict)]:
            out += [e['PromotionType'] for e in (q.get('FreePromotions') or []) if isinstance(e, dict)]
    return sorted(set(out))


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
        """A new unit of type t for owner (default us), with the promotions it is born with: the unit's FreePromotions and
        its owner's traits' FreePromotions for the unit's combat type (FreePromotionUnitCombats), from the records. Free
        experience (civics, buildings) is not counted: it buys a promotion the player picks."""
        owner = self.seat if owner is None else owner
        return dict(type=t, promotions=free_promotions(self.R, self.S, t, owner), damage=0, fortifyTurns=0, owner=owner)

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

    def defence(self, threshold=0.05, horizon=(1, 3)):
        """Per city of ours, for each horizon h in turns: the foreign units of players we are at war with (and barbarians)
        that can reach it within h turns by the AI's own reach rule (CvPlayerAI::AI_getEnemyPlotStrength with bTestMoves:
        plot distance <= h x (moves + 1 if the unit stands on a route)), the chance they take the city attacking it in turn
        with our defenders as they stand (forecast.assault, fortify turns and damage as they are), and the fewest fresh
        units of our best defender type trainable now that bring that chance to the threshold or below.
        [(city, h, attackers, defenders, p_fall, (unit type, n) or None)]."""
        import forecast as FC
        S, R = self.S, self.R
        war = {p['id'] for p in S['players'] if p.get('atWar')} | {50}
        mp = self.sc.plots() or {}
        enemies = [dict(u) for u in S.get('foreignUnits', []) if (u['owner'] in war or u.get('atWar')) and R.rec(u['type']).get('Domain') == 'DOMAIN_LAND'
                   and self.C.attrs(u)['base'] > 0 and not self.C.attrs(u)['onlyDef']]
        land = [c for c in self.candidates() if c[4] is None and R.rec(c[0]).get('Domain') == 'DOMAIN_LAND' and R.rec(c[0]).get('iCombat')]
        out = []
        for c in S['cities']:
            pl = C.plot_of(S, R, c['x'], c['y'], self.seat)
            if pl is None: continue
            mine = [dict(u, owner=self.seat) for u in S['units'] if (u['x'], u['y']) == (c['x'], c['y']) and C.can_defend(R, u, False)]
            for h in horizon:
                att = []
                for e in enemies:
                    on_route = bool((mp.get((e['x'], e['y'])) or {}).get('route'))
                    if self.sc.dist((e['x'], e['y']), (c['x'], c['y'])) <= h * (int(R.rec(e['type']).get('iMoves') or 1) + (1 if on_route else 0)):
                        att.append(e)
                if not att:
                    out.append((c, h, [], mine, 0.0, None)); continue
                pf = FC.assault(self.C, att, mine, pl, keep=64)['capture'] if mine else 1.0
                need = None
                if pf > threshold and land:
                    best = None
                    for cd in land:
                        for k in range(1, 9):
                            extra = [dict(self.fresh(cd[0]), fortifyTurns=0) for _ in range(k)]
                            if FC.assault(self.C, att, mine + extra, pl, keep=64)['capture'] <= threshold:
                                if best is None or k * cd[1] < best[1] * best[2]: best = (cd[0], k, cd[1])
                                break
                    need = (best[0], best[1]) if best else ('more than 8 of any unit we can train', 0)
                out.append((c, h, att, mine, pf, need))
        return out

    def fieldable(self, owners=None):
        """The land fighters each rival can field with the techs we know it has (our techs, less those it lacks, plus those
        it has that we lack: the diplomacy figures), its civilization's own units in place of the defaults, and none
        that needs a building its civilization cannot build; resources not checked (we cannot see them). Fresh units, no promotions. {player id: [unit dict, ...]}"""
        S, R = self.S, self.R
        mine = set(S['me']['techs'])
        out = {}
        for p in S['players']:
            if owners is not None and p['id'] not in owners: continue
            techs = (mine - {t['tech'] for t in p.get('techsWeHave', [])}) | {t['tech'] for t in p.get('techsTheyHave', [])}
            civ = R.rec(p['civ'])
            repl = {x['UnitClassType']: x['UnitType'] for x in (civ.get('Units') or []) if isinstance(x, dict)}
            brepl = {x['BuildingClassType']: x['BuildingType'] for x in (civ.get('Buildings') or []) if isinstance(x, dict)}
            units = []
            for t, (kind, r) in R.recs.items():
                if kind != 'UnitInfo' or r.get('Domain') != 'DOMAIN_LAND' or not int(r.get('iCombat') or 0) or int(r.get('iCost') or 0) <= 0: continue
                cls = r.get('Class')
                if cls in repl and repl[cls] != t: continue
                if cls not in repl and R.rec(cls).get('DefaultUnit') != t: continue
                if r.get('PrereqReligion') not in (None, 'NONE') or r.get('PrereqCorporation') not in (None, 'NONE'): continue
                pb = r.get('PrereqBuilding')
                if pb not in (None, 'NONE', ''):          # a building only another civilization has (Rome's Senate for the Praetorian)
                    bcls = R.rec(pb).get('BuildingClass')
                    if brepl.get(bcls, R.rec(bcls).get('DefaultBuilding')) != pb: continue
                need = [x for x in [r.get('PrereqTech')] + [y for y in (r.get('TechTypes') or []) if isinstance(y, str)] if x not in (None, 'NONE')]
                if all(x in techs for x in need) and r.get('ObsoleteTech') not in techs:
                    units.append(dict(type=t, promotions=free_promotions(self.R, self.S, t, p['id']), damage=0, fortifyTurns=0, owner=p['id']))
            out[p['id']] = units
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
        self._extra = {}
        F = self.foreign()
        fcity = {(c['x'], c['y']): c for c in S['foreignCities']}
        att = [f[1] for f in F if self.C.attrs(f[1])['base'] > 0 and not self.C.attrs(f[1])['onlyDef'] and R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
        field = [(f[1], f[3][0]) for f in F if R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND' and not any(xy in fcity for xy in f[3])]
        cities = {}
        for f in F:
            for xy in f[3]:
                if xy in fcity and C.can_defend(R, f[1], False): cities.setdefault(xy, []).append(f[1])
        open_plot = dict(terrain='TERRAIN_GRASS', feature=None, hills=False, improvement=None, is_city=False, water=False, river_crossing=False, amphibious=False)
        war = [p['id'] for p in S['players'] if p.get('atWar')]
        fld = [u for us in self.fieldable(war).values() for u in us]
        f_att = [u for u in fld if not self.C.attrs(u)['onlyDef']]
        # a city of theirs as we have seen them: the average defence of their cities seen, fortified defenders
        defs = [c.get('defense') or 0 for c in S['foreignCities'] if c['owner'] in war and 'size' in c]
        city_plot = dict(open_plot, is_city=True, city_defense=(sum(defs) // len(defs)) if defs else 0, city_defense_nb=0)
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
            fesc = min((1000 - self.C.odds(a, d, open_plot) for a in f_att), default=None)
            fsg = min((self.C.odds(u, dict(x, fortifyTurns=5), city_plot) for x in fld), default=None) if not A['onlyDef'] else None
            ai = (self.S['me'].get('aiUnitValue') or {}).get(u['type'], {})
            aitop = ', '.join(f"{k.replace('UNITAI_', '').lower()} {v}" for k, v in sorted(ai.items(), key=lambda kv: -kv[1]) if k != 'UNITAI_EXPLORE')[:60]
            self._extra[id(u)] = (None if fesc is None else fesc // 10, None if fsg is None else fsg // 10, aitop)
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
                if xy in fcity and C.can_defend(self.R, f[1], False): cities.setdefault(xy, []).append(f[1])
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
        L.append(f"\nDEFENCE (per city: enemies at war that can reach it within 1 and 3 turns by the AI's reach rule; the chance they take it attacking in turn"
                 " against our defenders as they stand (forecast.py); the fewest fresh units of one type we can train now that bring it to 5% or below)")
        for c, h, att, mine, pf, need in self.defence():
            if not att: continue
            nm_ = c['name'].replace('TXT_KEY_CITY_NAME_', '').title()
            L.append(f"  {nm_} within {h} turn(s): {len(att)} attacker(s) ({', '.join(sorted({short(a['type']) for a in att}))}) against {len(mine)} defender(s): "
                     f"falls {pf:.0%}" + (f"; NEEDS {need[1]} {short(need[0])}" if need and need[1] else (f"; NEEDS {need[0]}" if need else '')))
        L.append('\nROLES (game quantities, % unless marked; definitions in army.py roles(); - = nothing seen to measure against)')
        L.append("  escort/siege: against the units seen; F.esc/F.sie: against what the rivals at war can field with their known techs"
                 " (fresh units; their cities at the average defence seen, defenders fortified); AI: CvPlayerAI::AI_unitValue by role")
        L.append(f"  {'unit':28s} mv escort siege F.esc F.sie bomb annihil blitz wdraw  counters / countered by; AI")
        ours = {}
        for u in self.S['units']:
            if self.R.rec(u['type']).get('iCombat'): ours.setdefault((u['type'], tuple(sorted(u.get('promotions', [])))), []).append(u)
        pool = [(f"our {short(k[0])}" + (f"+{len(k[1])}p" if k[1] else '') + f" x{len(v)}", dict(v[0], owner=self.seat)) for k, v in ours.items()]
        pool += [(f"new {short(c[0])}" + ('' if c[4] is None else '*'), self.fresh(c[0])) for c in cand]
        rows = self.roles([u for _, u in pool])
        names = {id(u): nmx for nmx, u in pool}
        f = lambda x: '-' if x is None else str(x)
        for u, mv, esc, sg, bomb, col, bl, wd, cnt, by in rows:
            fe, fs, ai = self._extra.get(id(u), (None, None, ''))
            L.append(f"  {names[id(u)][:28]:28s} {mv:2d} {f(esc):>6s} {f(sg):>5s} {f(fe):>5s} {f(fs):>5s} {bomb:4d} {col:6d}hp {f(bl):>5s} {wd:5d}  {', '.join(cnt) or '-'} / {', '.join(by) or '-'}" + (f"; AI {ai}" if ai else ''))
        # counters: for each enemy unit type seen or fieldable, our unit types with a bonus against it
        seen_t = [f[1]['type'] for f in self.foreign() if self.R.rec(f[1]['type']).get('Domain') == 'DOMAIN_LAND']
        fld_t = [u['type'] for us in self.fieldable([p['id'] for p in self.S['players'] if p.get('atWar')]).values() for u in us]
        enemy_types = sorted(set(seen_t + fld_t))
        L.append('\nCOUNTERS (land types seen from any player, or fieldable by players at war: our candidates with a bonus against each, and its bonuses against ours)')
        ourt = {u['type'] for _, u in pool}
        for et in enemy_types:
            E = self.C.attrs(dict(type=et, promotions=[]))
            vs = [f"{short(t)} +{v}%" for t in ourt for k, v in list(self.C.attrs(dict(type=t, promotions=[]))['ucMod'].items()) if k == E['combat'] and v > 0] + \
                 [f"{short(t)} +{v}%" for t in ourt for k, v in list(self.C.attrs(dict(type=t, promotions=[]))['clsAtt'].items()) if k == E['cls'] and v > 0]
            it = [f"+{v}% {short(k)}" for k, v in E['ucMod'].items() if v > 0 and any(self.C.attrs(dict(type=t, promotions=[]))['combat'] == k for t in ourt)]
            L.append(f"  {short(et):18s} str {E['base']:2d}: beaten by {', '.join(sorted(set(vs))) or '-'}; it has {', '.join(it) or '-'}")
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
