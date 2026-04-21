import json
import pandas as pd
import os
from src.utils.logger import get_logger

log = get_logger(__name__)

def load_raw(path="data/raw/logs.json"):
    with open(path) as f:
        return pd.DataFrame(json.load(f))

def clean(df):
    df = df.drop_duplicates(subset="file_id")
    df = df.dropna()
    df["size_mb"] = df["size_mb"].clip(lower=0)
    return df

def preprocess(input_path="data/raw/logs.json", output_path="data/processed/features_raw.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df = clean(load_raw(input_path))
    df.to_csv(output_path, index=False)
    log.info(f"Preprocessed {len(df)} rows → {output_path}")
    return df

if __name__ == "__main__":
    preprocess()