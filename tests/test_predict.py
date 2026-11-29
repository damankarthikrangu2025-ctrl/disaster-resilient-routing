# tests/test_predict.py
from simulator.network import create_network, get_alive_nodes
from ml.predict import score_graph


def test_score_graph():
    G = create_network(n_nodes=20, seed=1)
    scores = score_graph(G)
    print(list(scores.items())[:5])  # show five scores
    assert all(0.0 <= v <= 1.0 for v in scores.values()), "score out of range"
    alive = set(get_alive_nodes(G))
    assert set(scores.keys()) == alive, "scores must cover exactly alive nodes"
    print("test_predict passed")


if __name__ == "__main__":
    test_score_graph()