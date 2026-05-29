from typing import List


RAW_FEATURES = ["area", "bedrooms", "bathrooms", "age", "location_score"]
DERIVED_FEATURES = ["total_rooms", "price_per_sqft_est"]
TARGET_COLUMN = "price"


def feature_engineering(df):
    """Apply consistent feature engineering to raw house data.

    The function expects raw numeric columns, creates derived features,
    and returns the augmented DataFrame.
    """
    df = df.copy()

    missing_columns = [col for col in RAW_FEATURES if col not in df.columns]
    if missing_columns:
        raise ValueError(
            f"Missing required raw features for engineering: {missing_columns}"
        )

    df["total_rooms"] = df["bedrooms"] + df["bathrooms"]
    df["price_per_sqft_est"] = df["area"] / (df["age"] + 1)

    return df


def get_feature_columns(df) -> List[str]:
    """Return the full feature list after engineering, excluding the target."""
    return [col for col in df.columns if col != TARGET_COLUMN]
