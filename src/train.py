from pathlib import Path
import sys

import numpy as np
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from src.features import TARGET_COLUMN, feature_engineering, get_feature_columns

MODEL_ARTIFACT_PATH = ROOT_DIR / "models" / "model.pkl"
RAW_DATA_PATH = ROOT_DIR / "data" / "houses.csv"
IMAGES_DIR = ROOT_DIR / "images"


MODEL_ARTIFACT_PATH = ROOT_DIR / "models" / "model.pkl"
RAW_DATA_PATH = ROOT_DIR / "data" / "houses.csv"


def load_raw_data(path: Path) -> pd.DataFrame:
    """Load raw housing data from CSV."""
    return pd.read_csv(path)


def build_training_data(df: pd.DataFrame):
    """Apply feature engineering and separate features from the target."""
    engineered_df = feature_engineering(df)

    X = engineered_df.drop(columns=[TARGET_COLUMN])
    y = engineered_df[TARGET_COLUMN]

    feature_columns = get_feature_columns(engineered_df)
    return X, y, feature_columns


def save_model_artifact(model, feature_columns, path: Path) -> None:
    """Save trained model and feature metadata."""
    path.parent.mkdir(parents=True, exist_ok=True)
    artifact = {
        "model": model,
        "feature_columns": feature_columns
    }
    joblib.dump(artifact, path)


def evaluate(y_true, y_pred) -> None:
    """Evaluate model performance."""
    print("MAE:", mean_absolute_error(y_true, y_pred))
    print("RMSE:", np.sqrt(mean_squared_error(y_true, y_pred)))
    print("R2:", r2_score(y_true, y_pred))


def main() -> None:
    df = load_raw_data(RAW_DATA_PATH)
    X, y, feature_columns = build_training_data(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    print("\nModel evaluation")
    y_pred = model.predict(X_test)

    evaluate(y_test, y_pred)

    save_model_artifact(model, feature_columns, MODEL_ARTIFACT_PATH)

    print("\nSaved model artifact:", MODEL_ARTIFACT_PATH)
    print("Preserved feature order:", feature_columns)

    # Generate and save simple visualizations (pairplot and actual vs predicted)
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns

        IMAGES_DIR.mkdir(parents=True, exist_ok=True)

        # Pairplot of raw features and target (sample to keep size small)
        plot_cols = list(X.columns) + [TARGET_COLUMN] if TARGET_COLUMN in df.columns else list(X.columns)
        sample_df = df.sample(n=min(500, len(df)), random_state=42)
        sns.pairplot(sample_df[plot_cols])
        pairplot_path = IMAGES_DIR / "pairplot.png"
        plt.savefig(pairplot_path, bbox_inches="tight")
        plt.close()
        print("Saved pairplot:", pairplot_path)

        # Actual vs Predicted scatter
        plt.figure(figsize=(6, 6))
        plt.scatter(y_test, y_pred, alpha=0.6)
        plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--")
        plt.xlabel("Actual Price")
        plt.ylabel("Predicted Price")
        plt.title("Actual vs Predicted - Test Set")
        pred_path = IMAGES_DIR / "prediction.png"
        plt.savefig(pred_path, bbox_inches="tight")
        plt.close()
        print("Saved prediction plot:", pred_path)
    except Exception as exc:
        print("Skipping visualization generation (missing packages or error):", exc)


if __name__ == "__main__":
    main()