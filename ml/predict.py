# ml/predict.py
import os
import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="sklearn.utils.parallel")
import random
import pandas as pd
import joblib

from config import FEATURES, MODEL_PATH
from simulator.network import get_node_features, get_alive_nodes

_model = None          # lazy loaded once
_missing_warned = False
_fallback_rng = random.Random(42)  # fixed seed so fallback is reproducible


def _load_model():
    global _model, _missing_warned
    if _model is None:
        if os.path.exists(MODEL_PATH):
            _model = joblib.load(MODEL_PATH)
        else:
            _model = "MISSING"  # sentinel, so we do not retry the file check every call
            if not _missing_warned:
                print("warning: model.joblib missing, returning random reliability")
                _missing_warned = True
    return _model


def predict_reliability(node_features):
    model = _load_model()
    if model == "MISSING":
        return _fallback_rng.random()  # stub fallback, contract allows this
    df = pd.DataFrame([node_features], columns=FEATURES)  # same column order as training
    model.n_jobs = 1  # no thread pool for a single row
    return float(model.predict_proba(df)[0][1])  # probability of label 1


def score_graph(G):
    return {n: predict_reliability(get_node_features(G, n)) for n in get_alive_nodes(G)}