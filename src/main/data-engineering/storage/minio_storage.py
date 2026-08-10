import json
import os
from io import BytesIO
from typing import Any

from minio import Minio
from minio.error import S3Error


class MinioStorage:
    """Reusable storage client for DataGuard AI."""

    def __init__(self) -> None:
        endpoint = os.getenv("MINIO_ENDPOINT", "localhost:9000")
        access_key = os.getenv("MINIO_ACCESS_KEY", "admin")
        secret_key = os.getenv("MINIO_SECRET_KEY", "dataguardadmin")

        self.client = Minio(
            endpoint,
            access_key=access_key,
            secret_key=secret_key,
            secure=False,
        )

    def ensure_bucket(self, bucket_name: str) -> None:
        try:
            if not self.client.bucket_exists(bucket_name):
                self.client.make_bucket(bucket_name)
                print(f"Created bucket: {bucket_name}")
            else:
                print(f"Bucket already exists: {bucket_name}")

        except S3Error as exc:
            raise RuntimeError(
                f"Unable to access MinIO: {exc}"
            ) from exc

    def upload_json(
        self,
        bucket_name: str,
        object_name: str,
        data: Any,
    ) -> None:

        payload = json.dumps(
            data,
            indent=2,
            default=str,
        ).encode("utf-8")

        self.client.put_object(
            bucket_name,
            object_name,
            BytesIO(payload),
            length=len(payload),
            content_type="application/json",
        )

        print(
            f"Uploaded {object_name} "
            f"to bucket {bucket_name}"
        )

    def download_json(
        self,
        bucket_name: str,
        object_name: str,
    ) -> Any:
        """Download a JSON object from MinIO."""

        response = None

        try:
            response = self.client.get_object(
                bucket_name,
                object_name,
            )

            data = response.read()

            return json.loads(
                data.decode("utf-8")
            )

        except S3Error as exc:
            raise RuntimeError(
                f"Unable to download "
                f"{object_name}: {exc}"
            ) from exc

        finally:
            if response is not None:
                response.close()
                response.release_conn()