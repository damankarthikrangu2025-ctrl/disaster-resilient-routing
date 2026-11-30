import os
import sys
import time

import numpy as np
import pandas as pd

from config import METHODS, MESSAGES_PER_STEP, RESULTS_DIR
from simulator.network import create_network, apply_failures, step
from simulator.messages import generate_messages, send_message
from routing.router import route, state_tick
from experiments.scenarios import SCENARIOS
from experiments.metrics import compute_metrics


def run_one(scenario_name, method, seed):
    if scenario_name not in SCENARIOS:
        raise ValueError(f"unknown scenario {scenario_name!r}")
    if method not in METHODS:
        raise ValueError(f"method must be one of {METHODS}, got {method!r}")
    cfg = SCENARIOS[scenario_name]

    # FAIRNESS: every method gets the same seed, so it sees the same network,
    # the same failed nodes and the same messages. Only the routing method differs.
    G = create_network(n_nodes=cfg["n_nodes"], seed=seed,
                       mobility_range=cfg["mobility_range"],
                       battery_range=cfg["battery_range"])
    apply_failures(G, cfg["fail_fraction"], np.random.default_rng(seed + 2))
    messages = generate_messages(G, cfg["n_messages"], np.random.default_rng(seed + 1))
    step_rng = np.random.default_rng(seed + 3)  # movement and random failures
    state = {}  # AODV cache and AI scores live here, one state per run
    results = []

    for i, m in enumerate(messages):
        path = route(G, m["source"], m["dest"], m["priority"], method, state)
        results.append(send_message(G, path, m))  # mutates this run's own G
        if (i + 1) % MESSAGES_PER_STEP == 0:  # the world moves every 2 messages
            step(G, step_rng)
            state_tick(state)  # ages the AI scores by one step

    return {"scenario": scenario_name, "method": method, "seed": seed,
            **compute_metrics(results, messages)}


def run_all(n_seeds=10):
    rows = []
    start = time.time()
    for scenario in SCENARIOS:
        for method in METHODS:
            for seed in range(n_seeds):  # seeds 0 to n_seeds-1, training used 1000 and up
                rows.append(run_one(scenario, method, seed))
            print(f"{scenario:14s} {method:9s} done, {time.time() - start:.0f} s")
    df = pd.DataFrame(rows)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    path = RESULTS_DIR + "/results.csv"
    df.to_csv(path, index=False)
    print("Saved", path, "rows:", len(df))
    return df


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10  # python -m experiments.run 2
    run_all(n_seeds=n)