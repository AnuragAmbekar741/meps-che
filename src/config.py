"""Single source of truth for paths, feature lists, and constants."""

from pathlib import Path

# ── Paths ────────────────────────────────────────────────────────────
ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_REFINED = ROOT / "data" / "refined"
MODELS_DIR = ROOT / "models"
FIGURES_DIR = ROOT / "reports" / "figures"

HH_CSV = DATA_RAW / "meps_pooled_household_2017_2023.csv"

# ── Train / test year split ──────────────────────────────────────────
TRAIN_YEARS = list(range(2017, 2022))  # 2017-2021
TEST_YEARS = [2022, 2023]

# ── Target ───────────────────────────────────────────────────────────
TARGET = "CATASTROPHIC"

# ── Feature columns ─────────────────────────────────────────────────
CHRONIC_CONDITIONS = [
    "HH_DIAB",
    "HH_HBPM",
    "HH_CHD",
    "HH_ANGINA",
    "HH_STROKE",
    "HH_CANCER",
    "HH_CHOL",
    "HH_ARTHRITIS",
    "HH_ASTHMA",
]

NUMERIC_FEATURES = [
    "REF_AGE",
    "REF_EDUC",
    "HH_SIZE",
    "HH_N_CONDITIONS",
]

BINARY_FEATURES = CHRONIC_CONDITIONS + ["HH_MULTIMORBID"]

CATEGORICAL_FEATURES = [
    "HH_INSURANCE",
    "INCOME_QUINTILE",
    "REF_AGEGROUP",
    "REF_SEX_LABEL",
    "REF_RACE_LABEL",
    "REGION_LABEL",
]

ALL_FEATURES = NUMERIC_FEATURES + BINARY_FEATURES + CATEGORICAL_FEATURES

# ── Reproducibility ─────────────────────────────────────────────────
RANDOM_SEED = 42
