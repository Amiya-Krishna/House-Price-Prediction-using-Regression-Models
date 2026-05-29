from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="House Price Prediction API")

model = joblib.load("models/model.joblib")

class HouseInput(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    age: int
    location_score: float

@app.post("/predict")
def predict_price(data: HouseInput):
    input_data = np.array([[data.area, data.bedrooms, data.bathrooms, data.age, data.location_score]])
    prediction = model.predict(input_data)[0]

    return {
        "predicted_price": round(prediction, 2)
    }