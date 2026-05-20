from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# Create FastAPI app
app = FastAPI()

# Load trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Input schema
class StockData(BaseModel):
    open: float
    high: float
    low: float
    volume: float

# Home route
@app.get("/")
def home():
    return {
        "message": "Finance ML API Running Successfully"
    }

# Prediction route
@app.post("/predict")
def predict(data: StockData):

    # Prepare features
    features = np.array([
        [
            data.open,
            data.high,
            data.low,
            data.volume
        ]
    ])

    # Predict
    prediction = model.predict(features)[0]

    # Convert output
    result = "UP 📈" if prediction == 1 else "DOWN 📉"

    return {
        "prediction": result
    }