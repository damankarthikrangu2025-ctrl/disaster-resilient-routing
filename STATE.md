STATE (CONTRACT version 1, no changes agreed)

**TASKS DONE**
- Task 1 (task1-network): written. Mark tested after `python -m tests.test_network` runs clean.
- Task 2 (task2-messages): written. Mark tested after `python -m tests.test_messages` passes.

**FILES AND SIGNATURES**
- config.py: all constants from contract 4.2
- requirements.txt, .gitignore: done
- Empty `__init__.py`: simulator/, tests/ (create routing/, ml/, experiments/, dashboard/ with their tasks, as Git does not track empty folders)
- simulator/network.py:
  - create_network(n_nodes=DEFAULT_N_NODES, seed=0, mobility_range=DEFAULT_MOBILITY_RANGE, battery_range=DEFAULT_BATTERY_RANGE) -> nx.Graph
  - update_links(G) -> None
  - step(G, rng, failure_prob=DEFAULT_FAILURE_PROB) -> None
  - apply_failures(G, fraction, rng) -> list
  - get_alive_nodes(G) -> list
  - get_alive_subgraph(G) -> nx.Graph (copy)
  - get_node_features(G, n) -> dict (7 FEATURES keys)
  - draw_network(G, path=None, scores=None, ax=None) -> None
- simulator/messages.py:
  - generate_messages(G, n_messages, rng, priority_probs=PRIORITY_PROBS) -> list
  - send_message(G, path, msg) -> dict (mutates G)
- tests/test_network.py: `python -m tests.test_network`
- tests/test_messages.py: `python -m tests.test_messages`

**CONTRACT DEVIATIONS**
- None. update_links uses numpy for distances (same formula).
- send_message calls update_links when a sender's battery hits 0 (keeps edges in sync, no signature change).

**KNOWN BUGS AND LIMITATIONS**
- draw_network calls plt.show() when ax is None, so it blocks until the window closes.
- test_messages uses nx.shortest_path as a stand-in until Task 3.
- STATE.md, CONTRACT.md, README.md still need to be created.

**NEXT TASK**
RUN TASK: 3 (branch task3-baselines): routing/__init__.py, routing/dijkstra.py, routing/aodv_simple.py, tests/test_baselines.py