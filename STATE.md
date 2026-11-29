TASKS DONE: 1,2,3,4,5
Task 1 (task1-network): done, tested (python -m tests.test_network)
Task 2 (task2-messages): done, tested (python -m tests.test_messages)
Task 3 (task3-baselines): done, tested (python -m tests.test_baselines)
Task 4 (task4-data): done, tested (python -m ml.generate_data, 128573 rows, label 1=102454 0=26119)
Task 5 (task5-model): done, tested (python -m ml.train then python -m tests.test_predict)

FILES AND SIGNATURES
config.py: all constants from contract 4.2 (stray "#hi" comment still present, delete it)
simulator/network.py: create_network(n_nodes, seed, mobility_range, battery_range) -> nx.Graph; update_links(G); step(G, rng, failure_prob); apply_failures(G, fraction, rng) -> list; get_alive_nodes(G) -> list; get_alive_subgraph(G) -> nx.Graph; get_node_features(G, n) -> dict; draw_network(G, path, scores, ax)
simulator/messages.py: generate_messages(G, n_messages, rng, priority_probs) -> list; send_message(G, path, msg) -> dict (mutates G)
routing/dijkstra.py: dijkstra_route(G, source, dest) -> list | None
routing/aodv_simple.py: aodv_route(G, source, dest, cache) -> list | None
ml/generate_data.py: generate_dataset(n_seeds, steps, n_nodes, lookahead, out_path) -> pd.DataFrame
ml/train.py: train_model(data_path=DATA_PATH, model_path=MODEL_PATH) -> dict (acc/precision/recall/f1/roc_auc), used class_weight="balanced" since minority class 20.3% < 30%, also saves feature_importance.png, confusion_matrix.png, prints LogisticRegression baseline F1/AUC
ml/predict.py: predict_reliability(node_features) -> float (lazy load model, random fallback seed 42 if missing); score_graph(G) -> dict for alive nodes

CONTRACT DEVIATIONS: None.
update_links uses numpy for distances (same formula, no signature change).
send_message calls update_links when a sender's battery hits 0.
train_model used class_weight="balanced" (allowed by brief, minority class under 30%).

KNOWN BUGS/LIMITATIONS:
draw_network blocks with plt.show() when ax is None.
Failure chance same for every node, so ML label depends mostly on battery (watch for leakage, check accuracy not >99%).
config.py has stray "#hi" comment to delete.
CONTRACT.md and README.md still not created.
ml/model.joblib must be committed; if >100MB on GitHub, lower n_estimators.

NEXT TASK: 6 and 7 (branch task6-ai-routing): routing/ai_routing.py, routing/router.py, tests/test_routing.py