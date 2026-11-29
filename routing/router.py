from config import METHODS, SCORE_REFRESH_EVERY
from routing.dijkstra import dijkstra_route
from routing.aodv_simple import aodv_route
from routing.ai_routing import ai_route
from ml.predict import score_graph


def state_tick(state):
    # ADDITION (optional for callers): call once per simulation step to age the scores
    state["scores_age"] = state.get("scores_age", 0) + 1


def route(G, source, dest, priority="medium", method="dijkstra", state=None):
    if method not in METHODS:
        raise ValueError(f"method must be one of {METHODS}, got {method!r}")
    if state is None:
        state = {}  # fresh state when caller gives none
    if source not in G or dest not in G:
        return None
    if not G.nodes[source]["alive"] or not G.nodes[dest]["alive"]:
        return None
    if method == "dijkstra":
        return dijkstra_route(G, source, dest)
    if method == "aodv":
        return aodv_route(G, source, dest, state.setdefault("aodv_cache", {}))
    # method == "ai": rescore when no scores yet or scores are old
    if state.get("scores") is None or state.get("scores_age", 0) >= SCORE_REFRESH_EVERY:
        state["scores"] = score_graph(G)
        state["scores_age"] = 0
    return ai_route(G, source, dest, priority, state["scores"])