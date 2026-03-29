"""Load household CSV → clean → encode → temporal train/test split."""

import pandas as pd
from sklearn.model_selection import train_test_split
from src.config import (
    HH_CSV,
    DATA_REFINED,
    TARGET,
    TRAIN_YEARS,
    TEST_YEARS,
    ALL_FEATURES,
    NUMERIC_FEATURES,
    BINARY_FEATURES,
    CATEGORICAL_FEATURES,
    RANDOM_SEED,
)


def load_and_clean() -> pd.DataFrame:
    """Load household CSV and keep only rows with valid income."""
    df = pd.read_csv(HH_CSV)
    df = df[df["INCOME_VALID"] == 1].copy()
    df[TARGET] = df[TARGET].astype(int)
    return df


def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Impute NaNs: median for numerics, 'Unknown' for categoricals."""
    for col in NUMERIC_FEATURES:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())
    for col in CATEGORICAL_FEATURES:
        if df[col].isna().any():
            df[col] = df[col].fillna("Unknown")
    return df


def encode_categoricals(df: pd.DataFrame) -> pd.DataFrame:
    """One-hot encode categorical features, dropping the first level."""
    return pd.get_dummies(df, columns=CATEGORICAL_FEATURES, drop_first=True)


def temporal_split(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split into train (2017-2021) and test (2022-2023) by YEAR."""
    train = df[df["YEAR"].isin(TRAIN_YEARS)].copy()
    test = df[df["YEAR"].isin(TEST_YEARS)].copy()
    return train, test


def get_feature_columns(df: pd.DataFrame) -> list[str]:
    """Return final feature column names after one-hot encoding."""
    feature_cols = list(NUMERIC_FEATURES) + list(BINARY_FEATURES)
    ohe_cols = [c for c in df.columns if any(c.startswith(f"{cat}_") for cat in CATEGORICAL_FEATURES)]
    feature_cols += sorted(ohe_cols)
    return feature_cols


def run_preprocessing() -> dict:
    """Full preprocessing pipeline. Returns dict with train/test arrays and metadata."""
    print("Loading household data …")
    df = load_and_clean()
    print(f"  Valid-income rows: {len(df):,}")

    print("Handling missing values …")
    df = handle_missing(df)

    print("Encoding categoricals …")
    df = encode_categoricals(df)

    print("Temporal train/test split …")
    train_df, test_df = temporal_split(df)
    print(f"  Train ({TRAIN_YEARS[0]}–{TRAIN_YEARS[-1]}): {len(train_df):,}")
    print(f"  Test  ({TEST_YEARS[0]}–{TEST_YEARS[-1]}): {len(test_df):,}")

    feature_cols = get_feature_columns(train_df)
    print(f"  Features: {len(feature_cols)}")

    X_train = train_df[feature_cols].values
    y_train = train_df[TARGET].values
    X_test = test_df[feature_cols].values
    y_test = test_df[TARGET].values

    DATA_REFINED.mkdir(parents=True, exist_ok=True)
    train_df.to_csv(DATA_REFINED / "train.csv", index=False)
    test_df.to_csv(DATA_REFINED / "test.csv", index=False)
    print(f"  Saved refined CSVs → {DATA_REFINED}")

    return {
        "X_train": X_train,
        "y_train": y_train,
        "X_test": X_test,
        "y_test": y_test,
        "feature_names": feature_cols,
        "train_df": train_df,
        "test_df": test_df,
    }


if __name__ == "__main__":
    run_preprocessing()
