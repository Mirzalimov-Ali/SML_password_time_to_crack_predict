import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path

MODEL_PATH = Path("pipeline/full_pipeline.joblib")

app = FastAPI(
    title="Password Crack Time Prediction API",
    version="1.0"
)

pipeline = None

# -------------------------
# Load model on startup
# -------------------------
@app.on_event("startup")
def load_model():
    global pipeline
    try:
        pipeline = joblib.load(MODEL_PATH)
        print("✅ Model loaded successfully")
    except Exception as e:
        raise RuntimeError(f"❌ Failed to load model: {e}")

# -------------------------
# Schemas
# -------------------------
class PasswordInput(BaseModel):
    id: int
    password: str

class PredictionOutput(BaseModel):
    predicted_time: str
    min_time: str
    max_time: str
    strength_score: int
    security_assessment: str

# -------------------------
# Health endpoints
# -------------------------
@app.get("/")
def root():
    return {"status": "running"}

@app.get("/health")
def health():
    return {"status": "ok"}

# -------------------------
# Human readable time
# -------------------------
def human_time(seconds: float) -> str:
    minute = 60
    hour = 60 * minute
    day = 24 * hour
    month = 30 * day
    year = 365 * day

    if seconds < minute:
        return f"{seconds:.0f} seconds"
    elif seconds < hour:
        return f"{seconds / minute:.1f} minutes"
    elif seconds < day:
        return f"{seconds / hour:.1f} hours"
    elif seconds < month:
        return f"{seconds / day:.1f} days"
    elif seconds < year:
        return f"{seconds / month:.1f} months"
    else:
        return f"{seconds / year:,.0f} years"

# -------------------------
# Strength score
# -------------------------
def strength_score(seconds: float) -> int:
    minute = 60
    hour = 60 * minute
    day = 24 * hour
    month = 30 * day
    year = 365 * day

    if seconds < 1:
        return 0
    elif seconds < minute:
        return 10
    elif seconds < hour:
        return 25
    elif seconds < day:
        return 40
    elif seconds < month:
        return 55
    elif seconds < year:
        return 70
    elif seconds < 10 * year:
        return 85
    else:
        return 100

# -------------------------
# Security assessment
# -------------------------
def security_label(seconds: float) -> str:
    year = 365 * 24 * 3600

    if seconds < 1:
        return "🔴 Cracked instantly"
    elif seconds < 60:
        return "🔴 Very weak password"
    elif seconds < 3600:
        return "🟠 Weak password"
    elif seconds < 24 * 3600:
        return "🟡 Moderate password"
    elif seconds < 30 * 24 * 3600:
        return "🟡 Decent password"
    elif seconds < year:
        return "🟢 Strong password"
    elif seconds < 100 * year:
        return "🟢 Very strong password"
    else:
        return "🟣 Would take centuries to crack"

# -------------------------
# Predict endpoint
# -------------------------
@app.post("/predict", response_model=PredictionOutput)
def predict(data: PasswordInput):
    if pipeline is None:
        raise RuntimeError("Model not loaded")
    
    df = pd.DataFrame({
        "id": [data.id],
        "password": [data.password]
    })

    pred = float(pipeline.predict(df)[0])

    delta = abs(pred) * 0.1
    range_min = pred - delta
    range_max = pred + delta

    return PredictionOutput(
        predicted_time=human_time(pred),
        min_time=human_time(range_min),
        max_time=human_time(range_max),
        strength_score=strength_score(pred),
        security_assessment=security_label(pred)
    )
