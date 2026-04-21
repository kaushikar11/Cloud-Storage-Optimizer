
import json
import random
import os
from src.utils.logger import get_logger

log = get_logger(__name__)

def generate_logs(n=1000, output_path="data/raw/logs.json"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    records = []
    for i in range(n):
        access_7d  = random.randint(0, 50)
        access_30d = access_7d + random.randint(0, 80)
        days_ago   = random.randint(0, 90)
        label      = "HOT" if (access_7d > 10 or days_ago < 7) else "COLD"
        records.append({
            "file_id":              f"file_{i:04d}",
            "size_mb":              round(random.uniform(1, 5000), 2),
            "last_access_days_ago": days_ago,
            "access_count_7d":      access_7d,
            "access_count_30d":     access_30d,
            "label":                label
        })
    with open(output_path, "w") as f:
        json.dump(records, f, indent=2)
    log.info(f"Generated {n} records → {output_path}")

if __name__ == "__main__":
    generate_logs()