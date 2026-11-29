import os
import time

import numpy as np
import pandas as pd

from config import (DEFAULT_N_NODES, LOOKAHEAD_N, DATA_PATH, FEATURES,
                    RELIABLE_MIN_BATTERY)
from simulator.network import (create_network, step, get_alive_nodes,
                               get_node_features)

BATTERY_PRESETS = [(10, 40), (20, 100), (50, 100)]  # low, medium, high battery
MOBILITY_PRESETS = [(0, 5), (0, 10), (8, 20)]       # low, medium, high mobility
SEED_OFFSET = 1000  # training seeds start here, experiments use 0 to 9


def generate_dataset(n_seeds=100, steps=30, n_nodes=DEFAULT_N_NODES,
                     lookahead=LOOKAHEAD_N, out_path=DATA_PATH):
    rows = []
    start = time.time()
    for i in range(n_seeds):
        seed = SEED_OFFSET + i
        preset_rng = np.random.default_rng([seed, 1])  # own stream for presets
        battery_range = BATTERY_PRESETS[int(preset_rng.integers(len(BATTERY_PRESETS)))]
        mobility_range = MOBILITY_PRESETS[int(preset_rng.integers(len(MOBILITY_PRESETS)))]
        G = create_network(n_nodes=n_nodes, seed=seed,
                           mobility_range=mobility_range, battery_range=battery_range)
        rng = np.random.default_rng([seed, 2])  # own stream for the real network steps

        for t in range(steps):
            alive = get_alive_nodes(G)
            feats = {n: get_node_features(G, n) for n in alive}  # a. record features now
            G2 = G.copy()  # b. future copy, the real G is untouched
            rng2 = np.random.default_rng(seed * 1000 + t)
            for _ in range(lookahead):
                step(G2, rng2)
            for n in alive:  # c. label from the future copy
                ok = G2.nodes[n]["alive"] and G2.nodes[n]["battery"] > RELIABLE_MIN_BATTERY
                row = dict(feats[n])
                row["label"] = int(ok)
                rows.append(row)  # d. features plus label
            step(G, rng)  # e. move the real network forward one step

        if (i + 1) % 10 == 0:
            print(f"seed {i + 1} of {n_seeds} done, {time.time() - start:.0f} s, rows so far {len(rows)}")

    df = pd.DataFrame(rows, columns=FEATURES + ["label"])
    print("rows:", len(df), "columns:", df.shape[1])
    if len(df) > 0:
        p1 = float((df["label"] == 1).mean())
        p0 = 1.0 - p1
        print(f"label 0: {int((df['label'] == 0).sum())} ({100 * p0:.1f}%)")
        print(f"label 1: {int((df['label'] == 1).sum())} ({100 * p1:.1f}%)")
        if min(p0, p1) < 0.20:
            if p0 < p1:  # unreliable nodes are rare
                print("NOTE: too few unreliable nodes (label 0). Raise STEP_BATTERY_DRAIN "
                      "or DEFAULT_FAILURE_PROB in config.py. This changes the contract, tell the team.")
            else:  # reliable nodes are rare
                print("NOTE: too few reliable nodes (label 1). Lower STEP_BATTERY_DRAIN "
                      "or DEFAULT_FAILURE_PROB in config.py. This changes the contract, tell the team.")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)  # make folder if missing
    df.to_csv(out_path, index=False)
    print("Saved", out_path)
    return df


if __name__ == "__main__":
    generate_dataset()