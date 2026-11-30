TASKS DONE
Tasks 1 to 5: implemented and tested.
Tasks 6 and 7: code written. Confirm tests.test_routing passes.
Task 8: code written. Confirm tests.test_metrics passes.
Task 9: results summary provided for all 6 scenarios and 3 methods. Confirm experiment and plot generation tests.
Task 10: dashboard running. Node ID labels added. Screenshots and merge still need confirmation.
Task 11: report/report.md draft generated. NOT fully complete. Fill remaining placeholders and verify literature references before marking done.

TASK 11 RESULTS
Mean results supplied for:
normal, moderate, severe, high_mobility, low_battery, high_traffic.
Methods: dijkstra, aodv, ai.
AI slightly improves delivery ratio in low_battery and high_traffic, but uses slightly more delay and energy in several scenarios.
ML metrics, dataset size, class balance, seed count and actual graph filenames still need confirmation.

FILES AND SIGNATURES
config.py: shared project constants.
simulator/network.py: create_network, update_links, step, apply_failures, get_alive_nodes, get_alive_subgraph, get_node_features, draw_network.
simulator/messages.py: generate_messages, send_message.
routing/dijkstra.py: dijkstra_route.
routing/aodv_simple.py: aodv_route.
routing/ai_routing.py: edge_cost, ai_route, needs_reroute.
routing/router.py: route, state_tick.
ml/generate_data.py: generate_dataset.
ml/train.py: train_model.
ml/predict.py: predict_reliability, score_graph.
experiments/scenarios.py: SCENARIOS.
experiments/metrics.py: compute_metrics.
experiments/run.py: run_one, run_all.
experiments/plots.py: make_table, resilience_table, make_all_plots.
dashboard/app.py: fmt, new_demo_message, refresh, reset_network, do_step, do_send.
report/report.md: Task 11 report draft.

CONTRACT DEVIATIONS
state_tick(state) is an optional addition in routing/router.py. Update CONTRACT.md with team approval.

KNOWN BUGS AND LIMITATIONS
draw_network has no node labels. Dashboard adds labels separately.
draw_network calls plt.show() when ax is None.
config.py has a stray #hi comment.
CONTRACT.md and README.md creation still needs confirmation.
AI scores refresh every 3 steps.
Routes are not repaired during message transmission.
ML label depends mostly on battery.
Unscored nodes count as reliability 0.
Original ml/model.joblib is 223.25 MB and exceeds GitHub's normal file limit. Compressed ml/model.zip is 34.54 MB. Confirm ZIP push succeeded.
Task 11 report still has placeholders and unverified citation entries.

NEXT TASK
Finish Task 11: fill missing ML metrics, dataset details, seed count, figure names and team details. Verify all literature references and save report/report.md.
Then run the report checks, commit and merge branch task11-report.
After Task 11 is complete, RUN TASK: 12 (branch task12-slides).