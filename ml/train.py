# ml/train.py
import os
import pandas as pd
import matplotlib.pyplot as plt
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                              f1_score, roc_auc_score, classification_report,
                              ConfusionMatrixDisplay)

from config import FEATURES, DATA_PATH, MODEL_PATH, RESULTS_DIR


def train_model(data_path=DATA_PATH, model_path=MODEL_PATH):
    df = pd.read_csv(data_path)
    X = df[FEATURES]  # fixed column order, same order predict.py must use
    y = df["label"]

    minority_frac = y.value_counts(normalize=True).min()  # smaller class share
    use_weight = minority_frac < 0.3  # only weight if worse than 30/70
    weight = "balanced" if use_weight else None

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    clf = RandomForestClassifier(n_estimators=100, random_state=42,
                                  n_jobs=-1, class_weight=weight)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    y_proba = clf.predict_proba(X_test)[:, 1]  # probability of label 1

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1": f1_score(y_test, y_pred),
        "roc_auc": roc_auc_score(y_test, y_proba),
    }
    print(classification_report(y_test, y_pred))
    print(metrics)
    if use_weight:
        print("note: minority class under 30 percent, used class_weight='balanced'")

    os.makedirs(RESULTS_DIR, exist_ok=True)
    joblib.dump(clf, model_path)  # save trained model

    # feature importance, sorted, horizontal bars
    importances = pd.Series(clf.feature_importances_, index=FEATURES).sort_values()
    plt.figure(figsize=(6, 4))
    importances.plot(kind="barh")
    plt.title("Feature importance")
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "feature_importance.png"))
    plt.close()

    # confusion matrix image
    ConfusionMatrixDisplay.from_predictions(y_test, y_pred)
    plt.title("Confusion matrix")
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "confusion_matrix.png"))
    plt.close()

    # simple baseline so the report can justify choosing Random Forest
    lr = LogisticRegression(max_iter=1000, class_weight=weight)
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    lr_proba = lr.predict_proba(X_test)[:, 1]
    print(f"Logistic regression baseline: F1={f1_score(y_test, lr_pred):.3f} "
          f"AUC={roc_auc_score(y_test, lr_proba):.3f}")

    try:
        from xgboost import XGBClassifier  # optional, only if installed
        xgb = XGBClassifier(n_estimators=100, random_state=42, eval_metric="logloss")
        xgb.fit(X_train, y_train)
        xgb_pred = xgb.predict(X_test)
        xgb_proba = xgb.predict_proba(X_test)[:, 1]
        print(f"XGBoost (optional): F1={f1_score(y_test, xgb_pred):.3f} "
              f"AUC={roc_auc_score(y_test, xgb_proba):.3f}")
    except ImportError:
        pass  # xgboost not installed, skip silently as instructed

    return metrics


if __name__ == "__main__":
    train_model()