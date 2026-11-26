# Fresh literal brute force of Li-Nesetril-Yang Sec 3.2 definitions.
import itertools, sys

def paths_from(y, out, k):
    # all simple directed paths starting at y with <= k arcs (as vertex lists)
    res = []
    def dfs(p):
        res.append(p)
        if len(p) - 1 == k: return
        for w in out[p[-1]]:
            if w not in p: dfs(p + [w])
    dfs([y]); return res

def sets(n, arcs, sigma, k, strong):
    pos = {v: i for i, v in enumerate(sigma)}
    out = {v: [] for v in range(n)}; inn = {v: [] for v in range(n)}
    for a, b in arcs: out[a].append(b); inn[b].append(a)
    def reach(adj, y):
        R = set()
        for p in paths_from(y, adj, k):
            x = p[-1]
            if pos[x] > pos[y]: continue
            if any(pos[z] < pos[x] for z in p): continue
            if strong and any(pos[z] <= pos[y] for z in p[1:-1]): continue
            R.add(x)
        return R
    plus = {y: reach(out, y) for y in range(n)}   # directed y -> x
    minus = {y: reach(inn, y) for y in range(n)}  # (k,-): reversed orientation, i.e. x -> y
    return plus, minus

def oriented_values(n, arcs, k, strong):
    best_pm, best_u = 10**9, 10**9
    for sigma in itertools.permutations(range(n)):
        p, m = sets(n, arcs, sigma, k, strong)
        best_pm = min(best_pm, max(len(p[y]) for y in range(n)))
        best_u = min(best_u, max(len(p[y] | m[y]) for y in range(n)))
    return best_pm, best_u   # (+ value, union value)

def graph_values(n, edges, k, strong):
    plus_vals, uni_vals = [], []
    for bits in range(2 ** len(edges)):
        arcs = [(a, b) if (bits >> i) & 1 == 0 else (b, a) for i, (a, b) in enumerate(edges)]
        pv, uv = oriented_values(n, arcs, k, strong)
        plus_vals.append(pv); uni_vals.append(uv)
    return max(plus_vals), max(uni_vals), sorted(set(plus_vals)), sorted(set(uni_vals))

def undirected_wcol(n, edges, k):
    arcs = edges + [(b, a) for a, b in edges]  # symmetric digraph -> undirected paths
    return oriented_values(n, arcs, k, False)[0]

if __name__ == "__main__":
    P4 = (4, [(0, 1), (1, 2), (2, 3)])
    G6 = (6, [(0,1),(0,4),(0,5),(1,2),(2,3),(2,5),(3,4),(3,5),(4,5)])
    for name, (n, E) in [("P4", P4), ("G6", G6)]:
        for k in (1, 2, 3):
            for strong in (False, True):
                mp, mu, sp, su = graph_values(n, E, k, strong)
                tag = "col" if strong else "wcol"
                print(f"{name} k={k} {tag}: {tag}->+_k(G)={mp} {tag}->_k(G)={mu}  +vals over orientations={sp}  union vals={su}")
        print(name, "undirected wcol_2 =", undirected_wcol(n, E, 2))
    # paths, directed orientation only, large k
    for nn in range(2, 9):
        E = [(i, i+1) for i in range(nn-1)]
        print("dipath n=%d k=n: (+, union) =" % nn, oriented_values(nn, E, nn, False))
