// Fast exact computation of directed generalized colouring numbers (Li-Nesetril-Yang).
// Oriented graph given by out[v], inn[v] bitmasks.
// Strong (k,+): x<y, directed path y->x with <=k arcs, internal vertices > y.
// Weak  (k,+): x<=y, directed path y->x with <=k arcs, all vertices >= x.
// (k,-): same in reversed orientation. y counted in its own set.
// Usage: dcol graph KMAX FILE   (lines: n m u v u v ...; max over all orientations)
//        dcol oriented KMAX FILE (lines: n m u v ... ; arcs u->v; single oriented graph)
use std::io::{BufRead, Write};

#[derive(Clone, Copy, Debug, Default)]
struct Vals {
    colp: u32,
    colm: u32,
    col: u32,
    wcolp: u32,
    wcolm: u32,
    wcol: u32,
}

#[inline]
fn nb(adj: &[u32], set: u32) -> u32 {
    let mut s = set;
    let mut r = 0;
    while s != 0 {
        let v = s.trailing_zeros() as usize;
        s &= s - 1;
        r |= adj[v];
    }
    r
}

// strong: found set for y with suffix A (y not in A), using adjacency adj (out for +, in for -)
#[inline]
fn strong_found(adj: &[u32], y: usize, a: u32, k: usize) -> u32 {
    let yb = 1u32 << y;
    let mut cur = yb;
    let mut vis = yb;
    let mut found = 0u32;
    for _ in 0..k {
        let nx = nb(adj, cur) & !vis;
        if nx == 0 {
            break;
        }
        found |= nx & !a;
        cur = nx & a;
        vis |= nx;
        if cur == 0 {
            break;
        }
    }
    found & !yb
}

// BFS within allowed set U from x, depth k, using adj; returns reached set excluding x
#[inline]
fn bfs_within(adj: &[u32], x: usize, u: u32, k: usize) -> u32 {
    let xb = 1u32 << x;
    let mut cur = xb;
    let mut vis = xb;
    for _ in 0..k {
        let nx = nb(adj, cur) & u & !vis;
        if nx == 0 {
            break;
        }
        vis |= nx;
        cur = nx;
    }
    vis & !xb
}

fn strong_dp(n: usize, cost: &[u8]) -> u32 {
    // cost[y*2^n + A]
    let full = (1usize << n) - 1;
    let mut f = vec![0u8; 1 << n];
    for a in (0..full).rev() {
        let mut best = u8::MAX;
        let mut rem = (!a) & full;
        while rem != 0 {
            let y = rem.trailing_zeros() as usize;
            rem &= rem - 1;
            let c = cost[(y << n) | a];
            let v = c.max(f[a | (1 << y)]);
            if v < best {
                best = v;
            }
        }
        f[a] = best;
    }
    f[0] as u32
}

struct WeakCtx<'a> {
    n: usize,
    r: &'a [u32], // r[x*2^n + P]: vertices y (unplaced, != x) such that x in W(y) when x placed after prefix P
    best: u32,
    lb: u32,
}

fn weak_dfs(c: &mut WeakCtx, p: u32, cnt: &mut [u8; 32], curmax: u32) {
    let n = c.n;
    let full = (1u32 << n) - 1;
    if p == full {
        if curmax < c.best {
            c.best = curmax;
        }
        return;
    }
    if c.best <= c.lb {
        return;
    }
    let mut rem = full & !p;
    while rem != 0 {
        let x = rem.trailing_zeros() as usize;
        rem &= rem - 1;
        let rx = c.r[(x << n) | p as usize];
        // check feasibility: x's own value is 1+cnt[x]; each y in rx gets +1
        let vx = 1 + cnt[x] as u32;
        let mut ok = vx.max(curmax) < c.best;
        if ok {
            let mut s = rx;
            while s != 0 {
                let y = s.trailing_zeros() as usize;
                s &= s - 1;
                if 2 + cnt[y] as u32 >= c.best {
                    ok = false;
                    break;
                }
            }
        }
        if !ok {
            continue;
        }
        let mut s = rx;
        while s != 0 {
            let y = s.trailing_zeros() as usize;
            s &= s - 1;
            cnt[y] += 1;
        }
        weak_dfs(c, p | (1 << x), cnt, vx.max(curmax));
        let mut s = rx;
        while s != 0 {
            let y = s.trailing_zeros() as usize;
            s &= s - 1;
            cnt[y] -= 1;
        }
        if c.best <= c.lb {
            return;
        }
    }
}

fn weak_val(n: usize, r: &[u32], lb: u32) -> u32 {
    let mut c = WeakCtx { n, r, best: n as u32 + 1, lb };
    let mut cnt = [0u8; 32];
    weak_dfs(&mut c, 0, &mut cnt, 0);
    c.best
}

fn compute(n: usize, out: &[u32], inn: &[u32], k: usize, do_weak: bool, bufs: &mut Bufs) -> Vals {
    let sz = 1usize << n;
    let full = (sz - 1) as u32;
    // strong
    for y in 0..n {
        let yb = 1u32 << y;
        for a in 0..sz as u32 {
            if a & yb != 0 {
                continue;
            }
            let fp = strong_found(out, y, a, k);
            let fm = strong_found(inn, y, a, k);
            let idx = (y << n) | a as usize;
            bufs.cp[idx] = (1 + fp.count_ones()) as u8;
            bufs.cm[idx] = (1 + fm.count_ones()) as u8;
            bufs.cc[idx] = (1 + (fp | fm).count_ones()) as u8;
        }
    }
    let colp = strong_dp(n, &bufs.cp);
    let colm = strong_dp(n, &bufs.cm);
    let col = strong_dp(n, &bufs.cc);
    let mut v = Vals { colp, colm, col, ..Default::default() };
    if do_weak {
        for x in 0..n {
            let xb = 1u32 << x;
            for p in 0..sz as u32 {
                if p & xb != 0 {
                    continue;
                }
                let u = full & !p;
                // y with path y->x inside U: backward BFS (inn) from x
                let rp = bfs_within(inn, x, u, k);
                let rm = bfs_within(out, x, u, k);
                let idx = (x << n) | p as usize;
                bufs.rp[idx] = rp;
                bufs.rm[idx] = rm;
                bufs.rc[idx] = rp | rm;
            }
        }
        v.wcolp = weak_val(n, &bufs.rp, colp);
        v.wcolm = weak_val(n, &bufs.rm, colm);
        v.wcol = weak_val(n, &bufs.rc, col);
    }
    v
}

struct Bufs {
    cp: Vec<u8>,
    cm: Vec<u8>,
    cc: Vec<u8>,
    rp: Vec<u32>,
    rm: Vec<u32>,
    rc: Vec<u32>,
}
impl Bufs {
    fn new(n: usize) -> Bufs {
        let s = n << n;
        Bufs { cp: vec![0; s], cm: vec![0; s], cc: vec![0; s], rp: vec![0; s], rm: vec![0; s], rc: vec![0; s] }
    }
}

fn orient(n: usize, edges: &[(usize, usize)], mask: u64) -> (Vec<u32>, Vec<u32>) {
    let mut out = vec![0u32; n];
    let mut inn = vec![0u32; n];
    for (i, &(u, v)) in edges.iter().enumerate() {
        let (a, b) = if (mask >> i) & 1 == 0 { (u, v) } else { (v, u) };
        out[a] |= 1 << b;
        inn[b] |= 1 << a;
    }
    (out, inn)
}

#[derive(Clone, Default)]
struct Agg {
    col_max: u32,
    col_wit: u64,
    colp_max: u32,
    colp_wit: u64, // witness: mask; bit 63 set means reversed (col- value)
    wcol_max: u32,
    wcol_wit: u64,
    wcolp_max: u32,
    wcolp_wit: u64,
    colp_set: u64,
    wcolp_set: u64,
    // per-orientation max ratios col/colp computed on the SAME orientation (informational)
}

fn merge(a: &mut Agg, b: &Agg) {
    if b.col_max > a.col_max { a.col_max = b.col_max; a.col_wit = b.col_wit; }
    if b.colp_max > a.colp_max { a.colp_max = b.colp_max; a.colp_wit = b.colp_wit; }
    if b.wcol_max > a.wcol_max { a.wcol_max = b.wcol_max; a.wcol_wit = b.wcol_wit; }
    if b.wcolp_max > a.wcolp_max { a.wcolp_max = b.wcolp_max; a.wcolp_wit = b.wcolp_wit; }
    a.colp_set |= b.colp_set;
    a.wcolp_set |= b.wcolp_set;
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args[1].clone();
    let kmax: usize = args[2].parse().unwrap();
    let file = std::fs::File::open(&args[3]).unwrap();
    let do_weak = args.get(4).map(|s| s != "noweak").unwrap_or(true);
    let nthreads = 24usize;
    let stdout = std::io::stdout();
    for (gid, line) in std::io::BufReader::new(file).lines().enumerate() {
        let line = line.unwrap();
        let nums: Vec<usize> = line.split_whitespace().map(|s| s.parse().unwrap()).collect();
        if nums.is_empty() { continue; }
        let n = nums[0];
        let m = nums[1];
        let edges: Vec<(usize, usize)> = (0..m).map(|i| (nums[2 + 2 * i], nums[3 + 2 * i])).collect();
        for k in 1..=kmax {
            if mode == "oriented" {
                let (out, inn) = orient(n, &edges, 0);
                let mut b = Bufs::new(n);
                let v = compute(n, &out, &inn, k, do_weak, &mut b);
                // undirected
                let sym: Vec<u32> = (0..n).map(|i| out[i] | inn[i]).collect();
                let u = compute(n, &sym, &sym, k, do_weak, &mut b);
                let mut lk = stdout.lock();
                writeln!(lk, "{} {} colp={} colm={} col={} wcolp={} wcolm={} wcol={} ucol={} uwcol={}",
                    gid, k, v.colp, v.colm, v.col, v.wcolp, v.wcolm, v.wcol, u.colp, u.wcolp).unwrap();
                continue;
            }
            // graph mode: fix edge 0 orientation (reversal symmetry), compute both + and -.
            let half: u64 = if m == 0 { 1 } else { 1u64 << (m - 1) };
            let chunk = (half + nthreads as u64 - 1) / nthreads as u64;
            let mut agg = Agg::default();
            std::thread::scope(|sc| {
                let mut hs = vec![];
                for t in 0..nthreads as u64 {
                    let edges = &edges;
                    hs.push(sc.spawn(move || {
                        let mut a = Agg::default();
                        let mut b = Bufs::new(n);
                        let lo = t * chunk;
                        let hi = ((t + 1) * chunk).min(half);
                        for h in lo..hi {
                            let mask = h << 1; // bit0 = 0 always
                            let (out, inn) = orient(n, edges, mask);
                            let v = compute(n, &out, &inn, k, do_weak, &mut b);
                            let one = Agg {
                                col_max: v.col, col_wit: mask,
                                colp_max: v.colp.max(v.colm),
                                colp_wit: if v.colp >= v.colm { mask } else { mask | (1u64 << 63) },
                                wcol_max: v.wcol, wcol_wit: mask,
                                wcolp_max: v.wcolp.max(v.wcolm),
                                wcolp_wit: if v.wcolp >= v.wcolm { mask } else { mask | (1u64 << 63) },
                                colp_set: (1u64 << v.colp) | (1u64 << v.colm),
                                wcolp_set: (1u64 << v.wcolp) | (1u64 << v.wcolm),
                            };
                            merge(&mut a, &one);
                        }
                        a
                    }));
                }
                for h in hs {
                    let a = h.join().unwrap();
                    merge(&mut agg, &a);
                }
            });
            if m == 0 { // single orientation, computed above with mask 0; fine
            }
            let mut b = Bufs::new(n);
            let mut sym = vec![0u32; n];
            for &(u, v) in &edges { sym[u] |= 1 << v; sym[v] |= 1 << u; }
            let u = compute(n, &sym, &sym, k, do_weak, &mut b);
            let setstr = |s: u64| -> String {
                (0..64).filter(|i| (s >> i) & 1 == 1).map(|i| i.to_string()).collect::<Vec<_>>().join(",")
            };
            let mut lk = stdout.lock();
            writeln!(lk, "{} {} n={} m={} col={} colp={} wcol={} wcolp={} colpset={} wcolpset={} ucol={} uwcol={} wit_col={} wit_colp={} wit_wcol={} wit_wcolp={}",
                gid, k, n, m, agg.col_max, agg.colp_max, agg.wcol_max, agg.wcolp_max,
                setstr(agg.colp_set), setstr(agg.wcolp_set), u.colp, u.wcolp,
                agg.col_wit, agg.colp_wit, agg.wcol_wit, agg.wcolp_wit).unwrap();
        }
    }
}
