# The wcol inequality of Li–Nešetřil–Yang, Problems 3.5/3.6, fails as literally stated

**Source.** Problems 3.5 and 3.6 of Wenwen Li, Jaroslav Nešetřil and Daqing Yang, *Generalized oriented chromatic numbers and directed generalized coloring numbers of graphs*, [arXiv:2611.33681](https://arxiv.org/abs/2611.33681), Section 3.2.

**Summary.**
- Read literally, the **weak** coloring part of both problems has a negative answer, already for the path $P_4$ at $k=2$.
- The **strong** coloring ($\mathrm{col}$) part held on every graph we tested, all graphs on $\le 7$ vertices among them. It is plausibly the intended content.
- We record the wcol observation because it is easy to miss, and because it probably calls for a small adjustment of the statement, not because it says anything against the paper's main results.

## Definitions (quoted verbatim from the paper's LaTeX)

> Fix a graph $G=(V,E)$, and let $\Pi:=\Pi(V)$ be the set of total orderings of the vertex set $V$. Let $\mathcal{O}(G)$ be the set of all orientations of $G$.
>
> For $\sigma\in\Pi$, $\vec{G} \in \mathcal{O}(G)$, and $x, y \in V$, we say that $x$ is *weakly* $(k,+)$*-reachable from* $y$ in $\vec{G}$ if $x\le_{\sigma}y$ and there exists a directed path $\vec{P}$ from $y$ to $x$ of length at most $k$ (i.e., with at most $k$ arcs) such that every vertex $z$ of $\vec{P}$ satisfies $x \le_{\sigma}z$. If in addition every internal vertex $z$ of $\vec{P}$ satisfies $y<_{\sigma}z$ then $x$ is $(k,+)$*-(strongly) reachable from* $y$. [...] Note that by this definition, $y \in S_{\vec{G}, \sigma}^{k,+}(y)$ and $y \in W_{\vec{G}, \sigma}^{k,+}(y)$.

The paper then defines the following parameters:

- **Oriented, + version:** $\overrightarrow{\mathrm{wcol}}^+_k(\vec G)=\min_{\sigma}\max_y |W^{k,+}_{\vec G,\sigma}(y)|$, and similarly $\overrightarrow{\mathrm{col}}^+_k(\vec G)$ with $S$.
- **Graph, + version:** $\overrightarrow{\mathrm{wcol}}^+_k(G)=\max_{\vec G\in\mathcal O(G)}\overrightarrow{\mathrm{wcol}}^+_k(\vec G)$.
- **The $(k,-)$ sets:** "Analogously, we can define [...]". Observation 3.3 obtains them by reversing all arcs.
- **The undecorated version:**

$$\overrightarrow{\mathrm{wcol}}_{k}(\vec{G})=\min_{\sigma\in \Pi}\max_{y}\left| W_{\vec{G}, \sigma}^{k,+}(y) \cup W_{\vec{G}, \sigma}^{k,-}(y) \right|,\qquad \overrightarrow{\mathrm{wcol}}_{k}(G)=\max_{\vec{G} \in \mathcal{O}(G)} \overrightarrow{\mathrm{wcol}}_{k}(\vec{G}),$$

and the same for $\mathrm{col}$ with $S$.

**Problem 3.5.**

> For any graph $G$, are there linear functions $f, g$, such that for any $k \ge 1$ we have $\overrightarrow{\mathrm{col}}_{k}(G) \le f(\overrightarrow{\mathrm{col}}^+_{k}(G))$ and $\overrightarrow{\mathrm{wcol}}_{k}(G) \le g( \overrightarrow{\mathrm{wcol}}^+_{k}(G))?$ In particular, do the following inequalities hold: $\overrightarrow{\mathrm{col}}_{k}(G) \le 2\overrightarrow{\mathrm{col}}^+_{k}(G)$ and $\overrightarrow{\mathrm{wcol}}_{k}(G) \le 2 \overrightarrow{\mathrm{wcol}}^+_{k}(G)?$

**Problem 3.6.**

> For any graph $G$, any $k \ge 1$, is there an orientation $\vec{G}$ of $G$ such that $\overrightarrow{\mathrm{col}}^+_{k}(\vec{G}) = \lceil \overrightarrow{\mathrm{col}}_{k}(G)/2 \rceil$, $\overrightarrow{\mathrm{wcol}}^+_{k}(\vec{G}) = \lceil \overrightarrow{\mathrm{wcol}}_{k}(G)/2 \rceil$?

## Result

> For $G = P_4$ and $k = 2$: $\overrightarrow{\mathrm{wcol}}_2(P_4) = 3$ and $\overrightarrow{\mathrm{wcol}}^+_2(P_4) = 1$.

- **Problem 3.5:** $3 > 2\cdot 1$, so the "in particular" wcol inequality fails.
- **Problem 3.6:** every orientation has $\overrightarrow{\mathrm{wcol}}^+_2 = 1 \ne \lceil 3/2\rceil = 2$, so it fails too.
- **The same happens on a graph with cycles.** The 6-vertex graph below has $\overrightarrow{\mathrm{wcol}}_2 = 5$ and $\overrightarrow{\mathrm{wcol}}^+_2 = 2$, a ratio of $5/2$. Its orientations only attain $\overrightarrow{\mathrm{wcol}}^+_2\in\lbrace 1,2 \rbrace$, never $\lceil 5/2\rceil = 3$.
- **No uniform linear $g$ exists.** On directed paths, $\overrightarrow{\mathrm{wcol}}_k$ grows without bound while $\overrightarrow{\mathrm{wcol}}^+_k = 1$. "For any graph $G$, are there $f,g$" literally allows $f,g$ to depend on $G$. That reading is trivially true, since every parameter is at most $|V|$.

## Hand verification for $P_4 = a - b - c - d$, $k=2$

**$\overrightarrow{\mathrm{wcol}}^+_2(P_4) = 1$.**
- Every orientation of a forest is acyclic. Take $\sigma$ to be a topological order, so every arc goes from a $\sigma$-earlier to a $\sigma$-later vertex.
- A directed path starting at $y$ then only visits vertices after $y$. So no $x <_\sigma y$ is reachable, and $W^{2,+}(y)=\lbrace y \rbrace$.
- This holds for all 8 orientations, so the maximum over orientations is 1.
- The same argument gives $\overrightarrow{\mathrm{wcol}}^+_k(F) = \overrightarrow{\mathrm{col}}^+_k(F)=1$ for every forest $F$ and every $k$.

**$\overrightarrow{\mathrm{wcol}}_2(P_4) \ge 3$.**
- Take the orientation $a\to b\to c\to d$. Each sub-path is directed one way or the other, so $W^{2,+}(y)\cup W^{2,-}(y)$ is exactly the undirected weak 2-reachable set.
- We show that every $\sigma$ has some $y$ with $|W(y)|\ge 3$.
  - **First vertex $b$** (the case $c$ is symmetric). Let $y$ be the later of $c$ and $d$; it reaches both of the other two among $\lbrace b,c,d \rbrace$.
  - **First vertex $a$** (the case $d$ is symmetric). If the last vertex is $b$ or $c$, it sees both of its neighbours. If the last vertex is $d$, then $c\in W(d)$. In addition $b \in W(d)$ when $c>_\sigma b$, and otherwise $W(b)\supseteq\lbrace a,b,c \rbrace$.

**$\overrightarrow{\mathrm{wcol}}_2(P_4) \le 3$.**
- In any orientation, the directed reachable sets are contained in the undirected ones, so the value is at most $\mathrm{wcol}_2(P_4)$.
- That value is 3, attained by $\sigma=(b,c,a,d)$: $W(b)=\lbrace b \rbrace$, $W(c)=\lbrace b,c \rbrace$, $W(a)=\lbrace a,b \rbrace$ and $W(d)=\lbrace b,c,d \rbrace$.

**The col half on $P_4$ is fine.** $\overrightarrow{\mathrm{col}}_k(P_4)=2 \le 2\cdot 1$, and $\lceil 2/2\rceil = 1$ is attained.

## Computer verification

Everything is in [`code/`](code/) and [`data/`](data/).

**The programs:**

| Program | What it is |
|---|---|
| [`code/ref.py`](code/ref.py) | Literal reference implementation. It enumerates all simple directed paths with $\le k$ arcs and all $n!$ orders, for one orientation or all of them. |
| [`code/bf.py`](code/bf.py) | An independent literal brute force, written separately. Output: [`data/bf_out.txt`](data/bf_out.txt). |
| [`code/verify.py`](code/verify.py) | A third implementation, using networkx `all_simple_paths` over all orders and all orientations, run on the two counterexamples. Output: [`data/verify_out.txt`](data/verify_out.txt). |
| [`code/dcol/`](code/dcol/) | Fast exact Rust implementation. It uses a subset DP for the strong parameters and branch-and-bound for the weak ones, over all $2^{m-1}$ orientations (by reversal symmetry). |
| [`code/crosscheck.py`](code/crosscheck.py) | Compares Rust against `ref.py`: 240 random oriented graphs and 75 graph-level cases per seed. 0 mismatches for seeds 1 and 2. |

**Results (all from [`data/`](data/)):**
- **Counterexamples** ([`data/counterexamples.txt`](data/counterexamples.txt)):
  - (A) $P_4$.
  - (B) The non-forest graph on 6 vertices with edges `0-1 0-4 0-5 1-2 2-3 2-5 3-4 3-5 4-5`. An orientation attaining $\overrightarrow{\mathrm{wcol}}_2=5$ is `0->1 4->0 5->0 1->2 2->3 2->5 3->4 3->5 5->4`.
  - (C) A 7-vertex graph with ratio $5/2$ at $k=3,4$.
- **Exhaustive, all 996 connected graphs on $\le 7$ vertices, $k=1..4$, all four parameters** ([`data/atlas_conn_le7.txt`](data/atlas_conn_le7.txt) and [`data/atlas_out.txt`](data/atlas_out.txt)):
  - **col:** the maximum of $\overrightarrow{\mathrm{col}}_k/\overrightarrow{\mathrm{col}}^+_k$ is exactly 2, and Problem 3.6 holds for col in every case.
  - **wcol:** there are 66 (graph, $k$) failures of Problem 3.6, the maximum ratio is 3 (attained on trees), and the maximum on non-forests is $5/2$.
  - **Paper's statements:** all of them held on every output: $\mathrm{col}=\overrightarrow{\mathrm{col}}_1=\overrightarrow{\mathrm{wcol}}_1$, the comparison with undirected $\mathrm{col}_k$ and $\mathrm{wcol}_k$, Lemma 3.7 and Observation 3.3.
- **col only, 146 graphs on 8–10 vertices** ([`data/struct.txt`](data/struct.txt), [`data/struct_names.txt`](data/struct_names.txt) and [`data/struct_out_strong.txt`](data/struct_out_strong.txt)). These are Q3, $K_{4,4}$, $K_{3,5}$, Petersen, grids, wheels, circulants, prisms and 120 random graphs. The maximum col ratio is again exactly 2, and there are no col failures of Problem 3.6.
- **Directed paths $\vec P_n$, $n\le 13$, $k\le 12$** ([`data/dipaths_out.txt`](data/dipaths_out.txt)): $\overrightarrow{\mathrm{wcol}}_k(\vec P_n)$ reaches 4 at $n=8$ while $\overrightarrow{\mathrm{wcol}}^+_k=1$. In general it equals the undirected $\mathrm{wcol}_k(P_n)$, which is unbounded in $n$; for $k\ge n$ it is about $\log_2 n$.

**To rerun** (Python 3 with `networkx`; Rust via `cargo`):

```sh
cd code
python bf.py                 # P4 and the 6-vertex graph, k = 1..3; ~2 min
python verify.py             # networkx check of both counterexamples; ~3 min
(cd dcol && cargo build --release)
python crosscheck.py 1       # Rust vs. ref.py, expect 0 mismatches
./dcol/target/release/dcol graph 4 ../data/atlas_conn_le7.txt > atlas_out.txt          # all graphs n <= 7
python analyze.py ../data/atlas_conn_le7.txt atlas_out.txt
./dcol/target/release/dcol graph 4 ../data/struct.txt noweak > struct_out_strong.txt   # col only
python analyze_strong.py struct_out_strong.txt ../data/struct_names.txt
./dcol/target/release/dcol oriented 12 ../data/dipaths.txt                              # directed paths
```

## Scope and caveats

- **Everything here is about the statements read literally.** The weak $(k,+)$ parameter collapses to 1 on acyclic orientations. The union of $+$ and $-$ recovers undirected reachability on directed paths. That mismatch is what breaks the wcol inequality.
- **No alternative definition we tried rescues the wcol half.** We tried reversing the path direction in $(k,+)$, using walks instead of paths, and taking a minimum over orientations on the $+$ side. Each of these still gives $\overrightarrow{\mathrm{wcol}}^+=1$ on forests and $\overrightarrow{\mathrm{wcol}}_2(P_4)=3$.
- **A weaker form survives on forests.** If $g$ may depend on $k$, the linear-$g$ clause is not refuted on forests, since $\mathrm{wcol}_k \le k+1$ there. The explicit "$\le 2\cdot$" inequality and Problem 3.6 still fail.
- **The col half is untouched.** It is the strong-coloring half, plausibly what the authors care about most.
  - Its $k=1$ case has a short proof: $\overrightarrow{\mathrm{col}}_1=\mathrm{col}=d+1$ for degeneracy $d$, and a balanced orientation of a $d$-core gives $\overrightarrow{\mathrm{col}}^+_1\ge 1+\lfloor d/2\rfloor$.
  - For $k\ge 2$ we only have the computational evidence above (exhaustive for $n \le 7$, sampled for $n \le 10$), not a proof.

---

curated by myself and claude opus 5.5
