import yaml
import os

_config = None

def get_config(path: str = "config/config.yaml") -> dict:
    """Load and cache the YAML config."""
    global _config
    if _config is None:
        with open(path, "r") as f:
            _config = yaml.safe_load(f)
    return _config