"""What-if sums over the play seat's empire as it stands (the state of HH_playState and the rule records): what each civic
would change, what each worker build gives on each tile, and what each technology in reach changes on our tiles.

The DLL gives the parts the game computes itself (per city: base yield, yield modifier, trade profit and trade yields,
maintenance parts, military units; per plot: every build the plot allows with the yield of each stage it grows into and
the worked turns between stages; per civic not held: the anarchy and the civic upkeep the game computes for that change).
This module adds the civic's effects to those parts with the game's own formulas:
  city yield     = base x modifier / 100                                   (CvCity::getYieldRate)
  trade yield    = route profit x the player's trade yield modifier / 100  (CvCity::calculateTradeYield, 0 if the modifier <= 0)
  base changes   = the civic's ImprovementYieldChanges on the improvements of worked plots, and the trade yield change
  modifier       = the civic's YieldModifiers, and CapitalYieldModifiers in the capital
  maintenance    = each part (number of cities, distance) with the player's modifier replaced, times the city's modifier
  happiness      = BuildingHappinessChanges on the city's buildings, HappyPerMilitaryUnit x its military units,
                   LargestCityHappiness in the largest city
Everything else a civic does is listed beside the sums as it stands in its record (worker speed, upgrade rate, commerce
modifiers, specialists, hurry, ...). check() rebuilds every city's current yields from the parts and reports a mismatch.
"""

YIELDS = ('food', 'hammers', 'commerce')
HANDLED = {'iWorkerSpeedModifier', 'ImprovementYieldChanges', 'YieldModifiers', 'CapitalYieldModifiers', 'TradeYieldModifiers', 'BuildingHappinessChanges',
           'iHappyPerMilitaryUnit', 'iLargestCityHappiness', 'iNumCitiesMaintenanceModifier', 'iDistanceMaintenanceModifier',
           'Upkeep', 'iAnarchyLength', 'TechPrereq', 'CivicOptionType'}
META = ('Type', 'Description', 'Civilopedia', 'Strategy', 'Button', 'Help', '_index', '_sources', 'Text', 'iAIWeight', 'Flavor', 'Weight')


def _list3(v):
    return [int(x) for x in (v or [0, 0, 0])][:3] + [0] * max(0, 3 - len(v or []))


def _iyc(civic):
    """{improvement: [food, hammers, commerce]} of a civic's ImprovementYieldChanges."""
    out = {}
    v = civic.get('ImprovementYieldChanges') or []
    for e in (v if isinstance(v, list) else [v]):
        if isinstance(e, dict) and e.get('ImprovementType'): out[e['ImprovementType']] = _list3(e.get('ImprovementYields'))
    return out


def _bhc(civic):
    out = {}
    v = civic.get('BuildingHappinessChanges') or []
    for e in (v if isinstance(v, list) else [v]):
        if isinstance(e, dict) and e.get('BuildingType'): out[e['BuildingType']] = int(e.get('iHappinessChange') or 0)
    return out


def _empty(v):
    return v in (None, '', 0, '0', [], {}, 'NONE', False, [0, 0, 0], [0, 0, 0, 0])


def build_turns(time, rate):
    """Worker turns for a build with `time` left at work rate `rate`: CvPlot::getBuildTurnsLeft(eBuild, ePlayer), one unit
    (iNowExtra = iThenExtra = rate, units on the plot not counted)."""
    if rate <= 0: return None
    left = max(0, time - rate)
    return max(1, -(-left // rate) + 1)


def scaled_rate(base, modifier):
    """AICivicPolicy::scaledWorkRate for a human player: base x max(10, modifier + 100) / 100, at least 1."""
    if base <= 0: return 0
    return max(1, base * max(10, modifier + 100) // 100)


def base_rate(rate, modifier):
    """The unit's own work rate behind a scaled rate, or None if no base reproduces it."""
    guess = rate * 100 // max(10, modifier + 100)
    for b in range(max(1, guess - 3), guess + 4):
        if scaled_rate(b, modifier) == rate: return b
    return None


def output(state):
    """What one turn of the seat's cities yields now, as anarchy would stop it (CvCity::isDisorder: no food surplus, no
    production, no commerce): food surplus kept for growth, production (with the food a food-production item eats),
    commerce."""
    f = sum(max(0, c['foodDiff']) for c in state['cities'])
    h = sum(c.get('productionDiff', c['yieldRate'][1]) for c in state['cities'])
    c_ = sum(c['yieldRate'][2] for c in state['cities'])
    return [f, h, c_]


def limits(city):
    """From the game's own numbers for the next sizes (the state's 'sizes': CvCity functions with iExtra citizens, all else
    as now): the first size with an angry citizen (it works no tile but eats), the first with more bad health than good
    (each point beyond costs a food), and the food each size eats. None for a state without them."""
    S = city.get('sizes')
    if not S: return None
    angry = next((x['pop'] for x in S if x['angry'] > 0), None)
    sick = next((x['pop'] for x in S if x['badHealth'] > x['goodHealth']), None)
    return dict(firstAngry=angry, firstUnhealthy=sick, sizes=S)


class WhatIf:
    def __init__(self, rules, state):
        if state['cities'] and 'baseYield' not in state['cities'][0]:
            raise ValueError('this state has no what-if parts (a DLL before the what-if layer)')
        self.R, self.S = rules, state
        self.me = state['me']
        self.held = self.me['civics']                     # option -> civic
        self.cities = state['cities']
        self.biggest = max(self.cities, key=lambda c: c['pop'])['id'] if self.cities else None

    def rec(self, t):
        return self.R.rec(t) or {}

    def building_class(self, b):
        return self.rec(b).get('BuildingClass') or b

    # ---------------------------------------------------------------- consistency
    def check(self):
        """Cities whose yield the parts do not reproduce: [(city, yield, game, parts)]."""
        bad = []
        for c in self.cities:
            for y in range(3):
                calc = c['baseYield'][y] * c['yieldModifier'][y] // 100
                if calc != c['yieldRate'][y]: bad.append((c['name'], YIELDS[y], c['yieldRate'][y], calc))
        return bad

    # ---------------------------------------------------------------- civics
    def civic(self, new):
        """What switching to civic `new` (from the one held in its option) would change, city by city and in total."""
        N = self.rec(new)
        opt = N.get('CivicOptionType')
        old = self.held.get(opt)
        H = self.rec(old)
        iN, iH = _iyc(N), _iyc(H)
        tN, tH = _list3(N.get('TradeYieldModifiers')), _list3(H.get('TradeYieldModifiers'))
        ymN, ymH = _list3(N.get('YieldModifiers')), _list3(H.get('YieldModifiers'))
        cyN, cyH = _list3(N.get('CapitalYieldModifiers')), _list3(H.get('CapitalYieldModifiers'))
        bN, bH = _bhc(N), _bhc(H)
        hpuD = int(N.get('iHappyPerMilitaryUnit') or 0) - int(H.get('iHappyPerMilitaryUnit') or 0)
        lchD = int(N.get('iLargestCityHappiness') or 0) - int(H.get('iLargestCityHappiness') or 0)
        nmD = int(N.get('iNumCitiesMaintenanceModifier') or 0) - int(H.get('iNumCitiesMaintenanceModifier') or 0)
        dmD = int(N.get('iDistanceMaintenanceModifier') or 0) - int(H.get('iDistanceMaintenanceModifier') or 0)
        tym = self.me.get('tradeYieldModifiers', [0, 100, 0])
        nm, dm = self.me.get('maintNumCitiesModifier', 0), self.me.get('maintDistanceModifier', 0)
        per, tot, happy, maint = [], [0, 0, 0], {}, 0.0
        for c in self.cities:
            d = []
            for y in range(3):
                base, mod = c['baseYield'][y], c['yieldModifier'][y]
                db = 0
                for p in c['plots']:
                    if p.get('worked') and p.get('improvement'):
                        i = p['improvement']
                        db += iN.get(i, [0, 0, 0])[y] - iH.get(i, [0, 0, 0])[y]
                newMod = tym[y] + tN[y] - tH[y]
                newTrade = c.get('tradeProfit', 0) * newMod // 100 if newMod > 0 else 0
                db += newTrade - c['tradeYield'][y]
                dmod = ymN[y] - ymH[y] + ((cyN[y] - cyH[y]) if c['capital'] else 0)
                now = base * mod // 100
                after = (base + db) * max(0, mod + dmod) // 100
                d.append(after - now)
                tot[y] += after - now
            h = sum(bN.get(self.building_class(b), 0) - bH.get(self.building_class(b), 0) for b in c['buildings'])
            h += hpuD * c.get('militaryUnits', 0) + (lchD if c['id'] == self.biggest else 0)
            happy[c['name']] = h
            # maintenance: each part with the player's modifier replaced, then the city's own modifier
            n100, d100 = c.get('maintNumCities100', 0), c.get('maintDistance100', 0)
            nNew = n100 * 100 / max(1, 100 + nm) * max(0, 100 + nm + nmD) / 100 if nmD else n100
            dNew = d100 * 100 / max(1, 100 + dm) * max(0, 100 + dm + dmD) / 100 if dmD else d100
            maint += (nNew - n100 + dNew - d100) * (100 + c.get('maintModifier', 0)) / 100 / 100
            per.append((c['name'], d))
        w = next((e for e in self.me.get('civicWhatIf', []) if e['civic'] == new), {})
        other = []
        for k in sorted(set(N) | set(H)):
            if k in HANDLED or any(k.startswith(m) for m in META): continue
            a, b = N.get(k), H.get(k)
            if a == b or (_empty(a) and _empty(b)): continue
            other.append(f"{k}: {('-' if _empty(b) else b)} -> {('-' if _empty(a) else a)}")
        wsD = int(N.get('iWorkerSpeedModifier') or 0) - int(H.get('iWorkerSpeedModifier') or 0)
        return dict(civic=new, option=opt, held=old, total=tot, perCity=per, happy=happy, maintenance=maint, workerSpeedDelta=wsD,
                    upkeepDelta=w.get('upkeepDelta'), anarchy=w.get('anarchy'), allowed=w.get('allowed', False), other=other)

    def worker_turns(self, delta):
        """For the builds workers can do now on the seat's city plots: (city, x, y, build, turns now, turns with the
        worker speed modifier changed by delta)."""
        mod = self.me.get('workerSpeedModifier', 0)
        out = []
        for c in self.cities:
            for p in c['plots']:
                for b in p.get('builds') or []:
                    if not b.get('now') or 'time' not in b: continue
                    base = base_rate(b['workRate'], mod)
                    if base is None: continue
                    out.append((c['name'], p['x'], p['y'], b['build'], b['turns'], build_turns(b['time'], scaled_rate(base, mod + delta))))
        return out

    def all_civics(self):
        out = []
        for e in self.me.get('civicWhatIf', []):
            out.append(self.civic(e['civic']))
        return out

    # ---------------------------------------------------------------- tiles
    def tile_rows(self, city):
        """For each plot of the city that is ours or unowned: the yield now, the improvement chain, and the builds."""
        rows = []
        for p in city['plots']:
            if p.get('owner') not in (self.S['game']['seat'], -1): continue
            rows.append(p)
        return rows
