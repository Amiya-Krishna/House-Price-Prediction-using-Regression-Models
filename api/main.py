from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import os

from src.features import feature_engineering

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_ARTIFACT_PATH = ROOT_DIR / "models" / "model.pkl"

app = FastAPI(
    title="House Price Prediction API",
    description="Predict house prices with a production-safe feature-engineered Random Forest model.",
    version="1.0.0",
)

# Allow local frontend to call the API during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class HouseInput(BaseModel):
    area: float = Field(..., gt=0, description="Living area in square feet")
    bedrooms: int = Field(..., ge=0, description="Number of bedrooms")
    bathrooms: int = Field(..., ge=0, description="Number of bathrooms")
    age: int = Field(..., ge=0, description="House age in years")
    location_score: float = Field(..., ge=0, description="Location quality score")


# Lazy-loaded model and metadata
_MODEL = None
_FEATURE_COLUMNS = None


def load_model_artifact(path: Path):
    """Load the saved model and feature order metadata from disk.

    This is intentionally not called at import-time to avoid blocking the
    FastAPI startup if the artifact is missing or slow to load.
    """
    if not path.exists():
        raise FileNotFoundError(f"Model artifact not found at {path}")
    artifact = joblib.load(path)
    return artifact["model"], artifact["feature_columns"]


def get_model():
    """Return the loaded model and feature columns, loading from disk on first use."""
    global _MODEL, _FEATURE_COLUMNS
    if _MODEL is None or _FEATURE_COLUMNS is None:
        try:
            _MODEL, _FEATURE_COLUMNS = load_model_artifact(MODEL_ARTIFACT_PATH)
        except Exception as exc:
            # Do not crash the server; provide a helpful message to the client
            raise HTTPException(
                status_code=503,
                detail={"error": "Model artifact unavailable", "message": str(exc)},
            )
    return _MODEL, _FEATURE_COLUMNS


@app.get("/", summary="Health check")
def root():
    return {
        "service": "House Price Prediction API",
        "status": "ready",
        "predict_endpoint": "/predict",
    }


@app.post("/predict", summary="Predict house price")
def predict(data: HouseInput):
    model, feature_columns = get_model()

    raw_df = pd.DataFrame([data.dict()])
    engineered_df = feature_engineering(raw_df)

    missing_cols = [c for c in feature_columns if c not in engineered_df.columns]
    extra_cols = [c for c in engineered_df.columns if c not in feature_columns]
    if missing_cols or extra_cols:
        raise HTTPException(
            status_code=400,
            detail={
                "error": "Feature mismatch after engineering",
                "missing_columns": missing_cols,
                "extra_columns": extra_cols,
                "expected_columns": feature_columns,
                "engineered_columns": engineered_df.columns.tolist(),
            },
        )

    X = engineered_df.loc[:, feature_columns]
    try:
        prediction = model.predict(X)
    except Exception as exc:
        raise HTTPException(status_code=500, detail={"error": "Model prediction failed", "message": str(exc)})

    return {"predicted_price": float(prediction[0])}

