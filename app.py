import os
import boto3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google.cloud import storage

# Load environment variables
load_dotenv()

# Initialize AWS S3 client
s3_client = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_DEFAULT_REGION"),
)

# Initialize GCS client (uses service account key JSON file)
storage_client = storage.Client.from_service_account_json(
    os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
)

# FastAPI app
app = FastAPI(title="Cross-Cloud Replicator", version="1.0")

# Request body model
class ReplicateRequest(BaseModel):
    s3_bucket: str
    s3_key: str


@app.post("/v1/replicate")
def replicate_file(req: ReplicateRequest):
    try:
        # 1. Download file from AWS S3
        download_path = f"./{req.s3_key}"
        s3_client.download_file(req.s3_bucket, req.s3_key, download_path)

        # 2. Upload file to GCS
        gcs_bucket_name = os.getenv("GCS_BUCKET")
        bucket = storage_client.bucket(gcs_bucket_name)
        blob = bucket.blob(req.s3_key)
        blob.upload_from_filename(download_path)

        return {"message": f"File {req.s3_key} replicated successfully to GCS."}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Replication error: {str(e)}")
