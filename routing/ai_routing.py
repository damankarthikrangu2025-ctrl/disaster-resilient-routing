import networkx as nx

from config import COST_EPS, HIGH_MIN_RELIABILITY, REROUTE_THRESHOLD
from simulator.network import get_alive_subgraph


def edge_cost(r_a, r_b, priority):
    if priority == "low":
        return 1.0  # low priority: every hop costs 1, so plain hop count
    avg = (r_a + r_b) / 2  # average reliability of the two ends
    base = 1 / (avg + COST_EPS)  # low reliability means high cost, EPS avoids divide by zero
    if priority == "high":
        return base ** 2  # squaring punishes weak links even more
    return base  # medium


def _shortest(H, source, dest):
    try:
        path = nx.shortest_path(H, source, dest, weight="weight")  # Dijkstra with weights
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None  # no path, never crash
    return path if path else None  # never return an empty list


def ai_route(G, source, dest, priority, scores):
    if source not in G or dest not in G:
        return None
    if not G.nodes[source]["alive"] or not G.nodes[dest]["alive"]:
        return None
    scores = scores or {}
    H = get_alive_subgraph(G)  # copy, so adding weights does not touch G
    for a, b in H.edges:
        H.edges[a, b]["weight"] = edge_cost(scores.get(a, 0.0), scores.get(b, 0.0), priority)
    if priority == "high":
        keep = [n for n in H.nodes
                if n in (source, dest) or scores.get(n, 0.0) >= HIGH_MIN_RELIABILITY]
        path = _shortest(H.subgraph(keep), source, dest)  # strict graph first
        if path:
            return path
        # fallback: a risky route is better than no route in an emergency
    return _shortest(H, source, dest)


def needs_reroute(path, scores, threshold=REROUTE_THRESHOLD):
    if not path:
        return False  # None or empty path: nothing to check
    return any(n not in scores or scores[n] < threshold for n in path)  # predictive check