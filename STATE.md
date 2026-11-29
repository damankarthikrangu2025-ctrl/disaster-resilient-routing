
PROJECT STATE (CONTRACT version 1, no changes agreed)

TASKS DONE
Task 1 (branch task1-network): code written. Mark as tested only after python -m tests.test_network runs clean on your laptop.

FILES
config.py: all constants from contract 4.2, exact names and values
requirements.txt: networkx, numpy, pandas, scikit-learn, joblib, matplotlib, streamlit
.gitignore: __pycache__/, *.pyc, .venv/, .vscode/, .DS_Store
Empty __init__.py: simulator/, tests/, routing/, ml/, experiments/, dashboard/

simulator/network.py
  create_network(n_nodes=DEFAULT_N_NODES, seed=0, mobility_range=DEFAULT_MOBILITY_RANGE, battery_range=DEFAULT_BATTERY_RANGE) -> nx.Graph
  update_links(G) -> None
  step(G, rng, failure_prob=DEFAULT_FAILURE_PROB) -> None
  get_alive_nodes(G) -> list
  get_alive_subgraph(G) -> nx.Graph (copy)
  get_node_features(G, n) -> dict (7 FEATURES keys)
  draw_network(G, path=None, scores=None, ax=None) -> None

tests/test_network.py
  Run: python -m tests.test_network
  Checks same seed gives the same first node position, feature keys, steps 20 times, prints alive and edge counts, saves experiments/results/network_test.png, then shows the plot.

CONTRACT DEVIATIONS
None. update_links uses numpy for the distance matrix (same formula, faster).

KNOWN BUGS AND LIMITATIONS
None found yet.
apply_failures is not written (Task 2).
draw_network calls plt.show() when ax is None, so it blocks until the window is closed.
STATE.md, CONTRACT.md and README.md still need to be created by you.

NEXT TASK
RUN TASK: 2 (branch task2-messages): apply_failures in simulator/network.py, simulator/messages.py, tests/test_messages.py