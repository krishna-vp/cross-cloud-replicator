  **Cross-Cloud Event-Driven Storage Replicator**

##  Overview
This project implements an event-driven service that automatically replicates files from AWS S3 to Google Cloud Storage (GCS).  
It ensures high data availability in a multi-cloud environment.


## Features
- Exposes an HTTP POST endpoint `/v1/replicate`
- Streams files from AWS S3 to Google Cloud Storage
- Configurable with environment variables
- Implements idempotency (skips upload if file already exists in GCS)
- Handles transient errors with retries
- Lightweight implementation using FastAPI

## Sequence Diagram

- participant Client
- participant ReplicatorService
- participant AWS_S3
- participant GCS

- Client->>ReplicatorService: POST /v1/replicate {bucket, key}
- ReplicatorService->>AWS_S3: Download file
- AWS_S3-->>ReplicatorService: File stream
- ReplicatorService->>GCS: Upload file
- GCS-->>ReplicatorService: Success
- ReplicatorService-->>Client: {"message": "File replicated successfully"}



