from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import torch

from backend.inference import load_model, predict

app = FastAPI(title="Weather AI Emulator API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


model = load_model()

class LocationRequest(BaseModel):
    lat: float
    lon: float

@app.get("/")
def root():
    return {"status": "Weather AI Emulator running"}

@app.post("/predict")
def predict_weather(req: LocationRequest):

    # Dummy input (replace later with real weather API)
    X = np.random.rand(1, 6, 5)
    X_tensor = torch.tensor(X, dtype=torch.float32)

    reg, cls_probs = predict(model, X_tensor)

    events = [
        "cloudburst","thunderstorm","heatwave","coldwave","cyclone_like",
        "heavy_rain","high_wind","fog","drought","humidity_extreme"
    ]

    return {
        "rain": float(reg[0]),
        "temp": float(reg[1]),
        "wind": float(reg[2]),
        "events": dict(zip(events, cls_probs.tolist()))
    }
