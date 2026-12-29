import os
from pathlib import Path
import boto3
from dotenv import load_dotenv

load_dotenv()

file_name = "ivan_mashchenko.html"
file_path = Path(file_name)

endpoint_url = os.getenv("AWS_ENDPOINT_URL_S3")
access_key = os.getenv("AWS_ACCESS_KEY_ID")
secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
region = os.getenv("AWS_REGION", "eu-central-1")

bucket = os.getenv("AWS_BUCKET_NAME")
if not bucket:
    raise ValueError("Не задано имя бакета (AWS_BUCKET_NAME)")

s3 = boto3.client(
    "s3",
    endpoint_url=endpoint_url,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name=region,
)

s3.upload_file(
    Filename=str(file_path),
    Bucket=bucket,
    Key=file_name,
    ExtraArgs={"ContentType": "text/html; charset=utf-8"},
)

print(f"Завантажено в {bucket}/{file_name}")

