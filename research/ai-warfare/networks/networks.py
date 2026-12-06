"""Figures for research/ai-warfare/networks/report.md.in: the resource and trade networks of the g10 line.

Run from the repository root:
    python3 research/ai-warfare/networks/networks.py research/ai-warfare/networks/networks.fig.json
It writes that registry (method/figlib.py). The network rules are in netmodel.py.

What it computes, per state of the g10 line (one per turn):
- validation: the model's plot groups against the game's connectedToCapital, and the resources of the capital's group
  against the game's resource list (CvPlayer::getNumAvailableBonuses reads the capital's group, CvPlayer.cpp:5826-5833);
- the seat's network: plots, links, groups, degree, articulation plots (Tarjan), bridges;
- single cuts on the capital's group, by kind: a plot taken out (blockade of a water plot, a plot passing to an enemy, a
  city taken), a route pillaged, an improvement pillaged; each with the cities cut from the capital and the resource
  types the capital's group loses;
- war cuts: the plots of one other player taken out (war with that player, CvPlot::isTradeNetwork);
- each city's vertex connectivity to the capital (Menger: the fewest plots whose removal cuts it), by max flow;
- rivals' networks over the plots the seat has revealed, with each rival's own war list;
- the human's network orders in the logged games (human_commands.csv);
- least-squares fits and run times.
"""
import collections, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'method'))
sys.path.insert(0, HERE)
import figlib
from netmodel import State, DX, DY

RECORDS = '/root/play/records.json'
# The g10 line: g10 is the harness game; t10d replays it from its turn-300 snapshot, t10 is a copy resumed to turn 330.
LINE = [('t10d', 0), ('t10d', 1), ('g10', 0), ('g10', 1), ('g10', 2), ('t10', 24), ('t10', 25), ('t10', 26)]
STATES = [f'/root/play/{g}/play/state.{i}.json' for g, i in LINE]
# Other exported states of the same build, used only for the validation and run-time fits.
EXTRA = [f'/root/play/{g}/play/state.{i}.json' for g, i in
         [('t10d', 6), ('t10c', 0), ('t10b', 0), ('eera', 1), ('eind', 51), ('emed', 49), ('eren', 51)]]
GAMES = [f'{REPO}/research/ai-warfare/games/game{g}/human_commands.csv' for g in (1, 2, 3, 4)]
SRC_STATE = 'harness state file (map export, turn shown)'


# ------------------------------------------------------------------ graph algorithms
OPS = [0]   # plot and link visits, counted (the cost measure of the complexity figures)


def graph(st, pl, cut=frozenset()):
    """Nodes and undirected links of player pl's trade network. Links are tested both ways; asym counts the pairs
    where isTradeNetworkConnected differs by direction (expected none)."""
    nodes = {k for k, p in st.P.items() if st.trade_net(p, pl, cut)}
    adj = {k: set() for k in nodes}
    asym = 0
    for k in nodes:
        a = st.P[k]
        for i in range(8):
            n = (k[0] + DX[i], k[1] + DY[i])
            if n not in nodes or n < k: continue
            ab, ba = st.linked(a, st.P[n], pl, cut), st.linked(st.P[n], a, pl, cut)
            if ab != ba: asym += 1
            if ab or ba: adj[k].add(n); adj[n].add(k)
    return adj, asym


def comps(adj, removed=frozenset()):
    out, gid = {}, 0
    for s in adj:
        if s in out or s in removed: continue
        out[s] = gid; stack = [s]
        while stack:
            k = stack.pop()
            for n in adj[k]:
                if n not in out and n not in removed: out[n] = gid; stack.append(n)
        gid += 1
    return out


def reach(adj, start, removed=frozenset(), drop_edges=frozenset()):
    if start in removed or start not in adj: return set()
    seen = {start}; stack = [start]
    while stack:
        k = stack.pop(); OPS[0] += 1
        for n in adj[k]:
            OPS[0] += 1
            if n in seen or n in removed: continue
            if (k, n) in drop_edges: continue
            seen.add(n); stack.append(n)
    return seen


def tarjan(adj, root):
    """Articulation plots and bridges of root's component (iterative Hopcroft-Tarjan, O(V+E))."""
    disc, low, parent = {root: 0}, {root: 0}, {root: None}
    aps, bridges, t, children = set(), set(), 1, collections.Counter()
    stack = [(root, iter(adj[root]))]
    while stack:
        v, it = stack[-1]; OPS[0] += 1
        for w in it:
            OPS[0] += 1
            if w not in disc:
                parent[w] = v; disc[w] = low[w] = t; t += 1; children[v] += 1
                stack.append((w, iter(adj[w]))); break
            elif w != parent[v]:
                low[v] = min(low[v], disc[w])
        else:
            stack.pop()
            p = parent[v]
            if p is not None:
                low[p] = min(low[p], low[v])
                if low[v] >= disc[p] and parent[p] is not None: aps.add(p)
                if low[v] > disc[p]: bridges.add((p, v)); bridges.add((v, p))
    if children[root] > 1: aps.add(root)
    return aps, bridges


def vertex_connectivity(adj, s, t):
    """Fewest nodes other than s and t whose removal separates s from t (max flow on split nodes, unit capacities)."""
    if t in adj[s]: return None, []   # adjacent: no plot between them can cut them
    cap = collections.defaultdict(int); nb = collections.defaultdict(set)
    def edge(a, b, c):
        cap[a, b] += c; nb[a].add(b); nb[b].add(a)
    for v in adj:
        edge((v, 0), (v, 1), 1 if v not in (s, t) else 1 << 20)
        for w in adj[v]: edge((v, 1), (w, 0), 1 << 20)
    src, dst, flow = (s, 1), (t, 0), 0
    while True:
        prev = {src: None}; q = collections.deque([src])
        while q and dst not in prev:
            u = q.popleft()
            for w in nb[u]:
                if w not in prev and cap[u, w] > 0: prev[w] = u; q.append(w)
        if dst not in prev:
            cut = sorted(v for v in adj if (v, 0) in prev and (v, 1) not in prev)
            return flow, cut
        w = dst
        while prev[w] is not None:
            u = prev[w]; cap[u, w] -= 1; cap[w, u] += 1; w = u
        flow += 1


# ------------------------------------------------------------------ statistics
def describe(xs):
    xs = sorted(xs); n = len(xs)
    if not n: return dict(n=0)
    q = lambda f: xs[min(n - 1, max(0, int(math.floor(f * (n - 1) + 0.5))))]
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else 0.0
    return dict(n=n, mean=round(m, 2), sd=round(sd, 2), min=xs[0], q1=q(.25), median=q(.5), q3=q(.75), max=xs[-1])


def lstsq(xs, ys, deg):
    """Polynomial least squares y = b0 + b1 x + ... (normal equations, Gauss-Jordan). Returns (coefficients, R2, adjR2)."""
    n, p = len(xs), deg + 1
    if n <= p: return None
    A = [[sum(x ** (i + j) for x in xs) for j in range(p)] + [sum(y * x ** i for x, y in zip(xs, ys))] for i in range(p)]
    for c in range(p):
        r = max(range(c, p), key=lambda r: abs(A[r][c]))
        A[c], A[r] = A[r], A[c]
        if abs(A[c][c]) < 1e-12: return None
        for r in range(p):
            if r != c:
                f = A[r][c] / A[c][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    b = [A[i][p] / A[i][i] for i in range(p)]
    my = sum(ys) / n
    sst = sum((y - my) ** 2 for y in ys)
    sse = sum((y - sum(bi * x ** i for i, bi in enumerate(b))) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - sse / sst if sst else float('nan')
    adj = 1 - (1 - r2) * (n - 1) / (n - p) if n > p and sst else float('nan')
    return b, r2, adj


def pearson(xs, ys):
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs)); sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float('nan')


# ------------------------------------------------------------------ the seat's capital group
def resources_of(st, pl, members, sources, free, removed=frozenset()):
    out = collections.Counter(b for k, b in sources.items() if k in members and k not in removed)
    for k, n in free.items():
        if k in members and k not in removed: out.update(n)
    return out


def unit_needs(R, utype):
    """(AND resource, OR resources) of a unit type (UnitInfo BonusType, PrereqBonuses)."""
    u = R['UnitInfo'].get(utype, {})
    a = u.get('BonusType') if u.get('BonusType') not in (None, '', 'NONE') else None
    o = u.get('PrereqBonuses') or []
    if isinstance(o, str): o = [o] if o else []
    o = [x if isinstance(x, str) else x.get('BonusType') for x in o]
    return a, [x for x in o if x]


def untrainable(R, units, before, after):
    """Unit types (of those the seat's cities can train) whose resource need the capital's group met before and not after."""
    out = []
    for u in units:
        a, o = unit_needs(R, u)
        ok = lambda res: (a is None or res.get(a, 0) > 0) and (not o or any(res.get(x, 0) > 0 for x in o))
        if (a or o) and ok(before) and not ok(after): out.append(u)
    return out


def seat_cuts(st, R):
    pl = st.seat
    adj, asym = graph(st, pl)
    cap = next(c for c in st.S['cities'] if c.get('capital'))
    cp = (cap['x'], cap['y'])
    cities = {(c['x'], c['y']): c for c in st.S['cities']}
    members = reach(adj, cp)
    sources, free = st.bonus_sources(pl), st.city_free(pl)
    base = resources_of(st, pl, members, sources, free)
    units = sorted({u['type'] for c in st.S['cities'] for u in c.get('canTrain', [])})
    t0 = OPS[0]
    aps, bridges = tarjan(adj, cp)
    t_tarjan = OPS[0] - t0

    def effect(new_members, removed=frozenset(), sources_=None):
        res = resources_of(st, pl, new_members, sources if sources_ is None else sources_, free, removed)
        lost_c = sorted(k for k in cities if k != cp and k in members and k not in new_members and k not in removed)
        lost_r = sorted(b for b in base if res.get(b, 0) == 0)
        return lost_c, lost_r, untrainable(R, units, base, res), res

    def _self(v):
        """Resource types lost only because the plot itself (its own source or a city's free resources) goes."""
        own = collections.Counter()
        if v in sources: own[sources[v]] += 1
        own.update(free.get(v, {}))
        return sorted(b for b in own if base[b] - own[b] <= 0)
    rows = []
    # plot taken out (blockade, capture, ownership to an enemy): only articulation plots can cut anything
    for v in sorted(aps):
        nm = reach(adj, cp, removed={v})
        lc, lr, lu, _ = effect(nm, removed={v})
        p = st.P[v]
        own = 'seat' if p['owner'] == pl else ('none' if p['owner'] in (None, -1, '') else 'other')
        rows.append(dict(kind='plot', plot=v, water=p['kind'] == 'w', owner=own, city=v in cities, cities=lc, self_res=_self(v),
                         res=lr, units=lu, size=len(members) - len(nm) - 1))
    # route pillaged: candidates are route plots that are articulation plots or end a bridge
    route_plots = [k for k in members if st.P[k]['route'] and k not in cities and not st.is_city(st.P[k], pl)]
    bridge_ends = {a for a, b in bridges}
    def route_cut(k):
        cut = frozenset({('route', k[0], k[1])})
        if not st.trade_net(st.P[k], pl, cut): return reach(adj, cp, removed={k}), {k}
        keep = {n for n in adj[k] if st.linked(st.P[k], st.P[n], pl, cut)}
        drop = {(k, n) for n in adj[k] - keep} | {(n, k) for n in adj[k] - keep}
        return reach(adj, cp, drop_edges=drop), set()
    t0 = OPS[0]; fast = {}
    for k in route_plots:
        if k in aps or k in bridge_ends or k in sources:
            nm, rem = route_cut(k)
            src = dict(sources)
            if k in src and not st.bonus_net(st.P[k], pl, frozenset({('route', k[0], k[1])})): del src[k]
            fast[k] = effect(nm, removed=rem, sources_=src)
    t_fast = OPS[0] - t0 + t_tarjan
    t0 = OPS[0]; brute = {}
    for k in route_plots:
        nm, rem = route_cut(k)
        src = dict(sources)
        if k in src and not st.bonus_net(st.P[k], pl, frozenset({('route', k[0], k[1])})): del src[k]
        brute[k] = effect(nm, removed=rem, sources_=src)
    t_brute = OPS[0] - t0
    agree = all((fast.get(k, ([], [], [], None))[:2] == brute[k][:2]) or (not brute[k][0] and not brute[k][1] and k not in fast)
                for k in route_plots)
    for k, (lc, lr, lu, _) in brute.items():
        if lc or lr:
            rows.append(dict(kind='route', plot=k, water=False, owner='seat' if st.P[k]['owner'] == pl else 'other',
                             city=False, cities=lc, res=lr, units=lu, size=None))
    # improvement pillaged: the only source of a resource type in the group
    for k, b in sources.items():
        if k not in members or st.is_city(st.P[k], pl): continue
        if base.get(b, 0) == 1:
            src = {kk: bb for kk, bb in sources.items() if kk != k}
            lc, lr, lu, _ = effect(members, sources_=src)
            rows.append(dict(kind='improvement', plot=k, water=st.P[k]['kind'] == 'w', owner='seat', city=False,
                             cities=[], res=lr, units=lu, size=None, imp=st.P[k]['improvement'], bonus=b))
    # war with one other player: all its plots out
    wars = []
    others = sorted({st.P[k]['owner'] for k in members if st.P[k]['owner'] not in (None, -1, '', pl)})
    for o in others:
        rem = {k for k in members if st.P[k]['owner'] == o}
        nm = reach(adj, cp, removed=rem)
        lc, lr, lu, _ = effect(nm, removed=rem)
        wars.append(dict(player=o, plots=len(rem), cities=lc, res=lr, units=lu,
                         names=[cities[k]['name'].replace('TXT_KEY_CITY_NAME_', '') for k in lc]))
    # vertex connectivity of each city to the capital
    kc = {k: vertex_connectivity(adj, cp, k) for k in cities if k != cp and k in members}
    kappa = {k: v[0] for k, v in kc.items()}
    mincut = {k: v[1] for k, v in kc.items()}
    # hop distance from the capital, for each articulation plot
    dist = {cp: 0}; q = collections.deque([cp])
    while q:
        k = q.popleft()
        for n in adj[k]:
            if n not in dist: dist[n] = dist[k] + 1; q.append(n)
    links = sum(len(v) for v in adj.values()) // 2
    deg = [len(adj[k]) for k in members]
    return dict(adj=adj, asym=asym, members=members, aps=aps, bridges=bridges, base=base, rows=rows, wars=wars,
                kappa=kappa, mincut=mincut, dist=dist, links=links, deg=deg, route_plots=route_plots, units=units,
                t_tarjan=t_tarjan, t_fast=t_fast, t_brute=t_brute, agree=agree, cand=len(fast),
                groups=len(set(comps(adj).values())), cp=cp, cities=cities,
                V=len(members), E=sum(len(adj[k]) for k in members) // 2)


def rival(st, pid):
    """A rival's network over the plots the seat has revealed, with the rival's own war list."""
    p = st.players[pid]
    st.war[pid] = set(p.get('warsWithTeams') or []) | ({st.seat} if p.get('atWar') else set())
    adj, _ = graph(st, pid)
    known = [(c['x'], c['y']) for c in st.S.get('foreignCities', []) if c['owner'] == pid]
    known = [k for k in known if k in adj]
    if not known: return None
    cg = comps(adj)
    by = collections.Counter(cg[k] for k in known)
    main = by.most_common(1)[0][0]
    ref = next(k for k in known if cg[k] == main)
    members = {k for k, g in cg.items() if g == main}
    aps, bridges = tarjan(adj, ref)
    cut_aps = 0
    for v in aps:
        sub = comps({k: adj[k] for k in members}, removed={v})
        ks = [k for k in known if k in members and k != v]
        cnt = collections.Counter(sub[k] for k in ks)
        if len(cnt) > 1: cut_aps += 1
    sources = st.bonus_sources(pid)
    res = collections.Counter(b for k, b in sources.items() if k in members)
    singles = sorted((k, b) for k, b in sources.items() if k in members and res[b] == 1 and not st.is_city(st.P[k], pid))
    single = len(singles)
    return dict(pid=pid, cities_total=p['cities'], known=len(known), groups=len(by), plots=len(members),
                aps=len(aps), cut_aps=cut_aps, types=len(res), single=single, singles=singles,
                owned=sum(1 for k in members if st.P[k]['owner'] == pid))


def human_orders():
    kinds = ['MISSION_PILLAGE', 'MISSION_PLUNDER', 'MISSION_ROUTE_TO', 'MISSION_SEAPATROL', 'MISSION_BUILD']
    out = []
    for f in GAMES:
        c = collections.Counter(); total = 0
        for line in open(f).read().splitlines()[1:]:
            parts = line.split(',', 2)
            if len(parts) < 3 or parts[1] != 'MISSION': continue
            total += 1
            a = parts[2].split('|')
            if len(a) > 4: c[a[4]] += 1
        out.append([c[k] for k in kinds] + [total])
    return kinds, out


# ------------------------------------------------------------------ main
def main():
    R = json.load(open(RECORDS))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'networks.fig.json')
    reg = figlib.Registry(out, [*STATES, *EXTRA, RECORDS, *GAMES, os.path.join(HERE, 'netmodel.py'), __file__], R)
    states = [State(p, R) for p in STATES]
    S0 = states[0].S
    seat = states[0].seat
    who = f'the seat (player {seat})'
    turns = [s.turn for s in states]
    tr = f'{turns[0]}-{turns[-1]}'
    g = S0['game']
    reg.fig('seat', seat, 'xml', 'harness', turns[0], SRC_STATE + ': game.seat')
    reg.fig('world', g['worldSize'], 'xml', 'game', turns[0], SRC_STATE + ': game.worldSize')
    reg.fig('speed', g['speed'], 'xml', 'game', turns[0], SRC_STATE + ': game.speed')
    reg.fig('handicap', g['handicap'], 'xml', 'game', turns[0], SRC_STATE + ': game.handicap')
    reg.fig('options', ', '.join(o.replace('GAMEOPTION_', '') for o in g['options']), 'xml', 'game', turns[0], SRC_STATE + ': game.options')
    reg.fig('turn_first', turns[0], 'turn', 'game', turns[0], SRC_STATE)
    reg.fig('turn_last', turns[-1], 'turn', 'game', turns[-1], SRC_STATE)
    reg.fig('n_states', len(states), 'runs', 'harness', tr, 'state files of the g10 line: ' + ', '.join(f'{a}/{b}' for a, b in LINE))
    reg.fig('plots_map', len(states[-1].P), 'distinct plots', 'map', turns[-1], SRC_STATE + ': map.plots (revealed plots only)')
    reg.fig('free_world', R['WorldInfo'][g['worldSize']]['iNumFreeBuildingBonuses'], 'xml', 'game', turns[0],
            'records.json WorldInfo ' + g['worldSize'] + ' iNumFreeBuildingBonuses')
    reg.fig('blockade_range', R['Define']['SHIP_BLOCKADE_RANGE']['iDefineIntVal'], 'xml', 'game', turns[0],
            'records.json Define SHIP_BLOCKADE_RANGE iDefineIntVal (read by CvUnit::updatePlunder, CvUnit.cpp:5651)')
    reg.fig('war_with', ', '.join(str(p) for p in sorted(states[-1].war[seat])) or 'none', 'category', who, turns[-1],
            SRC_STATE + ': players[].atWar')
    reg.fig('war_with_304', ', '.join(str(p) for p in sorted(states[4].war[seat])) or 'none', 'category', who, turns[4],
            SRC_STATE + ': players[].atWar')

    # ---- validation over every exported state with cities
    vrows, vlist = [], []
    for path in STATES + EXTRA:
        st = State(path, R); pl = st.seat
        if not st.S.get('cities'): continue
        gg = st.groups(pl)
        cap = next((c for c in st.S['cities'] if c.get('capital')), st.S['cities'][0])
        cg = gg.get((cap['x'], cap['y']))
        agree = sum(1 for c in st.S['cities'] if bool(c.get('connectedToCapital')) == (gg.get((c['x'], c['y'])) == cg))
        model = st.group_bonuses(pl, (cap['x'], cap['y']), g=gg)
        game = {b['bonus']: b['count'] for b in st.S['me']['bonuses']}
        keys = set(model) | set(game)
        eq = sum(1 for k in keys if model.get(k, 0) == game.get(k, 0))
        name = path.split('/')[3] + '/' + path.split('.')[-2]
        vlist.append(name)
        vrows.append([name, st.turn, len(st.S['cities']), agree, len(keys), eq])
    reg.result_table('validation', ['state', 'turn', 'cities', 'connection agrees', 'resource types', 'counts equal'], vrows,
                     'cities at save', 'the seat of each state', 'per row', SRC_STATE + ' and netmodel.py; resource columns are resource types', vlist)
    reg.fig('val_states', len(vrows), 'runs', 'harness', 'per state', 'state files with cities')
    reg.fig('val_city_ok', sum(r[3] for r in vrows), 'cities at save', 'the seats', 'per state', 'netmodel groups vs connectedToCapital')
    reg.fig('val_city_n', sum(r[2] for r in vrows), 'cities at save', 'the seats', 'per state', SRC_STATE + ': cities')
    reg.fig('val_res_ok', sum(r[5] for r in vrows), 'resources', 'the seats', 'per state', 'resource types whose count equals me.bonuses')
    reg.fig('val_res_n', sum(r[4] for r in vrows), 'resources', 'the seats', 'per state', 'resource types in model or me.bonuses')

    # ---- the seat per turn
    res = [seat_cuts(st, R) for st in states]
    extra_res = []
    for path in EXTRA:
        st = State(path, R)
        if any(c.get('capital') for c in st.S.get('cities', [])): extra_res.append(seat_cuts(st, R))
    reg.fig('n_time_states', len(res) + len(extra_res), 'runs', 'the analysis', 'per state', 'states with a capital, timed')
    reg.fig('asym', sum(r['asym'] for r in res), 'links', who, tr, 'pairs where isTradeNetworkConnected differs by direction in the model')
    T = [str(t) for t in turns]
    rows_plots, rows_cuts, rows_res, rows_city, rows_time = [], [], [], [], []
    for t, r in zip(T, res):
        pr = [x for x in r['rows'] if x['kind'] == 'plot']
        cut_p = [x for x in pr if x['cities'] or x['res']]
        rr = [x for x in r['rows'] if x['kind'] == 'route']
        ir = [x for x in r['rows'] if x['kind'] == 'improvement']
        rows_plots.append([t, r['V'], len(r['aps']), len(cut_p), sum(1 for x in cut_p if x['water']),
                           sum(1 for x in cut_p if not x['water'] and x['owner'] == 'seat'),
                           sum(1 for x in cut_p if x['owner'] == 'other'), sum(1 for x in cut_p if x['owner'] == 'none'),
                           len(r['route_plots']), len(rr), sum(1 for x in rr if x['cities']), len(ir)])
        rows_cuts.append([t, r['links'], r['E']])
        rows_res.append([t, len(r['base']), sum(r['base'].values()),
                         len({b for x in r['rows'] if x['kind'] == 'plot' for b in x['res']}),
                         len({b for x in rr for b in x['res']}), len({b for x in ir for b in x['res']}),
                         len({u for x in r['rows'] for u in x['units']})])
        ks = [v for v in r['kappa'].values() if v is not None]
        rows_city.append([t, len(r['cities']), sum(1 for k in r['cities'] if k in r['members']),
                          sum(1 for v in ks if v == 1), sum(1 for v in r['kappa'].values() if v is None),
                          min(ks) if ks else '-', max(ks) if ks else '-'])
        rows_time.append([t, r['V'], r['E'], len(r['route_plots']), r['cand'], r['t_brute'], r['t_fast']])
    reg.fig('groups_last', res[-1]['groups'], 'plot groups', who, turns[-1], 'netmodel graph, connected components')
    reg.fig('groups_304', res[4]['groups'], 'plot groups', who, turns[4], 'netmodel graph, connected components')
    reg.result_table('seat_plots', ['turn', 'capital group', 'articulation', 'articulation that cut', 'of them water',
                                    'seat land', 'other owner', 'unowned', 'route plots', 'route cuts', 'route cuts a city',
                                    'improvement single source'],
                     rows_plots, 'distinct plots', who, tr, 'netmodel.py over the state files; networks.py seat_cuts', T)
    reg.result_table('seat_links', ['turn', 'links', 'links in capital group'], rows_cuts, 'links', who, tr,
                     'netmodel.py: pairs passing CvPlot::isTradeNetworkConnected', T)
    reg.result_table('seat_res', ['turn', 'types', 'count', 'types one plot cut removes', 'types one route pillage removes',
                                  'types one improvement pillage removes', 'unit types that lose a need'],
                     rows_res, 'resources', who, tr, 'netmodel.py; the last column is unit types (UnitInfo BonusType, '
                     'PrereqBonuses) among the cities\' canTrain lists', T)
    reg.result_table('seat_city', ['turn', 'cities', 'in capital group', 'cut by one plot', 'adjacent to capital',
                                   'least plots to cut', 'most plots to cut'], rows_city, 'cities at save', who, tr,
                     'max flow on the netmodel graph (vertex connectivity); the last two columns are plots', T)

    # ---- detail at turn 304 (the war with player 17) and the last turn
    for idx, tag in ((4, '304'), (len(res) - 1, 'last')):
        r, st = res[idx], states[idx]
        cut = [x for x in r['rows'] if (x['cities'] or x['res'])]
        lab = lambda x: f"{x['kind']} ({x['plot'][0]},{x['plot'][1]})"
        over = [lab(x) for x in cut]
        rows = []
        for x in cut:
            p = st.P[x['plot']]
            rows.append([lab(x), 'water' if x['water'] else ('city' if x['city'] else 'land'), x['owner'],
                         len(x['cities']), ', '.join(b.replace('BONUS_', '') for b in x['res']) or '-',
                         ', '.join(b.replace('BONUS_', '') for b in x.get('self_res', x['res'] if x['kind'] != 'plot' else [])) or '-',
                         x['size'] if x['size'] is not None else '-', len(x['units']), r['dist'].get(x['plot'], '-')])
        reg.result_table(f'cuts_{tag}', ['cut', 'plot', 'owner', 'other cities cut', 'resource types lost',
                                         'of them held on the plot itself', 'plots separated', 'unit types lose a need',
                                         'steps from capital'], rows, 'cities at save', who, st.turn,
                         'networks.py seat_cuts; columns 7-9 are plots, unit types and plots', over)
        # each city: fewest plots that cut it from the capital, and one such set
        cover = sorted(k for k in r['kappa'])
        cn = lambda k: r['cities'][k]['name'].replace('TXT_KEY_CITY_NAME_', '')
        reg.result_table(f'kappa_{tag}', ['city', 'plots to cut', 'one smallest cut', 'steps from capital'],
                         [[cn(k), r['kappa'][k] if r['kappa'][k] is not None else 'adjacent',
                           ' '.join(f'({a},{b})' for a, b in r['mincut'][k]) or '-', r['dist'].get(k, '-')] for k in cover],
                         'distinct plots', who, st.turn, 'max flow on split plots (Menger), networks.py vertex_connectivity',
                         [cn(k) for k in cover])
        bres = sorted(r['base'])
        reg.result_table(f'base_{tag}', ['resource', 'count in capital group'], [[b, r['base'][b]] for b in bres], 'resources',
                         who, st.turn, 'netmodel group_bonuses (equals me.bonuses, see validation)', bres, xml='BonusInfo', xml_vals=bres)
        allres = sorted({b for x in cut for b in x['res']})
        if allres:
            reg.result_table(f'cutres_{tag}', ['resource', 'cuts that remove it'],
                             [[b, sum(1 for x in cut if b in x['res'])] for b in allres], 'resources', who, st.turn,
                             'networks.py seat_cuts', allres, xml='BonusInfo', xml_vals=allres)
        wover = [f"player {w['player']}" for w in r['wars']]
        reg.result_table(f'wars_{tag}', ['war with', 'its plots in capital group', 'cities cut off', 'resource types lost', 'unit types lose a need'],
                         [[f"player {w['player']}", w['plots'], ', '.join(w['names']) or '-',
                           ', '.join(b.replace('BONUS_', '') for b in w['res']) or '-', len(w['units'])] for w in r['wars']],
                         'distinct plots', who, st.turn, 'networks.py: plots of one owner removed (CvPlot::isTradeNetwork at war); '
                         'columns 3-5 are city names, resource types and unit types', wover)
        units_lost = sorted({u for x in r['rows'] for u in x['units']} | {u for w in r['wars'] for u in w['units']})
        if units_lost:
            reg.result_table(f'units_{tag}', ['unit', 'cuts that take its need'],
                             [[u, sum(1 for x in r['rows'] if u in x['units']) + sum(1 for w in r['wars'] if u in w['units'])] for u in units_lost],
                             'unit types', who, st.turn, 'networks.py seat_cuts and war cuts', units_lost, xml='UnitInfo', xml_vals=units_lost)
        d = describe(r['deg'])
        reg.result_table(f'deg_{tag}', ['statistic', 'value'], [[k, v] for k, v in d.items()], 'links', who, st.turn,
                         'netmodel graph: links per plot of the capital group', list(d))
        sizes = [x['size'] for x in r['rows'] if x['kind'] == 'plot' and x['size'] is not None]
        d2 = describe(sizes)
        reg.result_table(f'apsize_{tag}', ['statistic', 'value'], [[k, v] for k, v in d2.items()], 'distinct plots', who, st.turn,
                         'plots an articulation plot separates from the capital (excluding itself)', list(d2))
        reg.fig(f'res_types_{tag}', len(r['base']), 'resources', who, st.turn, 'netmodel: resource types in the capital group')
        reg.fig(f'v_{tag}', r['V'], 'distinct plots', who, st.turn, 'netmodel: plots in the capital group')
        reg.fig(f'aps_{tag}', len(r['aps']), 'distinct plots', who, st.turn, 'Tarjan on the capital group')
        reg.fig(f'cuts_n_{tag}', len(cut), 'distinct plots', who, st.turn, 'single cuts that cut a city or a resource type')
        reg.fig(f'kappa1_{tag}', sum(1 for v in r['kappa'].values() if v == 1), 'cities at save', who, st.turn, 'max flow')
        reg.fig(f'cities_{tag}', len(r['cities']), 'cities at save', who, st.turn, SRC_STATE)

    # ---- fits on the seat's articulation plots at the last turn: plots cut off against steps from the capital
    r = res[-1]
    pts = [(r['dist'][x['plot']], x['size']) for x in r['rows'] if x['kind'] == 'plot' and x['size'] is not None]
    fit_rows, fit_over = [], []
    def add_fit(name, xs, ys, deg, who_, turn_):
        f = lstsq(xs, ys, deg)
        fit_over.append(name)
        if f is None: fit_rows.append([name, len(xs), '-', '-', '-', '-', '-']); return
        b, r2, a = f
        bb = [float(f'{x:.4g}') for x in b] + ['-'] * (3 - len(b))
        fit_rows.append([name, len(xs)] + bb[:3] + [round(r2, 3), round(a, 3)])
    if pts:
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        add_fit('separated plots ~ steps, linear', xs, ys, 1, who, turns[-1])
        add_fit('separated plots ~ steps, quadratic', xs, ys, 2, who, turns[-1])
        reg.fig('r_sep_steps', round(pearson(xs, ys), 3), 'fit statistic', who, turns[-1], 'Pearson r over articulation plots', n=len(xs))
    # network growth over the turns
    xs = [float(t) for t in turns]
    add_fit('capital group plots ~ turn, linear', xs, [float(r['V']) for r in res], 1, who, tr)
    add_fit('capital group plots ~ turn, quadratic', xs, [float(r['V']) for r in res], 2, who, tr)
    add_fit('articulation plots ~ capital group plots, linear', [float(r['V']) for r in res], [float(len(r['aps'])) for r in res], 1, who, tr)

    # ---- rivals at the last turn and at 304
    rv = {}
    for idx in (4, len(states) - 1):
        st = states[idx]
        rows, over = [], []
        for pid in sorted(st.players):
            x = rival(st, pid)
            if not x: continue
            over.append(f'player {pid}')
            rows.append([f'player {pid}', x['plots'], x['owned'], x['aps'], x['cut_aps'], x['single']])
            rv.setdefault(idx, []).append(x)
        reg.result_table(f'rivals_{st.turn}', ['rival', 'main group plots (revealed)', 'of them its own', 'articulation',
                                               'articulation that cut a known city', 'single-source improvement plots'],
                         rows, 'distinct plots', 'rivals with a known city', st.turn,
                         'netmodel over the plots the seat has revealed, each rival\'s warsWithTeams', over)
        rows2 = [[f"player {x['pid']}", x['cities_total'], x['known'], x['groups']] for x in rv[idx]]
        reg.result_table(f'rivalcities_{st.turn}', ['rival', 'cities (players[].cities)', 'known to the seat', 'groups holding them'],
                         rows2, 'cities at save', 'rivals with a known city', st.turn, SRC_STATE + ': players, foreignCities', over)
    x = rv[len(states) - 1]
    for idx in (4, len(states) - 1):
        st = states[idx]
        for a in rv[idx]:
            if a['pid'] not in st.war[seat] or not a['singles']: continue
            over = [f'({k[0]},{k[1]})' for k, _ in a['singles']]
            bl = sorted({b for _, b in a['singles']})
            reg.result_table(f"enemy_{a['pid']}_{st.turn}", ['plot', 'resource', 'improvement (as last seen)', 'owner'],
                             [[f'({k[0]},{k[1]})', b, st.P[k]['improvement'], st.P[k]['owner']] for k, b in a['singles']],
                             'distinct plots', f"player {a['pid']} (at war with the seat)", st.turn,
                             'netmodel bonus_sources over revealed plots: the only source of its type in the main group', over,
                             xml='BonusInfo', xml_vals=bl)
    xs, ys = [float(a['plots']) for a in x], [float(a['aps']) for a in x]
    add_fit('rival articulation ~ main group plots, linear', xs, ys, 1, 'rivals', turns[-1])
    add_fit('rival articulation ~ main group plots, quadratic', xs, ys, 2, 'rivals', turns[-1])

    # ---- run time: brute force route scan against R (V + E), over every state of the line
    times = [(len(r['route_plots']) * (r['V'] + r['E']), r['t_brute']) for r in res + extra_res]
    add_fit('route scan operations ~ R(V+E), linear', [float(a) for a, _ in times], [float(b) for _, b in times], 1, 'the analysis', 'per state')
    add_fit('route scan operations ~ R(V+E), quadratic', [float(a) for a, _ in times], [float(b) for _, b in times], 2, 'the analysis', 'per state')
    reg.result_table('fits', ['model', 'n', 'b0', 'b1', 'b2', 'R2', 'adjusted R2'], fit_rows, 'fit statistic', 'per row',
                     'per row', 'networks.py lstsq (normal equations); n is the cases fitted', fit_over)
    reg.result_table('times', ['turn', 'plots V', 'links E', 'route plots R', 'candidates', 'brute force', 'Tarjan and candidates'],
                     rows_time, 'operations', 'the analysis', tr, 'networks.py OPS counter; columns 2-5 are plots, links, '
                     'plots and plots', T)
    reg.fig('fast_share_last', round(res[-1]['t_fast'] / res[-1]['t_brute'], 3), 'share', 'the analysis', turns[-1],
            'operations of Tarjan and candidates over operations of the brute-force route scan', n=res[-1]['t_brute'])
    cap = next(c for c in states[-1].S['cities'] if c.get('capital'))
    reg.fig('capital', cap['name'].replace('TXT_KEY_CITY_NAME_', ''), 'category', who, turns[-1], SRC_STATE + ': cities[].capital')
    reg.fig('route_plots_last', len(res[-1]['route_plots']), 'distinct plots', who, turns[-1], 'route plots of the capital group, not cities')
    reg.fig('route_plots_304', len(res[4]['route_plots']), 'distinct plots', who, turns[4], 'route plots of the capital group, not cities')
    reg.fig('map_plots', S0['map']['w'] * S0['map']['h'], 'distinct plots', 'map', turns[0], SRC_STATE + ': map.w times map.h')
    reg.fig('plots_map_304', len(states[4].P), 'distinct plots', 'map', turns[4], SRC_STATE + ': map.plots (revealed plots only)')
    for idx, tag in ((4, '304'), (len(res) - 1, 'last')):
        r = res[idx]
        wc = [w for w in r['wars'] if w['cities'] or w['res']]
        reg.fig(f'war_cut_players_{tag}', ', '.join(str(w['player']) for w in wc) or 'none', 'category', who, turns[idx],
                'networks.py war cuts')
        reg.fig(f'war_cut_cities_{tag}', ', '.join(n for w in wc for n in w['names']) or 'none', 'category', who, turns[idx],
                'networks.py war cuts')
        km = min(v for v in r['kappa'].values() if v is not None)
        reg.fig(f'kappa_min_{tag}', km, 'distinct plots', who, turns[idx], 'max flow (vertex connectivity) to the capital')
        reg.fig(f'kappa_min_city_{tag}', ', '.join(r['cities'][k]['name'].replace('TXT_KEY_CITY_NAME_', '')
                for k, v in r['kappa'].items() if v == km), 'category', who, turns[idx], 'max flow')
        reg.fig(f'kappa_max_{tag}', max(v for v in r['kappa'].values() if v is not None), 'distinct plots', who, turns[idx], 'max flow')
        reg.fig(f'water_cut_{tag}', sum(1 for x in r['rows'] if x['kind'] == 'plot' and x['water'] and (x['cities'] or x['res'])),
                'distinct plots', who, turns[idx], 'articulation water plots whose blockade cuts a city or a resource type')
        reg.fig(f'route_cut_{tag}', sum(1 for x in r['rows'] if x['kind'] == 'route'), 'distinct plots', who, turns[idx],
                'route plots whose pillage cuts a city or a resource type')
        reg.fig(f'imp_cut_{tag}', sum(1 for x in r['rows'] if x['kind'] == 'improvement'), 'distinct plots', who, turns[idx],
                'improvement plots that are the only source of their type')
    e = [a for a in rv[len(states) - 1] if a['pid'] in states[-1].war[seat]]
    reg.fig('enemy_single_last', sum(a['single'] for a in e), 'distinct plots', 'rivals at war with the seat', turns[-1],
            'single-source improvement plots in their main groups, revealed plots')
    reg.fig('rival_cut_aps_last', sum(a['cut_aps'] for a in rv[len(states) - 1]), 'distinct plots', 'rivals with a known city',
            turns[-1], 'articulation plots that cut a known city from the others')
    reg.fig('rival_known_last', sum(a['known'] for a in rv[len(states) - 1]), 'cities at save', 'rivals', turns[-1], SRC_STATE + ': foreignCities')
    reg.fig('rival_n_last', len(rv[len(states) - 1]), 'category', 'rivals', turns[-1], 'rivals with a known city in the revealed network')
    kinds_, hrows_ = human_orders()
    for i, k in enumerate(kinds_):
        reg.fig('human_' + k.replace('MISSION_', '').lower(), sum(h[i] for h in hrows_), 'orders', 'the human', 'whole game',
                'human_commands.csv, games 1-4')
    reg.fig('human_missions', sum(h[-1] for h in hrows_), 'orders', 'the human', 'whole game', 'human_commands.csv, games 1-4')
    reg.fig('agree_all', all(r['agree'] for r in res), 'category', 'the analysis', tr,
            'brute-force route scan and Tarjan candidates give the same cuts')

    # ---- the human's orders
    kinds, hrows = human_orders()
    over = [f'game{g}' for g in (1, 2, 3, 4)]
    reg.result_table('human', ['game'] + [k.replace('MISSION_', '') for k in kinds] + ['all MISSION lines'],
                     [[o] + h for o, h in zip(over, hrows)], 'orders', 'the human', 'whole game',
                     'research/ai-warfare/games/game*/human_commands.csv (MISSION lines, field 5)', over)
    reg.save()
    print('wrote', out, len(reg.figs), 'figures')


if __name__ == '__main__':
    main()
