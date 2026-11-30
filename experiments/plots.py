import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from config import METHODS, RESULTS_DIR
from experiments.scenarios import SCENARIOS

METRICS = ["delivery_ratio", "avg_delay", "total_energy", "critical_delivery_ratio"]
TITLES = {
    "delivery_ratio": "Delivery ratio by scenario (higher is better)",
    "avg_delay": "Average delay of delivered messages by scenario (lower is better)",
    "total_energy": "Total energy spent by scenario (lower is better)",
    "critical_delivery_ratio": "Delivery ratio of high priority messages by scenario (higher is better)",
}
COLORS = {"dijkstra": "tab:blue", "aodv": "tab:orange", "ai": "tab:green"}
RANK = {name: i for i, name in enumerate(list(SCENARIOS) + list(METHODS))}  # fixed order


def make_table(df):
    # pandas mean skips nan, so a nan critical ratio does not break the average
    table = df.groupby(["scenario", "method"], as_index=False)[METRICS].mean()
    table = table.sort_values(by=["scenario", "method"],
                              key=lambda col: col.map(RANK)).reset_index(drop=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    table.to_csv(RESULTS_DIR + "/results_table.csv", index=False)
    return table


def resilience_table(df):
    names = ["normal", "moderate", "severe"]  # failure 0.05, 0.30, 0.50
    sub = df[df["scenario"].isin(names)]
    rt = sub.pivot_table(index="scenario", columns="method",
                         values="delivery_ratio", aggfunc="mean")
    rt = rt.reindex(index=[s for s in names if s in rt.index],
                    columns=[m for m in METHODS if m in rt.columns])
    rt.columns.name = None
    rt.insert(0, "fail_fraction", [SCENARIOS[s]["fail_fraction"] for s in rt.index])
    os.makedirs(RESULTS_DIR, exist_ok=True)
    rt.to_csv(RESULTS_DIR + "/resilience_table.csv")
    return rt


def _bar_chart(table, metric):
    pivot = table.pivot(index="scenario", columns="method", values=metric)
    scen = [s for s in SCENARIOS if s in pivot.index]
    methods = [m for m in METHODS if m in pivot.columns]
    if not scen or not methods:
        return
    width = 0.8 / len(methods)  # bar width, all bars of one scenario fit in 0.8
    x = np.arange(len(scen))
    fig, ax = plt.subplots(figsize=(10, 5))
    for i, m in enumerate(methods):
        offset = (i - (len(methods) - 1) / 2) * width  # centre the group on the tick
        ax.bar(x + offset, pivot.loc[scen, m].values, width, label=m, color=COLORS.get(m))
    ax.set_xticks(x)
    ax.set_xticklabels(scen)
    ax.set_xlabel("Scenario")
    ax.set_ylabel(metric.replace("_", " "))
    ax.set_title(TITLES[metric])
    if metric.endswith("ratio"):
        ax.set_ylim(0, 1.05)
    ax.legend(title="Method")
    fig.tight_layout()
    fig.savefig(f"{RESULTS_DIR}/{metric}.png", dpi=150)
    plt.close(fig)


def _resilience_chart(rt):
    if rt.empty:
        return
    fig, ax = plt.subplots(figsize=(7, 5))
    for m in [m for m in METHODS if m in rt.columns]:
        ax.plot(rt["fail_fraction"], rt[m], marker="o", label=m, color=COLORS.get(m))
    ax.set_xticks(rt["fail_fraction"].tolist())
    ax.set_xlabel("Fraction of nodes failed at the start")
    ax.set_ylabel("Delivery ratio")
    ax.set_title("Resilience: delivery ratio as failures grow")
    ax.set_ylim(0, 1.05)
    ax.grid(True, alpha=0.3)
    ax.legend(title="Method")
    fig.tight_layout()
    fig.savefig(RESULTS_DIR + "/resilience.png", dpi=150)
    plt.close(fig)


def make_all_plots(csv_path=RESULTS_DIR + "/results.csv"):
    if not os.path.exists(csv_path):
        print("No results file at", csv_path, "- run python -m experiments.run first")
        return
    df = pd.read_csv(csv_path)
    table = make_table(df)
    rt = resilience_table(df)
    for metric in METRICS:
        _bar_chart(table, metric)
    _resilience_chart(rt)
    print(table.round(3).to_string(index=False))
    print("Saved tables and PNG graphs in", RESULTS_DIR)


if __name__ == "__main__":
    make_all_plots()