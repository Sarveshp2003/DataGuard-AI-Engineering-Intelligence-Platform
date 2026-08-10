import os
from pathlib import Path

from dotenv import load_dotenv

from migration.mysql_reader import MySQLReader
from storage.minio_storage import MinioStorage


# Load .env from the data-engineering directory
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


BUCKET_NAME = os.getenv("MINIO_BUCKET", "dataguard-raw")

TABLES = [
    "customers",
    "products",
    "orders",
    "order_items",
    "payments",
]


def main() -> None:
    print("=" * 60)
    print("DataGuard AI - MySQL to MinIO")
    print("=" * 60)

    print(f"MinIO bucket: {BUCKET_NAME}")
    print()

    # Initialize clients
    reader = MySQLReader()
    storage = MinioStorage()

    # Make sure bucket exists
    storage.ensure_bucket(BUCKET_NAME)

    print()
    print("Reading MySQL tables...")
    print()

    # Read all source tables
    tables = reader.read_all_tables()

    for table_name in TABLES:
        df = tables[table_name]

        print(
            f"{table_name}: "
            f"{len(df)} records"
        )

        # Convert DataFrame to JSON-compatible records
        records = df.to_dict(orient="records")

        # Store each table separately in MinIO
        object_name = (
            f"raw/mysql/{table_name}.json"
        )

        storage.upload_json(
            BUCKET_NAME,
            object_name,
            records,
        )

    print()
    print("=" * 60)
    print("MySQL → MinIO completed successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()