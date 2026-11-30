PROJECT STATE (CONTRACT version 1, one optional addition below)

TASKS DONE
Tasks 1 to 5: done and tested
Tasks 6 and 7: code written, not confirmed. Run python -m tests.test_routing and mark done only if it passes.
Task 8: code written. Test hit a ModuleNotFoundError for experiments.scenarios (file was in the wrong place). Mark done after python -m tests.test_metrics prints "All metric checks passed".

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
routing/router.py: route(G, source, dest, priority, method, state) -> list | None; state_tick(state) (optional addition)
experiments/scenarios.py: SCENARIOS dict (normal, moderate, severe, high_mobility, low_battery, high_traffic)
experiments/metrics.py: compute_metrics(results, messages) -> dict (ValueError if lengths differ, nan critical ratio if no high priority message)
tests: test_network, test_messages, test_baselines, test_routing, test_metrics (run with python -m tests.<name>)

CONTRACT DEVIATIONS
None, except one optional addition: state_tick(state) in router.py. Add it to CONTRACT.md and tell the team. run.py and the dashboard must call it once per step() for each method's state.

KNOWN BUGS AND LIMITATIONS
draw_network calls plt.show() when ax is None, so it blocks scripts.
config.py has a stray "#hi" comment, delete it.
CONTRACT.md and README.md not created yet.
ML label depends mostly on battery (same failure chance for all nodes), so watch for leakage.
AI scores refresh every 3 steps. The route is chosen at send time, with no repair mid flight.
Unscored nodes count as 0.0 reliability in ai_route.
ml/model.joblib must be committed. Lower n_estimators if the file is over 100 MB.

NEXT TASK
RUN TASK: 9 (branch task9-experiments): experiments/run.py, experiments/plots.py