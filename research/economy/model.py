#!/usr/bin/env python3
"""The economy's structure, computed from the rule records and from formulas read in the DLL source (code map),
and checked against a real game's state. No game is simulated.

usage: model.py <records.json> <state.json of the seat's turn>

Every formula names the DLL function it was read from (comments removed, codemap/tool/claims.py body ...):
  growth box          CvCity::growthThreshold: (BASE_CITY_GROWTH_THRESHOLD + CITY_GROWTH_MULTIPLIER x size) x speed growth %
  food eaten          FOOD_CONSUMPTION_PER_POPULATION per citizen
  Settler cost        CvPlayer::getProductionNeeded(unit) with iCost 0 plus getUnitExtraCost = getNewCityProductionValue
  Settler production  CvCity::getProductionDifference: hammers + max(0, food yield - food eaten) for a bFood unit
  city maintenance    CvCity::calculateDistanceMaintenanceTimes100 + calculateNumCitiesMaintenanceTimes100
  tile upgrades       CvPlot::doImprovementUpgrade, AICivicPolicy::improvementUpgradeStep, CvGame::getImprovementUpgradeTime
"""
import json, sys

R = json.load(open(sys.argv[1]))
S = json.load(open(sys.argv[2]))


def recs(k):
    X = R[k]
    return list(X.values()) if isinstance(X, dict) else X


def one(k, t):
    return next(r for r in recs(k) if r['Type'] == t)


DEF = {r['DefineName']: r.get('iDefineIntVal') for r in recs('Define')}
SPEED = one('GameSpeedInfo', 'GAMESPEED_' + S['game']['speed'].split('_')[-1])
WORLD = one('WorldInfo', 'WORLDSIZE_STANDARD')
HAND = one('HandicapInfo', 'HANDICAP_NOBLE')
ERA = one('EraInfo', 'ERA_ANCIENT')

print('== Food and growth')
EAT = DEF['FOOD_CONSUMPTION_PER_POPULATION']
box = lambda p: (DEF['BASE_CITY_GROWTH_THRESHOLD'] + DEF['CITY_GROWTH_MULTIPLIER'] * p) * SPEED['iGrowthPercent'] // 100
print(f"each citizen eats {EAT} food; the growth box at size p is {DEF['BASE_CITY_GROWTH_THRESHOLD']}+{DEF['CITY_GROWTH_MULTIPLIER']}p, x{SPEED['iGrowthPercent']}%: "
      + ', '.join(f'size {p}->{p + 1}: {box(p)}' for p in range(1, 7)))

print('\n== What a Settler costs')
B = {r['Type']: r for r in recs('BuildingInfo')}
construct = SPEED['iConstructPercent'] * ERA.get('iConstructPercent', 100) // 100
free = [(t, b['iCost']) for t, b in B.items() if b.get('FreeStartEra') == 'ERA_ANCIENT' and b.get('iCost', 0) > 0
        and any(x.get('BuildingType') == t for x in (one('CivilizationInfo', S['me']['civ']).get('Buildings') or [])) or t == 'BUILDING_SETTLEMENT_ESSENTIALS']
bld = sum(c * DEF.get('BUILDING_PRODUCTION_PERCENT', 100) // 100 * construct // 100 for t, c in free if t == 'BUILDING_SETTLEMENT_ESSENTIALS')
bld = bld * (100 + DEF['NEW_CITY_BUILDING_VALUE_MODIFIER']) // 100
city = DEF['ADVANCED_START_CITY_COST'] * SPEED['iGrowthPercent'] // 100
pop = sum(box(i) * DEF['ADVANCED_START_POPULATION_COST'] // 100 for i in range(1, DEF['INITIAL_CITY_POPULATION'] + 1))
SETTLER = bld + city + pop
print(f'free Settlement Essentials {bld} + city value {city} + {DEF["INITIAL_CITY_POPULATION"]} starting citizen(s) {pop} = {SETTLER} production, '
      f'the same as {SETTLER / (box(1) + box(2) + box(3)):.2f} x the food of growing a city from size 1 to 4 ({box(1) + box(2) + box(3)}).')
print('paid per turn with the city\'s hammers plus its whole food surplus; a city with +12 food and 3 hammers makes one in', round(SETTLER / 15), 'turns.')

print('\n== City maintenance (gold per turn): checked against the seat\'s real cities')
MAXD = 63 + 43 // 2   # plotDistance(0, 0, 63, 43) on the 64 x 44 map
pd = lambda a, b: max(abs(a[0] - b[0]), abs(a[1] - b[1])) + min(abs(a[0] - b[0]), abs(a[1] - b[1])) // 2


def civic_mods(civics):
    nm = dm = 0
    for c in civics:
        r = one('CivicInfo', c)
        nm += r.get('iNumCitiesMaintenanceModifier') or 0
        dm += r.get('iDistanceMaintenanceModifier') or 0
    return nm, dm


def maint100(n, pop, dist, nm, dm):
    """gold x 100 for one city: the two parts the DLL adds (colony and corporation parts are 0 here)."""
    ncp = 100 * (pop + 17) // 18
    ncp = ncp * WORLD['iNumCitiesMaintenancePercent'] // 100 * HAND['iNumCitiesMaintenancePercent'] // 100
    num = min(n * ncp, HAND['iMaxNumCitiesMaintenance'] * 100) * max(0, nm + 100) // 100
    d = 100 * (DEF['MAX_DISTANCE_CITY_MAINTENANCE'] * dist) * (pop + 7) // 10
    d = d * max(0, dm + 100) // 100 * WORLD['iDistanceMaintenancePercent'] // 100 * HAND['iDistanceMaintenancePercent'] // 100 // MAXD
    return num + d


cap = next(c for c in S['cities'] if c['capital'])
held = list(S['me']['civics'].values())
nm, dm = civic_mods(held)
ok = True
print(f'civics {", ".join(c[6:] for c in held)}: number-of-cities modifier {nm:+d}%, distance modifier {dm:+d}%')
for c in S['cities']:
    m = maint100(len(S['cities']), c['pop'], 0 if c['capital'] else pd((c['x'], c['y']), (cap['x'], cap['y'])), nm, dm) // 100
    ok &= (m == c['maintenance'])
    print(f"  {c['name'][-10:]:10s} pop {c['pop']} distance {0 if c['capital'] else pd((c['x'], c['y']), (cap['x'], cap['y']))}: formula {m}, game {c['maintenance']}")
print('formula reproduces the game for every city:', ok)

print('\ntotal maintenance of n cities of size 4 at typical distance 6 from the capital, and what the n-th city adds:')
for label, civs in (('Patriarch + Tablets (my start)', ['CIVIC_PATRIARCH', 'CIVIC_TABLETS']),
                    ('Oligarchy + Tribute + Slavery + Tablets', ['CIVIC_OLIGARCHY', 'CIVIC_TRIBUTE', 'CIVIC_SLAVERY', 'CIVIC_TABLETS']),
                    ('Standardized Tablets + Oligarchy', ['CIVIC_STANDARDIZED_TABLETS', 'CIVIC_OLIGARCHY'])):
    nmx, dmx = civic_mods(civs)
    tot = lambda n: (maint100(n, 4, 0, nmx, dmx) + (n - 1) * maint100(n, 4, 6, nmx, dmx)) / 100
    print(f'  {label}: nm {nmx:+d}% dm {dmx:+d}%  total ' + ', '.join(f'{n}: {tot(n):.1f}' for n in (2, 4, 6, 8, 12, 16)) +
          '  | n-th city adds ' + ', '.join(f'{n}: {tot(n) - tot(n - 1):.1f}' for n in (2, 4, 6, 8, 12, 16)))

print('\n== The improvement clock: a worked cottage\'s commerce over time')
IM = {r['Type']: r for r in recs('ImprovementInfo')}
stage = [('COTTAGE', IM['IMPROVEMENT_COTTAGE']), ('HAMLET', IM['IMPROVEMENT_HAMLET']), ('VILLAGE', IM['IMPROVEMENT_VILLAGE']), ('TOWN', IM['IMPROVEMENT_TOWN'])]
need = [r['iUpgradeTime'] * SPEED['iImprovementPercent'] // 100 * ERA.get('iImprovementPercent', 100) // 100 for _, r in stage[:3]]
yld = [r['YieldChanges'][2] for _, r in stage]
print(f'upgrade needs {need} progress units at stage 1, 2, 3 (UpgradeTime x {SPEED["iImprovementPercent"]}% speed); commerce added by stage {yld}; '
      f'progress per WORKED turn = (100 + civic upgrade-rate modifier) / 100 (an unworked tile gets none)')
mods = {c['Type']: c.get('iImprovementUpgradeRateModifier') for c in recs('CivicInfo') if c.get('iImprovementUpgradeRateModifier')}
print('civic upgrade-rate modifiers:', {k[6:]: v for k, v in sorted(mods.items(), key=lambda x: -x[1])})
for rate in (100, 150, 200, 250):
    t1, t2, t3 = [n * 100 / rate for n in need]
    cum = lambda t: sum(min(max(t - s, 0), e - s) * y for (s, e), y in zip(((0, t1), (t1, t1 + t2), (t1 + t2, t1 + t2 + t3), (t1 + t2 + t3, 1e9)), yld))
    print(f'  rate {rate}%: hamlet after {t1:.0f} worked turns, village after {t1 + t2:.0f}, town after {t1 + t2 + t3:.0f}; '
          f'commerce so far from one cottage tile after 100 / 150 / 200 / 250 worked turns: {cum(100):.0f} / {cum(150):.0f} / {cum(200):.0f} / {cum(250):.0f}')

print('\n== The capital\'s food capacity (its real tiles, worked best food first)')
centre = next(c for c in S['cities'] if c['capital'])
centre_plot = next(p for p in centre['plots'] if (p['x'], p['y']) == (centre['x'], centre['y']))
tiles = sorted((p['yield'][0] for p in centre['plots'] if (p['x'], p['y']) != (centre['x'], centre['y'])), reverse=True)
cityfood = centre_plot['yield'][0]
print('tile food, best first:', tiles[:12], '...')
print(f"city centre tile gives {cityfood} food; surplus at size p with the p best food tiles worked:")
cum, line = cityfood, []
for p in range(1, 13):
    cum += tiles[p - 1]
    line.append(f'{p}: {cum - EAT * p:+d} (box {box(p)}, {box(p) / max(1, cum - EAT * p):.0f} turns)')
print('  ' + '; '.join(line))

print('\n== A worked grass-river cottage tile (base 2/0/1), by stage, with and without Peasantry (records: improvement YieldChanges + civic ImprovementYieldChanges)')
base = [2, 0, 1]
peas = {x['ImprovementType']: x['ImprovementYields'] for x in one('CivicInfo', 'CIVIC_PEASANTRY')['ImprovementYieldChanges']}
print('stage      no Peasantry      Peasantry        extra food needed by the citizen (3)')
for name, r in stage:
    imp = [0, 0, r['YieldChanges'][2]]
    plain = [base[i] + imp[i] for i in range(3)]
    p = peas.get('IMPROVEMENT_' + name, [0, 0, 0])
    withp = [plain[i] + p[i] for i in range(3)]
    print(f'{name:9s}  {plain[0]}/{plain[1]}/{plain[2]} (sum {sum(plain)})     {withp[0]}/{withp[1]}/{withp[2]} (sum {sum(withp)})     food surplus of the worker: {plain[0] - EAT:+d} vs {withp[0] - EAT:+d}')
