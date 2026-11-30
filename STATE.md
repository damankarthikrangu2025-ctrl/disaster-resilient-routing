PROJECT STATE (CONTRACT version 1, one optional addition below)

TASKS DONE
Tasks 1 to 5: done and tested
Tasks 6 and 7: code written. router.py was used by run.py and works up to scoring. Mark done after python -m tests.test_routing passes.
Task 8: code written. Mark done after python -m tests.test_metrics prints "All metric checks passed".
Task 9: code written. python -m experiments.run 10 was too slow (AI runs), stopped with Ctrl+C. Speed fix for ml/predict.py given, not yet confirmed. Mark done after run 2, run 10 and plots all finish.

FILES AND SIGNATURES
config.py: all constants from contract 4.2
simulator/network.py: create_network(n_nodes, seed, mobility_range, battery_range) -> nx.Graph; update_links(G); step(G, rng, failure_prob); apply_failures(G, fraction, rng) -> list; get_alive_nodes(G) -> list; get_alive_subgraph(G) -> nx.Graph; get_node_features(G, n) -> dict; draw_network(G, path, scores, ax)
simulator/messages.py: generate_messages(G, n_messages, rng, priority_probs) -> list; send_message(G, path, msg) -> dict (mutates G)
routing/dijkstra.py: dijkstra_route(G, source, dest) -> list | None
routing/aodv_simple.py: aodv_route(G, source, dest, cache) -> list | None
routing/ai_routing.py: edge_cost(r_a, r_b, priority) -> float; ai_route(G, source, dest, priority, scores) -> list | None; needs_reroute(path, scores, threshold) -> bool
routing/router.py: route(G, source, dest, priority, method, state) -> list | None; state_tick(state) (optional addition)
ml/generate_data.py: generate_dataset(n_seeds, steps, n_nodes, lookahead, out_path) -> pd.DataFrame (training seeds 1000 + i)
ml/train.py: train_model(data_path, model_path) -> dict (class_weight balanced)
ml/predict.py: predict_reliability(node_features) -> float; score_graph(G) -> dict
experiments/scenarios.py: SCENARIOS dict (normal, moderate, severe, high_mobility, low_battery, high_traffic)
experiments/metrics.py: compute_metrics(results, messages) -> dict
experiments/run.py: run_one(scenario_name, method, seed) -> dict; run_all(n_seeds=10) -> DataFrame; run with python -m experiments.run 2
experiments/plots.py: make_table(df), resilience_table(df), make_all_plots(csv_path); run with python -m experiments.plots
report/analysis_template.md: 12 point analysis with [INSERT RESULT] blanks
tests: test_network, test_messages, test_baselines, test_routing, test_metrics (python -m tests.<name>)

CONTRACT DEVIATIONS
None, except one optional addition: state_tick(state) in router.py. Add it to CONTRACT.md and tell the team. run.py and the dashboard must call it once per step().

KNOWN BUGS AND LIMITATIONS
predict_reliability was slow (thread pool per node). Fix: model.n_jobs = 1 before predict_proba, and a warnings filter for the sklearn UserWarning. If still slow, batch score all nodes in one call.
draw_network calls plt.show() when ax is None, so it blocks scripts.
config.py has a stray "#hi" comment, delete it.
CONTRACT.md and README.md not created yet.
ML label depends mostly on battery (same failure chance for all nodes).
AI scores refresh every 3 steps. The route is chosen at send time, with no repair mid flight.
Unscored nodes count as 0.0 reliability in ai_route.
ml/model.joblib must be committed. Lower n_estimators if the file is over 100 MB.

NEXT TASK
RUN TASK: 10 (branch task10-dashboard): dashboard/__init__.py, dashboard/app.py