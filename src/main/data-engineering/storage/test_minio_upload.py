import json
from io import BytesIO
import os

from minio import Minio


client = Minio(
    os.getenv("MINIO_ENDPOINT", "localhost:9000"),
    access_key=os.getenv("MINIO_ACCESS_KEY", "admin"),
    secret_key=os.getenv("MINIO_SECRET_KEY", "dataguardadmin"),
    secure=False,
)

bucket = "dataguard-raw"

data = {
    "dataset": "customers",
    "source": "mysql",
    "record_count": 5,
    "status": "VALIDATED",
}

payload = json.dumps(data, indent=2).encode("utf-8")

client.put_object(
    bucket,
    "customers/test_customers.json",
    BytesIO(payload),
    length=len(payload),
    content_type="application/json",
)

print("Uploaded customers/test_customers.json successfully")