import sys
from fractions import Fraction
from collections import defaultdict

graphs = [l.split() for l in open(sys.argv[1]) if l.strip()]
best = defaultdict(lambda: (Fraction(0), []))
fails36 = []
sanity = 0
for line in open(sys.argv[2]):
    p = line.split()
    if not p:
        continue
    gid, k = int(p[0]), int(p[1])
    r = dict(kv.split("=") for kv in p[2:])
    col, colp, wcol, wcolp = (int(r[x]) for x in ("col", "colp", "wcol", "wcolp"))
    ucol, uwcol = int(r["ucol"]), int(r["uwcol"])
    # sanity: paper's inequalities
    if not (col <= ucol and wcol <= uwcol and colp <= col and wcolp <= wcol and wcolp <= colp ** k and wcol <= col ** k):
        sanity += 1
        print("SANITY FAIL", line.strip())
    if k == 1 and not (col == wcol == ucol):
        sanity += 1
        print("SANITY FAIL k=1", line.strip())
    for name, a, b in (("col", col, colp), ("wcol", wcol, wcolp)):
        q = Fraction(a, b)
        bq, bl = best[(name, k)]
        if q > bq:
            best[(name, k)] = (q, [gid])
        elif q == bq:
            bl.append(gid)
        target = -(-a // b if False else -(-a // 2))
        target = (a + 1) // 2
        s = set(map(int, r[name + "pset"].split(",")))
        if target not in s:
            fails36.append((name, k, gid, a, sorted(s), " ".join(graphs[gid])))
print("sanity failures:", sanity)
for key in sorted(best):
    q, l = best[key]
    print(f"{key[0]:5s} k={key[1]} max ratio {q} ({float(q):.3f}) attained by {len(l)} graphs; e.g. {' '.join(graphs[l[0]])}")
print("Problem 3.6 failures (ceil(X/2) not attained by any orientation):", len(fails36))
for f in fails36[:40]:
    print(f)
