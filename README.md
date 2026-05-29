# House Price Prediction System

A production-ready house price prediction project built with a shared training and inference pipeline, feature engineering, and a FastAPI prediction service.

**Quick Links:** [🚀 Quick Start](QUICK_START.md) | [📖 Setup Guide](SETUP_GUIDE.md) | [🏗️ MLOps Design](docs/mlops_design_notes.md)

## Project Summary

This repository demonstrates an industry-grade ML deployment pattern that uses a `RandomForestRegressor` and consistent feature engineering across training and inference.
It is designed to avoid production issues such as feature mismatch, model input warnings, and API validation failures.

## Project Highlights

- Shared feature engineering between training and inference
- Preserved model metadata and feature order in a single artifact
- Clean separation of concerns (`src`, `api`, `data`, `models`, `docs`)
- FastAPI endpoint with Pydantic validation and deterministic input handling
- Simple, recruiter-friendly code and documentation

## Problem Statement

House price prediction requires consistent preprocessing across model training and inference.
Without a shared pipeline, production systems often fail with errors like:
- `X has n features but model expects m features`
- feature name mismatch warnings from scikit-learn
- invalid API payloads or 422 validation failures

## Objective

Create a stable ML pipeline that:
- trains a regression model on engineered features,
- saves the exact inference feature order,
- loads the same pipeline in a FastAPI service,
- returns reliable predictions for production use.

## Tech Stack

- **Backend:** Python 3, FastAPI, scikit-learn, pandas, joblib
- **Frontend:** Next.js, React, CSS Modules
- **ML Model:** RandomForestRegressor
- **Server:** Uvicorn (Python), Node.js (Frontend)

## System Architecture

```
┌─────────────────────────────────────────┐
│        Web Browser (Port 3000)          │
│  ┌─────────────────────────────────┐   │
│  │  Interactive React UI           │   │
│  │  • Form Input Validation       │   │
│  │  • Gradient Design             │   │
│  │  • Real-time Feedback         │   │
│  └──────────────┬──────────────────┘   │
└─────────────────┼──────────────────────┘
                  │ HTTP POST
                  │ /predict
                  ▼
┌─────────────────────────────────────────┐
│    FastAPI Backend (Port 8000)         │
│  ┌─────────────────────────────────┐   │
│  │  Input Validation (Pydantic)   │   │
│  │           ↓                     │   │
│  │  Feature Engineering (Shared)  │   │
│  │           ↓                     │   │
│  │  RandomForestRegressor         │   │
│  │           ↓                     │   │
│  │  Price Prediction              │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

## Dataset Description

Input data is stored in `data/houses.csv` and includes the following fields:
- `area`
- `bedrooms`
- `bathrooms`
- `age`
- `location_score`
- `price`

The dataset is used to train a regression model for house price prediction.

## ML Pipeline Overview

1. Load raw data from CSV.
2. Apply shared feature engineering in `src/features.py`.
3. Build feature matrix and target vector.
4. Train `RandomForestRegressor`.
5. Save the trained model and feature order metadata.
6. Use the same feature order in API inference.

## Feature Engineering

Feature engineering is centralized in `src/features.py`.
Derived features include:
- `total_rooms` = `bedrooms + bathrooms`
- `price_per_sqft_est` = `area / (age + 1)`

This shared transformation ensures the training and inference pipelines are identical.

## Model Training Process

The training workflow is implemented in `src/train.py`.
It performs:
- raw data ingestion,
- feature engineering,
- regression model training,
- model evaluation,
- artifact saving with metadata.

## Evaluation Metrics

Model performance is measured with:
- `MAE` (Mean Absolute Error)
- `RMSE` (Root Mean Squared Error)
- `R2` (Coefficient of Determination)

These metrics are printed at the end of the training script.

## API Documentation

### Endpoint
`POST /predict`

### Input Schema
- `area`: float, required, > 0
- `bedrooms`: int, required, >= 0
- `bathrooms`: int, required, >= 0
- `age`: int, required, >= 0
- `location_score`: float, required, >= 0

### Output Schema
- `predicted_price`: float

### Example Request
```json
{
  "area": 1800,
  "bedrooms": 3,
  "bathrooms": 2,
  "age": 12,
  "location_score": 8.0
}
```

### Example Response
```json
{
  "predicted_price": 425000.0
}
```

## How to Run

For a complete step-by-step guide to running both the backend API and interactive frontend, see [SETUP_GUIDE.md](SETUP_GUIDE.md).

### Quick Start (Backend Only)

```bash
python -m pip install -r requirements.txt
python src/train.py
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### Full System (Backend + Interactive Frontend)

**Terminal 1 — Start Backend:**
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python src/train.py
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 — Start Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Then open: **`http://localhost:3000`**

The web UI provides:
- 🎨 Modern, responsive interface
- 📱 Mobile-friendly design
- ✅ Real-time input validation
- 🎯 Instant price predictions
- 📊 Formatted currency display

### API Testing

If you prefer terminal testing:
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "area": 1800,
    "bedrooms": 3,
    "bathrooms": 2,
    "age": 12,
    "location_score": 8.0
  }'
```

Or visit: `http://127.0.0.1:8000/docs` for interactive API documentation

## Folder Structure

```text
/
├── api/
│   └── main.py                    # FastAPI inference endpoint
├── data/
│   └── houses.csv                 # Training dataset
├── docs/
│   └── mlops_design_notes.md      # MLOps architecture notes
├── frontend/
│   ├── app/
│   │   ├── page.js               # Interactive React UI component
│   │   └── globals.css           # Global styles
│   ├── styles/
│   │   └── page.module.css       # Component-scoped styles
│   ├── package.json
│   └── README.md
├── images/
│   ├── pairplot.png              # Feature correlation visualization
│   └── prediction.png            # Model prediction example
├── models/
│   └── model.pkl                 # Trained RandomForest + feature metadata
├── src/
│   ├── __init__.py
│   ├── features.py               # Shared feature engineering
│   └── train.py                  # Model training pipeline
├── README.md                     # This file
├── SETUP_GUIDE.md               # Complete setup and deployment guide
└── requirements.txt             # Python dependencies
```

## Frontend User Interface

The interactive web frontend (`frontend/app/page.js`) provides a modern, user-friendly experience:

**Features:**
- 🎨 Gradient design with smooth animations
- 📝 Real-time input validation with error messages
- 🔄 Loading state during predictions
- ✅ Success confirmation with formatted results
- 📱 Fully responsive mobile design
- 🔧 Reset button to clear form

**Live Styling:**
- Modern gradient background (purple to blue)
- Interactive form with hover effects
- Visual feedback on input focus
- Success notification with currency formatting (₹)
- Error alerts with shake animation

**User Flow:**
1. User enters house details (area, bedrooms, bathrooms, age, location)
2. Frontend validates input in real-time
3. Submit triggers API call to backend
4. Backend performs feature engineering and prediction
5. Result displayed with rupee currency format

## Project Visualizations

The `images/` folder contains:
- **pairplot.png** — Feature correlation heatmap showing relationships between variables
- **prediction.png** — Example prediction output from the model

These visualizations help understand data distribution and model performance.

## Results Summary

The trained model artifact includes both a `RandomForestRegressor` and the canonical order of engineered features.
This approach eliminates feature mismatch at inference and makes the service reliable for production.

## Interview Explanation

This project is a good example of production ML engineering because it clearly separates data transformation, model training, and inference.
During an interview, explain that:
- the core risk in ML production is inconsistent preprocessing,
- saving feature metadata with the model is essential,
- using a shared feature module avoids drift between training and serving,
- API validation prevents malformed input from reaching the model.

## Future Improvements

- add automated unit tests for feature engineering and API endpoints
- add CI/CD integration for model artifact validation
- extend the project with versioned model deployments
- introduce monitoring for inference latency and prediction distribution

## MLOps Design Notes

See `docs/mlops_design_notes.md` for more details on training/inference consistency, feature store concepts, and production pipeline design.


## 👨‍💻 Author

Amiya Krishna Chaurasiya

B.Tech CSE Student

Aspiring Data Scientist and AI/ML Engineer

GitHub: https://github.com/Amiya-Krishna

LinkedIn: https://www.linkedin.com/in/amiya-krishna

## ⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork it
🤝 Contribute