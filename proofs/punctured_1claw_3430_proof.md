# Punctured triangle-skeleton bound (one claw center)

**Result.** Let \(G\) be a nonempty finite simple cubic graph with no cycle of power-of-two length. If it has exactly one induced-claw center, then \(|V(G)|\ge3424\); retaining the pentagon forest improves this to **3430**. For arbitrary numbers of centers we prove the punctured inequality below only if at least one triangle is present. This is not an unrestricted settlement.

## Contraction and the domain of the average

A vertex of a cubic graph is a claw center precisely when its neighbors are pairwise nonadjacent, equivalently it lies in no triangle. Distinct triangles meeting at a vertex must share an edge by cubicity, and their other four edges give a forbidden square. Contract the disjoint triangles to obtain a cubic skeleton \(K\). There are no loops, since each triangle already contains all its internal edges. Two joins between triangle blocks would use distinct ports (each has only one exterior edge), giving a square with one internal edge from each block. Two joins between a singleton and a block would give a triangle overlapping that block. Singleton–singleton edges are simple already. Thus \(K\) is simple.

Let \(U\) consist of the \(d\) singleton vertices, and \(H=K-U\) have \(f\) vertices. The original order is \(3f+d\). Define \(\delta(v)=3-\deg_H(v)\) and \(b=\sum_{V(H)}\delta(v)\). By the cut and degree sums,

\[
 b=3d-2|E(K[U])|\le3d,\qquad b\equiv d\equiv f\pmod 2.
\]

For any simple \(s\)-cycle of \(K\) visiting \(t\) expanded blocks, the lifted lengths are exactly the integers in \([s+t,s+2t]\). The join edges contribute \(s\); each block provides independently a one- or two-edge route between distinct ports. Conversely a noninternal cycle uses zero or two edges in each three-edge block boundary and projects to a simple cycle of \(K\). The only internal cycles are triangles. Thus every cycle of \(H\) has a length \(s\) with \([2s,3s]\) free of powers of two; call such lengths allowed. The allowed lengths through 32 are 5, 9, 10 and 17–21. The following root average is over \(V(H)\), so requires **\(f>0\)**. No connectivity assumption is made; \(f=0\) is triangle-free and not treated by the average.

## Missing slots and per-cycle charges

Fix a root and one BFS tree of its component. Let \(a_j\) be layer sizes, \(m_j\) the sum of missing degrees there, \(x_j\) the number of horizontal edges, and \(y_j\) the number of surplus parent edges into layer \(j\). We have \(a_0=1\), \(a_1=3-m_0\), \(y_1=0\) and for \(1\le j<R\),

\[
 a_{j+1}=2a_j-m_j-2x_j-y_j-y_{j+1}.
\]

Indeed besides the designated parent, slots are missing, occupied by the listed non-tree edges, or used by tree children. A slot lost at depth \(h\) removes \(w_R(h)=2^{R-h}-1\) from the total obtained by summing layers (zero at \(h=R\)). The Moore count is \(3\cdot 2^R-2\); subtract \(m_jw_R(j)\) for missing slots and \(w_R(u)+w_R(v)\) for each non-tree edge at endpoint depths \(u,v\le R\). This additive identity follows by unrolling the recurrence; it does not assume disjoint actual missing subtrees.

For a fixed missing slot at vertex \(v\), the number of roots at distance \(h\ge1\) is at most \(\deg_H(v)2^{h-1}\), by nonbacktracking walks. Summing over roots gives at most \(w_R(0)+\deg_H(v)\sum_{h=1}^{R-1} 2^{h-1}w_R(h)\). The coefficient using degree bound 3 is \((3R-4)2^{R-1}+2\) (22, 66, 178, 13314 at radii 3, 4, 5, 10). A vertex with a missing slot has degree at most 2, so use \((R-1)2^R+1\), respectively **17, 49, 129, 9217**. This includes vertices with multiple missing slots by charging each separately.

A non-tree edge has a simple fundamental cycle, charged at most once for the fixed rooted tree because that cycle contains just one non-tree edge. For length \(L\) and LCA depth \(h\) the endpoint depths are \(h+\lfloor(L-1)/2\rfloor\) and \(h+\lfloor L/2\rfloor\). At a fixed cycle vertex used as LCA, there is at most one root at depth difference zero, and at positive difference \(h\) the selected predecessor path must first use the one possible off-cycle edge, then has at most \(2^{h-1}\) possibilities. Thus multiplying each loss by these root-count bounds and summing gives the per-incidence charge. At radius ten the charges for 5, 9, 10 are 2048, 384, 272 respectively; the positive-depth portions are 1538, 258, 178. Only these lengths and 17–20 can pay positive loss at radius ten.

## Transfer of the pinned v10/v12 combinatorial arguments

Use the strengthened [v10 proof](../../branch_B/average_v10/proof.md), not the rejected 224 cap. Its root length classes have weights 6, 4, 2, 1; the only below-root long classes have LCA at depth one, with weights 2 and 1. The combinatorial cap uses at most three root branches and at most two forward slots at any other vertex; a vacant slot requires no padded word. Prefix comparisons use actual BFS paths: the padded shallow endpoint gets a distinct occupied forward slot, and proper-ancestor or repeated endpoints are handled by the tree-path splice. For same-pair, cross-pair and three-branch splices, simplicity follows from branch disjointness and from distinct collision edges, not from extra edges of a cubic graph. The same filters and rectangle case analysis apply, with any vacant branch contributing zero. Therefore the positive long loss at each root is still at most \(258+3(2\cdot8+8)=330\). The missing slots are accounted for separately above.

For the short loss use [v12](../../branch_B/average_v12/proof.md), §§2–4. The ear tests depend only on allowed lengths. Intersecting cycles must share an edge at each common vertex by maximum degree three, and an even subgraph is still a union of disjoint cycles. Wedge and binary-prefix arguments use only the incident edges in the configuration and at most two continuations. Alignment, singleton complements, disjoint contact-path replacements and residual-group XOR matching likewise use only edges present in the specified cycles, paths, and thetas. A positive-depth shortcut assumes an actual predecessor; it must use the unique off-cycle slot, so the same shortcut works if that edge exists and the charge is impossible if it does not. Antipodal shortcuts use the actual alternative paths. Thus the v12 private-edge allocation carries over (cluster charge bounds \(3456,8056,4028,9200\); residual singleton/theta bounds \(2720,7092\) on at least 7 or 12 private edges). In particular total 9- and 10-cycle loss is at most \(920B\), where \(B\) counts edges with both endpoints off pentagons. No use is made of the cubic incidence identities of v12 §5 without correction.

## Punctured incidence ledger and forest slack

Let \(P\) count pentagons (disjoint by the v12 ear test), \(F=f-5P\), \(A\) count direct joins between pentagons, and \(C\) count mixed edges. Write \(b_P,b_F\) for sums of \(\delta\) on and off pentagons, respectively. A pentagon has no chord by the allowed lengths, so each vertex on one has at most one exterior slot. Consequently

\[
 5P-b_P=2A+C,\qquad 3F-b_F=2B+C,\qquad
 2B=3f-20P+2A+b_P-b_F.
\]

The multigraph of direct pentagon joins is a forest, also in the punctured graph: a cycle of \(s\) joined pentagons would lift through distinct ports. Local lengths including one join are \(\{2,5\}\) or \(\{3,4\}\). For a digon the possible supports are \(\{6,7,8\},\{5,6,8,9\},\{4,7,10\}\), all containing a forbidden length. For \(s\ge3\) and \(t\) adjacent-port pairs, the support is \(m+3i+j\), \(m=3s-t\), \(0\le i\le t\), \(0\le j\le s-t\), with maximum \(M=4s+t\) and gaps at most three. As \(m\ge6\), the intervals of further triangle lifts cover every integer in \([2m,3M]\), including \([6s,12s]\), which contains a power of two. This uses full avoidance and not the existence of missing joins. Put \(q=P-A\), the number of components of this forest, zero when \(P=0\).

Each deficient pentagon vertex has exactly one missing slot and no off-cycle edge, eliminating its entire positive-depth allowance 1538. For the other pentagon vertices count oriented first-hit prefixes of lengths 1, 2, 3 reaching a pentagon after leaving their own, with all interior vertices off pentagons. Counts are \(2A,D,E\), where for an off-pentagon vertex \(v\) with \(t_v\) pentagon neighbors,

\[
 D=\sum_v t_v(t_v-1),\qquad E=2\sum_{uv\text{ off-pentagon edge}}t_ut_v.
\]

The endpoints cannot be on the same pentagon, by the short ear exclusion (or the unique exterior slot when they coincide). After the first hit, neither direction of a three-edge pentagon arc is possible in a predecessor path because the alternate two-edge arc is shorter. At fixed LCA and depth use a full binary word space after the exterior edge, assigning distinct bits to available continuations and allowing fictitious suffix bits to fill out the bound. Each first-hit prefix of length \(r\) excludes \(2\cdot2^{h-r-3}\) words at every \(h\ge r+3\), including hypothetical suffixes which could never encode predecessors anyway. These exclusions are disjoint at fixed incidence and depth by the first-hit property and the two distinct directions, and no such prefix starts at a deficient pentagon vertex. Multiplying by \(2w_{10}(h+2)\) gives 196, 68, 20 per prefix. The resulting short charge \(S\), summed over roots, satisfies

\[
 S\le10240P-1538b_P-392A-68D-20E+920B.
\]

For an off-pentagon edge \(uv\), \(t_u,t_v\le2\), and \(t_ut_v\ge2(t_u+t_v-2)\). Moreover

\[
 \sum_{uv}(t_u+t_v)=\sum_v(3-\delta(v)-t_v)t_v
 =2C-D-\sum_v\delta(v)t_v\ge2C-D-2b_F,
\]

since \(\delta(v)>0\) implies \(t_v\le2\). Hence

\[
 D+E/4\ge2C-2B-2b_F=30P-3f-6A-3b_P-b_F
 \ge24P-3f-3b_P-b_F.
\]

As \(D,E\ge0\), \(68D+20E\ge68\max(0,24P-3f-3b_P-b_F)\). Substituting the equation for \(2B\) gives

\[
\begin{aligned}
 S&\le1380f+1040P+528A-1078b_P-460b_F-68D-20E\\
 &\le1380f+1568P-68\max(0,24P-3f)-874b_P-392b_F-528q\\
 &\le1576f-874b_P-392b_F-528q.
\end{aligned}
\]

Here \(\max(0,x-y)\ge\max(0,x)-y\) for \(y\ge0\); the piecewise-linear term in \(P\) has slopes 1568 and \(-64\) on either side of \(P=f/8\), where the total of the first three terms is \(1576f\). When \(P=0\), use instead \(S\le920B=1380f-460b_F\). Combining the Moore count, long loss, short loss, and missing slots, then multiplying by \(f>0\), gives

\[
 \boxed{f(1164-f)\le8343b_P+8825b_F-528q\le8825b\le26475d.}
\]

For \(P=0\) the stronger version is \(f(1360-f)\le8757b\le8825b\).

## Exactly one center: both small roots and parity

If \(d=1\), \(K\) has even order \(f+1\), so \(f\) is positive and odd. The singleton has three different neighbors, so \(b=3\). The case \(f=1\) cannot be simple cubic; for \(f=3\), \(K=K_4\), whose triangle not containing the singleton lifts throughout \([6,9]\), including 8. Thus \(f\ge5\).

At radius four positive loss can come only from 5-cycles: a horizontal edge at depth four has zero weight, and a surplus edge into layer four gives length at most eight. The sole positive pentagon LCA depths are 0 and 1, with per-vertex charges 6 and 2. As pentagons are disjoint, their total charge is at most \(8f\). With Moore count 46 and missing-slot charge \(49b\), one gets \(f(38-f)\le147\). On \([5,33]\) the concave left side is at least the smaller endpoint value \(165>147\). Thus the odd \(f\) is at least 35. On \([35,1139]\) the concave polynomial \(f(1164-f)\) has endpoint values \(39515,28475\), both greater than 26475. The next odd order is \(1141\), giving \(3\cdot1141+1=3424\). In particular no small-root branch is discarded by invoking the radius-ten quadratic alone.

For forest slack, \(1141(1164-1141)=26243>26475-528\), so \(1141\) cannot occur when \(P>0\). If \(P=0\), \(1141(1360-1141)=249879>26475\), also impossible. The next odd order is 1143, hence \(3\cdot1143+1=3430\).

## Reproduction and scope

Run `python3 branch_A/punctured_v1/verify_partial.py` with no arguments. The verifier checks hash pins and live upstream replays (including the earlier recurrence-only snapshot), BFS identities on explicit subcubic fixtures, charge/ledger arithmetic, and the small mixed lifts and rounding. Universal graph reasoning is in this proof and the specified analytic parts of v10/v12, not an inference from the fixtures. See `i31_initial.*` and `verify_partial.{stdout,stderr,exit}` for the initial and final live runs and `SHA256SUMS` for the bundle. The proof does not exclude triangle-free graphs or settle Erdős Problem 64.
