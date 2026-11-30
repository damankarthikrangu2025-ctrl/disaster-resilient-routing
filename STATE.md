TASKS DONE
Tasks 1 to 5: done and tested.
Tasks 6, 7: code written, mark done after `python -m tests.test_routing` passes.
Task 8: code written, mark done after `python -m tests.test_metrics` passes.
Task 9: code written, mark done after run 2, run 10 and plots all finish (predict.py speed fix not yet confirmed).
Task 10: dashboard written and running (Next step changes the picture). Node id labels added in app.py. Mark done after screenshots are saved in report/screenshots/ and merged.

FILES AND SIGNATURES
config.py: all constants from contract 4.2
simulator/network.py: create_network(n_nodes, seed, mobility_range, battery_range); update_links(G); step(G, rng, failure_prob); apply_failures(G, fraction, rng); get_alive_nodes(G); get_alive_subgraph(G); get_node_features(G, n); draw_network(G, path, scores, ax)
simulator/messages.py: generate_messages(G, n_messages, rng, priority_probs); send_message(G, path, msg)
routing/dijkstra.py: dijkstra_route(G, source, dest)
routing/aodv_simple.py: aodv_route(G, source, dest, cache)
routing/ai_routing.py: edge_cost(r_a, r_b, priority); ai_route(G, source, dest, priority, scores); needs_reroute(path, scores, threshold)
routing/router.py: route(G, source, dest, priority, method, state); state_tick(state)
ml/generate_data.py: generate_dataset(n_seeds, steps, n_nodes, lookahead, out_path)
ml/train.py: train_model(data_path, model_path)
ml/predict.py: predict_reliability(node_features); score_graph(G)
experiments/scenarios.py: SCENARIOS
experiments/metrics.py: compute_metrics(results, messages)
experiments/run.py: run_one(scenario_name, method, seed); run_all(n_seeds)
experiments/plots.py: make_table(df); resilience_table(df); make_all_plots(csv_path)
dashboard/app.py: helper functions fmt, new_demo_message, refresh, reset_network, do_step, do_send. Uses session_state keys G, rng, msg_rng, state, scores, demo, current_path, last_path, step_count, note, last_send, route_method. Seed offsets: network seed, messages seed+1, failures seed+2, movement seed+3.

CONTRACT DEVIATIONS
Only one optional addition: state_tick(state) in router.py. Add it to CONTRACT.md and tell the team. run.py and the dashboard call it once per step().

KNOWN BUGS AND LIMITATIONS
draw_network has no node labels. Dashboard adds ids with a "Show node ids" checkbox using nx.draw_networkx_labels.
draw_network calls plt.show() when ax is None, so it blocks scripts.
config.py has a stray "#hi" comment, delete it.
CONTRACT.md and README.md not created yet.
Dashboard demo message is always high priority, random source and dest, sent on a copy of G.
Seed only takes effect on Reset network.
ML label depends mostly on battery.
AI scores refresh every 3 steps, route chosen at send time with no repair mid flight.
Unscored nodes count as 0.0 reliability in ai_route.
ml/model.joblib must be committed (lower n_estimators if over 100 MB).

NEXT TASK
Finish Task 9 checks, then RUN TASK: 11 (branch task11-report): report/report.md, with [INSERT RESULT] until real results exist.