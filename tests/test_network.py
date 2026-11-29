import os
import numpy as np
import matplotlib.pyplot as plt

from config import FEATURES, RESULTS_DIR
from simulator.network import (create_network, step, get_alive_nodes,
                               get_alive_subgraph, get_node_features, draw_network)

# same seed must give the same first node position
a = create_network(n_nodes=50, seed=1)
b = create_network(n_nodes=50, seed=1)
assert (a.nodes[0]["x"], a.nodes[0]["y"]) == (b.nodes[0]["x"], b.nodes[0]["y"])
print("Same seed, same first node position: OK")

# feature dict must have exactly the 7 contract keys
assert list(get_node_features(a, 0).keys()) == FEATURES
print("Feature keys: OK")

# step 20 times
G = create_network(n_nodes=50, seed=1)
rng = np.random.default_rng(1)
for _ in range(20):
    step(G, rng)

print("Alive nodes:", len(get_alive_nodes(G)))
print("Edges:", G.number_of_edges())
assert get_alive_subgraph(G).number_of_nodes() == len(get_alive_nodes(G))

# draw, save a copy, then show
os.makedirs(RESULTS_DIR, exist_ok=True)
fig, ax = plt.subplots(figsize=(7, 7))
draw_network(G, ax=ax)
fig.savefig(os.path.join(RESULTS_DIR, "network_test.png"))
plt.show()