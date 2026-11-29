import networkx as nx

from simulator.network import get_alive_subgraph


def dijkstra_route(G, source, dest):
    # dead or missing source or dest means no route
    if source not in G or dest not in G:
        return None
    if not G.nodes[source]["alive"] or not G.nodes[dest]["alive"]:
        return None
    H = get_alive_subgraph(G)  # dead nodes cannot relay
    try:
        path = nx.shortest_path(H, source, dest)  # no weight, so it counts hops
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None  # no path, never crash
    return path if path else None  # never return an empty list