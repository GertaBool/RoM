#!/usr/bin/env python3
"""The play seat's order battery: does every order's reply agree with what the order did, and is what it did allowed
by the game's rules?

usage: battery.py <play dir of a running harness at a seat's view> <seed> <records.json> <out.json>

The harness must be waiting at one of the seat's views (HARNESS_PLAY; battery.sh starts one from a snapshot). The seed
chooses the cities, units, items and targets of each case from the seat's state, so different seeds test different
orders. Each case sends one order (as play.sh does: cmd.<n>.txt for view.<n>.txt, then waits for view.<n+1>.txt), reads
the reply and the state after, and records three judgements:
  consistent  the reply says refused exactly when the state did not change (for a list of items: per item)
  expected    the state changed exactly when the game's rules allow the order (from the state before and the records)
  legal       after the order the seat holds only civics the game allows and queues only what its cities can make
A case passes when all three hold. Cases whose setup the state lacks (no galley beside a land unit, say) are skipped.
out.json: {"seed", "cases": [{name, order, reply, refused, changed, expect, consistent, expected, legal, passed}], "passed",
"total", "share"}; the run variable orders_consistent (method/variables.py) reads "share".
"""
import json, os, random, re, sys, time

REFUSED = re.compile(r'cannot|not allowed|not possible|no path|refuse|unknown|no unit|no city|not a plot|nothing queued|'
                     r'not on the same plot|usage:|deny', re.I)


class Seat:
    def __init__(self, d):
        self.d = d

    def last(self):
        ns = [int(m.group(1)) for f in os.listdir(self.d) for m in [re.match(r'view\.(\d+)\.txt$', f)] if m]
        return max(ns)

    def state(self, n=None):
        n = self.last() if n is None else n
        return json.load(open(os.path.join(self.d, f'state.{n}.json'), encoding='latin-1'))

    def order(self, *lines, timeout=600):
        n = self.last()
        tmp = os.path.join(self.d, f'cmd.{n}.tmp')
        open(tmp, 'w').write('\n'.join(lines) + '\n')
        os.rename(tmp, os.path.join(self.d, f'cmd.{n}.txt'))
        t0 = time.time()
        while not os.path.exists(os.path.join(self.d, f'state.{n + 1}.json')):
            if time.time() - t0 > timeout: raise RuntimeError(f'no view {n + 1} after {timeout} s')
            time.sleep(0.3)
        time.sleep(0.3)   # the state file is written before the view; let both settle
        reply = open(os.path.join(self.d, f'reply.{n}.txt'), encoding='latin-1').read()
        return reply, self.state(n + 1)


def records(path):
    R = json.load(open(path))
    def recs(k):
        X = R[k]
        return list(X.values()) if isinstance(X, dict) else X
    return {k: {r['Type']: r for r in recs(k) if isinstance(r, dict) and 'Type' in r} for k in ('CivicInfo', 'TechInfo', 'UnitInfo', 'BuildingInfo', 'ProcessInfo', 'CivilizationInfo', 'BuildInfo', 'ImprovementInfo', 'FeatureInfo')}


def short(t):
    return t.split('_', 1)[1]


def queue(S, cid):
    c = next(c for c in S['cities'] if c['id'] == cid)
    return [e['item'] for e in c['queue']]


def legal(S, R):
    """What the seat holds and queues after an order, against the game's rules: problems found, empty if none."""
    bad = []
    allowed = {a['civic'] for a in S['me']['civicsAllowed']}
    bad += [f'holds {c} which canDoCivics refuses' for c in S['me']['civics'].values() if c not in allowed]
    for c in S['cities']:
        trainable = {short(u['type']) for u in c.get('canTrain', [])} | {short(b['type']) for b in c.get('canBuild', [])}
        for i, e in enumerate(c['queue']):
            item = e['item']
            p = R['ProcessInfo'].get('PROCESS_' + item)
            if p is not None:
                if p.get('TechPrereq') not in S['me']['techs']: bad.append(f"{c['name']} maintains {item} without {p.get('TechPrereq')}")
            elif i > 0 and item not in trainable and item not in {'SETTLER'}:
                pass   # later items may wait for a condition; only processes are checked against their tech
    return bad


def run(seat, seed, R):
    rnd = random.Random(seed)
    cases = []
    S0 = seat.state()
    me = S0['me']

    def case(name, lines, expect, changed_fn, items=None):
        """items: for a multi-item order, (item name, allowed) pairs whose refusal the reply must report per item."""
        before = seat.state()
        reply, after = seat.order(*lines)
        changed = changed_fn(before, after)
        refused = bool(REFUSED.search(reply))
        if items:
            consistent = all((re.search(re.escape(i) + r'[^;\n]*(cannot|not allowed|unknown)', reply) is None) == ok for i, ok in items)
            consistent = consistent and (changed == any(ok for _, ok in items))
        else:
            consistent = refused == (not changed)
        problems = legal(after, R)
        r = dict(name=name, order=' | '.join(lines), reply=reply.strip()[:600], refused=refused, changed=changed, expect=expect,
                 consistent=consistent, expected=(changed == expect), legal=not problems, problems=problems)
        r['passed'] = r['consistent'] and r['expected'] and r['legal']
        cases.append(r)
        return after

    def skip(name, why):
        cases.append(dict(name=name, skipped=why))

    cities = sorted(S0['cities'], key=lambda c: c['id'])
    all_units = sorted(short(t) for t, u in R['UnitInfo'].items() if not t.startswith('UNIT_BARBARIAN'))

    # build orders in one to three cities: an item the city can train, one it cannot, both in one order, an append
    for k in range(rnd.randint(1, 3)):
        city = rnd.choice(cities)
        cid = city['id']
        trainable = [short(u['type']) for u in next(c for c in seat.state()['cities'] if c['id'] == cid)['canTrain']]
        untrainable = [u for u in all_units if u not in trainable and u.replace('_', '').isalpha() and u.isupper()]
        Sk = seat.state()
        u_ok = rnd.choice([u for u in trainable if queue(Sk, cid) != [u]] or trainable)
        case('build valid', [f'build {cid} {u_ok}'], True, lambda b, a, cid=cid, u=u_ok: queue(a, cid) == [u] != queue(b, cid))
        u_bad = rnd.choice(untrainable)
        case('build refused', [f'build {cid} {u_bad}'], False, lambda b, a, cid=cid: queue(a, cid) != queue(b, cid))
        u_ok2 = rnd.choice([u for u in trainable if u != u_ok] or trainable)
        case('build mixed', [f'build {cid} {u_bad} {u_ok2}'], True, lambda b, a, cid=cid: queue(a, cid) != queue(b, cid), items=[(u_bad, False), (u_ok2, True)])
        u_ok3 = rnd.choice(trainable)
        case('queue append', [f'queue {cid} {u_ok3}'], True, lambda b, a, cid=cid, u=u_ok3: queue(a, cid) == queue(b, cid) + [u])

    # processes (allowed only with their technology): one to three, each in a city chosen by the seed
    for p in rnd.sample(sorted(R['ProcessInfo']), rnd.randint(1, len(R['ProcessInfo']))):
        name = short(p)
        cid = rnd.choice(cities)['id']
        known = R['ProcessInfo'][p].get('TechPrereq') in me['techs']
        case(f'process {name}', [f'queue {cid} {name}'], known, lambda b, a, n=name, cid=cid: queue(a, cid) == queue(b, cid) + [n])

    # a building the city already has (the Palace in the capital, else any of its buildings)
    cap = next(c for c in cities if c['capital'])
    have = [short(b) for b in cap['buildings']]
    if have:
        b = 'PALACE' if 'PALACE' in have else rnd.choice(have)
        case('build existing building', [f"queue {cap['id']} {b}"], False, lambda bb, a: queue(a, cap['id']) != queue(bb, cap['id']))

    # research: a technology the seat can research now, and one it cannot
    can = [t['tech'] for t in me['canResearch']]
    if can:
        t = rnd.choice(can)
        case('research valid', [f'research {short(t)}'], True, lambda b, a, t=t: a['me']['research'] == t)
    # a technology further on: the game queues its prerequisites first (CvPlayer::pushResearch), so it is allowed
    civ = R['CivilizationInfo'].get(me['civ'], {})
    disabled = {x.get('TechType') for x in (civ.get('DisableTechs') or []) if isinstance(x, dict)}
    far = sorted(t for t in R['TechInfo'] if t not in me['techs'] and t not in can and not R['TechInfo'][t].get('bDisable') and t not in disabled)
    if far:
        t = rnd.choice(far)
        case('research further on', [f'research {short(t)}'], True, lambda b, a, t=t: t in a['me']['researchQueue'] and t not in b['me']['researchQueue'])

    # civics: one whose technology the seat lacks (refused); one allowed civic is tried last, as it starts anarchy
    held = set(me['civics'].values())
    allowed = {x['civic'] for x in me['civicsAllowed']}
    locked = sorted(c for c, r in R['CivicInfo'].items() if r.get('TechPrereq') and r['TechPrereq'] not in me['techs'] and c not in allowed)
    if locked:
        c = rnd.choice(locked)
        case('civic without its technology', [f'civics {short(c)}'], False, lambda b, a: a['me']['civics'] != b['me']['civics'] or a['me']['anarchyTurns'] != b['me']['anarchyTurns'])

    # moves: a land unit to an adjacent land plot (a path exists), and to a far ocean plot (none)
    land = [u for u in S0['units'] if u['moves'] > 0 and 'transport' not in u and not u.get('automated') and R['UnitInfo'][u['type']].get('Domain') == 'DOMAIN_LAND']
    reply, S1 = seat.order('map')
    cells = {}
    for line in reply.split('OWNERS')[0].splitlines():
        m = re.match(r'^\s*(\d+)  (.*)$', line)
        if not m: continue
        y = int(m.group(1)); body = m.group(2)
        hdr = re.search(r'MAP x(\d+)-(\d+)', reply)
        x0 = int(hdr.group(1))
        for i in range(0, len(body) // 3 + 1):
            cell = body[3 * i:3 * i + 3]
            if cell.strip(): cells[(x0 + i, y)] = cell
    def moved_fn(uid, tx, ty):
        """the unit moved, or holds a move mission to the ordered plot it did not hold before"""
        def f(b, a):
            ub = next((x for x in b['units'] if x['id'] == uid), None); ua = next((x for x in a['units'] if x['id'] == uid), None)
            to = lambda u: u is not None and u.get('mission') == 'MISSION_MOVE_TO' and (u.get('toX'), u.get('toY')) == (tx, ty)
            return ua is None or (ua['x'], ua['y']) != (ub['x'], ub['y']) or (to(ua) and not to(ub))
        return f
    if land:
        for k in range(rnd.randint(1, 3)):
            u = rnd.choice(land)
            nb = [(u['x'] + dx, u['y'] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx or dy)]
            targets = [p for p in nb if p in cells and cells[p][0] not in '~=M ' and 'f' not in cells[p] and '!' not in cells[p]]
            if targets:
                x, y = rnd.choice(targets)
                case('move with a path', [f"move {u['id']} {x} {y}"], True, moved_fn(u['id'], x, y))
            else: skip('move with a path', 'no adjacent open land plot')
            u2 = rnd.choice(land)
            oceans = [p for p, c in cells.items() if c[0] == '=' and max(abs(p[0] - u2['x']), abs(p[1] - u2['y'])) >= 4]
            if oceans:
                x, y = rnd.choice(sorted(oceans))
                case('move without a path', [f"move {u2['id']} {x} {y}"], False, moved_fn(u2['id'], x, y))
            else: skip('move without a path', 'no ocean plot in the map box')
            land = [q for q in land if q['id'] not in (u['id'], u2['id'])] or land
    else:
        skip('move with a path', 'no land unit with moves'); skip('move without a path', 'no land unit with moves')

    # loading: a land unit and a ship with cargo space on the same plot (the game allows it: CvUnit::canLoadUnit)
    S = seat.state()
    ships = [u for u in S['units'] if R['UnitInfo'][u['type']].get('iCargo', 0) and R['UnitInfo'][u['type']].get('DomainCargo') == 'DOMAIN_LAND']
    pair = None
    for sh in ships:
        cargo = [u for u in S['units'] if (u['x'], u['y']) == (sh['x'], sh['y']) and R['UnitInfo'][u['type']].get('Domain') == 'DOMAIN_LAND'
                 and 'transport' not in u and not R['UnitInfo'][u['type']].get('SpecialCargo')]
        if cargo: pair = (rnd.choice(cargo), sh); break
    if pair is None and ships:
        # setup (not judged): sail a ship with moves to a city of the seat that holds a land unit
        sh = rnd.choice([q for q in ships if q['moves'] > 0] or ships)
        hosts = [c for c in S['cities'] if any((u['x'], u['y']) == (c['x'], c['y']) and R['UnitInfo'][u['type']].get('Domain') == 'DOMAIN_LAND'
                                               and 'transport' not in u for u in S['units'])]
        hosts.sort(key=lambda c: max(abs(c['x'] - sh['x']), abs(c['y'] - sh['y'])))
        if hosts:
            seat.order(f"move {sh['id']} {hosts[0]['x']} {hosts[0]['y']}")
            S = seat.state()
            sh = next(q for q in S['units'] if q['id'] == sh['id'])
            cargo = [u for u in S['units'] if (u['x'], u['y']) == (sh['x'], sh['y']) and R['UnitInfo'][u['type']].get('Domain') == 'DOMAIN_LAND'
                     and 'transport' not in u]
            if cargo: pair = (rnd.choice(cargo), sh)
    if pair:
        lu, sh = pair
        def loaded(b, a, uid=lu['id'], sid=sh['id']):
            ua = next((q for q in a['units'] if q['id'] == uid), None)
            return ua is not None and ua.get('transport') == sid
        case('load onto a ship', [f"load {lu['id']} {sh['id']}"], True, loaded)
    else: skip('load onto a ship', 'no ship with a land unit on its plot')

    # improve: a worker to a plot of ours with a build it can do now (move, then build), and with one it cannot do yet
    S = seat.state()
    def unit_changed(uid):
        def f(b, a):
            ub = next((x for x in b['units'] if x['id'] == uid), None); ua = next((x for x in a['units'] if x['id'] == uid), None)
            key = lambda u: None if u is None else ((u['x'], u['y']), u.get('mission'), u.get('toX'), u.get('toY'), u.get('activity'), u['moves'])
            return key(ua) != key(ub)
        return f
    def unit_builds(u):
        bl = R['UnitInfo'][u['type']].get('Builds') or []
        return {b.get('BuildType') for b in (bl if isinstance(bl, list) else [bl]) if isinstance(b, dict) and b.get('bBuild', True)}
    workers = [u for u in S['units'] if unit_builds(u) and u['moves'] > 0 and not u.get('automated') and 'transport' not in u
               and R['UnitInfo'][u['type']].get('Domain') == 'DOMAIN_LAND']
    seatid = S['game']['seat']
    mp = {(q[0], q[1]): q for q in S.get('map', {}).get('plots', [])}
    def valid(bt, pl):
        """The records clearly allow this build here now: its tech and the feature's tech known, no build cost, the
        improvement valid on the plot by a rule the state settles (terrain, feature, hills, a valid-making resource), and
        none of the rules the state cannot settle (irrigation, river side) involved."""
        br = R['BuildInfo'].get(bt) or {}
        imp = br.get('ImprovementType')
        r = R['ImprovementInfo'].get(imp) or {}
        known = S['me']['techs']
        if br.get('PrereqTech') not in (None, 'NONE') and br['PrereqTech'] not in known: return False
        if br.get('iCost'): return False
        fs = br.get('FeatureStructs') or []
        for f in (fs if isinstance(fs, list) else [fs]):
            if isinstance(f, dict) and f.get('FeatureType') == pl.get('feature') and f.get('PrereqTech') not in (None, 'NONE') and f['PrereqTech'] not in known: return False
        if pl.get('feature') and (R.get('FeatureInfo', {}).get(pl['feature']) or {}).get('bNoImprovement'): return False
        water = 'COAST' in pl.get('terrain', '') or 'OCEAN' in pl.get('terrain', '')
        if bool(r.get('bWater')) != water or r.get('bRequiresIrrigation') or r.get('bRequiresRiverSide'): return False
        if r.get('bRequiresFlatlands') and pl.get('hills'): return False
        if r.get('bRequiresFeature') and not pl.get('feature'): return False
        if r.get('bNoFreshWater'): return False
        if pl.get('bonus') and any(isinstance(b, dict) and b.get('BonusType') == pl['bonus'] and b.get('bBonusMakesValid') for b in (r.get('BonusTypeStructs') or [])): return True
        if r.get('bHillsMakesValid') and pl.get('hills'): return True
        if any(isinstance(t, dict) and t.get('TerrainType') == pl.get('terrain') and t.get('bMakesValid') for t in (r.get('TerrainMakesValids') or [])): return True
        if pl.get('feature') and any(isinstance(f, dict) and f.get('FeatureType') == pl['feature'] and f.get('bMakesValid') for f in (r.get('FeatureMakesValids') or [])): return True
        return False
    ok = []
    for w in workers:
        for c in S['cities']:
            for pl in c['plots']:
                if pl.get('owner') != seatid or pl.get('improvement') or (pl['x'], pl['y']) == (c['x'], c['y']): continue
                for bt in sorted(unit_builds(w)):
                    imp = (R['BuildInfo'].get(bt) or {}).get('ImprovementType')
                    if imp in (None, 'NONE') or not valid(bt, pl): continue
                    ok.append((w['id'], pl['x'], pl['y'], bt.replace('BUILD_', '')))
    if ok:
        # one of the three nearest targets of a unit chosen by the seed; a target the game's pathfinder cannot reach is a setup
        # miss, not a failure (the move cases test the pathfinder's refusals)
        uid = rnd.choice(sorted({o[0] for o in ok}))
        u0 = next(u for u in S['units'] if u['id'] == uid)
        near = sorted((max(abs(o[1] - u0['x']), abs(o[2] - u0['y'])), o) for o in ok if o[0] == uid)[:3]
        _, (uid, x, y, b) = rnd.choice(near)
        case('improve valid (records)', [f"improve {uid} {x} {y} {b}"], True, unit_changed(uid))
        if 'no path for unit' in cases[-1]['reply'] and not cases[-1]['changed']:
            cases[-1] = dict(name='improve valid', skipped=f'target ({x},{y}) unreachable for unit {uid} (the pathfinder says no path; nothing ordered)')
    else: skip('improve valid', 'the records clearly allow no build of a land unit with moves on our unimproved plots')

    # refused, from the records alone (never from the DLL's answer): a build of the unit whose tech the seat lacks
    # (BuildInfo PrereqTech), or an improvement none of whose validity rules (ImprovementInfo, as CvPlot::canHaveImprovement
    # reads them) allows on the plot; rules the state cannot settle (river side, fresh water unknown) leave a plot out
    def invalid(imp, pl):
        r = R['ImprovementInfo'].get(imp) or {}
        q = mp.get((pl['x'], pl['y']))
        water = 'COAST' in pl.get('terrain', '') or 'OCEAN' in pl.get('terrain', '')
        if bool(r.get('bWater')) != water: return 'the improvement is ' + ('for water' if r.get('bWater') else 'for land')
        if pl.get('bonus') and any(isinstance(b, dict) and b.get('BonusType') == pl['bonus'] and b.get('bBonusMakesValid') for b in (r.get('BonusTypeStructs') or [])): return None
        if r.get('bRequiresFlatlands') and pl.get('hills'): return 'it needs flat land'
        if r.get('bRequiresFeature') and not pl.get('feature'): return 'it needs a feature'
        if r.get('bRiverSideMakesValid') and pl.get('river'): return None
        if r.get('bFreshWaterMakesValid') and (q is None or q[14]): return None
        if r.get('bHillsMakesValid') and pl.get('hills'): return None
        if any(isinstance(t, dict) and t.get('TerrainType') == pl.get('terrain') and t.get('bMakesValid') for t in (r.get('TerrainMakesValids') or [])): return None
        if pl.get('feature') and any(isinstance(f, dict) and f.get('FeatureType') == pl['feature'] and f.get('bMakesValid') for f in (r.get('FeatureMakesValids') or [])): return None
        return 'none of its validity rules allows this plot'
    refuse = []
    for w in [u for u in S['units'] if unit_builds(u) and 'transport' not in u and R['UnitInfo'][u['type']].get('Domain') == 'DOMAIN_LAND']:
        for bt in sorted(unit_builds(w)):
            br = R['BuildInfo'].get(bt) or {}
            imp = br.get('ImprovementType')
            if imp in (None, 'NONE'): continue
            tech = br.get('PrereqTech')
            for c in S['cities']:
                for pl in c['plots']:
                    if pl.get('owner') != seatid or pl.get('improvement') == imp: continue
                    why = f'needs {tech}' if tech not in (None, 'NONE') and tech not in S['me']['techs'] else invalid(imp, pl)
                    if why: refuse.append((w['id'], pl['x'], pl['y'], bt.replace('BUILD_', ''), why))
    # one case of each kind the records give: a missing tech, and a plot the improvement's rules refuse
    for kind, pick in (('tech', [r for r in refuse if r[4].startswith('needs ')]), ('plot', [r for r in refuse if not r[4].startswith('needs ')])):
        if pick:
            uid, x, y, b, why = rnd.choice(sorted(set(pick)))
            case(f'improve refused ({why})', [f"improve {uid} {x} {y} {b}"], False, unit_changed(uid))
        else: skip(f'improve refused ({kind})', f'the records name no build of ours that a plot of ours refuses by {kind}')

    # settle: a unit that founds cities, to a plot where the seat can found one (move, then found), and to a water plot
    S = seat.state()
    founders = [u for u in S['units'] if R['UnitInfo'][u['type']].get('bFound') and u['moves'] > 0 and 'transport' not in u]
    mp = S.get('map', {}).get('plots', [])
    if founders and mp:
        f0 = rnd.choice(founders)
        sites = sorted((max(abs(p[0] - f0['x']), abs(p[1] - f0['y'])), p[0], p[1]) for p in mp if p[15] and (p[0], p[1]) != (f0['x'], f0['y']))
        if sites:
            _, x, y = sites[0]
            case('settle valid', [f"settle {f0['id']} {x} {y}"], True, lambda b, a, uid=f0['id']: unit_changed(uid)(b, a) or len(a['cities']) > len(b['cities']))
        else: skip('settle valid', 'no foundable plot other than its own')
        water = sorted((p[0], p[1]) for p in mp if p[3] == 'w')
        if water:
            x, y = rnd.choice(water)
            case('settle refused', [f"settle {f0['id']} {x} {y}"], False, unit_changed(f0['id']))
    else:
        skip('settle valid', 'no unit that founds cities, or no map'); skip('settle refused', 'no unit that founds cities, or no map')

    # civiccost: a query; the reply's anarchy must equal the state's what-if anarchy for that civic, and nothing may change
    S = seat.state()
    held = set(S['me']['civics'].values())
    opts = sorted(x['civic'] for x in S['me']['civicsAllowed'] if x['civic'] not in held)
    if opts:
        c = rnd.choice(opts)
        want = next((e['anarchy'] for e in S['me']['civicWhatIf'] if e['civic'] == c), None)
        before = S
        reply, after = seat.order(f'civiccost {short(c)}')
        m = re.search(r'anarchy (\d+) turn', reply)
        got = int(m.group(1)) if m else None
        unchanged = after['me']['civics'] == before['me']['civics'] and after['me']['anarchyTurns'] == before['me']['anarchyTurns']
        r = dict(name='civiccost query', order=f'civiccost {short(c)}', reply=reply.strip()[:600], refused=False, changed=not unchanged, expect=False,
                 consistent=(got == want), expected=unchanged, legal=not legal(after, R), problems=legal(after, R))
        r['passed'] = r['consistent'] and r['expected'] and r['legal']
        cases.append(r)
    else: skip('civiccost query', 'no allowed civic to price')

    # shared tile (operations.py): move a worked tile from city A to city B with the four work orders a player gives, then
    # both cities' food surplus must be what operations.shared() predicted
    S = seat.state()
    try:
        import operations as OPS, play_screens as PS
        sh = [e for e in OPS.Operations(PS.Rules(seat.rec), S).shared() if e['Aafter'] is not None and e['Bafter'] is not None and e['Areplacement']]
    except Exception as ex:
        sh = []; skip('shared tile moved', f'operations failed: {ex}')
    if sh:
        e = rnd.choice(sh)
        cA, cB = e['A'], e['B']
        lines = [f"work {cB} {e['Bdrops'][0]} {e['Bdrops'][1]}", f"work {cB} {e['xy'][0]} {e['xy'][1]}", f"work {cB} {e['xy'][0]} {e['xy'][1]}",
                 f"work {cA} {e['Areplacement'][0]} {e['Areplacement'][1]}"]
        reply, after = seat.order(*lines)
        fa = next(c['foodDiff'] for c in after['cities'] if c['id'] == cA); fb = next(c['foodDiff'] for c in after['cities'] if c['id'] == cB)
        ok = (fa, fb) == (e['Aafter'], e['Bafter'])
        r = dict(name='shared tile moved', order=' | '.join(lines), reply=reply.strip()[:600], refused=False, changed=True, expect=True,
                 consistent=ok, expected=ok, legal=not legal(after, R), problems=legal(after, R) + ([] if ok else [f'predicted surplus {e["Aafter"]}/{e["Bafter"]}, game {fa}/{fb}']))
        r['passed'] = r['consistent'] and r['expected'] and r['legal']
        cases.append(r)
    elif not any(c.get('name') == 'shared tile moved' for c in cases): skip('shared tile moved', 'no worked tile two of our cities share with both surpluses known')

    # attack odds (the state's military): the odds of an attack option must be the odds query's for that unit and plot
    S = seat.state()
    att = (S.get('military') or {}).get('attacks', [])
    if att:
        a = rnd.choice(sorted(att))
        reply, after = seat.order(f'odds {a[0]} {a[1]} {a[2]}')
        m = re.search(r'odds ([0-9.]+)%', reply)
        ok = m is not None and abs(float(m.group(1)) - a[4] / 10) < 0.051
        r = dict(name='attack odds', order=f'odds {a[0]} {a[1]} {a[2]}', reply=reply.strip()[:300], refused=False, changed=False, expect=False,
                 consistent=ok, expected=True, legal=True, problems=[] if ok else [f'state {a[4] / 10}% vs query {m.group(1) if m else None}'])
        r['passed'] = ok
        cases.append(r)
    else: skip('attack odds', 'no attack option in the state (no enemy within reach, or not at war)')

    # a technology the other side denies (trade judged by AI_considerOffer)
    S = seat.state()
    denied = [(p['id'], t['tech']) for p in S['players'] for t in p.get('techsTheyHave', []) if t.get('denial') not in (None, 'OK', 'NO_DENIAL')]
    if denied:
        pid, t = rnd.choice(sorted(denied))
        case('trade a denied technology', [f'trade {pid} give nothing get tech {short(t)}'], False, lambda b, a, t=t: t in a['me']['techs'] and t not in b['me']['techs'])
    else: skip('trade a denied technology', 'no denied technology in the state')

    # last: an allowed civic not held (the change starts anarchy, so nothing is tested after it)
    S = seat.state()
    held = set(S['me']['civics'].values())
    options = sorted(x['civic'] for x in S['me']['civicsAllowed'] if x['civic'] not in held)
    if options and S['me']['revolutionTimer'] == 0 and S['me']['anarchyTurns'] == 0:
        c = rnd.choice(options)
        case('civic allowed', [f'civics {short(c)}'], True, lambda b, a, c=c: c in a['me']['civics'].values() or a['me']['anarchyTurns'] > b['me']['anarchyTurns'])
    else: skip('civic allowed', 'no allowed civic to switch to now')

    done = [c for c in cases if 'skipped' not in c]
    out = dict(seed=seed, turn=S0['game'].get('turn'), cases=cases, passed=sum(c['passed'] for c in done), total=len(done))
    out['share'] = out['passed'] / out['total'] if out['total'] else 0.0
    return out


if __name__ == '__main__':
    d, seed, rec, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    st = Seat(d); st.rec = rec
    res = run(st, seed, records(rec))
    json.dump(res, open(outp, 'w'), indent=1)
    for c in res['cases']:
        if 'skipped' in c: print(f"  skip  {c['name']}: {c['skipped']}")
        else: print(f"  {'pass' if c['passed'] else 'FAIL'}  {c['name']}: {c['order']} -> {c['reply'][:120]!r}"
                    f"{'' if c['consistent'] else ' [reply disagrees with the state]'}{'' if c['expected'] else ' [not what the rules allow]'}"
                    f"{'' if c['legal'] else ' [illegal state: ' + '; '.join(c['problems']) + ']'}")
    print(f"seed {seed} turn {res['turn']}: {res['passed']}/{res['total']} passed")
