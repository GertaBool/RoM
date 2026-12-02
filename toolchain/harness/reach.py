#!/usr/bin/env python3
"""What is within reach, judged as a player judges it: every building, wonder, unit and tech the seat could have within a
horizon, its requirements checked against our empire (techs, resources, religion, buildings, rivers and coast), and its
effects valued in our cities' numbers.

usage: reach.py <records.json> <play dir> <n> [horizon turns, default 80]

Requirements, from the records, each with its status:
  tech          the techs still missing (the cheapest path, Screens.tech_path) and their turns at our research rate
  resources     PrereqBonus (all needed) and PrereqBonuses (one of them) for buildings; BonusType and PrereqBonuses for
                units. A resource's status: connected (the game counts it for us), ours unconnected (a plot of ours holds it,
                or the tech that makes it count is missing), on a revealed plot no one owns (with the plot), or unknown.
  religion      PrereqReligion and StateReligion: whether it is founded, and by whom if we know
  civic         the mod's Python rules (Assets/Python/zCivics.py, addBuildingPre and addUnitPre): a civic that must be held
  buildings     BuildingClassNeededs (in the same city) and PrereqBuildingClasses (a number of them in the empire), per city
  site          bRiver, bWater (a coastal city), per city
  limits        a world wonder already built, a national one already ours, iCitiesPrereq, an obsolete tech we know
Effects valued per city where the records allow it (before the city's other modifiers):
  SeaPlotYieldChanges x the water plots the city works; YieldChanges; YieldModifiers % of the city's base yield;
  CommerceModifiers % of its gold, research, culture; iHappiness, iHealth, and BonusHappinessChanges and
  BonusHealthChanges for resources we have connected; iTradeRoutes x the profit of the city's best partner not used;
  iFoodKept % of the food box at its next growth; BonusYieldModifiers and BonusProductionModifiers as active (we have the
  resource) or idle (with what would make them active). Everything else is listed from the record.
Techs: each tech within the horizon with what it opens that we can use (a building or unit no resource or religion
blocks), the civics it allows (whatif), the builds it opens on our plots, and the sum of the valued effects of its
buildings over the cities that could build them.
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import play_screens as P
import whatif
import memory as MEM

Y = ('food', 'hammers', 'commerce')


def lst(v):
    return v if isinstance(v, list) else ([v] if v not in (None, '', 'NONE') else [])


class Reach:
    def __init__(self, R, S, play=None, horizon=80):
        self.R, self.S, self.play, self.horizon = R, S, play, horizon
        self.sc = P.Screens(R, S, None); self.sc.dir = play
        self.me = S['me']
        self.seat = S['game']['seat']
        self.map = self.sc.plots() or {}
        self.mem = MEM.load(play) if play else {'cities': {}}
        civ = R.rec(self.me['civ'])
        self.repl_b = {x['BuildingClassType']: x['BuildingType'] for x in lst(civ.get('Buildings')) if isinstance(x, dict)}
        self.repl_u = {x['UnitClassType']: x['UnitType'] for x in lst(civ.get('Units')) if isinstance(x, dict)}
        self.connected = {b['bonus'] for b in self.me['bonuses']}
        self.ours = {}
        for c in S['cities']:
            for p in c['plots']:
                if p.get('owner') == self.seat and p.get('bonus'): self.ours.setdefault(p['bonus'], (p['x'], p['y']))
        self.elsewhere, self.foreign = {}, {}    # resource -> (plot, distance to our nearest city): unowned / another player's
        caps = [(c['x'], c['y']) for c in S['cities']]
        for xy, p in self.map.items():
            if not p['bonus']: continue
            b = p['bonus'] if p['bonus'].startswith('BONUS_') else 'BONUS_' + p['bonus']
            if p['owner'] == self.seat: self.ours.setdefault(b, xy); continue
            d = min((self.sc.dist(xy, c) for c in caps), default=0)
            tgt = self.elsewhere if p['owner'] < 0 else self.foreign
            if b not in tgt or d < tgt[b][1]: tgt[b] = (xy, d, p['owner'])
        self.built_wonders = {w['wonder'] for w in S['wonders']}
        self.mybuildings = {}
        for c in S['cities']:
            for b in c['buildings']:
                cls = R.rec(b).get('BuildingClass')
                self.mybuildings.setdefault(cls, set()).add(c['id'])
        self.founded = {r['religion']: r for r in S['religions'] if r['founded']}
        self.civic_pre = self.python_civic_rules()   # the mod's Python rules (zCivics.py): building/unit -> civic held
        self.trade_imp = {}                       # resource -> the improvements that make it count (bBonusTrade)
        for t, (kind, r) in R.recs.items():
            if kind != 'ImprovementInfo': continue
            bs = r.get('BonusTypeStructs') or []
            while bs and isinstance(bs[0], list): bs = [x for y in bs for x in y]
            for e in bs:
                if isinstance(e, dict) and e.get('bBonusTrade'): self.trade_imp.setdefault(e['BonusType'], set()).add(t)
        self.ourplot = {(p['x'], p['y']): p for c in S['cities'] for p in c['plots'] if p.get('owner') == self.seat}
        self.trade_next = {}
        for e in (S.get('military') or {}).get('trade', []):
            nx = next((p for p in e['partners'] if not p[4]), None)
            self.trade_next[e['city']] = nx[3] if nx else 0

    def python_civic_rules(self):
        """{type: civic} from the mod's zCivics.py (addBuildingPre, addUnitPre): the game refuses these unless the civic is held."""
        import glob, json as _j, re as _re
        paths = []
        if self.play:
            root = os.path.dirname(os.path.abspath(self.play))
            paths += glob.glob(os.path.join(root, 'Mods', '*', 'Assets', 'Python', 'zCivics.py'))
            gj = os.path.join(root, 'game.json')
            if os.path.exists(gj): paths.append(os.path.join(_j.load(open(gj)).get('mod', ''), 'Assets', 'Python', 'zCivics.py'))
        for f in paths:
            if os.path.exists(f):
                txt = open(f, encoding='latin-1').read()
                return {a: b for a, b in _re.findall(r'^\s*self\.add(?:Building|Unit)Pre\("(\w+)",\s*"(\w+)"\)', txt, _re.M)}
        return {}

    def civic_block(self, t):
        c = self.civic_pre.get(t)
        if not c or c in self.me['civics'].values(): return None
        allowed = c in {e['civic'] for e in self.me.get('civicsAllowed', [])}
        tp = self.R.rec(c).get('TechPrereq')
        return f"the civic {P.short(c)} held (zCivics.py; " + ('we could adopt it now)' if allowed else f"needs {P.short(tp)})" if tp not in (None, 'NONE') else 'not allowed now)')

    # ------------------------------------------------------------------ requirements
    def tech_need(self, r):
        tot = frozenset()
        sb = r.get('SpecialBuildingType')            # CvPlayer::canConstruct: the special building's own tech
        sbt = self.R.rec(sb).get('TechPrereq') if sb not in (None, 'NONE') else None
        for t in [r.get('PrereqTech'), sbt] + [x for x in lst(r.get('TechTypes')) if x not in (None, 'NONE')]:
            if t in (None, 'NONE'): continue
            p = self.sc.tech_path(t)
            if p is None: return None
            tot |= p
        return tot

    def bonus_status(self, b):
        if b in self.connected: return 'connected'
        if b in self.ours:
            tr = self.R.rec(b).get('TechCityTrade')
            return f"ours at {self.ours[b]}, " + self.unconnected_why(b, tr)
        out = []
        if b in self.elsewhere: out.append(f"unowned at {self.elsewhere[b][0]}, {self.elsewhere[b][1]} plots from our nearest city")
        if b in self.foreign: out.append(f"P{self.foreign[b][2]}'s at {self.foreign[b][0]}")
        if out: return ', '.join(out)
        rv = self.R.rec(b).get('TechReveal')
        if rv not in (None, 'NONE') and rv not in self.sc.known: return f"hidden until {P.short(rv)}"
        return 'none seen'

    def unconnected_why(self, b, tr):
        """Why a resource on our plot does not count: the tech, the improvement (and the build that makes it), the route."""
        why = []
        if tr not in (None, 'NONE') and tr not in self.sc.known: why.append(f"needs {P.short(tr)}")
        p = self.ourplot.get(self.ours[b], {})
        imps = self.trade_imp.get(b, set())
        city_plot = self.ours[b] in {(c['x'], c['y']) for c in self.S['cities']}   # a city's own plot counts its resource
        if imps and not city_plot and p.get('improvement') not in imps:
            opts = []
            for bd in p.get('builds', []):
                st = bd.get('stages') or []
                if st and st[0]['imp'] in imps:
                    opts.append(f"{P.short(bd['build'])} " + (f"{bd['turns']} worker turn(s), buildable now" if bd['now'] else f"needs {','.join(P.short(x) for x in bd['needs'])}"))
            why.append('no ' + '/'.join(sorted(P.short(i) for i in imps)) + ' on it' + (f" ({'; '.join(opts[:2])})" if opts else ''))
        if not p.get('connected'):
            rb = sorted((int(r.get('iTime') or 0), t) for t, (k, r) in self.R.recs.items() if k == 'BuildInfo' and r.get('RouteType') not in (None, 'NONE')
                        and (r.get('PrereqTech') in (None, 'NONE') or r.get('PrereqTech') in self.sc.known))
            why.append('not connected by route to the capital' + (f" (a route build we can do: {P.short(rb[0][1])})" if rb else ''))
        return ', '.join(why) or 'not connected'

    def resource_block(self, r, unit=False):
        """None if the resources allow it now, else a text of what is missing."""
        andb = [b for b in ([r.get('PrereqBonus')] + ([r.get('BonusType')] if unit else [])) if b not in (None, 'NONE')]
        orb = [b for b in lst(r.get('PrereqBonuses')) if b not in (None, 'NONE')]
        miss = []
        for b in andb:
            if b not in self.connected: miss.append(f"{P.short(b)} ({self.bonus_status(b)})")
        if orb and not any(b in self.connected for b in orb):
            miss.append('one of ' + ', '.join(f"{P.short(b)} ({self.bonus_status(b)})" for b in orb))
        return '; '.join(miss) or None

    def religion_block(self, r):
        rel = [x for x in (r.get('PrereqReligion'), r.get('StateReligion')) if x not in (None, 'NONE')]
        if not rel: return None
        x = rel[0]
        f = self.founded.get(x)
        if not f: return f"{P.short(x)}, not founded yet (tech {P.short(self.R.rec(x).get('TechPrereq') or '?')})"
        incities = any(x in c['religions'] for c in self.S['cities'])
        if r.get('StateReligion') not in (None, 'NONE') and self.me.get('stateReligion') != x: return f"{P.short(x)} as our state religion ({self.convert_note(x)})"
        return None if incities else f"{P.short(x)} in the city (founded turn {f.get('turn')}, not in our cities)"   # per city: city_blocks

    def convert_note(self, rel):
        """What adopting rel as state religion takes now (the order convert; CvPlayer::canConvert)."""
        me = self.me
        if rel in me.get('canConvert', []): return f"convert now: {me.get('religionAnarchy')} turn(s) of anarchy"
        if not me.get('stateReligionAllowed', True):
            civ = [c for c, (k, r) in self.R.recs.items() if k == 'CivicInfo' and r.get('bStateReligion')]
            allowed = {e['civic'] for e in me.get('civicsAllowed', [])}
            now = [P.short(c) for c in civ if c in allowed]
            return (f"needs a civic that allows one: {', '.join(now)} adoptable now" if now else 'needs a civic that allows one') + \
                   f", then convert: {me.get('religionAnarchy')} turn(s) of anarchy (separate from the civic's)"
        if me.get('conversionTimer'): return f"conversion timer {me['conversionTimer']} turn(s)"
        return 'convert refused now'

    def city_blocks(self, t, r, c):
        out = []
        for e in lst(r.get('BuildingClassNeededs')):
            if isinstance(e, dict) and e.get('bNeededInCity') and c['id'] not in self.mybuildings.get(e['BuildingClassType'], set()):
                out.append(f"a {P.short(e['BuildingClassType'])} in the city")
        for e in lst(r.get('PrereqBuildingClasses')):
            if isinstance(e, dict) and e.get('iNumBuildingNeeded', 0) > len(self.mybuildings.get(e['BuildingClassType'], set())):
                out.append(f"{e['iNumBuildingNeeded']} {P.short(e['BuildingClassType'])} in the empire")
        rel = r.get('PrereqReligion')
        if rel not in (None, 'NONE') and rel in self.founded and rel not in c['religions'] and any(rel in x['religions'] for x in self.S['cities']):
            out.append(f"{P.short(rel)} in the city (a missionary, or spread)")
        mp = self.map.get((c['x'], c['y'])) or {}
        if r.get('bRiver') and not mp.get('river'): out.append('a river')
        if r.get('bWater') and not mp.get('coastal'): out.append('the coast')
        if t.replace('BUILDING_', '') in [b.replace('BUILDING_', '') for b in c['buildings']]: out.append('already built')
        return out

    # ------------------------------------------------------------------ values
    def value(self, r, c):
        """{'yield': [f, h, c], 'happy': n, 'health': n, 'notes': [...]} for the building in city c."""
        v = [0, 0, 0]; notes = []
        sea = lst(r.get('SeaPlotYieldChanges'))
        if sea and any(sea):
            n = sum(1 for p in c['plots'] if p.get('worked') and ('COAST' in p['terrain'] or 'OCEAN' in p['terrain']))
            for i in range(3): v[i] += (sea[i] if i < len(sea) else 0) * n
            if n: notes.append(f"{n} water plots worked")
        yc = lst(r.get('YieldChanges'))
        for i in range(min(3, len(yc))): v[i] += int(yc[i] or 0)
        ym = lst(r.get('YieldModifiers'))
        for i in range(min(3, len(ym))): v[i] += c['baseYield'][i] * int(ym[i] or 0) // 100
        cm = lst(r.get('CommerceModifiers'))
        com = [0, 0, 0]
        for i in range(min(3, len(cm))):
            if cm[i]: com[i] += c['commerceRate'][i] * int(cm[i]) // 100; notes.append(f"{('gold', 'research', 'culture')[i]} +{cm[i]}% of {c['commerceRate'][i]}")
        for key in ('CommerceChanges', 'ObsoleteSafeCommerceChanges'):
            for i, x in enumerate(lst(r.get(key))[:3]): com[i] += int(x or 0)
        happy = int(r.get('iHappiness') or 0); health = int(r.get('iHealth') or 0)
        srh = int(r.get('iStateReligionHappiness') or 0)
        if srh:
            rt = r.get('ReligionType')
            if self.me.get('stateReligion') == rt: happy += srh
            else: notes.append(f"happy +{srh} only with {P.short(rt)} as state religion (we have {P.short(self.me.get('stateReligion') or 'NONE')})")
        for e in lst(r.get('BonusHappinessChanges')):
            if isinstance(e, dict) and e.get('BonusType') in self.connected: happy += int(e.get('iHappinessChange') or 0)
        for e in lst(r.get('BonusHealthChanges')):
            if isinstance(e, dict) and e.get('BonusType') in self.connected: health += int(e.get('iHealthChange') or 0)
        trm = int(r.get('iTradeRouteModifier') or 0)
        if trm: notes.append(f"trade route yield +{trm}% of {c.get('tradeProfit', 0)}"); v[2] += c.get('tradeProfit', 0) * trm // 100
        if r.get('iForeignTradeRouteModifier'): notes.append(f"foreign routes +{r['iForeignTradeRouteModifier']}%")
        routes = int(r.get('iTradeRoutes') or 0)
        if routes: notes.append(f"+{routes} trade route(s), next partner's profit {self.trade_next.get(c['id'], 0)}")
        fk = int(r.get('iFoodKept') or 0)
        if fk: notes.append(f"keeps {c['growthThreshold'] * fk // 100} food at growth ({fk}%)")
        act, idle = [], []
        for e in lst(r.get('BonusYieldModifiers')):
            if not isinstance(e, dict): continue
            b, ym2 = e.get('BonusType'), lst(e.get('YieldModifiers'))
            while ym2 and isinstance(ym2[0], list): ym2 = ym2[0]
            txt = f"{P.short(b)} " + ', '.join(f"+{x}% {Y[i]}" for i, x in enumerate(ym2[:3]) if x)
            if b in self.connected:
                act.append(txt)
                for i, x in enumerate(ym2[:3]): v[i] += c['baseYield'][i] * int(x or 0) // 100
            else: idle.append(txt)
        if act: notes.append('with our ' + '; '.join(act))
        if idle: notes.append('would add with ' + '; '.join(idle[:6]))
        fast = [(P.short(e.get('BonusType')), e.get('iProductonModifier') or e.get('iProductionModifier')) for e in lst(r.get('BonusProductionModifiers')) if isinstance(e, dict)]
        have = [f"{b} +{x}%" for b, x in fast if 'BONUS_' + b in self.connected]
        if fast: notes.append('built faster with ' + ', '.join(f"{b} +{x}%" for b, x in fast) + (f" (we have {', '.join(have)})" if have else ' (we have none)'))
        return dict(yield_=v, commerce=com, happy=happy, health=health, notes=notes)

    # ------------------------------------------------------------------ the lists
    def buildings(self):
        out = []
        for t, (kind, r) in self.R.recs.items():
            if kind != 'BuildingInfo' or (r.get('iCost') or 0) <= 0 or r.get('PrereqCorporation') not in (None, 'NONE'): continue
            if r.get('bHolyCity') or r.get('FoundsCorporation') not in (None, 'NONE'): continue
            cls = r.get('BuildingClass'); cr = self.R.rec(cls)
            if cls in self.repl_b and self.repl_b[cls] != t: continue
            if cls not in self.repl_b and cr.get('DefaultBuilding') not in (None, t): continue
            if r.get('ObsoleteTech') in self.sc.known: continue
            need = self.tech_need(r)
            if need is None: continue
            turns = self.sc.turns(need) if need else 0
            if turns > self.horizon: continue
            wonder = cr.get('iMaxGlobalInstances') == 1; national = cr.get('iMaxPlayerInstances') == 1
            if wonder and cls in self.built_wonders: continue
            if national and cls in self.mybuildings: continue
            rel = next((x for x in (r.get('PrereqReligion'), r.get('StateReligion')) if x not in (None, 'NONE')), None)
            if rel and rel not in self.founded:
                rp = self.sc.tech_path(self.R.rec(rel).get('TechPrereq') or 'NONE')
                if rp is None or self.sc.turns(rp) > self.horizon or self.R.rec(self.R.rec(rel).get('TechPrereq') or '').get('iCost', 1) < 0: continue
            rb, gb = self.resource_block(r), self.religion_block(r)
            cb_ = self.civic_block(t)
            if cb_: gb = (gb + '; ' if gb else '') + cb_
            cities = []
            for c in self.S['cities']:
                cb = self.city_blocks(t, r, c)
                if 'already built' in cb: continue
                now = {e['type']: e['turns'] for e in c.get('canBuild', [])}
                v = self.value(r, c)
                q = [e for e in c.get('queue', []) if 'BUILDING_' + e['item'] == t or e['item'] == t]
                if q: v['status'] = ('in the queue' + (f", {q[0]['turns']} turns" if q[0].get('turns') is not None else ''))
                elif t in now: v['status'] = f"{now[t]} turns here"
                elif not need and not cb and not rb and not gb:
                    cb = ['!the game refuses it here (CvCity::canConstruct; a rule this screen does not check)']
                cities.append((c, cb, v))
            if not cities and not wonder: continue
            if r.get('iCitiesPrereq') and len(self.S['cities']) < r['iCitiesPrereq']: gb = (gb + '; ' if gb else '') + f"{r['iCitiesPrereq']} cities"
            direct = {x for x in [r.get('PrereqTech')] + lst(r.get('TechTypes')) if x not in (None, 'NONE')}
            out.append(dict(type=t, turns=turns, need=sorted(P.short(x) for x in need), direct=direct, wonder=wonder, national=national,
                            resource=rb, religion=gb, cities=cities, cost=r.get('iCost')))
        out.sort(key=lambda b: (b['resource'] is not None or b['religion'] is not None, b['turns'], b['type']))
        return out

    def units(self, B=None):
        B = B if B is not None else self.buildings()
        reach_b = {b['type'] for b in B}
        out, hidden = [], 0
        for t, (kind, r) in self.R.recs.items():
            if kind != 'UnitInfo' or (r.get('iCost') or 0) <= 0 or r.get('Domain') == 'DOMAIN_AIR': continue
            if r.get('PrereqCorporation') not in (None, 'NONE') or r.get('PrereqReligion') not in (None, 'NONE') and r['PrereqReligion'] not in self.founded: continue
            cls = r.get('Class'); cr = self.R.rec(cls)
            if cls in self.repl_u and self.repl_u[cls] != t: continue
            if cls not in self.repl_u and cr.get('DefaultUnit') not in (None, t): continue
            if r.get('ObsoleteTech') in self.sc.known: continue
            need = self.tech_need(r)
            if need is None: continue
            turns = self.sc.turns(need) if need else 0
            if turns > self.horizon: continue
            pb = r.get('PrereqBuilding')
            bneed = None
            if pb not in (None, 'NONE', ''):
                have = self.mybuildings.get(self.R.rec(pb).get('BuildingClass'), set())
                if not have and pb not in reach_b: hidden += 1; continue
                bneed = None if have else f"a {P.short(pb)}"
            stats = f"str {r.get('iCombat')} mv {r.get('iMoves')}" + (f" first strikes {r['iFirstStrikes']}" if r.get('iFirstStrikes') else '') + \
                    (f" city defence +{r['iCityDefense']}%" if r.get('iCityDefense') else '') + (f" city attack +{r['iCityAttack']}%" if r.get('iCityAttack') else '') + \
                    (f" collateral {r['iCollateralDamage']}" if r.get('iCollateralDamage') else '')
            mods = ', '.join(f"+{e['iUnitCombatMod']}% vs {P.short(e['UnitCombatType'])}" for e in lst(r.get('UnitCombatMods')) if isinstance(e, dict))
            pm = [f"{P.short(e['BonusType'])} +{e.get('iProductonModifier') or e.get('iProductionModifier')}% production"
                  for e in lst(r.get('BonusProductionModifiers')) if isinstance(e, dict) and e.get('BonusType') in self.connected]
            direct = {x for x in [r.get('PrereqTech')] + lst(r.get('TechTypes')) if x not in (None, 'NONE')}
            cu = self.civic_block(t)
            if cu: bneed = (bneed + '; ' if bneed else '') + cu
            out.append(dict(type=t, turns=turns, need=sorted(P.short(x) for x in need), direct=direct, resource=self.resource_block(r, unit=True), building=bneed,
                            stats=stats + (f"; {mods}" if mods else '') + (f"; {', '.join(pm)}" if pm else ''), cost=r.get('iCost')))
        out.sort(key=lambda u: (u['resource'] is not None or u['building'] is not None, u['turns'], u['type']))
        self.units_hidden = hidden
        return out

    def techs(self, B=None, U=None):
        B = B if B is not None else self.buildings()
        U = U if U is not None else self.units(B)
        cw = {}
        try:
            W = whatif.WhatIf(self.R, self.S)
        except Exception: W = None
        cand = {}
        for t, (kind, r) in self.R.recs.items():
            if kind != 'TechInfo' or t in self.sc.known or r.get('bDisable') or (r.get('iCost') or 0) < 0: continue
            p = self.sc.tech_path(t)
            if p is None: continue
            tu = self.sc.turns(p)
            if tu <= self.horizon: cand[t] = (tu, p)
        out = []
        for t, (tu, p) in sorted(cand.items(), key=lambda kv: kv[1][0]):
            opens = [b for b in B if t in b['direct']]
            usable = [b for b in opens if not b['resource'] and not b['religion']]
            tot = [0, 0, 0]; hap = hea = 0
            for b in usable:
                for c, cb, v in b['cities']:
                    if cb: continue
                    for i in range(3): tot[i] += v['yield_'][i]
                    hap += v['happy']; hea += v['health']
            civ = []
            for c, (k, cr) in self.R.recs.items():
                if k == 'CivicInfo' and cr.get('TechPrereq') == t and W:
                    try:
                        d = W.civic(c)
                        civ.append(f"{P.short(c)} (instead of {P.short(d['held'])}: f/h/c {'/'.join(f'{x:+d}' for x in d['total'])}" +
                                   (f", happy {sum(d['happy'].values()):+d}" if any(d['happy'].values()) else '') + (f", maintenance {d['maintenance']:+.1f}" if d['maintenance'] else '') + ')')
                    except Exception as ex: civ.append(f"{P.short(c)} (not measured: {type(ex).__name__})")
            units = [P.short(u['type']) + ('' if not (u['resource'] or u['building']) else '*') for u in U if t in u['direct']]
            res = [b for b, (k2, br) in self.R.recs.items() if k2 == 'BonusInfo' and t in (br.get('TechReveal'), br.get('TechCityTrade'))]
            resnote = [f"{P.short(b)} ({'ours' if b in self.ours else 'unowned seen' if b in self.elsewhere else 'none seen'})" for b in res if b in self.ours or b in self.elsewhere]
            out.append(dict(tech=t, turns=tu, usable=[P.short(b['type']) for b in usable], blocked=[(P.short(b['type']), b['resource'] or b['religion']) for b in opens if b['resource'] or b['religion']],
                            total=tot, happy=hap, health=hea, civics=civ, units=units, resources=resnote))
        return out

    # ------------------------------------------------------------------ text
    def text(self):
        T = self.S['game']['turn']
        L = [f"REACH, turn {T}: buildings, wonders, units and techs within {self.horizon} turns of research, requirements checked against our",
             "empire and effects valued per city (definitions in reach.py; yields before the city's other modifiers). Corporation buildings and",
             "religions no one has founded and we cannot found within the horizon are left out."]
        B = self.buildings(); U = self.units(B)
        nm = lambda c: c['name'].replace('TXT_KEY_CITY_NAME_', '').title()
        L.append('\nBUILDINGS AND WONDERS WE CAN HAVE (no resource or religion missing; per city the gain, or what the city lacks)')
        for b in [b for b in B if not b['resource'] and not b['religion']]:
            L.append(f"  {P.short(b['type'])}{' (WORLD WONDER)' if b['wonder'] else ' (national)' if b['national'] else ''} cost {b['cost']}, " +
                     (f"needs {','.join(b['need'])} ~{b['turns']}t" if b['need'] else 'buildable now'))
            unvalued = []
            for c, cb, v in b['cities']:
                if cb: L.append(f"      {nm(c)}: " + ('; '.join(x[1:] if x.startswith('!') else 'needs ' + x for x in cb))); continue
                parts = []
                if any(v['yield_']): parts.append('yield f/h/c ' + '/'.join(f"{x:+d}" for x in v['yield_']))
                if any(v['commerce']): parts.append('gold/research/culture ' + '/'.join(f"{x:+d}" for x in v['commerce']))
                if v['happy']: parts.append(f"happy {v['happy']:+d}")
                if v['health']: parts.append(f"health {v['health']:+d}")
                parts += v['notes']
                st = [v['status']] if v.get('status') else []
                if parts: L.append(f"      {nm(c)}: {'; '.join(st + parts)}")
                else: unvalued.append(nm(c) + (f" ({st[0]})" if st else ''))
            if unvalued: L.append(f"      {', '.join(unvalued)}: nothing valued; the record: {self.R.effects(b['type'], 6, rev=False)}")
        L.append('\nBLOCKED BY A RESOURCE, A RELIGION OR A CIVIC (what would unblock it)')
        byrel = {}
        for b in [b for b in B if b['resource'] or b['religion']]:
            if b['religion'] and not b['resource'] and not b['wonder']:
                byrel.setdefault(b['religion'], []).append(P.short(b['type'])); continue
            L.append(f"  {P.short(b['type'])}{' (WORLD WONDER)' if b['wonder'] else ''}: {'; '.join(x for x in (b['resource'], b['religion']) if x)}" +
                     (f"; techs {','.join(b['need'])} ~{b['turns']}t" if b['need'] else ''))
        for why, names in byrel.items(): L.append(f"  {', '.join(names)}: {why}")
        # rushing production: which civics allow which hurry (CivicInfo Hurrys; the records have no HurryInfo of their own)
        hur = {}
        for c, (k, r) in self.R.recs.items():
            if k != 'CivicInfo': continue
            for e in lst(r.get('Hurrys')):
                h = e.get('HurryType') if isinstance(e, dict) else e
                if h and (not isinstance(e, dict) or e.get('bHurry', True)): hur.setdefault(h, []).append(c)
        if hur:
            held = set(self.me['civics'].values())
            L.append('\nRUSHING PRODUCTION (civics that allow each hurry; held marked *, else the tech the civic needs)')
            for h, cs in sorted(hur.items()):
                L.append(f"  {P.short(h)}: " + ', '.join(P.short(c) + ('*' if c in held else f" ({P.short(self.R.rec(c).get('TechPrereq') or 'NONE')})") for c in cs))
        L.append('\nUNITS (* in brackets: what is missing)')
        for u in U:
            block = '; '.join(x for x in (u['resource'] and f"needs {u['resource']}", u['building'] and f"needs {u['building']}") if x)
            L.append(f"  {P.short(u['type'])} cost {u['cost']}: {u['stats']}" + (f"; techs {','.join(u['need'])} ~{u['turns']}t" if u['need'] else '') + (f" [{block}]" if block else ''))
        if getattr(self, 'units_hidden', 0): L.append(f"  ({self.units_hidden} more need a building out of reach: missionaries of religions not ours, orders' chapters, ...)")
        L.append('\nTECHS (what each opens; buildings we could use, their valued gain summed over the cities that could build them; * a unit missing something)')
        for t in self.techs(B, U):
            x = [f"buildings {', '.join(t['usable'])} (sum f/h/c {'/'.join(f'{v:+d}' for v in t['total'])}, happy {t['happy']:+d}, health {t['health']:+d})" if t['usable'] else '']
            x += [f"units {', '.join(t['units'])}" if t['units'] else '', f"civics {'; '.join(t['civics'])}" if t['civics'] else '',
                  f"resources {', '.join(t['resources'])}" if t['resources'] else '',
                  f"blocked: {', '.join(f'{n} ({w})' for n, w in t['blocked'][:4])}" if t['blocked'] else '']
            L.append(f"  {P.short(t['tech'])} ~{t['turns']}t: " + ('; '.join(y for y in x if y) or 'opens nothing listed here'))
        return '\n'.join(L)


def main():
    rec, d, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
    h = int(sys.argv[4]) if len(sys.argv) > 4 else 80
    print(Reach(P.Rules(rec), P.load_state(d, n), d, h).text())


if __name__ == '__main__':
    main()
