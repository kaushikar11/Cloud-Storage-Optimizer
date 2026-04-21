from src.services.inference_service import run_inference
from src.utils.logger import get_logger

log = get_logger(__name__)

def run(file_id: str, raw_features: dict) -> dict:
    log.info(f"Inference pipeline: {file_id}")
    return run_inference(file_id, raw_features)