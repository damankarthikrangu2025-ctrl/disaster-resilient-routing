import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

from config import (AREA, COMM_RANGE, DEFAULT_N_NODES, DEFAULT_MOBILITY_RANGE,
                    DEFAULT_BATTERY_RANGE, STEP_BATTERY_DRAIN, DEFAULT_FAILURE_PROB)


def create_network(n_nodes=DEFAULT_N_NODES, seed=0,
                   mobility_range=DEFAULT_MOBILITY_RANGE,
                   battery_range=DEFAULT_BATTERY_RANGE):
    rng = np.random.default_rng(seed)  # same seed gives the same network
    G = nx.Graph()
    for n in range(n_nodes):
        G.add_node(
            n,
            x=float(rng.uniform(0, AREA)),
            y=float(rng.uniform(0, AREA)),
            battery=float(rng.uniform(*battery_range)),
            mobility=float(rng.uniform(*mobility_range)),
            signal=float(rng.uniform(0.3, 1)),
            stability=float(rng.uniform(0.3, 1)),
            past_success=float(rng.uniform(0.5, 1)),
            num_connections=0,
            alive=True,
        )
    update_links(G)
    return G


def get_alive_nodes(G):
    return [n for n in G.nodes if G.nodes[n]["alive"]]


def get_alive_subgraph(G):
    return G.subgraph(get_alive_nodes(G)).copy()  # copy, so callers can edit it


def update_links(G):
    G.remove_edges_from(list(G.edges))  # start with no edges
    alive = get_alive_nodes(G)
    if len(alive) >= 2:
        pts = np.array([[G.nodes[n]["x"], G.nodes[n]["y"]] for n in alive])
        diff = pts[:, None, :] - pts[None, :, :]  # all pairs of x and y differences
        dist = np.sqrt((diff ** 2).sum(axis=2))   # distance formula sqrt(dx^2 + dy^2)
        ii, jj = np.where(np.triu(dist <= COMM_RANGE, k=1))  # each pair once, no self links
        for i, j in zip(ii, jj):
            G.add_edge(alive[i], alive[j], distance=float(dist[i, j]))
    for n in G.nodes:
        G.nodes[n]["num_connections"] = G.degree(n)  # dead nodes have no edges, so 0


def step(G, rng, failure_prob=DEFAULT_FAILURE_PROB):
    for n in get_alive_nodes(G):
        d = G.nodes[n]
        # random move, std = mobility, clipped to the world
        d["x"] = float(np.clip(d["x"] + rng.normal(0, d["mobility"]), 0, AREA))
        d["y"] = float(np.clip(d["y"] + rng.normal(0, d["mobility"]), 0, AREA))
        d["battery"] = max(0.0, d["battery"] - STEP_BATTERY_DRAIN)  # drain, never below 0
        if d["battery"] <= 0 or rng.random() < failure_prob:  # empty or random failure
            d["alive"] = False
    update_links(G)


def get_node_features(G, n):
    d = G.nodes[n]
    dists = [G.edges[n, m]["distance"] for m in G.neighbors(n)]
    avg_dist = float(np.mean(dists)) if dists else COMM_RANGE  # no neighbours: worst case
    return {
        "battery": d["battery"],
        "signal": d["signal"],
        "mobility": d["mobility"],
        "num_connections": d["num_connections"],
        "stability": d["stability"],
        "past_success": d["past_success"],
        "avg_neighbor_distance": avg_dist,
    }


def draw_network(G, path=None, scores=None, ax=None):
    own_figure = ax is None
    if own_figure:
        fig, ax = plt.subplots(figsize=(7, 7))  # make our own figure
    pos = {n: (G.nodes[n]["x"], G.nodes[n]["y"]) for n in G.nodes}
    alive = get_alive_nodes(G)
    dead = [n for n in G.nodes if not G.nodes[n]["alive"]]

    if G.number_of_edges() > 0:
        nx.draw_networkx_edges(G, pos, ax=ax, edge_color="lightgrey")  # all links
    if path is not None and len(path) > 1:
        path_edges = [e for e in zip(path[:-1], path[1:]) if G.has_edge(*e)]
        if path_edges:
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, ax=ax,
                                   edge_color="blue", width=3)  # route in blue
    if alive:
        if scores:
            colors = [scores.get(n, 0.0) for n in alive]  # missing score counts as 0
            nx.draw_networkx_nodes(G, pos, nodelist=alive, node_color=colors,
                                   cmap=plt.cm.RdYlGn, vmin=0, vmax=1,
                                   node_size=60, ax=ax)
        else:
            nx.draw_networkx_nodes(G, pos, nodelist=alive, node_color="green",
                                   node_size=60, ax=ax)
    if dead:
        nx.draw_networkx_nodes(G, pos, nodelist=dead, node_color="red",
                               node_size=60, ax=ax)

    ax.set_xlim(0, AREA)
    ax.set_ylim(0, AREA)
    ax.set_title(f"Alive: {len(alive)}  Dead: {len(dead)}")
    if own_figure:
        plt.show()  # only show when we made the figure

def apply_failures(G, fraction, rng):
    alive = get_alive_nodes(G)
    k = int(fraction * len(alive))  # how many nodes to kill
    killed = []
    if k > 0:
        picked = rng.choice(alive, size=k, replace=False)  # random alive nodes, no repeats
        killed = [int(n) for n in picked]
        for n in killed:
            G.nodes[n]["alive"] = False
    update_links(G)  # dead nodes lose all their edges
    return killed
