import pandas as pd
import os
from src.utils.logger import get_logger

log = get_logger(__name__)

def engineer(input_path="data/processed/features_raw.csv",
             output_path="data/processed/features.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df = pd.read_csv(input_path)

    df["recency_score"]   = 1 / (df["last_access_days_ago"] + 1)
    df["frequency_score"] = df["access_count_7d"] * 0.7 + df["access_count_30d"] * 0.3
    df["size_bucket"]     = pd.cut(df["size_mb"],
                                   bins=[0, 100, 1000, 5000],
                                   labels=[0, 1, 2]).astype(int)

    df.to_csv(output_path, index=False)
    log.info(f"Features saved → {output_path}")
    return df

if __name__ == "__main__":
    engineer()