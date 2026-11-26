"""Independent verification (networkx-based, all n! orders, all 2^m orientations)
of the counterexamples to Problems 3.5 / 3.6 (wcol part), arXiv:2611.33681.
Implements the definitions literally:
  x in W^{k,+}(y)  iff  x <=_s y and there is a directed path y->x with <=k arcs,
                        all of whose vertices z satisfy x <=_s z.
  W^{k,-}: same in the reversed orientation.  W^k(y) = W^{k,+}(y) u W^{k,-}(y).
  wcol(+)_k(D) = min_s max_y |W|;  graph version = max over orientations.
"""
import itertools
import networkx as nx


def weak_sets(D, sigma, k):
    pos = {v: i for i, v in enumerate(sigma)}
    W = {y: {y} for y in D}
    for y in D:
        for x in D:
            if x == y or pos[x] > pos[y]:
                continue
            for P in nx.all_simple_paths(D, y, x, cutoff=k):
                if all(pos[z] >= pos[x] for z in P):
                    W[y].add(x)
                    break
    return W


def wcols(D, k):
    R = D.reverse(copy=True)
    plus = minus = comb = 10**9
    for sigma in itertools.permutations(D.nodes()):
        Wp, Wm = weak_sets(D, sigma, k), weak_sets(R, sigma, k)
        plus = min(plus, max(len(s) for s in Wp.values()))
        minus = min(minus, max(len(s) for s in Wm.values()))
        comb = min(comb, max(len(Wp[y] | Wm[y]) for y in D))
    return plus, minus, comb


def graph_level(n, edges, k):
    vals_plus, vals_comb = set(), set()
    for bits in itertools.product([0, 1], repeat=len(edges)):
        D = nx.DiGraph()
        D.add_nodes_from(range(n))
        D.add_edges_from((u, v) if b == 0 else (v, u) for (u, v), b in zip(edges, bits))
        p, m, c = wcols(D, k)
        vals_plus.add(p)
        vals_comb.add(c)
    return max(vals_comb), max(vals_plus), sorted(vals_plus)


if __name__ == "__main__":
    tests = [
        ("P4 (path 3-0-1-2)", 4, [(0, 1), (0, 3), (1, 2)], 2),
        ("6-vertex, 9-edge graph", 6, [(0, 1), (0, 4), (0, 5), (1, 2), (2, 3), (2, 5), (3, 4), (3, 5), (4, 5)], 2),
    ]
    for name, n, e, k in tests:
        w, wp, s = graph_level(n, e, k)
        print(f"{name}, k={k}: wcol_k(G)={w}  wcol+_k(G)={wp}  values of wcol+_k over orientations={s}"
              f"  -> 3.5 violated: {w > 2 * wp};  3.6 target ceil(w/2)={(w + 1) // 2} attained: {(w + 1) // 2 in s}")
