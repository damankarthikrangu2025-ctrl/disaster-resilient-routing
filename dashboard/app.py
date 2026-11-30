import os
import sys
import networkx as nx

# streamlit puts dashboard/ on the path, so add the project root to make "import config" work
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib
matplotlib.use("Agg")  # draw to an image, no desktop window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from config import METHODS
from experiments.scenarios import SCENARIOS
from simulator.network import create_network, apply_failures, step, get_alive_nodes, draw_network
from simulator.messages import generate_messages, send_message
from routing.router import route, state_tick
from routing.ai_routing import needs_reroute
from ml.predict import score_graph

st.set_page_config(page_title="Disaster Resilient Routing", layout="wide")
ss = st.session_state  # keeps G, rng, state and the rest between clicks
HIGH_ONLY = (1.0, 0.0, 0.0)  # priority_probs for (high, medium, low)


def fmt(path):
    return " → ".join(str(n) for n in path) if path else "none"


def new_demo_message():
    msgs = generate_messages(ss.G, 1, ss.msg_rng, priority_probs=HIGH_ONLY)
    return msgs[0] if msgs else None  # None when fewer than 2 nodes are alive


def refresh():
    # recompute scores, demo pair and route after the network changed
    G = ss.G
    ss.scores = score_graph(G)  # also used to colour the picture
    d = ss.demo
    picked_new = False
    if d is None or not (G.nodes[d["source"]]["alive"] and G.nodes[d["dest"]]["alive"]):
        picked_new = d is not None  # the old source or dest died
        ss.demo = new_demo_message()
    d = ss.demo
    ss.current_path = (route(G, d["source"], d["dest"], d["priority"], ss.method, ss.state)
                       if d else None)
    ss.route_method = ss.method
    return picked_new


def reset_network(scenario, n_nodes, seed):
    cfg = SCENARIOS[scenario]
    G = create_network(n_nodes=n_nodes, seed=seed,
                       mobility_range=cfg["mobility_range"], battery_range=cfg["battery_range"])
    apply_failures(G, cfg["fail_fraction"], np.random.default_rng(seed + 2))
    ss.G = G
    ss.rng = np.random.default_rng(seed + 3)      # movement and random failures
    ss.msg_rng = np.random.default_rng(seed + 1)  # messages
    ss.state = {}
    ss.step_count = 0
    ss.last_path = None
    ss.note = None
    ss.demo = None
    ss.last_send = None
    refresh()


def do_step():
    old = ss.current_path
    flag = bool(old) and needs_reroute(old, ss.scores)  # predictive check before the step
    step(ss.G, ss.rng)
    state_tick(ss.state)  # ages the AI scores
    ss.step_count += 1
    ss.last_path = old
    ss.last_send = None
    picked_new = refresh()
    kind = "pair" if picked_new else ("changed" if ss.current_path != old else "same")
    ss.note = {"kind": kind, "old": old, "new": ss.current_path, "flag": flag}


def do_send():
    msg = new_demo_message()
    if msg is None:
        ss.last_send = {"error": "Not enough alive nodes to make a message"}
        return
    ss.demo = msg  # the new message becomes the route shown in the picture
    path = route(ss.G, msg["source"], msg["dest"], msg["priority"], ss.method, ss.state)
    result = send_message(ss.G.copy(), path, msg)  # send on a COPY, the demo network stays intact
    ss.current_path = path
    ss.note = None
    ss.last_send = {"msg": msg, "path": path, "result": result}


# ---------- sidebar ----------
st.title("Disaster Resilient Routing Demo")
st.write("Phones act as relay nodes after a disaster. Node colour shows the predicted reliability. "
         "Press Next step to move time forward and watch the route react.")
with st.sidebar:
    scenario = st.selectbox("Scenario", list(SCENARIOS))
    method = st.selectbox("Routing method", list(METHODS))
    n_nodes = st.slider("Number of nodes", 20, 100, 50)
    seed = int(st.number_input("Seed", min_value=0, value=0, step=1))
    reset_clicked = st.button("Reset network")
    step_clicked = st.button("Next step")
    send_clicked = st.button("Send message")
    show_ids = st.checkbox("Show node ids", value=True)  # turn off if 100 nodes look crowded

# ---------- handle clicks ----------
ss.method = method
if "G" not in ss or reset_clicked:
    reset_network(scenario, n_nodes, seed)
elif ss.route_method != method:  # method changed in the selectbox
    ss.state = {}  # every method keeps its own cache and scores
    ss.note = None
    ss.last_send = None
    refresh()
elif step_clicked:
    do_step()
elif send_clicked:
    do_send()

# ---------- main view ----------
G = ss.G
alive = get_alive_nodes(G)
left, right = st.columns([3, 2])

with left:
    fig, ax = plt.subplots(figsize=(6, 6))
    draw_network(G, path=ss.current_path, scores=ss.scores, ax=ax)
    if show_ids:  # draw node numbers on top of the picture
        pos = {n: (G.nodes[n]["x"], G.nodes[n]["y"]) for n in G.nodes}
        nx.draw_networkx_labels(G, pos, font_size=7, ax=ax)
    st.pyplot(fig)
    plt.close(fig)
with right:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Alive", len(alive))
    c2.metric("Failed", G.number_of_nodes() - len(alive))
    c3.metric("Links", G.number_of_edges())
    c4.metric("Step", ss.step_count)

    d = ss.demo
    if d is None:
        st.error("Not enough alive nodes to send a message")
    elif ss.current_path is None:
        st.error(f"No route available from {d['source']} to {d['dest']}")
    else:
        st.success(f"Route ({ss.method}, {d['priority']} priority): {fmt(ss.current_path)}")

    note = ss.note
    if note:
        if note["kind"] == "pair":
            st.info("The source or destination failed, so a new pair was picked.")
        elif note["kind"] == "changed":
            st.warning(f"Route changed. Old: {fmt(note['old'])}  New: {fmt(note['new'])}")
        else:
            st.info("Route unchanged after the step.")
        if ss.method == "ai":
            st.write(f"needs_reroute was {note['flag']} before the step.")

    ls = ss.last_send
    if ls:
        if "error" in ls:
            st.error(ls["error"])
        elif ls["path"] is None:
            st.error("No route available, message not sent.")
        elif ls["result"]["success"]:
            r = ls["result"]
            st.success(f"Message delivered: {r['hops']} hops, delay {r['delay']}, energy {r['energy']}")
        else:
            st.error(f"Message failed after {ls['result']['hops']} hops.")

    st.subheader("10 least reliable alive nodes")
    rows = [{"node": n, "battery": round(G.nodes[n]["battery"], 1),
             "reliability": round(ss.scores.get(n, 0.0), 3)} for n in alive]
    table = pd.DataFrame(rows, columns=["node", "battery", "reliability"])
    st.dataframe(table.sort_values("reliability").head(10), hide_index=True)