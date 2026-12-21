"""Explicit small multigraph/edge-budget regressions, not admissible graphs."""
from collections import defaultdict
from itertools import combinations


def routes_graph(paths):
    # Component incidences retain edge identities even when their ends agree.
    return {e: (u,v) for path in paths for u,e,v in zip(path[::2],path[1::2],path[2::2])}


def cycles(edges):
    adj = defaultdict(list)
    for e,(u,v) in edges.items():
        adj[u].append((e,v)); adj[v].append((e,u))
    found = {}
    for root in adj:
        def walk(tip,vertices,used):
            for e,v in adj[tip]:
                if e in used:
                    continue
                if v == root:
                    found[frozenset(used | {e})] = frozenset(vertices)
                elif v not in vertices:
                    walk(v,vertices | {v},used | {e})
        walk(root,{root},set())
    return found


def check(require):
    # Uppercase are contracted forest components, lowercase are off vertices.
    tests = [
        ('parallel same-component', ['A 1 x 2 A'], 1),
        ('two off vertices same-component', ['A 1 x 2 y 3 A'], 2),
        ('shared first edge', ['A 1 x 2 y 3 B','A 1 x 4 z 5 B'], 3),
        ('shared interior edge', ['A 1 x 2 y 3 B','A 4 x 2 y 5 B'], 1),
        ('reversed shared edge', ['A 1 x 2 y 3 B','A 4 y 2 x 5 B'], 2),
        ('D against E', ['A 1 x 2 B','A 3 y 4 z 5 B'], 3),
        ('two disjoint E interiors', ['A 1 x 2 y 3 B','A 4 z 5 w 6 B'], 4),
        ('D against wedge', ['A 1 x 2 B','A 3 y 4 C 5 z 6 B'], 3),
        ('E against wedge sharing edge', ['A 1 x 2 y 3 B','A 1 x 4 C 5 z 6 B'], 3),
        ('two wedges', ['A 1 x 2 C 3 y 4 B','A 5 z 6 D 7 w 8 B'], 4),
    ]
    for label,paths,mink in tests:
        circuit = cycles(routes_graph([p.split() for p in paths]))
        require(circuit and min(sum(v.islower() for v in vs) for vs in circuit.values()) == mink, label)
    # Explicit forest expansion, including a same-pentagon zero-edge tree path.
    second = routes_graph([p.split() for p in ('A 1 x 2 B','A 3 y 4 B')])
    first = {'1':('A0','x'),'2':('x','B0'),'3':('A2','y'),'4':('y','B0'),
             'a':('A0','A1'),'b':('A1','A2')}
    require(len(cycles(first)) == len(cycles(second)) == 1 and
            next(iter(cycles(first).values())) == {'A0','A1','A2','B0','x','y'}, 'expanded tree and zero-edge path')

    # Two distinct degree-three labels at one component create four ordered
    # wedges in each direction; equal-label wedges are the triangles' six each.
    tri = {'x':'ABC','y':'ADE'}
    by_center = defaultdict(list)
    for tag, cs in tri.items():
        for u,v in combinations(cs,2):
            by_center[u].append((v,tag)); by_center[v].append((u,tag))
    equal, different = 0, []
    for c, arms in by_center.items():
        for (a,x),(b,y) in combinations(arms,2):
            require(a != b, 'labeled simple D graph')
            if x == y:
                equal += 2
            else:
                different.extend(((a,x,c,y,b),(b,y,c,x,a)))
    require(equal == 12 and len(different) == 8 and
            len({(p[0],p[-1]) for p in different}) == 8, 'oriented incidence')

    def path(vertices):
        return {frozenset(e) for e in zip(vertices,vertices[1:])}
    J = path('j01234567j')
    R = path('r012s') | path('r3456s') | path('r789as')
    U = path('u0123v')
    V = path('b0123c') | path('b4567c')
    residual = path('m012345678m') - path('m012')
    unused = path('xy')
    # Exercises endpoints on U and on a fully unused edge, and distinct charges.
    # A residual private-edge path has degree-one endpoints in its *budget*, but
    # not in the underlying off graph, where its other cycle edges still exist.
    complete = [J,R,U,V,path('m012345678m'),unused]
    charged = [J,R,U,V,residual,unused]
    require([len(g) for g in charged] == [9,14,5,10,7,1], 'budget edge counts')
    got_endpoints = []
    for graph, budget, cost in zip(complete,charged,[3456,8056,4028,9200,2720,0]):
        all_vertices = set().union(*graph)
        leaves = {v for v in all_vertices if sum(v in e for e in graph) == 1}
        got_endpoints.append(len(leaves))
        require(all(any(v in e for e in budget) for v in leaves), 'degree-one allocation')
        require(920*len(budget)-286*len(leaves)>=cost, 'resource fixture charge')
    require(got_endpoints == [0,0,2,0,0,2], got_endpoints)
    print('[OK] 10 overlap fixtures, forest expansion, oriented wedge incidences, and 6 edge budgets')
