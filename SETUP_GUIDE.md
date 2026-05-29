# Complete Setup Guide: Backend + Frontend

This guide walks you through setting up and running the entire House Price Prediction system, including the ML backend and interactive web frontend.

## Table of Contents

1. [System Architecture](#system-architecture)
2. [Prerequisites](#prerequisites)
3. [Backend Setup (FastAPI + ML Model)](#backend-setup)
4. [Frontend Setup (Next.js Web UI)](#frontend-setup)
5. [Running Both Services](#running-both-services)
6. [Troubleshooting](#troubleshooting)

---

## System Architecture

```
┌─────────────────────────────────────────────────────┐
│                  Web Browser                        │
│          (Next.js Frontend on Port 3000)            │
└──────────────────┬──────────────────────────────────┘
                   │ HTTP POST /predict
                   │
┌──────────────────▼──────────────────────────────────┐
│               FastAPI Backend                       │
│          (Python Service on Port 8000)              │
│  ┌──────────────────────────────────────────────┐  │
│  │  Feature Engineering                         │  │
│  │  ↓                                           │  │
│  │  RandomForestRegressor Model                 │  │
│  │  ↓                                           │  │
│  │  Price Prediction                            │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

---

## Prerequisites

### Required Software

- **Python 3.8+** — for the ML backend
- **Node.js 16+** and **npm** — for the frontend
- **Git** (optional, for cloning the repo)

### Check Your Installation

```bash
python --version
node --version
npm --version
```

---

## Backend Setup

### Step 1: Install Python Dependencies

Navigate to the project root directory and create a virtual environment:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

Install required packages:

```bash
pip install -r requirements.txt
```

Expected packages:
- scikit-learn
- pandas
- joblib
- fastapi
- uvicorn
- pydantic

### Step 2: Train the ML Model

Run the training script to generate the model artifact:

```bash
python src/train.py
```

**Output:**
```
MAE: 45230.5
RMSE: 52341.2
R2: 0.8945

Saved model artifact: models/model.pkl
Preserved feature order: ['area', 'bedrooms', 'bathrooms', 'age', 'location_score', 'total_rooms', 'price_per_sqft_est']
```

This creates `models/model.pkl` which contains:
- Trained RandomForestRegressor
- Final feature column order
- Feature metadata

### Step 3: Start the FastAPI Server

```bash
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started server process [XXXX]
INFO:     Application startup complete
```

**Verify the server:**
- Visit: `http://127.0.0.1:8000/docs`
- You should see: `{"service": "House Price Prediction API", "status": "ready"}`

---

## Frontend Setup

### Step 1: Navigate to Frontend Directory

```bash
cd frontend
```

### Step 2: Install Node Dependencies

```bash
npm install
```

This installs Next.js, React, and other frontend dependencies.

### Step 3: Start the Development Server

```bash
npm run dev
```

**Expected Output:**
```
  ▲ Next.js 14.0.0
  - Local:        http://localhost:3000
  - Environments: .env.local

✓ Ready in 1.2s
✓ Compiled /app in 2.5s (25 modules)
```

---

## Running Both Services

### Full Setup Workflow

**Terminal 1 — Backend:**
```bash
# From project root
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python src/train.py
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 — Frontend:**
```bash
# From project root
cd frontend
npm install
npm run dev
```

**Result:**
- Backend running on: `http://127.0.0.1:8000`
- Frontend running on: `http://localhost:3000`

### Opening the UI

Open your browser and go to: **`http://localhost:3000`**

You should see:
- 🏠 House Price Predictor title
- Input fields for: Area, Bedrooms, Bathrooms, Age, Location Score
- "Predict Price" button
- Result display with predicted price

---

## Using the Application

### Making Predictions

1. **Fill in house details:**
   - Living Area (sq ft): `1800`
   - Bedrooms: `3`
   - Bathrooms: `2`
   - House Age (years): `12`
   - Location Score (0-10): `8.5`

2. **Click "Predict Price"**

3. **View result:**
   ```
   Predicted Price
   ₹ 425000
   ```

### Input Validation

The frontend validates:
- All fields are filled
- Numeric values are non-negative
- Area must be > 0

The backend double-checks:
- Feature values match training schema
- All required features present
- Feature order is preserved

---

## Troubleshooting

### Issue: "Backend connection failed"

**Cause:** FastAPI server is not running

**Solution:**
```bash
# In Terminal 1, ensure you're in the project root
python -m venv venv

# Activate venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Install and start
pip install -r requirements.txt
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### Issue: "ModuleNotFoundError: No module named 'sklearn'"

**Cause:** Dependencies not installed

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Address already in use" (Port 8000 or 3000)

**Cause:** Another process is using the port

**Solution:**
```bash
# Find process on port 8000
# Windows
netstat -ano | findstr :8000

# macOS/Linux
lsof -i :8000

# Kill the process and retry
```

### Issue: "Cannot find module 'next'"

**Cause:** Node dependencies not installed

**Solution:**
```bash
cd frontend
npm install
npm run dev
```

### Issue: CORS Error

**Cause:** Frontend and backend CORS mismatch

**Current Setup:**
- Backend accepts requests from: `http://127.0.0.1:8000` (localhost)
- Frontend connects to: `http://127.0.0.1:8000`

**Solution:** Ensure both are running on localhost (127.0.0.1), not different machines.

---

## Project Structure

```
/
├── api/
│   └── main.py                 # FastAPI endpoint
├── frontend/
│   ├── app/
│   │   ├── page.js            # React component (interactive UI)
│   │   └── globals.css        # Global styles
│   ├── styles/
│   │   └── page.module.css    # Component styles
│   ├── package.json
│   └── README.md
├── src/
│   ├── train.py               # Model training
│   ├── features.py            # Feature engineering
│   └── __init__.py
├── data/
│   └── houses.csv             # Training data
├── models/
│   └── model.pkl              # Trained model artifact
├── docs/
│   └── mlops_design_notes.md
├── README.md                  # Main documentation
├── requirements.txt           # Python dependencies
└── SETUP_GUIDE.md            # This file
```

---

## Feature Engineering in Action

### Raw Input
```json
{
  "area": 1800,
  "bedrooms": 3,
  "bathrooms": 2,
  "age": 12,
  "location_score": 8.0
}
```

### After Engineering
```
area: 1800
bedrooms: 3
bathrooms: 2
age: 12
location_score: 8.0
total_rooms: 5                    (bedrooms + bathrooms)
price_per_sqft_est: 150.0        (area / (age + 1))
```

### Model Input
Features sent to RandomForestRegressor in this exact order:
```
[1800, 3, 2, 12, 8.0, 5, 150.0]
```

---

## Performance Notes

### First Request Takes Longer

The first prediction request may take 2-5 seconds because:
- Model is loaded from disk
- Feature engineering is applied
- Inference is computed

Subsequent requests are faster (usually <100ms).

### Recommended System

- CPU: 2+ cores
- RAM: 4GB+
- Disk: 500MB+ for dependencies

---

## Production Deployment

For production, consider:

1. **Remove `--reload` flag** (development only)
2. **Use a production server** (Gunicorn + Uvicorn)
3. **Enable HTTPS**
4. **Set up monitoring and logging**
5. **Use environment variables** for configuration

Example production start:
```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker api.main:app
```

---

## Next Steps

- Review [../README.md](../README.md) for project overview
- Check [../docs/mlops_design_notes.md](../docs/mlops_design_notes.md) for architecture details
- Explore model evaluation metrics from `python src/train.py`

---

## Support

If you encounter issues:
1. Check the Troubleshooting section above
2. Verify both services are running (`http://127.0.0.1:8000` and `http://localhost:3000`)
3. Check terminal output for error messages
4. Ensure all dependencies are installed
