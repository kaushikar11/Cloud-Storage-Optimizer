from fastapi import APIRouter
from src.api.schemas import FileFeatures, PredictionResponse
from src.services.inference_service import run_inference
from src.services.monitoring_service import get_metrics

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict_route(payload: FileFeatures):
    features = {
        "recency_score":   1 / (payload.last_access_days_ago + 1),
        "frequency_score": payload.access_count_7d * 0.7 + payload.access_count_30d * 0.3,
        "size_bucket":     0 if payload.size_mb < 100 else (1 if payload.size_mb < 1000 else 2)
    }
    result = run_inference(payload.file_id, features)
    return PredictionResponse(file_id=payload.file_id, **result)

@router.post("/upload")
def upload_route(payload: FileFeatures):
    return {"status": "received", "file_id": payload.file_id}

@router.get("/metrics")
def metrics_route():
    return get_metrics()