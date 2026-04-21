import pandas as pd
import joblib, json, os
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from src.utils.logger import get_logger

log = get_logger(__name__)

FEATURES = ["recency_score", "frequency_score", "size_bucket"]

def train(input_path="data/processed/features.csv",
          model_path="models_artifacts/model.pkl",
          scaler_path="models_artifacts/scaler.pkl",
          meta_path="models_artifacts/metadata.json"):

    os.makedirs("models_artifacts", exist_ok=True)
    df = pd.read_csv(input_path)

    X = df[FEATURES]
    y = (df["label"] == "HOT").astype(int)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test  = scaler.transform(X_test)

    model = LogisticRegression()
    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)
    log.info(f"Accuracy: {acc:.4f}")

    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    json.dump({"accuracy": acc, "features": FEATURES}, open(meta_path, "w"), indent=2)
    log.info("Model saved.")

if __name__ == "__main__":
    train()