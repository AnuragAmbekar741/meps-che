"""Penalized logistic regression (L1/L2 elastic-net via saga solver)."""

import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    classification_report,
)
from src.config import MODELS_DIR, RANDOM_SEED


def train_logistic(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
    feature_names: list[str],
) -> dict:
    """Train penalized logistic regression and return metrics + coefficients."""

    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(
            solver="saga",
            l1_ratio=0.5,
            C=1.0,
            max_iter=5000,
            random_state=RANDOM_SEED,
            class_weight="balanced",
        )),
    ])

    print("\nTraining penalized logistic regression …")
    pipe.fit(X_train, y_train)

    y_pred = pipe.predict(X_test)
    y_prob = pipe.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, zero_division=0),
        "recall": recall_score(y_test, y_pred, zero_division=0),
        "f1": f1_score(y_test, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(y_test, y_prob),
        "avg_precision": average_precision_score(y_test, y_prob),
    }

    coefs = pipe.named_steps["clf"].coef_[0]
    coef_df_data = sorted(
        zip(feature_names, coefs), key=lambda x: abs(x[1]), reverse=True
    )

    print(classification_report(y_test, y_pred, target_names=["No CHE", "CHE"]))

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    model_path = MODELS_DIR / "logistic_regression.joblib"
    joblib.dump(pipe, model_path)
    print(f"  Model saved → {model_path}")

    return {
        "name": "Logistic Regression (Elastic-Net)",
        "pipeline": pipe,
        "metrics": metrics,
        "y_pred": y_pred,
        "y_prob": y_prob,
        "coefficients": coef_df_data,
    }
