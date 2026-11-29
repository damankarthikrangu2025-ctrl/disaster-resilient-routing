STATE (paste into STATE.md and section 9 of the new chat)

TASKS DONE: 1,2,3,4,5 (tested). 6+7 (code written, test not yet confirmed: run python -m tests.test_routing and only then mark done)

FILES AND SIGNATURES
config.py: all constants from contract 4.2
simulator/network.py: create_network(n_nodes, seed, mobility_range, battery_range) -> nx.Graph; update_links(G); step(G, rng, failure_prob); apply_failures(G, fraction, rng) -> list; get_alive_nodes(G) -> list; get_alive_subgraph(G) -> nx.Graph; get_node_features(G, n) -> dict; draw_network(G, path, scores, ax)
simulator/messages.py: generate_messages(G, n_messages, rng, priority_probs) -> list; send_message(G, path, msg) -> dict (mutates G)
routing/dijkstra.py: dijkstra_route(G, source, dest) -> list | None
routing/aodv_simple.py: aodv_route(G, source, dest, cache) -> list | None
ml/generate_data.py: generate_dataset(n_seeds, steps, n_nodes, lookahead, out_path) -> pd.DataFrame
ml/train.py: train_model(data_path, model_path) -> dict (class_weight balanced)
ml/predict.py: predict_reliability(node_features) -> float; score_graph(G) -> dict
routing/ai_routing.py: edge_cost(r_a, r_b, priority) -> float; ai_route(G, source, dest, priority, scores) -> list | None; needs_reroute(path, scores, threshold) -> bool
routing/router.py: route(G, source, dest, priority, method, state) -> list | None; state_tick(state) (ADDITION, optional)

CONTRACT DEVIATIONS: none. One optional addition: state_tick(state) in router.py. Add to CONTRACT.md. run.py and dashboard should call it once per step() for each method's state.

KNOWN BUGS AND LIMITATIONS
- draw_network calls plt.show() when ax is None (blocks scripts).
- config.py has a stray "#hi" comment, delete it.
- CONTRACT.md and README.md not created yet.
- ML label depends mostly on battery (same failure chance for all nodes), so watch for leakage.
- AI scores refresh every 3 steps, and the route is chosen at send time, with no mid-flight repair.
- ml/model.joblib must be committed, lower n_estimators if over 100MB.
- Unscored nodes count as 0.0 reliability in ai_route.

NEXT TASK: 8 (branch task8-metrics): experiments/__init__.py, experiments/scenarios.py, experiments/metrics.py