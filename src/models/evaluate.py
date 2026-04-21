import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix
from src.utils.logger import get_logger

log = get_logger(__name__)

FEATURES = ["recency_score", "frequency_score", "size_bucket"]

def evaluate(data_path="data/processed/features.csv",
             model_path="models_artifacts/model.pkl",
             scaler_path="models_artifacts/scaler.pkl"):

    df     = pd.read_csv(data_path)
    model  = joblib.load(model_path)
    scaler = joblib.load(scaler_path)

    X = scaler.transform(df[FEATURES])
    y = (df["label"] == "HOT").astype(int)

    preds = model.predict(X)
    log.info("\n" + classification_report(y, preds, target_names=["COLD", "HOT"]))
    log.info("Confusion matrix:\n" + str(confusion_matrix(y, preds)))

if __name__ == "__main__":
    evaluate()