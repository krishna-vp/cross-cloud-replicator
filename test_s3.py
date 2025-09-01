import boto3
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Debug prints to confirm .env is loaded
print("DEBUG AWS_ACCESS_KEY_ID:", os.getenv("AWS_ACCESS_KEY_ID"))
print("DEBUG AWS_SECRET_ACCESS_KEY:", os.getenv("AWS_SECRET_ACCESS_KEY"))
print("DEBUG AWS_DEFAULT_REGION:", os.getenv("AWS_DEFAULT_REGION"))

# Create boto3 S3 client using .env values
s3 = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_DEFAULT_REGION"),
)

# List buckets to confirm connectivity
try:
    response = s3.list_buckets()
    print("S3 Buckets:")
    for bucket in response['Buckets']:
        print(f" - {bucket['Name']}")
except Exception as e:
    print("ERROR:", e)
