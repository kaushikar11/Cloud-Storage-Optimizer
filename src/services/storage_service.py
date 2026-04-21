import os, shutil
from src.utils.config_loader import get_config
from src.utils.logger import get_logger

log = get_logger(__name__)

def _ensure(path):
    os.makedirs(path, exist_ok=True)

def move_to_hot(file_id: str):
    cfg = get_config()
    hot = cfg["storage"]["hot_path"]
    _ensure(hot)
    marker = os.path.join(hot, f"{file_id}.txt")
    with open(marker, "w") as f:
        f.write(f"{file_id} → HOT")
    log.info(f"{file_id} moved to HOT")

def move_to_cold(file_id: str):
    cfg = get_config()
    cold = cfg["storage"]["cold_path"]
    _ensure(cold)
    marker = os.path.join(cold, f"{file_id}.txt")
    with open(marker, "w") as f:
        f.write(f"{file_id} → COLD")
    log.info(f"{file_id} moved to COLD")