from config import PRIORITIES, PRIORITY_PROBS, ENERGY_PER_HOP, HOP_DELAY
from simulator.network import get_alive_nodes, update_links


def generate_messages(G, n_messages, rng, priority_probs=PRIORITY_PROBS):
    alive = get_alive_nodes(G)
    if len(alive) < 2:
        return []  # cannot make a message with fewer than 2 alive nodes
    messages = []
    for i in range(n_messages):
        src, dst = rng.choice(alive, size=2, replace=False)  # two different alive nodes
        priority = str(rng.choice(PRIORITIES, p=priority_probs))
        messages.append({"id": i, "source": int(src), "dest": int(dst),
                         "priority": priority, "time": i})
    return messages


def send_message(G, path, msg):
    # NOTE: this function MUTATES G (battery, alive, past_success). Pass a copy when comparing methods.
    if path is None or len(path) < 2:
        return {"success": False, "delay": 0.0, "energy": 0.0, "hops": 0}

    hops = 0
    energy = 0.0
    success = True
    node_died = False
    for a, b in zip(path[:-1], path[1:]):
        # a hop fails if either node is dead or the link is missing
        if not (G.nodes[a]["alive"] and G.nodes[b]["alive"] and G.has_edge(a, b)):
            success = False
            break
        d = G.nodes[a]
        d["battery"] = max(0.0, d["battery"] - ENERGY_PER_HOP)  # sender pays energy
        if d["battery"] <= 0:
            d["alive"] = False  # battery empty, but this hop still counts as sent
            node_died = True
        hops += 1
        energy += ENERGY_PER_HOP

    target = 1.0 if success else 0.0
    for n in path:  # move past_success 10% toward the outcome
        G.nodes[n]["past_success"] += 0.1 * (target - G.nodes[n]["past_success"])

    if node_died:
        update_links(G)  # keep edges in sync with dead nodes

    if success:
        return {"success": True, "delay": hops * HOP_DELAY, "energy": energy, "hops": hops}
    return {"success": False, "delay": 0.0, "energy": energy, "hops": hops}
