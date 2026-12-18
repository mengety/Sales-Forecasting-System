
import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate the saved model
MODEL_PATH = PROJECT_ROOT / "artifacts" / "model.joblib"


# Load the trained model
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}. "
        "Run the training notebook and save the model first."
    )

model = joblib.load(MODEL_PATH)


# Create the application
app = FastAPI(
    title="Sales Forecasting API",
    version="1.0.0"
)


# Define the request structure
class SalesRequest(BaseModel):

    store_nbr: int
    family: str
    onpromotion: int
    day_of_week: int
    day_of_month: int
    month: int
    year: int
    is_weekend: int
    lag_1: float
    lag_7: float
    rolling_mean_7: float


# Health-check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": True
    }


# Prediction endpoint
@app.post("/predict")
def predict_sales(request: SalesRequest):

    input_df = pd.DataFrame([
        request.model_dump()
    ])

    prediction = model.predict(input_df)

    return {
        "predicted_sales": max(
            0.0,
            float(prediction[0])
        )
    }
