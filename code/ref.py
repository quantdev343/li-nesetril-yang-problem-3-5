"""Literal reference implementation (slow) of the directed generalized colouring
numbers of Li-Nesetril-Yang, arXiv:2611.33681.

Oriented graph: n vertices, arcs = list of (u,v).  sigma = permutation (tuple), pos[v] = index.
x is weakly (k,+)-reachable from y: pos[x] <= pos[y] and there is a directed PATH
  y -> ... -> x with <= k arcs, every vertex z on it has pos[x] <= pos[z].
strongly: additionally every INTERNAL vertex z has pos[y] < pos[z].
(k,-): same in the reversed orientation.  y itself is in all sets (path of length 0).
Parameters: min over sigma of max over y of |set|.  Graph versions: max over orientations.
Implementation: enumerate all simple directed paths of length <= k explicitly, all n! orders.
"""
import itertools


def simple_paths(n, out, k):
    """all simple directed paths with <= k arcs, as tuples of vertices"""
    res = []

    def dfs(p):
        res.append(tuple(p))
        if len(p) - 1 == k:
            return
        for w in out[p[-1]]:
            if w not in p:
                p.append(w)
                dfs(p)
                p.pop()
    for v in range(n):
        dfs([v])
    return res


def reach_sets(n, paths, pos, strong):
    S = [set() for _ in range(n)]
    for p in paths:
        y, x = p[0], p[-1]
        if pos[x] > pos[y]:
            continue
        if strong:
            ok = all(pos[z] > pos[y] for z in p[1:-1])
        else:
            ok = all(pos[z] >= pos[x] for z in p)
        if ok:
            S[y].add(x)
    return S


def params(n, arcs, k):
    """returns dict col_plus, col_minus, col, wcol_plus, wcol_minus, wcol for the oriented graph"""
    out = [[] for _ in range(n)]
    inn = [[] for _ in range(n)]
    for u, v in arcs:
        out[u].append(v)
        inn[v].append(u)
    Pp = simple_paths(n, out, k)
    Pm = simple_paths(n, inn, k)
    best = {key: 10**9 for key in ["col+", "col-", "col", "wcol+", "wcol-", "wcol"]}
    for sigma in itertools.permutations(range(n)):
        pos = [0] * n
        for i, v in enumerate(sigma):
            pos[v] = i
        for strong, name in [(True, "col"), (False, "wcol")]:
            Sp = reach_sets(n, Pp, pos, strong)
            Sm = reach_sets(n, Pm, pos, strong)
            vp = max(len(s) for s in Sp)
            vm = max(len(s) for s in Sm)
            vc = max(len(Sp[y] | Sm[y]) for y in range(n))
            best[name + "+"] = min(best[name + "+"], vp)
            best[name + "-"] = min(best[name + "-"], vm)
            best[name] = min(best[name], vc)
    return best


def undirected_params(n, edges, k):
    arcs = list(edges) + [(v, u) for u, v in edges]
    b = params(n, arcs, k)
    return {"col_k": b["col+"], "wcol_k": b["wcol+"]}


def graph_params(n, edges, k):
    """max over all 2^m orientations"""
    m = len(edges)
    res = {}
    for mask in range(1 << m):
        arcs = [(u, v) if (mask >> i) & 1 == 0 else (v, u) for i, (u, v) in enumerate(edges)]
        b = params(n, arcs, k)
        for key, val in b.items():
            res.setdefault(key, set()).add(val)
    return res
