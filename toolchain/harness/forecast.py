#!/usr/bin/env python3
"""Assault forecast: the chance that a set of attackers takes a plot, and what each side loses, from the game's own rules.

One fight (CvUnit::resolveCombat, followed round by round):
  the round's die (COMBAT_DIE_SIDES) against the defender's odds; the loser of a round takes the winner's damage
  (getCombatOdds' damage formula) unless it still has combat first strikes; first strikes are firstStrikes plus a
  uniform draw from 0..chanceFirstStrikes, for each side unless the other is immune, and both counts fall by one
  each round; an attacker that would die withdraws with its iWithdrawalProb; a defender whose damage would pass the
  attacker's combat limit is left at that limit and the fight ends. The result is the exact distribution of the
  outcome: attacker wins, defender wins, attacker withdraws, defender held at the limit, each with the survivors'
  hit points.
Collateral (CvUnit::collateralCombat), before the fight: up to min(defenders - 1, iCollateralDamageMaxUnits) units other
  than the chosen defender take COLLATERAL_COMBAT_DAMAGE x (collStr + f) / (theirBase + f) per cent of ... as the
  source computes it, up to the unit's iCollateralDamageLimit scaled the same way. The game picks the targets at
  random, weighted by their hit points; the forecast hits the healthiest (the most likely ones).
The defender (CvUnit::LFBisBetterDefenderThan, Lead From Behind with combat odds): the unit with the highest rank,
  rank = its own odds against the attacker + (value x 1/3)^2 x (odds - 990) when the attacker's combat limit is 100,
  value = +1 per experience tier (10, 20, 40, ...) + 5 with a general + 5 for a limited class + 2 for a healer.
  Foreign units' experience is not in the state: they are ranked with value 0 (an approximation).
Attack order: collateral units first (most collateral first), then at each fight the attacker with the best odds
  against the defender the game would pick. States (each defender's hit points) are kept with their probabilities;
  at most KEEP of the most likely are carried (as AI_assaultForecast does with 2048).

usage: forecast.py <records.json> <play dir> <n> <x> <y> <unit id>...   our units attacking the plot (x, y)
"""
import os, sys
from functools import lru_cache

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import combat as C

KEEP = 2048


_FIGHTS = {}


def _ukey(u):
    return (u['type'], tuple(sorted(u.get('promotions', []))), u.get('damage', 0), min(u.get('fortifyTurns', 0), 5), u.get('owner'),
            bool(u.get('barbarian')), bool(u.get('animal')), u.get('x'), u.get('y'))


def fight(CR, a, d, dplot):
    k = (_ukey(a), _ukey(d), tuple(sorted((x, str(y)) for x, y in dplot.items())) if dplot else None)
    if k not in _FIGHTS: _FIGHTS[k] = _fight(CR, a, d, dplot)
    return _FIGHTS[k]


def _fight(CR, a, d, dplot):
    """[(prob, outcome, attacker hp, defender hp)] for one fight; outcome in 'win' (defender dead), 'loss' (attacker
    dead), 'withdraw' (attacker withdrew), 'limit' (defender held at the combat limit)."""
    As, Af = CR.curr_str(a), CR.firepower(a)
    Ds, Df = CR.curr_str(d, dplot, a), CR.firepower(d, dplot, a)
    die = CR.DIE
    dodds = (die * Ds) // (As + Ds) if As + Ds > 0 else die
    sf = (Af + Df + 1) // 2
    dmgA = max(1, (CR.DAMAGE * (Df + sf)) // (Af + sf))
    dmgD = max(1, (CR.DAMAGE * (Af + sf)) // (Df + sf))
    AA, DA = CR.attrs(a), CR.attrs(d)
    # CvUnit::withdrawalProbability: the unit's own plus its promotions' iWithdrawalChange (0 for a land unit on water)
    wd = max(0, int(CR.R.rec(a['type']).get('iWithdrawalProb') or 0)
             + sum(int(CR.R.rec(p).get('iWithdrawalChange') or 0) for p in a.get('promotions', []))) / 100.0
    limit = AA['limit']
    pD = dodds / die
    aFSlo, aFShi = (0, 0) if DA['fsImmune'] else (AA['fs'], AA['fs'] + AA['cfs'])
    dFSlo, dFShi = (0, 0) if AA['fsImmune'] else (DA['fs'], DA['fs'] + DA['cfs'])
    MAX = CR.MAXHP

    @lru_cache(maxsize=None)
    def go(adam, ddam, afs, dfs):
        out = {}
        def add(k, p):
            if p > 0: out[k] = out.get(k, 0) + p
        # defender wins the round
        if afs == 0:
            if adam + dmgA >= MAX:
                add(('withdraw', MAX - adam, MAX - ddam), pD * wd)
                add(('loss', 0, MAX - ddam), pD * (1 - wd))
            else:
                for k, p in go(adam + dmgA, ddam, max(0, afs - 1), max(0, dfs - 1)).items(): add(k, pD * p)
        else:
            for k, p in go(adam, ddam, afs - 1, max(0, dfs - 1)).items(): add(k, pD * p)
        # attacker wins the round
        if dfs == 0:
            if min(MAX, ddam + dmgD) > limit:
                add(('limit', MAX - adam, MAX - limit) if limit < MAX else ('win', MAX - adam, 0), 1 - pD)
            elif ddam + dmgD >= MAX:
                add(('win', MAX - adam, 0), 1 - pD)
            else:
                for k, p in go(adam, ddam + dmgD, max(0, afs - 1), max(0, dfs - 1)).items(): add(k, (1 - pD) * p)
        else:
            for k, p in go(adam, ddam, max(0, afs - 1), dfs - 1).items(): add(k, (1 - pD) * p)
        return out

    res = {}
    na, nd = aFShi - aFSlo + 1, dFShi - dFSlo + 1
    for afs in range(aFSlo, aFShi + 1):
        for dfs in range(dFSlo, dFShi + 1):
            for k, p in go(a.get('damage', 0), d.get('damage', 0), afs, dfs).items():
                res[k] = res.get(k, 0) + p / (na * nd)
    return [(p, k[0], k[1], k[2]) for k, p in res.items()]


def collateral(CR, a, d):
    """The damage CvUnit::collateralCombat leaves on unit d (a dict), attacker a: d's new damage. As the source: strengths
    are base strengths (the record's iCombat); promotions add a percentage to the damage (iCollateralDamageChange) and
    protect against it (iCollateralDamageProtection)."""
    R = CR.R
    r, rd = R.rec(a['type']), R.rec(d['type'])
    extra = sum(int(R.rec(pz).get('iCollateralDamageChange') or 0) for pz in a.get('promotions', []))
    cs = CR.attrs(a)['base'] * int(r.get('iCollateralDamage') or 0) // 100
    cur = d.get('damage', 0)
    if cs == 0 and extra == 0: return cur
    comb = r.get('Combat')
    for e in rd.get('UnitCombatCollateralImmunes') or []:
        if isinstance(e, dict) and e.get('UnitCombatType') == comb and e.get('bUnitCombatCollateralImmune', True): return cur
    ts = CR.attrs(d)['base']
    f = (cs + ts + 1) // 2
    dmg = (int(R.rec('COLLATERAL_COMBAT_DAMAGE').get('iDefineIntVal') or 0) * (cs + f)) // (ts + f)
    prot = sum(int(R.rec(pz).get('iCollateralDamageProtection') or 0) for pz in d.get('promotions', []))
    dmg = dmg * (100 + extra) * max(0, 100 - prot) // 100 // 100
    lim = int(r.get('iCollateralDamageLimit') or 0) * CR.MAXHP // 100
    mx = min(lim, (lim * (cs + f)) // (ts + f))
    return max(cur, min(cur + max(0, dmg), mx))


def lfb_rank(CR, d, a, dplot, value):
    o = 1000 - CR.odds(a, d, dplot)
    if CR.attrs(a)['limit'] == CR.MAXHP:
        adj = (value * 1) ** 2 * (o - 990) // 9
        return o + adj + 10000
    return o


def unit_value(u):
    v = 0
    xp, tier = u.get('xp'), 10
    if xp is not None:
        while xp >= tier: v += 1; tier *= 2
    if u.get('leader'): v += 5
    return v


def assault(CR, attackers, defenders, dplot, keep=KEEP):
    """dict(capture, attackers_lost (expected), defenders_killed (expected), order) for our attackers (unit dicts with
    damage) against the defenders (unit dicts) on dplot, each attacker attacking once."""
    att = sorted(attackers, key=lambda a: -int(CR.R.rec(a['type']).get('iCollateralDamage') or 0))
    coll = [a for a in att if int(CR.R.rec(a['type']).get('iCollateralDamage') or 0) > 0]
    rest = [a for a in att if a not in coll]
    states = {tuple(d.get('damage', 0) for d in defenders): 1.0}   # defender damages (100 = dead)
    lost = 0.0
    order = []
    MAX = CR.MAXHP
    for step in range(len(att)):
        new = {}
        for st, p in states.items():
            alive = [i for i, dm in enumerate(st) if dm < MAX]
            if not alive: new[st] = new.get(st, 0) + p; continue
            ds = [dict(defenders[i], damage=st[i]) for i in alive]
            # the attacker: a collateral unit while any is left, else the best odds against the defender it would meet
            pool = coll if coll else rest
            if not pool: new[st] = new.get(st, 0) + p; continue
            def best_def(a):
                return max(range(len(ds)), key=lambda j: lfb_rank(CR, ds[j], a, dplot, unit_value(ds[j])))
            a = pool[0] if coll else max(pool, key=lambda a: CR.odds(a, ds[best_def(a)], dplot))
            j = best_def(a)
            st2 = list(st)
            if int(CR.R.rec(a['type']).get('iCollateralDamage') or 0) > 0:
                others = sorted([i for i in alive if i != alive[j]], key=lambda i: st2[i])   # healthiest first
                n = min(len(alive) - 1, int(CR.R.rec(a['type']).get('iCollateralDamageMaxUnits') or 0))
                for i in others[:n]: st2[i] = collateral(CR, a, dict(defenders[i], damage=st2[i]))
            dj = dict(defenders[alive[j]], damage=st2[alive[j]])
            for q, outc, ahp, dhp in fight(CR, a, dj, dplot):
                s3 = list(st2); s3[alive[j]] = MAX - dhp
                if outc == 'loss': lost += p * q
                k = tuple(s3); new[k] = new.get(k, 0) + p * q
        # this step's attacker is spent in every state (one attack each)
        if coll: order.append(coll.pop(0)['type'])
        elif rest:
            # the attacker used most often across states leaves the pool (greedy order; the same unit in nearly all states)
            a_used = max(rest, key=lambda a: CR.attrs(a)['base'] * (100 - a.get('damage', 0)))
            order.append(a_used['type']); rest.remove(a_used)
        states = dict(sorted(new.items(), key=lambda kv: -kv[1])[:keep])
        tot = sum(states.values())
        if tot > 0 and tot < 0.999: states = {k: v / tot for k, v in states.items()}   # renormalise what was kept
    capture = sum(p for st, p in states.items() if all(dm >= MAX for dm in st))
    killed = sum(p * sum(1 for dm in st if dm >= MAX) for st, p in states.items())
    return dict(capture=capture, attackers_lost=lost, defenders_killed=killed, order=order)


def main():
    import play_screens as P
    rec, d, n, x, y = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    ids = {int(v) for v in sys.argv[6:]}
    R = P.Rules(rec); S = P.load_state(d, n); CR = C.Rules(R)
    seat = S['game']['seat']
    att = [dict(u, owner=seat) for u in S['units'] if u['id'] in ids]
    ds0 = [u for u in S['foreignUnits'] if (u['x'], u['y']) == (x, y)]
    pl = C.plot_of(S, R, x, y, ds0[0]['owner'] if ds0 else -1, (att[0]['x'], att[0]['y']) if att else None)
    ds = [u for u in ds0 if C.can_defend(R, u, pl['water'])]
    r = assault(CR, att, ds, pl)
    print(f"{len(att)} attackers against {len(ds)} defenders at ({x},{y}): capture {r['capture']:.1%}, expected attackers lost {r['attackers_lost']:.1f}, "
          f"defenders killed {r['defenders_killed']:.1f}")


if __name__ == '__main__':
    main()
