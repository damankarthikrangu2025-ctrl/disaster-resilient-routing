import numpy as np

from simulator.network import create_network, apply_failures, get_alive_nodes
from routing.router import route, state_tick
from routing.ai_routing import needs_reroute
from ml.predict import score_graph

G = create_network(seed=1)
apply_failures(G, 0.1, np.random.default_rng(3))
alive = get_alive_nodes(G)

# find a pair that has a path of at least 3 nodes, so there is a relay to test
src, dst = None, None
for a in alive:
    for b in alive:
        p = route(G, a, b, method="dijkstra")
        if a != b and p and len(p) >= 3:
            src, dst = a, b
            break
    if src is not None:
        break
assert src is not None, "no pair with a relay found, try another seed"

state_by_method = {m: {} for m in ("dijkstra", "aodv", "ai")}
for priority in ("high", "low"):
    for method in ("dijkstra", "aodv", "ai"):
        path = route(G, src, dst, priority, method, state_by_method[method])
        state_tick(state_by_method[method])
        print(priority, method, path)
        assert path[0] == src and path[-1] == dst

# needs_reroute: all good scores, then one weak relay
scores = score_graph(G)
path = route(G, src, dst, "medium", "dijkstra")
good = {n: 0.9 for n in path}
assert needs_reroute(path, good) is False
weak = dict(good)
weak[path[1]] = 0.1  # a relay on the path scores 0.1
assert needs_reroute(path, weak) is True
assert needs_reroute(path, {}) is True  # missing from scores
assert needs_reroute(None, scores) is False

# invalid method must raise
try:
    route(G, src, dst, "low", "bogus")
    raise AssertionError("ValueError not raised")
except ValueError:
    pass

print("ALL ROUTING TESTS PASSED")