import networkx as nx
import numpy as np

from simulator.network import (create_network, apply_failures, get_alive_subgraph)
from simulator.messages import generate_messages, send_message


def find_path(G, src, dst):
    H = get_alive_subgraph(G)  # stand-in for Dijkstra (real one is Task 3)
    try:
        return nx.shortest_path(H, src, dst)
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None


G = create_network(seed=1)
killed = apply_failures(G, 0.3, np.random.default_rng(1))
print("Killed:", len(killed), "of 50")
assert len(killed) == 15

msgs = generate_messages(G, 20, np.random.default_rng(2))
assert len(msgs) == 20 and all(m["source"] != m["dest"] for m in msgs)

G2 = G.copy()  # send on a copy, sending changes the network
ok = 0
for m in msgs:
    r = send_message(G2, find_path(G, m["source"], m["dest"]), m)
    ok += r["success"]
print(f"Successful: {ok} of 20")

# path through a dead node must fail
a, b = next(iter(get_alive_subgraph(G).edges))
dead = killed[0]
r = send_message(G.copy(), [a, b, dead], msgs[0])
print("Dead node path:", r)
assert r["success"] is False and r["hops"] == 1 and r["energy"] == 0.5

# path None gives the zero result
r = send_message(G.copy(), None, msgs[0])
print("None path:", r)
assert r == {"success": False, "delay": 0.0, "energy": 0.0, "hops": 0}
print("All checks passed")