import boto3, os
from src.utils.config_loader import get_config
from src.utils.logger import get_logger

log = get_logger(__name__)

def _s3():
    return boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION")
    )

def move_to_hot(file_id: str):
    cfg    = get_config()
    bucket = os.getenv("AWS_BUCKET_NAME")
    _s3().put_object(Bucket=bucket, Key=f"hot/{file_id}", Body=file_id)
    log.info(f"{file_id} → S3 HOT")

def move_to_cold(file_id: str):
    bucket = os.getenv("AWS_BUCKET_NAME")
    _s3().put_object(Bucket=bucket, Key=f"cold/{file_id}", Body=file_id)
    log.info(f"{file_id} → S3 COLD")