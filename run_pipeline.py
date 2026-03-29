"""
MEPS Catastrophic Healthcare Spending — ML Pipeline
====================================================
Single entry point:  uv run python run_pipeline.py
"""

from src.preprocess import run_preprocessing
from src.model_logistic import train_logistic
from src.model_rf import train_random_forest
from src.compare import run_comparison


def main() -> None:
    # ── 1. Preprocess ────────────────────────────────────────────────
    data = run_preprocessing()

    # ── 2. Train models ──────────────────────────────────────────────
    logistic_result = train_logistic(
        data["X_train"],
        data["y_train"],
        data["X_test"],
        data["y_test"],
        data["feature_names"],
    )

    rf_result = train_random_forest(
        data["X_train"],
        data["y_train"],
        data["X_test"],
        data["y_test"],
        data["feature_names"],
    )

    # ── 3. Compare ───────────────────────────────────────────────────
    run_comparison(data["y_test"], logistic_result, rf_result)


if __name__ == "__main__":
    main()
