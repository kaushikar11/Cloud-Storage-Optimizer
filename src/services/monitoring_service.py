import json, os
from datetime import datetime
from src.utils.logger import get_logger

log = get_logger(__name__)
METRICS_PATH = "data/processed/metrics.json"

def _load():
    if os.path.exists(METRICS_PATH):
        with open(METRICS_PATH) as f:
            return json.load(f)
    return {"total": 0, "HOT": 0, "COLD": 0, "predictions": []}

def log_prediction(file_id: str, tier: str, confidence: float, latency: float):
    os.makedirs(os.path.dirname(METRICS_PATH), exist_ok=True)
    data = _load()
    data["total"] += 1
    data[tier]    += 1
    data["predictions"].append({
        "file_id":    file_id,
        "tier":       tier,
        "confidence": confidence,
        "latency_s":  latency,
        "timestamp":  datetime.utcnow().isoformat()
    })
    with open(METRICS_PATH, "w") as f:
        json.dump(data, f, indent=2)

def get_metrics():
    return _load()