#!/usr/bin/env python3
"""The game's combat odds, computed from the records: a port of this DLL's CvUnit::maxCombatStr, currCombatStr,
currFirepower, getCombatOdds and the Lead-From-Behind odds (LFBgetCombatOdds, LFBlookupCombatOdds with its 16-wide
interpolation, LFBcalculateCombatOdds), so that odds can be had for any unit type, promotions, health and plot,
including units not built yet.

A fighter is a dict: type (UNIT_...), promotions [PROMOTION_...], damage (0..100), fortifyTurns, owner (player id),
barbarian, animal, plot: dict(terrain, feature, hills, improvement, owner_team_friendly, city_defense (the city's
getDefenseModifier, or None), city_defense_nb (without buildings), is_city, river_crossing (attacker crosses a river
into it), amphibious (attacker attacks from water), water).

usage: combat.py check <records.json> <combatcheck reply file> <state.json>   compare with the game's own odds
"""
import json, math, os, sys
from functools import lru_cache

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)


def lst(v):
    return v if isinstance(v, list) else []


class Rules:
    def __init__(self, R, handicap='HANDICAP_NOBLE'):
        self.R = R
        d = lambda k: int(R.rec(k).get('iDefineIntVal') or 0)
        self.DIE, self.DAMAGE = d('COMBAT_DIE_SIDES'), d('COMBAT_DAMAGE')
        self.FORT, self.MAXFORT = d('FORTIFY_MODIFIER_PER_TURN'), d('MAX_FORTIFY_TURNS')
        self.HILLS, self.RIVER, self.AMPHIB = d('HILLS_EXTRA_DEFENSE'), d('RIVER_ATTACK_MODIFIER'), d('AMPHIB_ATTACK_MODIFIER')
        self.MAXHP, self.CITY_BARB = d('MAX_HIT_POINTS'), d('CITY_BARBARIAN_DEFENSE_MODIFIER')
        self._odds_cache = {}
        h = R.rec(handicap)
        self.animal_h, self.animal_ai = int(h.get('iAnimalBonus') or 0), int(h.get('iAIAnimalBonus') or 0)
        self.barb_h, self.barb_ai = int(h.get('iBarbarianBonus') or 0), int(h.get('iAIBarbarianBonus') or 0)

    # ------------------------------------------------------------------ unit attributes (unit info + promotions)
    def attrs(self, u):
        key = (u['type'], tuple(sorted(u.get('promotions', []))))
        return self._attrs(key)

    @lru_cache(maxsize=None)
    def _attrs(self, key):
        t, proms = key
        r = self.R.rec(t)
        a = dict(base=int(r.get('iCombat') or 0), combat=r.get('Combat'), cls=r.get('Class'), domain=r.get('Domain'),
                 extra=0, cityDef=int(r.get('iCityDefense') or 0), cityAtt=int(r.get('iCityAttack') or 0),
                 hillsDef=int(r.get('iHillsDefense') or 0), hillsAtt=int(r.get('iHillsAttack') or 0),
                 featDef={}, featAtt={}, terrDef={}, terrAtt={}, ucMod={}, domMod={}, clsAtt={}, clsDef={},
                 fs=int(r.get('iFirstStrikes') or 0), cfs=int(r.get('iChanceFirstStrikes') or 0),
                 fsImmune=bool(r.get('bFirstStrikeImmune')), limit=int(r.get('iCombatLimit') or 0),
                 noDef=bool(r.get('bNoDefensiveBonus')), animalMod=int(r.get('iAnimalCombat') or 0), river=False, amphib=False,
                 ignoreBld=bool(r.get('bIgnoreBuildingDefense')), onlyDef=bool(r.get('bOnlyDefensive')), kamikaze=0)
        def add(dct, k, v): dct[k] = dct.get(k, 0) + int(v or 0)
        for e in lst(r.get('FeatureDefenses')): add(a['featDef'], e['FeatureType'], e.get('iFeatureDefense'))
        for e in lst(r.get('FeatureAttacks')): add(a['featAtt'], e['FeatureType'], e.get('iFeatureAttack'))
        for e in lst(r.get('TerrainDefenses')): add(a['terrDef'], e['TerrainType'], e.get('iTerrainDefense'))
        for e in lst(r.get('TerrainAttacks')): add(a['terrAtt'], e['TerrainType'], e.get('iTerrainAttack'))
        for e in lst(r.get('UnitCombatMods')): add(a['ucMod'], e['UnitCombatType'], e.get('iUnitCombatMod'))
        for e in lst(r.get('DomainMods')): add(a['domMod'], e['DomainType'], e.get('iDomainMod'))
        for e in lst(r.get('UnitClassAttackMods')): add(a['clsAtt'], e['UnitClassType'], e.get('iUnitClassMod'))
        for e in lst(r.get('UnitClassDefenseMods')): add(a['clsDef'], e['UnitClassType'], e.get('iUnitClassMod'))
        immune = 0
        for p in proms:
            q = self.R.rec(p)
            a['extra'] += int(q.get('iCombatPercent') or 0)
            a['cityDef'] += int(q.get('iCityDefense') or 0); a['cityAtt'] += int(q.get('iCityAttack') or 0)
            a['hillsDef'] += int(q.get('iHillsDefense') or 0); a['hillsAtt'] += int(q.get('iHillsAttack') or 0)
            a['fs'] += int(q.get('iFirstStrikesChange') or 0); a['cfs'] += int(q.get('iChanceFirstStrikesChange') or 0)
            a['kamikaze'] += int(q.get('iKamikazePercent') or 0)
            if q.get('bImmuneToFirstStrikes'): immune += 1
            if q.get('bRiver'): a['river'] = True
            if q.get('bAmphib'): a['amphib'] = True
            for e in lst(q.get('FeatureDefenses')): add(a['featDef'], e['FeatureType'], e.get('iFeatureDefense'))
            for e in lst(q.get('FeatureAttacks')): add(a['featAtt'], e['FeatureType'], e.get('iFeatureAttack'))
            for e in lst(q.get('TerrainDefenses')): add(a['terrDef'], e['TerrainType'], e.get('iTerrainDefense'))
            for e in lst(q.get('TerrainAttacks')): add(a['terrAtt'], e['TerrainType'], e.get('iTerrainAttack'))
            for e in lst(q.get('UnitCombatMods')): add(a['ucMod'], e['UnitCombatType'], e.get('iUnitCombatMod'))
            for e in lst(q.get('DomainMods')): add(a['domMod'], e['DomainType'], e.get('iDomainMod'))
        a['fs'], a['cfs'] = max(0, a['fs']), max(0, a['cfs'])
        a['fsImmune'] = a['fsImmune'] or immune > 0
        a['fortifyable'] = a['base'] > 0 and not a['noDef'] and a['domain'] in ('DOMAIN_LAND', 'DOMAIN_IMMOBILE')
        return a

    # ------------------------------------------------------------------ CvUnit::maxCombatStr
    def max_str(self, d, plot=None, att=None):
        """maxCombatStr of d on plot against att (both None: the attacker's own strength)."""
        A = self.attrs(d)
        if A['base'] == 0: return 0
        m = A['extra']
        if att is not None:
            B = self.attrs(att)
            if d.get('animal'): m += self.animal_h if att.get('human') else self.animal_ai
            if att.get('animal'): m -= self.animal_h if d.get('human') else self.animal_ai
            if d.get('barbarian'): m += self.barb_h if att.get('human') else self.barb_ai
            if att.get('barbarian'): m -= self.barb_h if d.get('human') else self.barb_ai
        if plot is not None:
            if not A['noDef']:
                m += self.plot_defense(plot, B['ignoreBld'] if att is not None else A['ignoreBld'])
            if A['fortifyable']: m += min(d.get('fortifyTurns', 0), self.MAXFORT) * self.FORT
            if plot.get('is_city'): m += A['cityDef']
            if plot.get('hills'): m += A['hillsDef']
            if plot.get('feature'): m += A['featDef'].get(plot['feature'], 0)
            else: m += A['terrDef'].get(plot.get('terrain'), 0)
        if att is not None and plot is not None:
            t = 0
            if plot.get('is_city'):
                t -= B['cityAtt']
                if att.get('barbarian'): t += self.CITY_BARB
            if plot.get('hills'): t -= B['hillsAtt']
            if plot.get('feature'): t -= B['featAtt'].get(plot['feature'], 0)
            else: m -= B['terrAtt'].get(plot.get('terrain'), 0)      # the DLL adds this one to iModifier directly
            t += A['clsDef'].get(B['cls'], 0)
            t -= B['clsAtt'].get(A['cls'], 0)
            if B['combat']: t += A['ucMod'].get(B['combat'], 0)
            if A['combat']: t -= B['ucMod'].get(A['combat'], 0)
            t += A['domMod'].get(B['domain'], 0)
            t -= B['domMod'].get(A['domain'], 0)
            if att.get('animal'): t += A['animalMod']
            if d.get('animal'): t -= B['animalMod']
            if not B['river'] and plot.get('river_crossing'): t -= self.RIVER
            if not B['amphib'] and plot.get('amphibious'): t -= self.AMPHIB
            t += B['kamikaze']
            m += t
        c = A['base'] * (m + 100) if m > 0 else (A['base'] * 10000) // (100 - m)
        return max(1, c)

    def plot_defense(self, plot, ignore_building):
        """CvPlot::defenseModifier: terrain or feature, hills, a friendly improvement, the city."""
        R = self.R
        m = int(R.rec(plot['feature']).get('iDefense') or 0) if plot.get('feature') else int(R.rec(plot.get('terrain')).get('iDefense') or 0)
        if plot.get('hills'): m += self.HILLS
        if plot.get('improvement') and plot.get('improvement_friendly'):
            m += int(R.rec(plot['improvement']).get('iDefenseModifier') or 0)
        if plot.get('is_city'):
            m += (plot.get('city_defense_nb') if ignore_building else plot.get('city_defense')) or 0
        return m

    def curr_str(self, u, plot=None, att=None):
        return self.max_str(u, plot, att) * (self.MAXHP - u.get('damage', 0)) // self.MAXHP

    def firepower(self, u, plot=None, att=None):
        return (self.max_str(u, plot, att) + self.curr_str(u, plot, att) + 1) // 2

    # ------------------------------------------------------------------ getCombatOdds (LFB)
    def odds(self, a, d, dplot):
        """Per mille, the attacker's chance to win (getCombatOdds; withdrawal not counted, as in the game). Memoized on what
        the result depends on: each unit's type, promotions, damage, fortify turns, owner, barbarian and animal flags, and
        the plot."""
        k = (_ukey(a), _ukey(d), tuple(sorted((x, str(y)) for x, y in dplot.items())) if dplot else None)
        c = self._odds_cache.get(k)
        if c is None:
            c = self._odds_cache[k] = self._odds(a, d, dplot)
        return c

    def _odds(self, a, d, dplot):
        As, Af = self.curr_str(a), self.firepower(a)
        Ds, Df = self.curr_str(d, dplot, a), self.firepower(d, dplot, a)
        if As + Ds <= 0: return None
        dodds = (self.DIE * Ds) // (As + Ds)
        if dodds == 0: return 1000
        aodds = self.DIE - dodds
        if aodds == 0: return 0
        sf = (Af + Df + 1) // 2
        dmgA = max(1, (self.DAMAGE * (Df + sf)) // (Af + sf))
        dmgD = max(1, (self.DAMAGE * (Af + sf)) // (Df + sf))
        AA, DA = self.attrs(a), self.attrs(d)
        hitlimit = self.MAXHP - AA['limit']
        dhp, ahp = self.MAXHP - d.get('damage', 0), self.MAXHP - a.get('damage', 0)
        nA = (max(0, dhp - hitlimit) + dmgD - 1) // dmgD
        nD = (ahp + dmgA - 1) // dmgA
        aL = 0 if DA['fsImmune'] else AA['fs']; aH = 0 if DA['fsImmune'] else AA['fs'] + AA['cfs']
        dL = 0 if AA['fsImmune'] else DA['fs']; dH = 0 if AA['fsImmune'] else DA['fs'] + DA['cfs']
        return lfb_odds(aL, aH, dL, dH, nA, nD, aodds, self.DIE)


def can_defend(R, u, water):
    """CvUnit::canDefend on a plot: a unit that can fight, in its own domain (LAND_UNITS_CAN_ATTACK_WATER_CITIES 0 in
    this mod: a ship in a land city does not defend it, nor a land unit at sea)."""
    r = R.rec(u['type'])
    if not int(r.get('iCombat') or 0): return False
    if r.get('bCanMoveAllTerrain'): return True
    if int(R.rec('LAND_UNITS_CAN_ATTACK_WATER_CITIES').get('iDefineIntVal') or 0): return True
    dom = r.get('Domain')
    return (dom == 'DOMAIN_SEA') == bool(water) if dom in ('DOMAIN_SEA', 'DOMAIN_LAND', 'DOMAIN_IMMOBILE') else False


def _ukey(u):
    return (u['type'], tuple(sorted(u.get('promotions', []))), u.get('damage', 0), min(u.get('fortifyTurns', 0), 5), u.get('owner'),
            bool(u.get('barbarian')), bool(u.get('animal')), bool(u.get('human')))


EXTRA, STEP = 32, 16


def _binom(n, k):
    return math.comb(n, k)


@lru_cache(maxsize=None)
def lfb_calc(fs, nA, nD, aodds, die):
    """LFBcalculateCombatOdds (floats as the DLL's: single precision is not reproduced, see check)."""
    import numpy as np
    f32 = np.float32
    p = f32(aodds) / f32(die)
    q = f32(1.0) - p
    maxr = nA + nD - 1
    odds = 0
    if fs > 0:
        for i3 in range(fs + 1):
            ev = f32(_binom(fs, i3)) * f32(p ** i3) * f32(q ** (fs - i3))
            if i3 >= nA: after = f32(1)
            else:
                after = f32(0)
                for i4 in range(nA - i3, maxr - i3 + 1):
                    after += f32(_binom(maxr - i3, i4)) * f32(p ** i4) * f32(q ** ((maxr - i3) - i4))
            odds += int(f32(1000.0) * ev * after * f32(EXTRA) + f32(0.5))
    else:
        fsn = -fs
        for i3 in range(fsn + 1):
            if i3 < nD:
                ev = f32(_binom(fsn, i3)) * f32(q ** i3) * f32(p ** (fsn - i3))
                after = f32(0)
                for i4 in range(nA, maxr - i3 + 1):
                    after += f32(_binom(maxr - i3, i4)) * f32(p ** i4) * f32(q ** ((maxr - i3) - i4))
                odds += int(f32(1000.0) * ev * after * f32(EXTRA) + f32(0.5))
    return odds


def lfb_lookup(fs, nA, nD, aodds, die):
    lo = aodds // STEP
    lov = lo * STEP
    o = 0 if lo == 0 else lfb_calc(fs, nA, nD, lov, die)
    if lov < aodds:
        hi = lfb_calc(fs, nA, nD, lov + STEP, die)
        o += ((aodds - lov) * (hi - o)) // STEP
    return o


def lfb_odds(aL, aH, dL, dH, nA, nD, aodds, die):
    if nA == 0: return 1000
    if nD == 0: return 0
    dodds = die - aodds
    flip = aodds > dodds
    o = 0
    for i in range(aL, aH + 1):
        for j in range(dL, dH + 1):
            fs = i - j
            o += lfb_lookup(-fs, nD, nA, dodds, die) if flip else lfb_lookup(fs, nA, nD, aodds, die)
    o //= ((aH - aL + 1) * (dH - dL + 1))
    o = (o + EXTRA // 2) // EXTRA
    return 1000 - o if flip else o


# ------------------------------------------------------------------ plots from the state
DIRS = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]   # DirectionTypes: N, NE, E, ... (y grows north)


def plot_of(S, R, x, y, defender_owner, att_xy=None, att_water=False):
    """The defender's plot as combat.py wants it, from the state's map (and foreign city defence when seen). att_xy: the
    attacker's plot, for the river crossing (CvPlot::isRiverCrossing from the attacker's plot, adjacent only) and an
    amphibious attack (from water onto land)."""
    m = {(p[0], p[1]): p for p in S['map']['plots']}
    p = m.get((x, y))
    if p is None: return None
    W, Hh = S['map'].get('w', 10 ** 6), S['map'].get('h', 10 ** 6)
    terrain = 'TERRAIN_' + p[2] if not p[2].startswith('TERRAIN_') else p[2]
    feature = ('FEATURE_' + p[4]) if p[4] else None
    imp = ('IMPROVEMENT_' + p[7]) if p[7] else None
    owner = p[9]
    city = next((c for c in S['cities'] if (c['x'], c['y']) == (x, y)), None)
    fcity = next((c for c in S['foreignCities'] if (c['x'], c['y']) == (x, y)), None)
    friendly = owner < 0 or owner == defender_owner              # CvTeam::isFriendlyTerritory, teams taken as players
    ir = R.rec(imp) if imp else {}
    # CvPlot::isCity(true, team): an improvement that acts as a city counts for a friendly defender
    acts = bool(imp and ir.get('bActsAsCity') and ((owner < 0 and ir.get('bOutsideBorders')) or (owner >= 0 and owner == defender_owner)))
    out = dict(terrain=terrain, feature=feature, hills=p[3] == 'h', improvement=imp, improvement_friendly=friendly,
               is_city=bool(city or fcity) or acts, water=p[3] == 'w', river_crossing=False, amphibious=False)
    if att_xy is not None:
        dx, dy = x - att_xy[0], y - att_xy[1]
        if S['map'].get('wrapX'): dx = (dx + W // 2) % W - W // 2
        if S['map'].get('wrapY'): dy = (dy + Hh // 2) % Hh - Hh // 2
        a = m.get(tuple(att_xy))
        if (dx, dy) in DIRS and a is not None and len(a) > 20:
            out['river_crossing'] = bool(a[20] & (1 << DIRS.index((dx, dy))))
        if a is not None and a[3] == 'w' and p[3] != 'w': out['amphibious'] = True
    if city: out['city_defense'], out['city_defense_nb'] = city.get('defense', 0), city.get('defenseNoBuildings', city.get('defense', 0))
    if fcity: out['city_defense'], out['city_defense_nb'] = fcity.get('defense'), fcity.get('defenseNoBuildings', fcity.get('defense'))
    return out


def compare(R, S, J):
    """(pairs compared, [mismatches]) between the game's combatcheck answer J and this model, on the state S."""
    CR = Rules(R)
    U = dict(enumerate(J['units']))
    bad, n = [], 0
    for ai, di, godds, aS, aF, dS, dF in J['pairs']:
        a, d = U[ai], U[di]
        pl = plot_of(S, R, d['x'], d['y'], d['owner'], (a['x'], a['y']))
        if pl is None: continue
        n += 1
        mine = (CR.curr_str(a), CR.firepower(a), CR.curr_str(d, pl, a), CR.firepower(d, pl, a), CR.odds(a, d, pl))
        if mine != (aS, aF, dS, dF, godds): bad.append((a['type'], (a['x'], a['y']), d['type'], (d['x'], d['y']), (aS, aF, dS, dF, godds), mine))
    return n, bad


def parse_reply(txt):
    i = txt.find('{"units":')
    if i < 0: return None
    depth = 0
    for j in range(i, len(txt)):
        if txt[j] == '{': depth += 1
        elif txt[j] == '}':
            depth -= 1
            if depth == 0: return json.loads(txt[i:j + 1])
    return None


def check(rec, reply, state):
    import play_screens as P
    R = P.Rules(rec)
    S = json.load(open(state, encoding='latin-1'))
    J = parse_reply(open(reply, encoding='latin-1').read())
    n, bad = compare(R, S, J)
    print(f"{n} pairs, {n - len(bad)} exact")
    for b in bad[:15]: print('  ', b)
    return bad


if __name__ == '__main__':
    if sys.argv[1] == 'check': check(*sys.argv[2:5])
