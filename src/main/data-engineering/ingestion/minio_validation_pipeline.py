import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from storage.minio_storage import MinioStorage


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


BUCKET_NAME = os.getenv(
    "MINIO_BUCKET",
    "dataguard-raw",
)

TABLES = [
    "customers",
    "products",
    "orders",
    "order_items",
    "payments",
]


def validate_records(
    table_name: str,
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:

    valid_records = []
    invalid_records = []

    for record in records:

        errors = []

        # Primary-key validation
        if not record.get("id"):
            errors.append("Missing primary key: id")

        # Table-specific validation
        if table_name == "customers":

            if not record.get("first_name"):
                errors.append(
                    "first_name cannot be NULL"
                )

            if not record.get("last_name"):
                errors.append(
                    "last_name cannot be NULL"
                )

            if not record.get("email"):
                errors.append(
                    "email cannot be NULL"
                )

        elif table_name == "products":

            if not record.get("product_name"):
                errors.append(
                    "product_name cannot be NULL"
                )

            if record.get("price") is not None:
                if float(record["price"]) < 0:
                    errors.append(
                        "price cannot be negative"
                    )

            if record.get("stock_quantity") is not None:
                if int(record["stock_quantity"]) < 0:
                    errors.append(
                        "stock_quantity cannot be negative"
                    )

        elif table_name == "orders":

            if not record.get("customer_id"):
                errors.append(
                    "customer_id cannot be NULL"
                )

            if record.get("total_amount") is not None:
                if float(record["total_amount"]) < 0:
                    errors.append(
                        "total_amount cannot be negative"
                    )

        elif table_name == "order_items":

            if not record.get("order_id"):
                errors.append(
                    "order_id cannot be NULL"
                )

            if not record.get("product_id"):
                errors.append(
                    "product_id cannot be NULL"
                )

            if record.get("quantity") is not None:
                if int(record["quantity"]) <= 0:
                    errors.append(
                        "quantity must be greater than zero"
                    )

        elif table_name == "payments":

            if not record.get("order_id"):
                errors.append(
                    "order_id cannot be NULL"
                )

        if errors:

            invalid_records.append(
                {
                    "record": record,
                    "errors": errors,
                }
            )

        else:
            valid_records.append(record)

    return valid_records, invalid_records


def main() -> None:

    print("=" * 60)
    print("DataGuard AI - MinIO Data Validation")
    print("=" * 60)

    storage = MinioStorage()

    processed_prefix = "processed/mysql"
    quarantine_prefix = "quarantine/mysql"
    report_prefix = "reports/data-quality"

    total_valid = 0
    total_invalid = 0

    for table_name in TABLES:

        object_name = (
            f"raw/mysql/{table_name}.json"
        )

        print()
        print(f"Processing: {table_name}")

        records = storage.download_json(
            BUCKET_NAME,
            object_name,
        )

        print(
            f"Records loaded: {len(records)}"
        )

        valid_records, invalid_records = (
            validate_records(
                table_name,
                records,
            )
        )

        total_records = len(records)
        valid_count = len(valid_records)
        invalid_count = len(invalid_records)

        total_valid += valid_count
        total_invalid += invalid_count

        quality_score = (
            (valid_count / total_records) * 100
            if total_records > 0
            else 0
        )

        status = (
            "PASSED"
            if invalid_count == 0
            else "FAILED"
        )

        # Store valid records
        if valid_records:

            storage.upload_json(
                BUCKET_NAME,
                f"{processed_prefix}/{table_name}.json",
                valid_records,
            )

        # Store invalid records
        if invalid_records:

            storage.upload_json(
                BUCKET_NAME,
                f"{quarantine_prefix}/{table_name}.json",
                invalid_records,
            )

        # Generate report
        report = {
            "dataset": table_name,
            "total_records": total_records,
            "valid_records": valid_count,
            "invalid_records": invalid_count,
            "quality_score": round(
                quality_score,
                2,
            ),
            "status": status,
        }

        storage.upload_json(
            BUCKET_NAME,
            f"{report_prefix}/{table_name}.json",
            report,
        )

        print(
            f"Valid: {valid_count}"
        )

        print(
            f"Invalid: {invalid_count}"
        )

        print(
            f"Quality Score: "
            f"{quality_score:.2f}%"
        )

        print(
            f"Status: {status}"
        )

    print()
    print("=" * 60)
    print("DATA VALIDATION COMPLETED")
    print("=" * 60)

    print(
        f"Total valid records: {total_valid}"
    )

    print(
        f"Total invalid records: {total_invalid}"
    )


if __name__ == "__main__":
    main()