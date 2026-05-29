# MLOps Design Notes

## Training vs Inference Consistency

In production ML systems, the model must see the exact same features during inference as it did during training.
This project enforces that by:
- applying `feature_engineering()` in both training and API inference,
- saving the final ordered feature list with the trained model,
- reordering inference data before prediction.

## Feature Store Concept

A feature store is a central source of truth for feature definitions and computed values.
In this repository, the concept is implemented simply using:
- a shared `src/features.py` module for feature logic,
- a saved feature schema in the model artifact,
- a flexible inference pipeline that validates feature names.

## Why Pipeline Design Matters

Poor pipeline design causes:
- mismatched training and inference features,
- runtime prediction errors (`X has n features but model expects m features`),
- silent model degradation when data is transformed inconsistently.

By keeping training and inference code shared and versioned, the project avoids these risks and becomes safer to deploy.
