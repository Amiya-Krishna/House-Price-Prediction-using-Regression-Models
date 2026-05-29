# 🚀 Quick Start Reference

## One-Command Setup

### Backend + Model Training
```bash
python -m venv venv && \
(source venv/bin/activate || venv\Scripts\activate) && \
pip install -r requirements.txt && \
python src/train.py && \
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend (New Terminal)
```bash
cd frontend && npm install && npm run dev
```

## Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend UI | http://localhost:3000 | Interactive prediction interface |
| API Endpoint | http://127.0.0.1:8000/predict | Direct API calls |
| API Docs | http://127.0.0.1:8000/docs | Swagger documentation |
| API Health | http://127.0.0.1:8000/ | Service status check |

## Making a Prediction

### Via Web UI (Recommended)
1. Open http://localhost:3000
2. Fill in the form fields
3. Click "Predict Price"
4. View the result

### Via cURL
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

### Via Python
```python
import requests

data = {
    "area": 1800,
    "bedrooms": 3,
    "bathrooms": 2,
    "age": 12,
    "location_score": 8.0
}

response = requests.post(
    "http://127.0.0.1:8000/predict",
    json=data
)

print(response.json())
```

## Project Structure at a Glance

```
src/train.py          → Train the ML model
src/features.py       → Feature engineering logic
api/main.py          → FastAPI endpoint
frontend/app/page.js → React UI component
data/houses.csv      → Training data
models/model.pkl     → Trained model + metadata
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Backend connection failed | Ensure `uvicorn api.main:app ...` is running |
| ModuleNotFoundError | Run `pip install -r requirements.txt` |
| Port already in use | Change port or kill process using it |
| Cannot find module 'next' | Run `npm install` in frontend folder |

## Important Features

✅ **Shared Feature Pipeline** — Training and inference use identical feature engineering  
✅ **Metadata Preservation** — Feature order saved with model artifact  
✅ **Input Validation** — Pydantic schema + frontend validation  
✅ **Interactive UI** — Modern gradient design with real-time feedback  
✅ **Error Handling** — Clear error messages for debugging  

## Files to Know

- **README.md** — Project overview and architecture
- **SETUP_GUIDE.md** — Detailed step-by-step setup instructions
- **docs/mlops_design_notes.md** — MLOps design decisions

---

For detailed instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
