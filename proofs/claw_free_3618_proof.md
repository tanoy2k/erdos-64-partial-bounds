# Pentagon forest routes and short-cycle resources (v13)

**Theorem.** Every nonempty finite simple claw-free cubic graph with no cycle of power-of-two length has at least **3618 vertices**. This is a lower bound for the subclass, not a solution of Erdős Problem 64.

## Inherited inputs

As in [v12, §§1–5](../average_v12/proof.md), the triangles partition the original graph: each vertex is on one by claw-freeness, and overlapping triangles in a cubic graph give a 4-cycle. They contract to a simple cubic skeleton H (parallel joins would give an original 4-cycle). Put n = |V(H)|. Then n is positive and even, the original order is 3n, and each simple skeleton s-cycle lifts to all integer lengths in [2s,3s] by independent triangle turns. Call such an H admissible. In particular, through 32 only 5, 9, 10 and 17–21 are permitted skeleton lengths. The pentagons are disjoint by the exterior-ear argument of v12 §2.

Use the radius-ten Moore count 3070, the passing v10 pointwise long-loss cap 330, and the v12 equation n ≥ 2740 − S/n, where S is the total 5-, 9- and 10-cycle charge over all roots. The v12 theorem already gives n ≥ 1166. These inputs work componentwise or by averaging over all vertices, so connectivity is not needed. For pentagon charge, let P be the pentagon count and A the number of edges joining distinct pentagons. Let D and E count oriented pentagon-to-pentagon first-contact paths of lengths two and three respectively (all internal vertices off pentagons). The v12 word exclusions give pentagon charge at most 10240P − 392A − 68D − 20E. A prefix starts with the unique exterior edge at its pentagon vertex; the first-hit lengths are disjoint classes. The quotient argument below shows in particular that none of these off-pentagon routes returns to its starting pentagon.

## 1. Quotient support and its exceptions

Contract each pentagon in H, retaining parallel edges and distinguishing the ports of every edge. There are no loops: an extra edge internal to a pentagon would be a chord giving a forbidden triangle. Each pentagon vertex has at most one exterior edge. An elementary cycle in this multigraph means a vertex-simple cycle, including a digon with two distinct edges. If it visits p pentagon vertices and k other vertices, let t of the p turns use adjacent ports. Choose either arc in each visited pentagon independently: the lifts are simple because the blocks are disjoint and visited only once, and all entering and leaving ports are distinct. The arc lengths are (1,4) at adjacent ports, (2,3) otherwise. Thus the exact skeleton support is

    {x+3i+j : 0≤i≤t, 0≤j≤p−t},  x=3p+k−t,  y=4p+k+t (maximum).

Successive supported lengths differ by at most three. For s≥5, 2(s+3) ≤ 3s+1, so triangle expansion covers the entire integer interval [2x,3y] if x≥5. For x<5, the restrictions p+k≥2, 0≤t≤p, and k≥3 if p=0 give exactly the following potential cases, some of which may already fail other graph restrictions:

| (p,k,t) | Skeleton support | Missing integers from [2x,3y] after triangle expansion |
|---|---|---|
| (0,3,0) | 3 | none |
| (0,4,0) | 4 | none |
| (1,1,0) | 4,5 | none |
| (1,1,1) | 3,6 | 10,11 |
| (1,2,1) | 4,7 | 13 |
| (2,0,2) | 4,7,10 | 13 |

Each contains an original lift of length 8. In the remaining admissible case there must be consecutive powers L,2L with L<2x≤3y<2L. Here L is even, so 2x−L≥2 and 2L−3y≥1. Therefore

    k−7t = 4x−3y = 2(2x−L)+(2L−3y) ≥5.                  (1)

In particular every elementary quotient cycle visits at least five off-pentagon vertices. The subgraph on the contracted pentagons is a forest (including exclusion of parallel edges); write q=P−A for its number of components.

## 2. Short routes, extended routes, and incidence

Contract each of those forest components further to a single vertex, retaining edge identities. A simple multigraph cycle in this second quotient expands to an elementary cycle in the first quotient, with unchanged k: at a component use the unique forest path between its entering and leaving pentagons. This path can be a single vertex, including at a digon, where the incident ports are still distinct. Each forest is used only once; the paths in different forests and the off-pentagon part are disjoint. Thus the second quotient also forbids cycles with k≤4.

An unoriented D- or E-route is a path through respectively one or two off-pentagon vertices, with component endpoints. Its two endpoints must differ, since otherwise it is already a forbidden cycle (including a possible digon). Any two distinct routes with the same endpoints contain a cycle in their union: an acyclic multigraph has at most one simple edge-identified path between given endpoints. This works also for routes sharing initial or final edges, or sharing off-pentagon vertices in a different order. Any cycle in their union has k≤4. Hence there is at most one such unoriented route per unordered component pair.

For the stronger incidence restrictions, define the simple graph on the q components with edges corresponding to unoriented D-routes. Its sum of degrees is D. The route's single off-pentagon vertex is its label. An off-pentagon vertex with i pentagon neighbors meets i distinct components (else a forbidden digon), so a vertex with three such neighbors labels the three edges of a triangle. A vertex with two such neighbors labels just one edge. Consider oriented wedges in this graph (ordered two-edge paths). Exactly six per triangle have equal labels on both edges, and these are the only equal-label wedges. Every other wedge lifts to a simple oriented path in the second quotient: its three components differ and so do its two off-pentagon vertices. It is edge-identified, and one recovers the wedge from the path including its middle component. These paths compete for the *same* ordered component pairs as D and E: any distinct pair of paths with identical endpoints has a cycle in its union with k≤4, even when their intersection is not a path. A wedge path is not a D- or E-route because it visits a middle component.

Write n_i for the number of off-pentagon vertices with i pentagon neighbors. For total a over q nonnegative integer entries define M(a,q)=min sum d_i(d_i−1). Smoothing two entries differing by at least two proves the minimum is the balanced distribution: for a=qm+r, M=qm(m−1)+2mr. The wedge count is at least max(0,M(D,q)−6n3). Also let s_i count the n3 vertices incident with the i-th component, so sum s_i=3n3. An ordered pair of distinct such vertices at one component yields four distinct oriented wedges there (two choices of the other end per label). There is no choice giving equal ends because the two labels would then give two D-edges for one component pair. The injection just proved applies to these wedges too. For q>0 the used necessary inequalities, with T=q(q−1), are therefore

    D + E + max(0,M(D,q)−6n3) ≤ T,
    4 M(3n3,q) ≤ T.                                      (2)

The latter counts only a subset of the wedges; we use it on its own without assuming independence from the first inequality.

## 3. Saving 286 per degree-one off-pentagon vertex

Let B be the number of off-pentagon edges (both endpoints off). The v12 §§3–4 allocation covers every 9- and 10-cycle by edge-disjoint budgets of 920 units per off-pentagon edge: J and R clusters are entirely off pentagons, U is one pentagon ear with its two arc choices, V is an aligned matched pentagon pair, and residual 10-groups are entirely off pentagons and charged on their private edges. Use the actual allocation, including the v12 shortcut deductions and its private-edge argument; do not count shared edges twice.

A vertex counted in n2 has off-pentagon degree one. Its unique off-pentagon edge cannot lie on an all-off-pentagon cycle, so cannot be in J, R, or a residual 10-group, or the off-pentagon part of V (the two five-edge arms together are the 10-cycle complement). The only allocated possibility is U, whose off-pentagon edges are the contiguous five-edge path inside the seven-edge ear. At most its two path endpoints can count in n2. The U charge is at most 4028 on its five edges; 4600−4028=572 pays 286 for each of at most two endpoints. Every unallocated edge also pays 286 for each of at most two endpoints (at most 572 of its unused 920 units). This partitions the degree-one vertices by their unique edge and proves the bound 920B−286n2. In particular the resource argument does not require the vertices of different edge budgets to be disjoint.

## 4. Ledger and exact census

Let C be the number of pentagon/off-pentagon edges and t_v the number of pentagon neighbors of an off-pentagon vertex v. Exact incidence identities are

    A = P−q,  C = 5P−2A = n1+2n2+3n3,
    n = 5P+n0+n1+n2+n3,
    2B = 3n0+2n1+n2,  B = 3n/2−10P+A,
    D = sum_v t_v(t_v−1) = 2n2+6n3,
    E = 2 sum_uv t_u t_v   (over off-pentagon edges uv).

In the last formula the two terminal vertices cannot coincide because a pentagon port has only one exterior edge. Thus the count is exact and E is even. At most 3n0 edges meet a zero endpoint, so E≥2B−6n0. On an off-pentagon edge t_u,t_v≤2, and (2−t_u)(2−t_v)≥0 gives t_u t_v≥2(t_u+t_v−2). Since sum_uv(t_u+t_v)=sum_v(3−t_v)t_v=2C−D, we have E≥4(2C−2B−D). Both lower bounds may be negative, so also use E≥0.

The combined short charge inequality and its substitution are

    n(2740−n) ≤ S ≤ 10240P−392A+920B−286n2−68D−20E
                     = 1576n−920q−196n0−226n2−16n3−20E.    (3)

Here 8P=n+n2+2n3−n0−2q follows from the incidence identities. If q=0, P=0 and S≤1380n, forcing n≥1360. Otherwise let R=1576n−n(2740−n). Enumerate 1≤q≤min(n//5,R//920); the bounds n3≤min(T//6,(R−920q)//16,n−5q) and n2≤min((T−6n3)//2,(R−920q−16n3)//226,n−5q−n3) follow from (2), (3), and nonnegativity. For fixed q,n2,n3 it suffices to test the least even E meeting all three lower bounds at any admissible n0: increasing E only worsens (2) and (3). Demand P≥q, n0,n1,B≥0, and all incidence identities. There are two exact implementations:

* `arithmetic.py` uses the affine expressions 8n1=3n−13n2−18n3+10q−3n0 and 8B=3n−9n2−18n3+10q+9n0. It imposes each E lower bound against the two upper inequalities separately to get an integer interval for n0, then takes its least element in the residue class n0≡n+n2+2n3−2q (mod 8). Both nonzero E lower bounds are already even on this class. For the second one, 2C−2B−D=4n2−12n0 by the degree identities.
* `census_check.py` enumerates P in descending order (ascending n0), constructs the balanced degree lists explicitly, and checks the charge in its original form. It retains the same least feasible n0 in each slice (q,n2,n3).

The complete ordered survivor lists agree at all 21 even n=1166,1168,…,1206. There are zero surviving slices through 1204, and 199 at 1206 (first row `(q,n0,n2,n3,P,B,E)=(1,244,0,0,120,728,0)`). Consequently n≥1206, and the claimed 3618 follows. Survivors are solutions of necessary inequalities only; no graph or sharpness is asserted.

## Scope and replay

Run `python3 branch_B/average_v13/verify_partial.py` with no arguments. It pins and reruns v12, checks finite quotient supports and explicit route/edge fixtures, and replays both integer censuses. The graph lemmas are analytic; the small fixtures are regression tests, not a graph-order enumeration. The saved final Python exit status and streams are `verify_partial.exit`, `verify_partial.log`, and `verify_partial.stderr`; `SHA256SUMS` inventories this bundle and the pinned v12 files. The earlier integrated verifier source and its original streams are preserved separately. This proof uses all-power avoidance, notably for arbitrary forest cycles, not just avoidance through any advertised small cutoff.
