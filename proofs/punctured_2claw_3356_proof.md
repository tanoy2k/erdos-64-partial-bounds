# Cubic graphs with exactly two claw centers

**Theorem.** A nonempty finite simple cubic graph with exactly two induced-claw centers and no cycle of power-of-two length has at least **3356 vertices**. Connectivity is not assumed. This is a lower bound in a subclass; it does not assert attainability or settle Erdős Problem 64.

## Reduction, parity and the zero case

A cubic vertex is a claw center exactly when it lies outside all triangles. Intersecting triangles would share an edge and give a square, so the triangles are disjoint. Contract each to a vertex to form a cubic graph K. There are no loops. Two joins between triangle blocks would yield a square (the ports are distinct); two joins between a singleton and a triangle block would produce an overlapping triangle. Thus K is simple. Write U for the two singleton vertices, H=K−U, and f=|V(H)|. The order of G is 3f+2. At each vertex of H put δ(v)=3−deg_H(v); then the total missing degree is b=6−2|E(K[U])|, hence b∈{4,6}. Since K has even order, f is even. If f=0, K would be simple cubic on two vertices, which is impossible. Every average below is taken only for f>0.

For a simple s-cycle in K with u vertices in U, each of its s−u triangle blocks independently contributes either one or two internal edges. The s joining edges and those paths give exactly the integer interval [2s−u,3s−2u]; these lifts are simple because blocks are disjoint and used ports distinct. In particular a cycle of H must have [2s,3s] disjoint from the powers of two. The allowed skeleton lengths through 32 are 5,9,10,17,18,19,20,21.

## Root deficits

In a BFS tree rooted anywhere in H (possibly disconnected), let a_j be its layer sizes, m_j the missing degree in layer j, x_j the number of horizontal edges, and y_j the number of non-tree edges from layer j−1 into layer j. The slot count gives a_0=1, a_1=3−m_0, y_1=0, and a_(j+1)=2a_j−m_j−2x_j−y_j−y_(j+1) for 1≤j<R. Unrolling and summing the layers gives the Moore count 3·2^R−2 minus losses: each missing slot at depth h costs w_R(h)=2^(R−h)−1, and a non-tree edge costs the sum of its two endpoint weights (only edges within the ball need be counted). Since a deficient vertex has degree at most two, its distance-h sphere has at most 2^h vertices for h≥1. A fixed missing slot therefore costs at most w_R(0)+Σ_(h=1)^(R−1) 2^h w_R(h)=(R−1)2^R+1 over all roots.

A collision makes a simple fundamental cycle, with only that one non-tree edge. For cycle length L and tree lowest common ancestor (LCA) at depth h, the endpoint depths are h+floor((L−1)/2) and h+floor(L/2). Fix the cycle vertex used as LCA. At h=0 there is one possible root; at h>0 its predecessor path must start on the unique possible exterior edge, so there are at most 2^(h−1) roots. If the exterior edge is missing there are none. Summing weighted endpoint losses gives:

| R | Moore count | Missing-slot cap | Per-cycle-vertex cap for 5, 9, 10 | Other positive-loss lengths |
|---|---:|---:|---|---|
| 4 | 46 | 49 | 8, 0, 0 | none |
| 5 | 94 | 129 | 24, 2, 1 | none |
| 10 | 3070 | 9217 | 2048, 384, 272 | 17–20 |

At radius five the pentagon contributions by LCA depth 0,1,2 are 14,6,4. In particular the positive-depth cap is 10. All ball sizes are at most f, so if S is total short loss over roots and each root loses at most L_long from long cycles, then f²≥(Moore count−L_long)f−S−(missing-slot cap)b.

## Pentagon ledger and the three radius inequalities

We use the analytic transfer in [punctured v1](../punctured_v1/proof.md) of the [v10 long-loss argument](../../branch_B/average_v10/proof.md) and [v12 short-cycle allocation](../../branch_B/average_v12/proof.md). The former uses at most three branches at the root and at most two forward slots elsewhere, so vacant slots do not alter its 330 cap. The latter uses maximum degree three: intersections at a vertex share an edge, even XORs are disjoint unions of cycles, and ear and contact replacements use only edges already present. A shortcut involving a positive-depth predecessor either uses the actual exterior edge or the incidence cannot occur. These transfers depend only on the length exclusions in H, not on the number of deleted singletons. The pentagon forest proof in v1 uses full power-of-two avoidance and also carries over.

Let P be the number of pentagons; they are vertex-disjoint and chordless. Let F=f−5P, A count edges directly joining pentagons, C count mixed edges, B count edges with both endpoints off pentagons, and b_P,b_F be the missing degrees on and off pentagons. The forest of direct joins has q=P−A components (q=0 when P=0). Counting slots gives 5P−b_P=2A+C and 3F−b_F=2B+C. The corrected identity is

    2B = 3f−20P+2A+b_P−b_F = 3f−18P−2q+b_P−b_F.

In particular one cannot use B≤3f/2−9P without a correction; b_P+b_F=b does not imply b_P≤b_F+2q.

**Radius four.** Disjoint pentagons give S≤40P≤8f, yielding f(38−f)≤49b≤294. Among positive even f this excludes exactly 12–26 inclusive (step two).

**Radius five.** Use the v12 private off-pentagon edge allocation with the new charges; no shortcut deductions on 9- or 10-cycles are needed. The four disjoint 9-cluster types are J (isolated off pentagons), R (matched off pentagons), U (isolated meeting a pentagon), V (matched meeting a pentagon). Including their associated 10-cycles, the (9-cycle count, 10-cycle count, off-pentagon edge budget) triples are (1,0,9), (2,1,14), (1,1,5), (2,3,10). The allocation keeps these edges separate from the private edges of residual 10-groups. A residual singleton or equal-arm theta loses at most two edges to one 9-cluster and at most one to another residual group, leaving at least 7 or 12 private edges respectively. The charges 18,46,28,66,10,30 on the six budgets 9,14,5,10,7,12 are each at most seven times the budget. Therefore the nonpentagon-cycle charge is at most 7B. Each deficient pentagon vertex has exactly one missing slot and loses the entire positive-depth allowance 10. Thus

    S ≤ 120P−10b_P+7B
      = (21/2)f+57P−7q−(13/2)b_P−(7/2)b_F
      ≤ (219/10)f.

The last step uses P≤f/5; it absorbs the potentially positive b_P term in B rather than dropping it. Consequently f(721−10f)≤1290b≤7740. This excludes exactly the positive even f from 14 to 58 inclusive; f=12 requires radius four.

**Radius ten.** By the v1 punctured ledger, the total short loss satisfies S≤1576f−874b_P−392b_F−528q. In brief, the pentagon charge starts at 10240P and loses 1538 per deficient pentagon slot and 196,68,20 per first-contact prefix of length 1,2,3. The prefix counts are 2A,D,E with D=Σ t_v(t_v−1), E=2Σ_(uv off pentagons) t_ut_v, where t_v counts pentagon neighbors of an off-pentagon vertex. As shown in v1 the corrected degree sums give D+E/4≥24P−3f−3b_P−b_F. Substituting B from the displayed identity into S≤10240P−1538b_P−392A−68D−20E+920B, using A=P−q and the positive part of that bound on D+E/4, gives the stated cap (the piecewise-linear maximum is at P=f/8 before defect deductions). Together with Moore count 3070, missing-slot cap 9217 and long-loss cap 330, this gives

    f(1164−f) ≤ 8343b_P+8825b_F−528q ≤ 52950.

This excludes exactly the positive even f from 48 to 1116 inclusive when using the relaxed right side 52950. We use that relaxed inequality for the stated bound, without claiming a stronger forest-slack result.

## Small skeletons and completeness

The saved census treats f=2,4,6,8,10, i.e. K of orders 4,6,8,10,12. Its numbers of nonisomorphic simple cubic graphs, including disconnected ones, are 1,2,6,21,94, of which 1,2,5,19,85 are connected. For each graph the verifier checks all unordered pairs U exactly once, a total of 7353 markings. Each rejection gives a simple cycle on actual edges and a power of two in [2s−u,3s−2u]. No generation is performed during verification. Canonicality imposes no additional exclusion requirement: all pairs are covered, and in particular no triangle can be entirely marked by two singleton vertices.

Completeness does not rely on a generator claim. From graph6 the verifier decodes the graphs and checks cubicity and pairwise nonisomorphism, and counts automorphisms by exhaustive adjacency-preserving bijections to get each labelled orbit size n!/|Aut|. It matches their sum to an independent labelled degree-histogram recurrence. In this recurrence one selects a distinguished vertex in a nonempty degree class, chooses its neighbors among the remaining residual-degree classes with binomial multiplicities, decrements those degrees, and removes the distinguished vertex. The empty graph counts once; impossible degrees or neighbor choices count zero. Every labelled completion determines exactly the neighbor choice and remaining labelled completion, hence this counts all labelled simple graphs with the prescribed degree assignment. The orbit sums are 1,70,19355,11180820,11555272575. The verifier also identifies each disconnected component and checks the complete multiset coverage (orders 4+4, 4+6, 4+4+4, 4+8, 6+6 as applicable).

The zero case, the census, and the three overlapping radius intervals cover all even f below 1118. Hence f≥1118 and |V(G)|=3f+2≥3356. The relaxed inequalities do not rule out f=1118, which is not a graph existence claim.

## Replay

Run `python3 branch_A/punctured_v2/verify_partial.py` with zero arguments. It rechecks the saved census, subcubic fixtures, ledger, parity and intervals and replays the pinned dependencies. The universal deductions are in this document and the linked proofs, not inferred from fixtures. See `publication_verify.stdout`, `publication_verify.stderr`, `publication_verify.exit`, and `SHA256SUMS` in this directory for the fresh publication run and file digests.
