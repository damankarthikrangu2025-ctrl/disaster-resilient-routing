PROJECT STATE (CONTRACT version 1, no changes agreed)

TASKS DONE
Task 1 (task1-network): done and tested (python -m tests.test_network)
Task 2 (task2-messages): done and tested (python -m tests.test_messages)
Task 3 (task3-baselines): written. Mark tested after python -m tests.test_baselines prints "All baseline checks passed".

FILES AND SIGNATURES
config.py: all constants from contract 4.2
requirements.txt, .gitignore: done
Empty __init__.py: simulator/, tests/, routing/ (ml/, experiments/, dashboard/ come with their tasks)

simulator/network.py
  create_network(n_nodes=DEFAULT_N_NODES, seed=0, mobility_range=DEFAULT_MOBILITY_RANGE, battery_range=DEFAULT_BATTERY_RANGE) -> nx.Graph
  update_links(G) -> None
  step(G, rng, failure_prob=DEFAULT_FAILURE_PROB) -> None
  apply_failures(G, fraction, rng) -> list
  get_alive_nodes(G) -> list
  get_alive_subgraph(G) -> nx.Graph (copy)
  get_node_features(G, n) -> dict (7 FEATURES keys)
  draw_network(G, path=None, scores=None, ax=None) -> None

simulator/messages.py
  generate_messages(G, n_messages, rng, priority_probs=PRIORITY_PROBS) -> list
  send_message(G, path, msg) -> dict (mutates G)

routing/dijkstra.py
  dijkstra_route(G, source, dest) -> list | None
routing/aodv_simple.py
  aodv_route(G, source, dest, cache) -> list | None (calls dijkstra_route for discovery)

tests: test_network.py, test_messages.py, test_baselines.py (run each with python -m tests.<name>)

CONTRACT DEVIATIONS
None. update_links uses numpy for distances (same formula).
send_message calls update_links when a sender's battery hits 0 (no signature change).

KNOWN BUGS AND LIMITATIONS
draw_network calls plt.show() when ax is None, so it blocks until the window closes.
test_messages uses nx.shortest_path as a stand-in for Dijkstra (can switch to dijkstra_route now).
config.py has a stray "#hi" comment to delete.
network.py needs two blank lines before def step and def apply_failures (style only).
CONTRACT.md and README.md still need to be created.

NEXT TASK
RUN TASK: 4 (branch task4-data): ml/__init__.py, ml/generate_data.py