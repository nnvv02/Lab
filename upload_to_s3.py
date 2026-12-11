import boto3

BUCKET_NAME = "lab-763679488173-eu-north-1-an"
LOCAL_FILE = "exchange_rates_2022.csv"
S3_KEY = "data/exchange_rates_2022.csv"

s3 = boto3.client("s3", region_name="eu-north-1")
s3.upload_file(LOCAL_FILE, BUCKET_NAME, S3_KEY)
print(f"Uploaded {LOCAL_FILE} to s3://{BUCKET_NAME}/{S3_KEY}")
