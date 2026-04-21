from src.data.generate_data import generate_logs
from src.data.preprocess import preprocess
from src.data.feature_engineering import engineer
from src.models.train import train
from src.utils.logger import get_logger

log = get_logger(__name__)

def run():
    log.info("── Training pipeline start ──")
    generate_logs()
    preprocess()
    engineer()
    train()
    log.info("── Training pipeline done ──")

if __name__ == "__main__":
    run()