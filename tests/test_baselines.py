import networkx as nx

from simulator.network import create_network, get_alive_nodes, update_links
from routing.dijkstra import dijkstra_route
from routing.aodv_simple import aodv_route


def is_valid(G, path):
    # all nodes alive and all consecutive links exist
    return (all(G.nodes[n]["alive"] for n in path)
            and all(G.has_edge(a, b) for a, b in zip(path[:-1], path[1:])))


def find_pair(G):
    # find a source and dest whose path has a middle node
    nodes = get_alive_nodes(G)
    for min_nodes in (4, 3):
        for s in nodes:
            for d in nodes:
                if s != d:
                    p = dijkstra_route(G, s, d)
                    if p is not None and len(p) >= min_nodes:
                        return s, d, p
    return None


# Dijkstra on a fresh network
G = create_network(n_nodes=50, seed=1)
pair = find_pair(G)
assert pair is not None, "no pair with a 3 node path, try another seed"
s, d, path = pair
print("Dijkstra path:", path)
assert path[0] == s and path[-1] == d
assert is_valid(G, path)
assert len(path) - 1 == nx.shortest_path_length(G, s, d)  # fewest hops
print("Dijkstra valid: OK")

# AODV reuses the cached path
cache = {}
p1 = aodv_route(G, s, d, cache)
p2 = aodv_route(G, s, d, cache)
print("AODV first call :", p1)
print("AODV second call:", p2)
assert p1 == p2 == path and cache[(s, d)] == path
print("AODV cache reuse: OK")

# kill a middle node of the cached path
mid = path[len(path) // 2]
G.nodes[mid]["alive"] = False
update_links(G)
p3 = aodv_route(G, s, d, cache)
print("Killed node", mid, "AODV new path:", p3)
if p3 is None:
    assert (s, d) not in cache  # stale entry removed
else:
    assert mid not in p3 and is_valid(G, p3) and cache[(s, d)] == p3
assert aodv_route(G, s, d, cache) == p3  # new path is cached too
print("AODV reroute after failure: OK")

# dead source gives None, never a crash
assert dijkstra_route(G, mid, d) is None
assert aodv_route(G, mid, d, {}) is None
print("Dead node returns None: OK")
print("All baseline checks passed")