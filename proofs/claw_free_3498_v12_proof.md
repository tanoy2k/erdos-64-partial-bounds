# Direct radius-ten charging with strict pentagon-forest slack

**Theorem.** Every nonempty finite simple claw-free cubic graph with no cycle of power-of-two length has at least **3498 vertices**. Without the strict part of the forest inequality the same method gives 3492. This is a subclass lower bound, not an unrestricted solution of Erdős Problem 64. No LP is needed for the new short-loss bound.

## 1. Reduction and the radius-ten inputs

Let the original graph be \(G\). At each vertex two of its three neighbors are adjacent by claw-freeness, so the vertex lies in a triangle. Two distinct intersecting triangles would share an edge by cubicity and yield a 4-cycle. The triangles therefore partition \(V(G)\). Contract them to a cubic skeleton \(H\). There are no loops (each triangle already contains all its internal edges), and parallel joins between two triangles would make a 4-cycle with a single edge in each triangle. Thus \(H\) is simple. Write \(n=|V(H)|>0\); \(n\) is even by the degree sum and \(|V(G)|=3n\).

Each simple \(s\)-cycle in \(H\) lifts to every length in \([2s,3s]\): between its two distinct ports in a triangle choose the path of length one or two independently. Call \(s\ge3\) *allowed* if that interval contains no power of two. All cycles in \(H\) have allowed lengths. Through 32 the only allowed lengths are 5, 9, 10, 17, 18, 19, 20 and 21.

For a root \(z\), fix a BFS tree. If \(b_j\) is the size of layer \(j\), \(x_j\) counts its horizontal edges, and \(y_j\) counts surplus parent edges into layer \(j\), then \(b_0=1,b_1=3,y_1=0\) and

\[
 b_{j+1}=2b_j-2x_j-y_j-y_{j+1}\qquad(1\le j<10).
\]

Indeed, the two slots other than the selected parent at each layer-\(j\) vertex are used by the edges indicated, or by tree children. Summing the recurrence through ten shows that the ball size equals the Moore count \(1+3(2^{10}-1)=3070\) minus the sum of the non-tree edge losses: an edge at endpoint depths \(u,v\) has loss \((2^{10-u}-1)+(2^{10-v}-1)\). A slot lost at depth \(d\) reduces the total by \(1+2+\cdots+2^{9-d}\) (empty for \(d=10\)). Its fundamental cycle is simple and has length \(u+v-2h+1\) for LCA depth \(h\). As a fundamental cycle has exactly one non-tree edge, no cycle is charged more than once at a fixed root.

We use the **passing** [v10 long-loss theorem](../average_v10/proof.md), strengthened result: the loss from cycles of length at least 17 is at most \(258+3\cdot24=330\) at each root. The v10 argument uses the same ball and triangle-lift restrictions; it does not exclude valid cross-pair \(h=1\) cases. No step of the rejected cap 224 is used. All positive-loss cycles not in this long class have length 5, 9 or 10. Write \(S\) for the sum of their losses over all roots. The ball of any root has size at most \(n\), whether or not \(H\) is connected, so

\[
 n\ge 3070-330-S/n. \tag{1}
\]

At a cycle-vertex incidence \((Q,x)\) whose LCA is \(x\), a positive-depth path back to the root starts with the unique edge at \(x\) not on \(Q\), then has at most two nonbacktracking choices per step. At depth \(h>0\) this gives at most \(2^{h-1}\) words; at \(h=0\) there is one. A word determines an endpoint root and, for this cycle, at most one charge. With endpoints at depths \((h+2,h+2),(h+4,h+4),(h+4,h+5)\) respectively, the per-incidence loss allowances are:

| Cycle length | Last depth with positive weight | All depths | Positive depth only |
|---:|---:|---:|---:|
| 5 | 7 | 2048 | 1538 |
| 9 | 5 | 384 | 258 |
| 10 | 5 | 272 | 178 |

These are the radius-ten [v8 inputs](../average_v8/proof.md), also recomputed by summing the weights. The extension-word argument permits deleting words that cannot be shortest paths; it does not assume different words always lead to different roots.

## 2. Universal short-cycle structure

An exterior \(d\)-edge ear of a \(q\)-cycle joins two of its vertices by a path with no interior vertices or edges on the cycle. If their shorter separation is \(a\), both \(d+a\) and \(d+q-a\) must be allowed. Testing these two lengths gives the following necessary possibilities (a putative \((1,1)\) would be the cycle edge and not an ear):

| \(q\) | Range of \(d\) | Possible \((d,a)\) |
|---:|---:|---|
|5|1–12|(7,2)|
|9|1–5|(3,2), (5,4)|
|10|1–6|(2,3), (4,5), (5,5)|

Two cycles in a cubic graph that share a vertex must share an incident edge there. The common subgraph of distinct cycles is consequently a union of positive-length paths with no isolated vertices. If two pentagons meet, an exterior excursion has length at most four, impossible. A 9- or 10-cycle meeting a pentagon has just one exterior excursion (two would need at least 14 edges); the table makes it a seven-edge ear. Its common arc thus has length two or three, respectively. If a 9-cycle met two pentagons, replacing both common arcs would create a forbidden 11-cycle: each replacement interior is disjoint from the 9-cycle and the two pentagons are disjoint. If a 10-cycle met two, shortening one arc first would give a 9-cycle still meeting both. Hence each meets at most one pentagon. For a seven-edge ear of a pentagon, the two arcs produce one 9-cycle and one 10-cycle; either cycle uniquely recovers the pentagon and ear. These are bijections.

For two intersecting 9-cycles, or two distinct 10-cycles sharing at least two edges, the XOR of the edge sets has positive even size at most 16. Any even subgraph of a subcubic graph is a disjoint union of simple cycles after deleting isolated vertices. The possible component lengths in this range are \((10),(5,5),(5,9)\). A pentagon component is impossible: if just one original cycle uses its edges, it cannot contain the whole pentagon, and if both use its edges their intersections have equal sizes (two or three, respectively). The XOR on that pentagon then has even size, not five. Thus the XOR is a 10-cycle. The common edge count is four for the 9-pair and five for the 10-pair. On either original cycle the remaining five edges cannot split into multiple ears by the table: there is no such partition into the available lengths. Thus the 9-pair shares just a four-edge path and the 10-pair just a five-edge path, with no extra common vertices. Two distinct 10-cycles with one common edge share only that edge and its endpoints.

At most two 9-cycles contain any vertex \(v\). To prove it, call the two cycle edges at \(v\) its wedge. If three cycles use the same wedge, compare the three pairs of walks started from \(v\) in each of its two directions. Each pair's two common prefix lengths sum to four, because the shared path is exactly the two prefixes. On each side at the first divergence a binary split gives two pairs attaining the minimum and one pair with strictly larger prefix. The constant sum would make a twice-attained minimum on one side a twice-attained maximum on the other, impossible. If exactly two cycles use the same wedge, they each share the same four-edge path starting at \(v\) with the third in the common direction, and they also share their other wedge edge, giving at least five common edges. If all three wedges differ, the pairwise four-edge shared paths start at \(v\) in three different directions. Each pair of paths lies on one 9-cycle, runs in opposite directions from \(v\), and has disjoint interiors and distinct ends because it uses eight of its nine edges. Those ends are adjacent via the ninth edge. The three ends therefore form a triangle, forbidden. It follows that a 9-cycle cannot meet two others: the two sets of five common vertices on it would have to intersect. Its intersection graph is a matching, so the connected 9-clusters are singletons and pairs and are vertex-disjoint.

For a paired 9-cluster, its common four-edge path and two internally disjoint five-edge paths give 14 edges. Its XOR is the 10-cycle formed by the two five-edge paths, called its *complement*. On every pentagon the XOR of the two 9-cycles has even size (each uses 0 or 2 edges), but a 10-cycle uses 0 or 3 there. Therefore the complement is off all pentagons, and the two 9-cycles meet either none or the same pentagon in the same arc. In the latter case the outer edge at each port of the shared arc is shared by cubicity; the arc is the middle two edges of the common path and both of its ends as a four-edge path are outside the pentagon.

### The 10-groups and pentagon alignment

Two 10-cycles sharing a five-edge path form a theta of three internally disjoint length-five paths. A 10-cycle lies in at most one such theta: a theta containing it adds a five-edge exterior ear between antipodal vertices. Two distinct such ears at the same antipodal pair share their first and last edges by cubicity, so together with a common five-edge arc they would produce two distinct 10-cycles sharing at least seven edges. For distinct antipodal pairs their endpoints interleave. A fixed five-edge arc of the first pair overlaps the two five-edge arcs of the second in \(k\) and \(5-k\) edges, where \(1\le k\le4\). If the exterior ears overlap in \(b\) edges, the corresponding 10-cycle overlaps are \(b+k,b+5-k\). Both would have to be 1 or 5, but their sum is odd. (All compared 10-cycles are distinct because their exterior ears have different ports.) Thus the partition into *10-groups* consists of the three member cycles of each theta and the singleton cycles remaining. We also use *group* for the union of the member edge sets and their vertices.

All seven-edge ears of a given pentagon use one pair of ports, and there are at most two. For the port claim, decompose each ear into two length-three paths from its ports and a middle edge. Paths from different ports are disjoint: a first meeting would yield a pentagon ear of length at most six. Paths from the same port start with the same edge by cubicity and cannot diverge and rejoin: their remaining lengths are at most two and such a rejoining gives a simple cycle of length at most four. Thus the same-root paths intersect only in their common prefix. The port pairs have separation two. If pairs are disjoint, label one \(\{0,2\}\) cyclically; the other is \(\{1,3\}\) or \(\{1,4\}\). The two disjoint ears can then be joined by two disjoint pentagon edges into a forbidden 16-cycle (use \(01,23\) or \(04,21\)). If pairs share exactly one port, the two other ports are adjacent and splicing away the common prefix of length \(h\in\{1,2,3\}\) gives a simple ear of length \(14-2h\) at separation one, forbidden by the table. For simplicity in the splice, all distinct-root paths are disjoint, and the two same-root suffixes after the common prefix are disjoint, or both empty. Hence all ears have the same ports. All their 9-cycles contain the same two-edge arc, so there are at most two by the vertex cap.

If a matched 9-pair meets a pentagon, replacing its middle two-edge arc by the pentagon's complementary three-edge arc turns the common four-arm into a five-arm. The new interior vertices are outside the 9-cluster; this gives an aligned theta, with the complement and both pentagon-meeting 10-cycles. Conversely suppose a theta meets a pentagon. Every theta vertex lies on at least two members, a hub on all three. At most two 10-cycles meet that pentagon by the ear bound, so exactly two members meet it and the hubs are off it. All pentagon vertices in the theta lie on the common arm of the meeting members, since any vertex on one of the other arms belongs to the third member. Their common pentagon arc occupies the middle three edges of their five-edge arm, and neither of the two meeting members meets any other pentagon. Replacing this arc by the complementary two-edge arc produces two 9-cycles meeting that pentagon in the same arc; they constitute a matched pair. The inverse is unique. In particular a 10-cycle associated to an isolated 9-cycle meeting a pentagon is a singleton group: if it belonged to a theta, this converse would make the 9-cycle determined by its ear a member of a pair.

### Mixed XOR and the off-pentagon pair singleton

Suppose a 9-cycle \(Q\) and a 10-cycle \(X\) share \(t\ge2\) edges and **at least one of them is off all pentagons**. Their XOR has positive odd size \(19-2t\le15\), and is again a disjoint union of cycles. No pentagon can occur since it could get edges only from the other original cycle, which cannot contain a whole distinct cycle. In the remaining allowed lengths the only possible odd partition of a number at most 15 is a single 9-cycle, so \(t=5\). This XOR shares edges with \(Q\), is distinct from it, and must be its unique partner in the 9-matching. Hence \(X\) must be the complement of that matched pair. In particular this covers the otherwise problematic case in which the 10-cycle might meet a pentagon but the 9-cycle does not.

For the complement of a matched off-pentagon pair, any other member of a putative theta through it would share five complement edges. Those edges lie on the two disjoint complementary arms of the two 9-cycles, so at least three lie on one of the 9-cycles. The mixed XOR lemma (that 9-cycle is off pentagons) forces the putative other member to equal the complement, a contradiction. The complement therefore forms a singleton group.

## 3. Charge the 9-clusters and all their associated 10-cycles

Use these four cluster types: J = isolated off pentagons, R = matched pair off pentagons, U = isolated meeting a pentagon, V = matched pair meeting a pentagon. Associate the complement to each matched pair, and to each pentagon-meeting 9-cycle associate the 10-cycle of its seven-edge ear. These cycles belong to whole groups: the R and U groups are singletons by §2, and the V group is the aligned theta. There is no duplication: a complement lies in the union of its own vertex-disjoint 9-cluster, and is off pentagons, whereas each meeting 10-cycle recovers its unique 9-cycle. All 10-cycles meeting a pentagon are now assigned. Changing arcs in a pentagon adds only pentagon edges, and a complement adds no edges to the union of its pair. Only edges of the cycles themselves are charged to each cluster, not arbitrary edges induced by their vertices. Hence the resulting off-pentagon edge sets are still disjoint across clusters. Their sizes are exactly 9, 14, 5 and 10: the first two are the full unions; for U, remove the two-edge shared arc and its two incident ear edges from nine; for V remove the same four edges from fourteen, since the shared arc sits centrally in the four-arm.

Here are the required exclusions of cycle–LCA incidences, with weights from §1. On a fundamental cycle, the two branches of its tree path start at the LCA; in a 9-cycle they run four edges to the collision, and in a 10-cycle they run four and five edges. In particular, the opposite end of a four-edge arc of a 9-cycle starting at its LCA is at depth \(h+4\); the same rule for a two-edge arc gives depth \(h+2\). The antipode of the LCA on a 10-cycle is at depth \(h+5\).

* At a hub \(x\) of a matched 9-pair, for either member with LCA \(x\) at depth \(h>0\), the other hub \(y\) would have depth \(h+4\). The predecessor of \(x\) must use its third edge, on the unused five-arm; traveling four more edges gives \(y\) depth at most \(h+3\). Save 258 at each of the four incidences (two vertices on each of two cycles).
* At a port of a pentagon-meeting 9-cycle the other port would have depth \(h+2\). At positive depth the predecessor is on the unused three-edge arc, and reaches the other port in two further edges, giving depth at most \(h+1\). Save 258 per port. For V the two ports are interior to the common four-arm, so none of these four incidences equals a hub incidence of the matched pair.
* At a theta hub on a 10-cycle the opposite hub would have depth \(h+5\). At positive depth the predecessor is on the unused five-arm and reaches the opposite hub in four more edges, giving depth at most \(h+3\). Save 178 at each of the six distinct incidences in a theta. This argument alone does not save the depth-zero loss.
* If the LCA on a 10-cycle is at graph distance at most four from its cycle antipode, that antipode cannot have depth \(h+5\), even at \(h=0\). Thus save all 272 at that incidence. A 10-cycle meeting a pentagon consists of a three-edge common arc and a seven-edge ear \(v_0,\ldots,v_7\). For \(i=0,1,2,5,6,7\) a five-edge route from \(v_i\) to its antipode traverses the entire arc; shortening it to two gives distance at most four. In U there are no theta savings to overlap. In V on each of the two pentagon-meeting members, the theta hubs are \(v_1,v_6\), so exactly two of these six counted incidences also receive the theta deduction. For each such cycle, count \(6\cdot272-2\cdot178\) in addition to its theta deductions.
* On the complement of either matched pair, the hubs are antipodal on the 10-cycle but joined by the common four-arm. In R save \(2\cdot272\). In V each incidence has already saved 178 as a theta hub, so the **additional** saving is \(2(272-178)=188\). These are incidences on the complement, not on either pentagon-meeting member, so do not overlap their deductions.

In the following table the base is \(3456=9\cdot384\) per 9-cycle and \(2720=10\cdot272\) per 10-cycle. The deductions in one column are all taken at different cycle-vertex incidences, except the explicitly restored overlap in the last column.

| Type | Off-pentagon edges | 9-/10-cycle counts | 9-cycle deductions | Theta deductions | Additional antipodal deductions | Net charge | \(920\) times the edges |
|---|---:|---:|---:|---:|---:|---:|---:|
| J | 9 | 1 / 0 | 0 | 0 | 0 | 3456 | 8280 |
| R | 14 | 2 / 1 | \(4\cdot258\) | 0 | \(2\cdot272\) | 8056 | 12880 |
| U | 5 | 1 / 1 | \(2\cdot258\) | 0 | \(6\cdot272\) | 4028 | 4600 |
| V | 10 | 2 / 3 | \(8\cdot258\) | \(6\cdot178\) | \(2(6\cdot272-2\cdot178)+188\) | 9200 | 9200 |

## 4. Private edges of the residual 10-groups

A residual 10-group is any 10-group not allocated in §3. The preceding allocation was by whole groups and included every pentagon-meeting 10-cycle, so all its members, and thus every vertex of its union, are off pentagons. **Any two edges of a 10-group lie together in some member.** This is immediate for a singleton. In a theta each edge belongs to one arm, and any chosen pair of arms forms a member (if the edges are on the same arm, choose either other arm).

For each individual 9-cycle \(Q\), a residual group shares at most one edge with \(Q\). If it had two, a member through them would satisfy the mixed XOR lemma, which would make it the assigned complement of the 9-pair containing \(Q\). This is impossible. For any member that shares a contact edge with \(Q\), their vertex intersection is exactly the two endpoints: cubicity would turn any extra common vertex into another common edge. In particular the same conclusion holds for the group union.

If a residual group contacted two vertex-disjoint 9-cycles, choose a member through the two contact edges. Delete each of these edges from the member and replace it along its cyclic traversal by the complementary eight-edge path of the corresponding 9-cycle. The edges have distinct endpoints (their 9-cycles are vertex-disjoint), each new path meets the member only at its own endpoints by the preceding intersection cap, and the two new paths are vertex-disjoint. Thus the resulting traversal is a single simple cycle of length \(10-2+8+8=24\), forbidden by the lift rule. As the 9-intersection graph is a matching, all 9-contacts of a fixed residual group are now confined to one 9-cluster, so it has at most two shared edges with the union of the 9-cycles. The only assigned 10-cycle edges not already in that union are on pentagons (the alternate pentagon arcs), unavailable to the residual group. Thus at most two of its edges were claimed in §3.

Two different residual groups share at most one edge. If they shared two edges, take a member of each containing both; the 10-intersection theorem puts those two members into one theta and thus into the same group. Every common vertex of the groups is on a member from each, so cubicity turns it into an endpoint of a shared edge. Hence a contact consists of exactly one edge and its endpoints. Also, three groups cannot share one edge: choose a member containing it in each group. At either endpoint of the edge there are only two choices for the next incident edge, so two of these members would share two edges, putting them in the same group.

The intersection graph of the residual groups is a matching. To prove it, suppose a group has two neighbors. If the end groups of this length-two path are disjoint, choose the middle member through the two contact edges and an end member through each corresponding edge. By the contact bounds, two complementary nine-edge paths of the end members intersect the middle member only at their own endpoints, and are disjoint from each other. The replacement argument just used now gives a simple cycle of length \(10-2+9+9=26\), forbidden. Otherwise the three groups form a triangle. Choose one member per group through both of its contacts. The three pairwise common edges are distinct (no edge is shared by three groups), and they cancel in the XOR, leaving \(3\cdot10-2\cdot3=24\) edges in an even subgraph. This count is valid even if all contacts are incident with one vertex: each repeated edge still cancels. Subcubicity decomposes it into vertex-disjoint simple cycles. The complete allowed partitions of 24 are \(5+19\), \(5+9+10\), and \(5+5+5+9\). All require a pentagon. None of its edges could have been supplied by any of the three residual members, which are off all pentagons. This contradiction excludes the triangle and proves the matching claim.

Consequently we may use only residual-group edges not present in any other residual group or in §3. A singleton of size 10 retains at least \(10-2-1=7\) such edges; a theta of size 15 retains at least \(15-2-1=12\). Their respective charges are bounded by \(2720\) and \(3\cdot2720-6\cdot178=7092\), both at most 920 times their private edge counts. Deletions may have been overcounted in deriving these lower bounds, which is harmless. Every edge used is off pentagons and each is used at most once across both stages. If \(B\) is the number of edges with both endpoints off pentagons, we have proved that the total loss from 9- and 10-cycles is at most **\(920B\)**.

## 5. Pentagon losses and the resource inequality

Let \(P\) be the number of pentagons, \(F=n-5P\) the number of vertices off them, \(A\) the number of edges directly joining pentagons and \(C\) the number of mixed edges, with one endpoint on a pentagon. Each pentagon vertex has just one exterior edge (a chord would give a triangle). Counting pentagon exterior slots and degrees off pentagons gives

\[
 5P=2A+C,\qquad 3F=2B+C,\qquad B=3n/2-10P+A. \tag{2}
\]

The multigraph with the pentagons as vertices and the direct joins as edges is a forest. For completeness, a quotient cycle of size \(s\) (allowing a digon) uses distinct ports in each visited pentagon. Its lifts to \(H\) are simple since the visited pentagons are disjoint. Including one join per pentagon, local contributions are \(\{2,5\}\) for adjacent ports and \(\{3,4\}\) otherwise. If \(t\) of the \(s\) ports-pairs are adjacent, the support consists of \(m+3i+j\) for \(0\le i\le t\) and \(0\le j\le s-t\), with \(m=3s-t\), maximum \(M=4s+t\), and successive gaps at most three. For a digon the three supports are \(\{6,7,8\}\), \(\{5,6,8,9\}\), and \(\{4,7,10\}\); each contains a forbidden skeleton length. For \(s\ge3\), \(m\ge6\), and for consecutive support values \(k,k'\) we have \(2k'\le2k+6\le3k+1\). The further lifts to \(G\) therefore contain all integers in \([2m,3M]\), including \([6s,12s]\). This interval contains a power of two, a contradiction. The forest has \(A\le P\), and \(A\le P-1\) whenever \(P>0\). This step requires avoidance of all powers of two, not just through a fixed cutoff.

At an incidence of a pentagon, consider its candidate predecessor word from §1, starting at a pentagon vertex using its unique exterior edge. For \(1\le r\le3\), fix an oriented prefix of length \(r\) with all internal vertices off pentagons and ending on another pentagon. This is the **first** pentagon reached after leaving the source; a simple exterior return to the source of length at most three would be a forbidden ear (or a chord), and actual predecessor paths are simple. When \(h\ge r+3\), following three successive edges around the contacted pentagon, in either direction, is impossible in a predecessor path: it would drop three levels between vertices joined by a two-edge alternative. For fixed \(h,r\) and prefix this excludes \(2\cdot2^{h-r-3}\) distinct candidate words. The suffix may be arbitrary; non-simple candidate words were already included in the initial upper bound. For each source vertex choose a fixed binary labelling of nonbacktracking continuations. The two directions give distinct words, and all distinct first-hit prefixes give disjoint sets of extensions: neither can be a proper prefix of the other, since then the longer would have a pentagon vertex in its interior after leaving the source. Words at different depths and charges at different starting incidences are counted in their own depth/incidence sums. Thus we may subtract all these exclusions without overlap. Weighting by the pentagon loss \(2(2^{8-h}-1)\) gives excluded charge per prefix \(196,68,20\) when \(r=1,2,3\), respectively. This uses strict predecessor shortening only, not any edge-rooted tie deduction.

Write \(t_v\) for the number of pentagon neighbors of each vertex \(v\) off pentagons. There are \(2A\) oriented prefixes of length one. For length two, choose the internal vertex and two different pentagon neighbors in order; for length three choose an oriented off-pentagon edge and one pentagon neighbor at each endpoint. In each case the ends belong to different pentagons by the short ear exclusions (the endpoints cannot coincide, in length three also because a pentagon vertex has only one outward edge). Thus the counts are

\[
 D=\sum_{v\text{ off pentagons}}t_v(t_v-1),\qquad
 E=2\sum_{uv\text{ off-pentagon edge}} t_ut_v.
\]

On an off-pentagon edge both \(t_u,t_v\) are at most two, so \((2-t_u)(2-t_v)\ge0\), or \(t_ut_v\ge2(t_u+t_v-2)\). Summing edge endpoint counts gives \(\sum_{uv}(t_u+t_v)=\sum_v(3-t_v)t_v=2C-D\). Consequently

\[
 D+E/4\ge2C-2B=30P-3n-6A\ge24P-3n. \tag{3}
\]

The nonnegative quantities \(D,E\) also give \(68D+20E\ge68(D+E/4)\ge68\max(0,24P-3n)\). These deductions are only from pentagon charges, disjoint from the 9/10 deductions.

## 6. Piecewise maximum and strict rounding

By the preceding bounds and (2),

\[
\begin{aligned}
 S&\le 10240P-392A-68D-20E+920B\\
  &=1380n+1040P+528A-68D-20E\\
  &\le 1380n+1568P-68\max(0,24P-3n)\le1576n.
\end{aligned}
\]

For the last inequality, the right-hand side divided by \(n\) is piecewise affine in \(P/n\), with slopes 1568 to the left of \(1/8\) and \(1568-68\cdot24=-64\) to the right. At \(P/n=1/8\) its value is 1576. The non-strict estimate and (1) already give \(n\ge3070-330-1576=1164\), or \(|V(G)|\ge3492\).

If \(P>0\), using \(A\le P-1\) in the term \(+528A\) saves **528 total units** from the displayed bound, still using the weaker \(A\le P\) in (3). Hence \(S\le1576n-528<1576n\). If \(P=0\), then \(A=D=E=0\) and \(S\le1380n<1576n\) because \(n>0\). Therefore (1) gives \(n>1164\) in all cases. Evenness improves this to \(n\ge1166\), so \(|V(G)|\ge3498\).

## 7. Executable checks and their scope

From the attempt directory run `python3 branch_B/average_v12/verify_partial.py` with no arguments. The checker uses only the standard library. It validates the saved v10 SHA-256 inventory and reruns the passing v10 verifier, requiring exit zero, empty stderr, and byte-for-byte agreement with both preserved stdout files. The v10 replay includes its historical v8/v9 checks; those LP replays certify the old fallback, not the new direct bound. The new calculation does not import v11 or solve an LP.

The local executable checks regenerate the ear and XOR partition tables and check simple-cycle inventories on finite subcubic fixtures, including the four cluster types, associated cycles, aligned theta, shortcut and overlap incidences, and the extra 188 saving. They check two-edge group coverage, the explicit C24 and C26 replacements, and XOR fixtures with and without a common contact vertex. They enumerate first-hit words and directed prefixes, spot-check the forest supports, and check the exact charge table, resource identities, the piecewise maximum and the rounded orders. They do **not** enumerate all admissible skeletons or prove universal lemmas by testing examples. The universal reasoning for intersections, singleton groups, contacts, allocations and the forest is given above, using the referenced v10 analytic long-loss bound.

`verify_initial_moore_partition.py` and `proof_initial.md` preserve the starting files; the starting checker by itself did not verify the theorem. The first local fixture run required a shortest path of *exactly* four from the unused theta neighbor to the opposite hub; on the V complement that distance can be three via the additional four-arm, so the assertion was too strong. That failed run is preserved as `initial_fixture.{log,stderr,exit}` and `initial_direct_checks.py`. The repaired check uses the proved upper bound of four; no universal claim was weakened. The final Python status, stdout and stderr are recorded in `verify_partial.{exit,log,stderr}`. No unrestricted `verify_certificate.py` is claimed.
