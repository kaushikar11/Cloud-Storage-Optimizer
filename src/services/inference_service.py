from src.models.predict import load_model, predict


from src.utils.config_loader import get_config

cfg = get_config()

if cfg["storage"]["use_aws"]:
    from src.services.storage_service_s3 import move_to_hot, move_to_cold
else:
    from src.services.storage_service import move_to_hot, move_to_cold
    
from src.services.monitoring_service import log_prediction
from src.utils.logger import get_logger
import time

log = get_logger(__name__)
_model, _scaler = None, None

def _get_model():
    global _model, _scaler
    if _model is None:
        _model, _scaler = load_model()
    return _model, _scaler

def run_inference(file_id: str, features: dict) -> dict:
    start   = time.time()
    model, scaler = _get_model()
    result  = predict(features, model, scaler)
    latency = round(time.time() - start, 4)

    if result["tier"] == "HOT":
        move_to_hot(file_id)
    else:
        move_to_cold(file_id)

    log_prediction(file_id, result["tier"], result["confidence"], latency)
    return result