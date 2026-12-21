#!/usr/bin/env python3
"""
Standalone Pure-Python 3 Verifier for Erdős Problem #64 Constructive Bounds.
Zero external dependencies (Python 3 standard library only).

Independently certifies:
  1. graph_8599_general.json: 8,599 vertices, 12,928 edges, delta(G) >= 3 ({3: 8540, 4: 59}),
     simple, connected, avoiding ALL cycles of length {4, 8, 16, 32, 64} (improves 8,671 by -72).
  2. graph_8708_cubic.json: 8,708 vertices, 13,062 edges, 3-regular (cubic),
     simple, connected, avoiding ALL cycles of length {4, 8, 16, 32, 64} (improves 8,716 by -8).
  3. Negative control: distinct 8,708-vertex cubic graph with a verified explicit C64.
  4. Epistemic honesty: explicit verified C128 cycles in BOTH positive graphs (proving neither
     settles the full Erdős–Gyárfás conjecture).

Proof method (completely independent of any quotient/convolution optimizer):
  - Delete all 930 joining edges from the partition to recover the 620 connected internal blocks.
  - Enumerate the full binary cycle space of every internal block via spanning-tree fundamental
    cycles; verify zero cycles of length 4 or 8 and max block order <= 15 (no cycle >= 16).
  - Delete each joining edge (u, v) one by one in the full raw graph and run unweighted BFS
    from u to v; verify dist(u, v) >= 64, hence EVERY crossing cycle has length >= 65.
"""
from collections import Counter, deque
import hashlib
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
CERTS = HERE / "certificates"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_and_check_graph(json_path: Path, edges_path: Path, expected_sha: str, expected_n: int, expected_m: int, expected_deg: dict):
    actual_sha = sha256_file(json_path)
    assert actual_sha == expected_sha, f"SHA-256 mismatch for {json_path.name}: {actual_sha} != {expected_sha}"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    n = data["n"]
    m = data["m"]
    edges = data["edges"]
    assert n == expected_n and m == expected_m and len(edges) == expected_m, (n, m, len(edges))

    adj = [set() for _ in range(n)]
    edge_set = set()
    for u, v in edges:
        assert isinstance(u, int) and isinstance(v, int), "Non-integer endpoint"
        assert 0 <= u < n and 0 <= v < n and u != v, f"Invalid edge {(u, v)}"
        e = (u, v) if u < v else (v, u)
        assert e not in edge_set, f"Duplicate edge {e}"
        edge_set.add(e)
        adj[u].add(v)
        adj[v].add(u)

    # Check degree histogram and connectivity
    deg_hist = dict(sorted((str(d), c) for d, c in Counter(len(adj[u]) for u in range(n)).items()))
    assert deg_hist == expected_deg, f"Degree histogram mismatch: {deg_hist} != {expected_deg}"

    seen = [False] * n
    q = deque([0])
    seen[0] = True
    count = 0
    while q:
        u = q.popleft()
        count += 1
        for w in adj[u]:
            if not seen[w]:
                seen[w] = True
                q.append(w)
    assert count == n, f"Graph disconnected: reached {count}/{n}"

    # Verify plain .edges export matches byte-for-edge
    if edges_path is not None:
        exported = set()
        for line in edges_path.read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#"):
                continue
            a, b = map(int, line.split())
            exported.add((a, b) if a < b else (b, a))
        assert exported == edge_set, f"Exported .edges mismatch for {edges_path.name}"

    return n, m, adj, edge_set


def verify_internal_cycle_space(n: int, adj, joins: list):
    """Delete all joining edges and enumerate every simple cycle in every internal block."""
    join_set = {(u, v) if u < v else (v, u) for u, v in joins}
    assert len(join_set) == len(joins), "Duplicate joining edges"

    # Build internal adjacency
    iadj = [set() for _ in range(n)]
    for u in range(n):
        for v in adj[u]:
            if u < v and (u, v) not in join_set:
                iadj[u].add(v)
                iadj[v].add(u)

    # Find connected components (blocks)
    comp_id = [-1] * n
    blocks = []
    for start in range(n):
        if comp_id[start] != -1:
            continue
        q = deque([start])
        comp_id[start] = len(blocks)
        verts = []
        while q:
            u = q.popleft()
            verts.append(u)
            for w in iadj[u]:
                if comp_id[w] == -1:
                    comp_id[w] = comp_id[start]
                    q.append(w)
        blocks.append(verts)

    block_sizes = Counter(len(b) for b in blocks)
    max_block = max(block_sizes)
    assert max_block <= 15, f"Block order {max_block} > 15; cannot exclude >=16 by order alone"

    # Enumerate full binary cycle space of each block using spanning-tree fundamental cycles
    cycle_counts = Counter()
    for verts in blocks:
        v_idx = {v: i for i, v in enumerate(verts)}
        k = len(verts)
        bedges = []
        for u in verts:
            for w in iadj[u]:
                if u < w:
                    bedges.append((v_idx[u], v_idx[w]))
        # Spanning tree BFS
        parent = [-1] * k
        parent_edge = [-1] * k
        depth = [-1] * k
        depth[0] = 0
        q = deque([0])
        tree_edges = set()
        badj = [[] for _ in range(k)]
        for ei, (a, b) in enumerate(bedges):
            badj[a].append((b, ei))
            badj[b].append((a, ei))
        while q:
            u = q.popleft()
            for w, ei in badj[u]:
                if depth[w] == -1:
                    depth[w] = depth[u] + 1
                    parent[w] = u
                    parent_edge[w] = ei
                    tree_edges.add(ei)
                    q.append(w)

        # Fundamental cycles as edge bitmasks
        fund = []
        for ei, (a, b) in enumerate(bedges):
            if ei in tree_edges:
                continue
            mask = 1 << ei
            x, y = a, b
            while depth[x] > depth[y]:
                mask |= 1 << parent_edge[x]
                x = parent[x]
            while depth[y] > depth[x]:
                mask |= 1 << parent_edge[y]
                y = parent[y]
            while x != y:
                mask |= 1 << parent_edge[x]
                mask |= 1 << parent_edge[y]
                x = parent[x]
                y = parent[y]
            fund.append(mask)

        # Iterate all 2^|fund| - 1 nonempty XOR combinations; keep connected 2-regular subgraphs (simple cycles)
        nf = len(fund)
        for comb in range(1, 1 << nf):
            cmask = 0
            for j in range(nf):
                if (comb >> j) & 1:
                    cmask ^= fund[j]
            deg = [0] * k
            cy_adj = {}
            ecount = 0
            tmp = cmask
            while tmp:
                lsb = tmp & -tmp
                ei = lsb.bit_length() - 1
                tmp ^= lsb
                a, b = bedges[ei]
                deg[a] += 1
                deg[b] += 1
                cy_adj.setdefault(a, []).append(b)
                cy_adj.setdefault(b, []).append(a)
                ecount += 1
            if any(d not in (0, 2) for d in deg):
                continue
            # Check single connected component
            start_v = next(iter(cy_adj))
            vis = {start_v}
            dq = deque([start_v])
            while dq:
                u = dq.popleft()
                for w in cy_adj[u]:
                    if w not in vis:
                        vis.add(w)
                        dq.append(w)
            if len(vis) == len(cy_adj):
                cycle_counts[ecount] += 1

    assert cycle_counts[4] == 0 and cycle_counts[8] == 0, f"Forbidden internal cycle found: {cycle_counts}"
    return len(blocks), dict(sorted(block_sizes.items())), dict(sorted(cycle_counts.items()))


def verify_crossing_girth_bfs(n: int, adj, joins: list, min_cycle_required: int = 65):
    """For every joining edge (u, v), delete it and run raw unweighted BFS in G - {uv}."""
    min_crossing = 10**9
    for u, v in joins:
        assert v in adj[u], f"Join {(u, v)} not in graph"
        dist = [-1] * n
        dist[u] = 0
        q = deque([u])
        found = None
        while q:
            x = q.popleft()
            dx = dist[x]
            if dx >= min_cycle_required - 1:
                break
            for y in adj[x]:
                if x == u and y == v:
                    continue
                if y == v:
                    found = dx + 1
                    break
                if dist[y] == -1:
                    dist[y] = dx + 1
                    q.append(y)
            if found is not None:
                break
        if found is not None:
            min_crossing = min(min_crossing, found + 1)
    assert min_crossing >= min_cycle_required, f"Crossing cycle of length {min_crossing} < {min_cycle_required}"
    return min_crossing


def verify_explicit_cycle(adj, cycle_verts: list, expected_len: int, label: str):
    assert len(cycle_verts) == expected_len, f"{label}: wrong length {len(cycle_verts)}"
    assert len(set(cycle_verts)) == expected_len, f"{label}: repeated vertices"
    for i in range(expected_len):
        u = cycle_verts[i]
        v = cycle_verts[(i + 1) % expected_len]
        assert v in adj[u], f"{label}: missing edge ({u}, {v})"


def main():
    t0 = time.time()
    c128 = json.loads((CERTS / "c128_witnesses.json").read_text(encoding="utf-8"))

    # 1. General delta >= 3 graph (8,599 vertices)
    n1, m1, adj1, _ = load_and_check_graph(
        CERTS / "graph_8599_general.json",
        CERTS / "graph_8599_general.edges",
        "45af82ca766f88f04cad84c376f1564dafac351b469a7fa5fd2c68975a238a90",
        8599, 12928, {"3": 8540, "4": 59},
    )
    part1 = json.loads((CERTS / "partition_8599_general.json").read_text(encoding="utf-8"))
    nb1, bs1, cc1 = verify_internal_cycle_space(n1, adj1, part1["joins"])
    verify_crossing_girth_bfs(n1, adj1, part1["joins"], 65)
    verify_explicit_cycle(adj1, c128["graph_8599_general_C128"], 128, "general_8599_C128")
    print(f"[PASS] graph_8599_general: n={n1}, m={m1}, blocks={nb1} ({bs1}), "
          f"internal C4=0/C8=0, all crossing cycles >= 65 => avoids {{C4,C8,C16,C32,C64}}; explicit C128 verified.")

    # 2. Pure cubic graph (8,708 vertices)
    n2, m2, adj2, _ = load_and_check_graph(
        CERTS / "graph_8708_cubic.json",
        CERTS / "graph_8708_cubic.edges",
        "8f30e8faf6cfc83ade274bc3a7362e31ec13a322393d13851d3f9ade79506fc3",
        8708, 13062, {"3": 8708},
    )
    part2 = json.loads((CERTS / "partition_8708_cubic.json").read_text(encoding="utf-8"))
    nb2, bs2, cc2 = verify_internal_cycle_space(n2, adj2, part2["joins"])
    verify_crossing_girth_bfs(n2, adj2, part2["joins"], 65)
    verify_explicit_cycle(adj2, c128["graph_8708_cubic_C128"], 128, "cubic_8708_C128")
    print(f"[PASS] graph_8708_cubic:   n={n2}, m={m2}, blocks={nb2} ({bs2}), "
          f"internal C4=0/C8=0, all crossing cycles >= 65 => avoids {{C4,C8,C16,C32,C64}}; explicit C128 verified.")

    # 3. Negative control (distinct 8,708-vertex cubic graph with verified C64)
    n3, m3, adj3, _ = load_and_check_graph(
        CERTS / "negative_control_cubic_8708.json",
        None,
        "a4625aed0430c62952fe14cb513c66796e6562be1c50e01ff02127eaeeddf02b",
        8708, 13062, {"3": 8708},
    )
    neg = json.loads((CERTS / "negative_control_C64_witness.json").read_text(encoding="utf-8"))
    verify_explicit_cycle(adj3, neg["raw_cycle"], 64, "negative_control_C64")
    print(f"[PASS] negative_control:   explicit C64 verified in rejected cubic graph (sha256 {neg['graph_sha256'][:16]}...).")

    print(f"ALL CONSTRUCTION CHECKS PASSED IN {time.time() - t0:.2f}s (pure Python 3, zero dependencies).")


if __name__ == "__main__":
    main()
