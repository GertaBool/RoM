"""The resource network of a saved harness state, by the DLL's rules (research/ai-warfare/networks/report.md.in).

A player's plot groups (CvPlotGroup) are the connected sets of plots that carry its trade network. The rules, read
through the code map (codemap/queries, map commit ede81881b7de):
- a plot carries the network for team T (CvPlot::isTradeNetwork, CvPlot.cpp:4059-4082) unless T is at war with the
  plot's team, an enemy blockades it, it is impassable and not a river network plot (isTradeNetworkImpassable,
  CvPlot.cpp:3989; isImpassable, CvPlot.cpp:4207-4217: a peak, or impassable terrain or feature), or it is unowned and
  not revealed; and then only if it is a bonus network plot (CvPlot::isBonusNetwork, CvPlot.cpp:4036-4051): a route, a
  river network plot, or network terrain;
- river network (CvPlot::isRiverNetwork, CvPlot.cpp:3994-4006): a river plot, and T has river trade or owns the plot;
- network terrain (CvPlot::isNetworkTerrain, CvPlot.cpp:4017-4026): T has the terrain's trade, or the plot is water T owns;
- river and terrain trade come from techs (CvTeam::processTech, CvTeam.cpp:6886-6897: TechInfo TerrainTrades, bRiverTrade);
- two adjacent plots are linked (CvPlot::isTradeNetworkConnected, CvPlot.cpp:4090-4164) by route to route, by T's city
  to network terrain, by network terrain to network terrain, and by a river connection between river network plots or
  between a river network plot and network terrain (CvPlot::isRiverConnection, CvPlot.cpp:1724-1756);
- a resource counts in the group of its plot's owner (CvPlot::updatePlotGroupBonus, CvPlot.cpp:1281-1323) when the
  owner's team has its TechCityTrade, the plot is a city or has an improvement that trades it (BonusTypeStructs
  bBonusTrade), and the plot is a bonus network plot;
- a city's buildings add free resources to the city (CvCity::processBuilding, CvCity.cpp:4449-4452: FreeBonus times
  CvGame::getNumFreeBonuses, CvGame.cpp:4257-4266, which is the building's iNumFreeBonuses, or the world size's
  iNumFreeBuildingBonuses when that is -1), and a city's free resources count in its plot group.

The state carries the plots the seat has revealed, as last seen (route, improvement, owner). It does not carry
blockades (taken as none) or plots never revealed. A fort-like improvement (bActsAsCity) is taken as a city of its
plot's team.
"""
import json
from collections import Counter

# DirectionTypes: N, NE, E, SE, S, SW, W, NW (CvEnums.h), as offsets (GC.getPlotDirectionX/Y)
DX = (0, 1, 1, 1, 0, -1, -1, -1)
DY = (1, 1, 0, -1, -1, -1, 0, 1)
F = ('x', 'y', 'terrain', 'kind', 'feature', 'river', 'bonus', 'improvement', 'route', 'owner', 'food', 'hammers',
     'commerce', 'coastal', 'fresh', 'canFound', 'city', 'visible', 'area', 'builds', 'riverCross')
# CvPlot::isRiverConnection: the crossings that make a river connection in each direction (CvPlot.cpp:1724-1756)
RIVCON = {0: (2, 6), 1: (0, 2), 2: (0, 4), 3: (4, 2), 4: (2, 6), 5: (4, 6), 6: (0, 4), 7: (0, 6)}


def flat(v):
    """The entries of a record list, which records.json may nest one level ([[{...}, ...]])."""
    for x in v:
        if isinstance(x, list): yield from flat(x)
        elif isinstance(x, dict): yield x


def direction(a, b):
    d = (b[0] - a[0], b[1] - a[1])
    for i in range(8):
        if (DX[i], DY[i]) == d: return i
    return None


class State:
    def __init__(self, path, records):
        S = json.load(open(path))
        self.S, self.R, self.path = S, records, path
        self.turn = S['game']['turn']
        self.P = {(p[0], p[1]): dict(zip(F, p)) for p in S['map']['plots']}
        cities = S.get('cities', [])
        self.seat = next(iter({self.P[(c['x'], c['y'])]['owner'] for c in cities}), None) if cities else S['game'].get('seat')
        self.players = {p['id']: p for p in S['players']}
        # every met player's team is its id in these states (players[].team == id); the seat's too
        self.team = {pid: p['team'] for pid, p in self.players.items()}
        self.team[self.seat] = self.seat
        mine = set(S['me']['techs'])
        self.techs = {self.seat: mine}
        for pid, p in self.players.items():   # ours, less the techs we have and they lack, plus theirs we lack
            self.techs[pid] = (mine - {t['tech'] for t in p['techsWeHave']}) | {t['tech'] for t in p['techsTheyHave']}
        self.war = {self.seat: {pid for pid, p in self.players.items() if p['atWar']}}
        T = records['TechInfo']
        self.rtrade = {pid: any(T[t].get('bRiverTrade') for t in ts if t in T) for pid, ts in self.techs.items()}
        self.ttrade = {pid: {x['TerrainType'] for t in ts if t in T for x in (T[t].get('TerrainTrades') or []) if x.get('bTerrainTrade')}
                       for pid, ts in self.techs.items()}
        self.city_owner = {(c['x'], c['y']): self.seat for c in cities}
        for c in S.get('foreignCities', []): self.city_owner[(c['x'], c['y'])] = c['owner']

    # ---------------------------------------------------------------- plot predicates for player pl
    def pteam(self, p):
        return self.team.get(p['owner'], p['owner']) if p['owner'] not in (None, -1) else None

    def is_city(self, p, pl):
        if p['city'] and self.pteam(p) == self.team[pl]: return True
        imp = p['improvement']
        if imp:
            r = self.R['ImprovementInfo'].get('IMPROVEMENT_' + imp, {})
            if r.get('bActsAsCity') and self.pteam(p) == self.team[pl]: return True
        return False

    def impassable(self, p):
        if p['kind'] == 'p': return True
        if p['feature']:
            return bool(self.R['FeatureInfo'].get('FEATURE_' + p['feature'], {}).get('bImpassable'))
        return bool(self.R['TerrainInfo'].get('TERRAIN_' + p['terrain'], {}).get('bImpassable'))

    def river_net(self, p, pl):
        return bool(p['river']) and (self.rtrade[pl] or self.pteam(p) == self.team[pl])

    def net_terrain(self, p, pl):
        if ('TERRAIN_' + p['terrain']) in self.ttrade[pl]: return True
        return p['kind'] == 'w' and self.pteam(p) == self.team[pl]

    def bonus_net(self, p, pl, cut):
        route = p['route'] and ('route', p['x'], p['y']) not in cut
        return bool(route) or self.river_net(p, pl) or self.net_terrain(p, pl)

    def trade_net(self, p, pl, cut):
        if ('plot', p['x'], p['y']) in cut: return False   # a blockade, or the plot taken out
        t = self.pteam(p)
        if t is not None and t in self.war.get(pl, set()): return False
        if self.impassable(p) and not self.river_net(p, pl): return False
        return self.bonus_net(p, pl, cut)

    def river_conn(self, p, d):
        a, b = RIVCON[d]
        rc = p['riverCross'] or 0
        return bool(rc >> a & 1 or rc >> b & 1)

    def linked(self, a, b, pl, cut):
        """CvPlot::isTradeNetworkConnected(b) seen from a, for player pl (CvPlot.cpp:4090-4164)."""
        w = self.war.get(pl, set())
        if self.pteam(a) in w or self.pteam(b) in w: return False
        if (self.impassable(a) and not self.river_net(a, pl)) or (self.impassable(b) and not self.river_net(b, pl)): return False
        ra = a['route'] and ('route', a['x'], a['y']) not in cut
        rb = b['route'] and ('route', b['x'], b['y']) not in cut
        if ra and rb: return True
        nta, ntb = self.net_terrain(a, pl), self.net_terrain(b, pl)
        if self.is_city(a, pl) and ntb: return True
        if nta:
            if self.is_city(b, pl): return True
            if ntb: return True
            if self.river_net(b, pl) and self.river_conn(b, direction((b['x'], b['y']), (a['x'], a['y']))): return True
        if self.river_net(a, pl):
            dab, dba = direction((a['x'], a['y']), (b['x'], b['y'])), direction((b['x'], b['y']), (a['x'], a['y']))
            if ntb and self.river_conn(a, dab): return True
            if (self.river_conn(a, dab) or self.river_conn(b, dba)) and self.river_net(b, pl): return True
        return False

    # ---------------------------------------------------------------- groups
    def groups(self, pl, cut=frozenset(), only_own=False):
        """Plot groups of player pl: {plot: group id}. only_own: the player's own plots only (a rival's network as its
        own territory gives it, without foreign plots whose war and blockade state the seat does not know)."""
        nodes = {k for k, p in self.P.items() if self.trade_net(p, pl, cut) and (not only_own or self.pteam(p) == self.team[pl])}
        gid, out = 0, {}
        for s in nodes:
            if s in out: continue
            out[s] = gid; st = [s]
            while st:
                k = st.pop(); a = self.P[k]
                for i in range(8):
                    n = (k[0] + DX[i], k[1] + DY[i])
                    if n in nodes and n not in out and self.linked(a, self.P[n], pl, cut):
                        out[n] = gid; st.append(n)
            gid += 1
        return out

    def bonus_sources(self, pl, cut=frozenset()):
        """Plots of player pl whose resource counts in its plot group (CvPlot::updatePlotGroupBonus)."""
        B, I, T = self.R['BonusInfo'], self.R['ImprovementInfo'], self.techs[pl]
        out = {}
        for k, p in self.P.items():
            if p['owner'] != pl or not p['bonus']: continue
            b = 'BONUS_' + p['bonus']; rec = B.get(b)
            if not rec: continue
            if rec.get('TechObsolete') not in (None, 'NONE') and rec['TechObsolete'] in T: continue
            if rec.get('TechCityTrade') not in (None, 'NONE') and rec['TechCityTrade'] not in T: continue
            ok = self.is_city(p, pl)
            imp = p['improvement']
            if not ok and imp and ('imp', k[0], k[1]) not in cut:
                for s in flat(I.get('IMPROVEMENT_' + imp, {}).get('BonusTypeStructs') or []):
                    if s.get('BonusType') == b and s.get('bBonusTrade'): ok = True
            if ok and self.bonus_net(p, pl, cut): out[k] = b
        return out

    def city_free(self, pl):
        """{city plot: Counter of free resources from its buildings}, for the seat's cities (only their buildings are in
        the state). A building made obsolete by a tech of the player is taken to give none."""
        if pl != self.seat: return {}
        B, W, T = self.R['BuildingInfo'], self.R['WorldInfo'], self.techs[pl]
        world = W.get(self.S['game'].get('worldSize'), {}).get('iNumFreeBuildingBonuses', 0)
        out = {}
        for c in self.S.get('cities', []):
            n = Counter()
            for b in c.get('buildings', []) + c.get('freeBuildings', []):
                r = B.get(b, {})
                fb = r.get('FreeBonus')
                if fb in (None, '', 'NONE'): continue
                if r.get('ObsoleteTech') not in (None, '', 'NONE') and r['ObsoleteTech'] in T: continue
                k = r.get('iNumFreeBonuses', 0)
                n[fb] += world if k == -1 else k
            out[(c['x'], c['y'])] = n
        return out

    def group_bonuses(self, pl, plot, cut=frozenset(), g=None):
        """Counter of the resources in the plot group holding plot, for player pl."""
        g = self.groups(pl, cut) if g is None else g
        gid = g.get(plot)
        out = Counter(b for k, b in self.bonus_sources(pl, cut).items() if g.get(k) == gid and gid is not None)
        for k, n in self.city_free(pl).items():
            if g.get(k) == gid and gid is not None and ('plot', k[0], k[1]) not in cut: out.update(n)
        return out
