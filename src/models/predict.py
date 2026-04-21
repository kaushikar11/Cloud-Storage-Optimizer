import joblib
import numpy as np
from src.utils.logger import get_logger

log = get_logger(__name__)

FEATURES = ["recency_score", "frequency_score", "size_bucket"]

def load_model(model_path="models_artifacts/model.pkl",
               scaler_path="models_artifacts/scaler.pkl"):
    return joblib.load(model_path), joblib.load(scaler_path)

def predict(features: dict, model, scaler) -> dict:
    x = np.array([[features[f] for f in FEATURES]])
    x_scaled = scaler.transform(x)
    prob  = model.predict_proba(x_scaled)[0]
    label = "HOT" if prob[1] >= 0.6 else "COLD"
    return {"tier": label, "confidence": round(float(max(prob)), 4)}