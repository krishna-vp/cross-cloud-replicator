import requests

url = "http://127.0.0.1:8000/v1/replicate"  # matches app.py endpoint

payload = {
    "s3_bucket": "cross-cloud-source-mumbai-12345",  # your source bucket
    "s3_key": "test.csv"  # file you uploaded earlier
}

response = requests.post(url, json=payload)

print("Status:", response.status_code)
print("Response:", response.json())
