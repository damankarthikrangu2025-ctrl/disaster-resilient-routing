"""Simplified AODV baseline (reactive routing with a route cache).

What is simplified, for the report:
- No RREQ and RREP packets. Route discovery is instant and costs nothing.
- No sequence numbers.
- No route timers or route expiry.
- A cached route is only checked when it is used. It breaks if a node on it
  is dead or a link on it is missing.
- Discovery picks the shortest path by hop count, same as the Dijkstra baseline.
"""
from routing.dijkstra import dijkstra_route


def _path_is_valid(G, path):
    # every node must exist and be alive, every consecutive link must exist
    if not path:
        return False
    for n in path:
        if n not in G or not G.nodes[n]["alive"]:
            return False
    for a, b in zip(path[:-1], path[1:]):
        if not G.has_edge(a, b):
            return False
    return True


def aodv_route(G, source, dest, cache):
    key = (source, dest)
    cached = cache.get(key)
    if cached is not None and _path_is_valid(G, cached):
        return list(cached)  # old route still works, reuse it
    path = dijkstra_route(G, source, dest)  # route broke or never existed, discover again
    if path is None:
        cache.pop(key, None)  # remove the stale entry
        return None
    cache[key] = path  # remember the new route
    return list(path)