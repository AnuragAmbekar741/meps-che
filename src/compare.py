"""Side-by-side model evaluation: metrics table + comparison plots."""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import roc_curve, precision_recall_curve
from src.config import FIGURES_DIR

sns.set_theme(style="whitegrid", font_scale=1.1)


def print_metrics_table(results: list[dict]) -> None:
    """Print a side-by-side metrics comparison table."""
    metric_names = ["accuracy", "precision", "recall", "f1", "roc_auc", "avg_precision"]
    header = f"{'Metric':<20}" + "".join(f"{r['name']:<35}" for r in results)
    print("\n" + "=" * len(header))
    print(header)
    print("=" * len(header))
    for m in metric_names:
        row = f"{m:<20}" + "".join(f"{r['metrics'][m]:<35.4f}" for r in results)
        print(row)
    print("=" * len(header))


def plot_roc_curves(y_test: np.ndarray, results: list[dict]) -> None:
    """Plot overlaid ROC curves for all models."""
    fig, ax = plt.subplots(figsize=(7, 6))
    for r in results:
        fpr, tpr, _ = roc_curve(y_test, r["y_prob"])
        ax.plot(fpr, tpr, lw=2, label=f"{r['name']} (AUC={r['metrics']['roc_auc']:.3f})")
    ax.plot([0, 1], [0, 1], "k--", lw=1, alpha=0.5)
    ax.set(xlabel="False Positive Rate", ylabel="True Positive Rate", title="ROC Curves")
    ax.legend(loc="lower right")
    fig.tight_layout()
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES_DIR / "roc_curves.png", dpi=150)
    plt.close(fig)
    print(f"  Saved → {FIGURES_DIR / 'roc_curves.png'}")


def plot_pr_curves(y_test: np.ndarray, results: list[dict]) -> None:
    """Plot overlaid precision-recall curves for all models."""
    fig, ax = plt.subplots(figsize=(7, 6))
    for r in results:
        prec, rec, _ = precision_recall_curve(y_test, r["y_prob"])
        ax.plot(rec, prec, lw=2, label=f"{r['name']} (AP={r['metrics']['avg_precision']:.3f})")
    baseline = y_test.mean()
    ax.axhline(baseline, color="k", ls="--", lw=1, alpha=0.5, label=f"Baseline ({baseline:.3f})")
    ax.set(xlabel="Recall", ylabel="Precision", title="Precision-Recall Curves")
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "pr_curves.png", dpi=150)
    plt.close(fig)
    print(f"  Saved → {FIGURES_DIR / 'pr_curves.png'}")


def plot_feature_importance(importances: list[tuple], top_n: int = 20) -> None:
    """Horizontal bar chart of top random-forest feature importances."""
    names, vals = zip(*importances[:top_n])
    fig, ax = plt.subplots(figsize=(8, 7))
    y_pos = range(len(names))
    ax.barh(y_pos, vals, color=sns.color_palette("viridis", len(names)))
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names)
    ax.invert_yaxis()
    ax.set(xlabel="Feature Importance", title=f"Top {top_n} Features — Random Forest")
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "feature_importance_rf.png", dpi=150)
    plt.close(fig)
    print(f"  Saved → {FIGURES_DIR / 'feature_importance_rf.png'}")


def plot_coefficient_importance(coefficients: list[tuple], top_n: int = 20) -> None:
    """Horizontal bar chart of top logistic regression coefficients (absolute value)."""
    top = coefficients[:top_n]
    names, vals = zip(*top)
    colors = ["#e74c3c" if v > 0 else "#3498db" for v in vals]
    fig, ax = plt.subplots(figsize=(8, 7))
    y_pos = range(len(names))
    ax.barh(y_pos, vals, color=colors)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names)
    ax.invert_yaxis()
    ax.axvline(0, color="k", lw=0.8)
    ax.set(xlabel="Coefficient (standardized)", title=f"Top {top_n} Coefficients — Logistic Regression")
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "coefficients_logistic.png", dpi=150)
    plt.close(fig)
    print(f"  Saved → {FIGURES_DIR / 'coefficients_logistic.png'}")


def run_comparison(y_test: np.ndarray, logistic_result: dict, rf_result: dict) -> None:
    """Full comparison: metrics table + all plots."""
    results = [logistic_result, rf_result]

    print_metrics_table(results)

    print("\nGenerating plots …")
    plot_roc_curves(y_test, results)
    plot_pr_curves(y_test, results)
    plot_feature_importance(rf_result["importances"])
    plot_coefficient_importance(logistic_result["coefficients"])
    print("\nDone — all figures saved to reports/figures/")
