"""Cross-check Rust fast code against literal Python reference (ref.py).
Build first:  cd dcol && cargo build --release
Usage:        python crosscheck.py [seed]   (writes two scratch files _cc_or.txt, _cc_g.txt here)"""
import random, subprocess, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref

D = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(D, "dcol", "target", "release", "dcol" + (".exe" if os.name == "nt" else ""))
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
KMAX = 4

# ---- oriented mode: random oriented graphs ----
cases = []
for t in range(60):
    n = random.randint(1, 6)
    p = random.random()
    arcs = []
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < p:
                arcs.append((u, v) if random.random() < 0.5 else (v, u))
    cases.append((n, arcs))
fn = os.path.join(D, "_cc_or.txt")
with open(fn, "w") as f:
    for n, arcs in cases:
        f.write(f"{n} {len(arcs)} " + " ".join(f"{u} {v}" for u, v in arcs) + "\n")
out = subprocess.run([EXE, "oriented", str(KMAX), fn], capture_output=True, text=True).stdout.split("\n")
rust = {}
for line in out:
    if not line.strip():
        continue
    parts = line.split()
    gid, k = int(parts[0]), int(parts[1])
    rust[(gid, k)] = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in parts[2:]}
bad = 0
for gid, (n, arcs) in enumerate(cases):
    for k in range(1, KMAX + 1):
        b = ref.params(n, arcs, k)
        edges = [(min(u, v), max(u, v)) for u, v in arcs]
        u = ref.undirected_params(n, edges, k)
        r = rust[(gid, k)]
        exp = {"colp": b["col+"], "colm": b["col-"], "col": b["col"], "wcolp": b["wcol+"],
               "wcolm": b["wcol-"], "wcol": b["wcol"], "ucol": u["col_k"], "uwcol": u["wcol_k"]}
        if exp != r:
            bad += 1
            print("MISMATCH", n, arcs, k, exp, r)
print("oriented cases checked:", len(cases) * KMAX, "mismatches:", bad)

# ---- graph mode: small random graphs, max over orientations ----
gcases = []
for t in range(25):
    n = random.randint(2, 5)
    p = random.random()
    edges = [(u, v) for u in range(n) for v in range(u + 1, n) if random.random() < p]
    if len(edges) > 8:
        edges = edges[:8]
    gcases.append((n, edges))
fn = os.path.join(D, "_cc_g.txt")
with open(fn, "w") as f:
    for n, e in gcases:
        f.write(f"{n} {len(e)} " + " ".join(f"{u} {v}" for u, v in e) + "\n")
out = subprocess.run([EXE, "graph", "3", fn], capture_output=True, text=True).stdout.split("\n")
gbad = 0
for line in out:
    if not line.strip():
        continue
    parts = line.split()
    gid, k = int(parts[0]), int(parts[1])
    r = dict(kv.split("=") for kv in parts[2:])
    n, e = gcases[gid]
    res = ref.graph_params(n, e, k)
    exp = {"col": max(res["col"]), "colp": max(res["col+"]), "wcol": max(res["wcol"]), "wcolp": max(res["wcol+"]),
           "colpset": ",".join(map(str, sorted(res["col+"]))), "wcolpset": ",".join(map(str, sorted(res["wcol+"])))}
    # also check paper's Observation 3.3: graph-level col+ = col-
    assert max(res["col+"]) == max(res["col-"]) and max(res["wcol+"]) == max(res["wcol-"])
    got = {key: r[key] for key in exp}
    got = {kk: (int(v) if kk not in ("colpset", "wcolpset") else v) for kk, v in got.items()}
    if exp != got:
        gbad += 1
        print("GMISMATCH", n, e, k, exp, got)
print("graph cases checked:", len(gcases) * 3, "mismatches:", gbad)
