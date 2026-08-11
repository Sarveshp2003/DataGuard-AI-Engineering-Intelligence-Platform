import json
import os
import sys
from pathlib import Path
from datetime import datetime, timezone

import psycopg


# ---------------------------------------------------------------------------
# PATHS
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[4]

DBT_RESULTS = (
    PROJECT_ROOT
    / "src"
    / "main"
    / "data-engineering"
    / "dbt"
    / "dataguard"
    / "target"
    / "run_results.json"
)


# ---------------------------------------------------------------------------
# DATABASE CONFIGURATION
# ---------------------------------------------------------------------------

DB_HOST = os.getenv(
    "DATAGUARD_DB_HOST",
    "localhost",
)

DB_PORT = int(
    os.getenv(
        "DATAGUARD_DB_PORT",
        "5432",
    )
)

DB_NAME = os.getenv(
    "DATAGUARD_DB_NAME",
    "dataguard",
)

DB_USER = os.getenv(
    "DATAGUARD_DB_USER",
    "dataguard",
)

DB_PASSWORD = os.getenv(
    "DATAGUARD_DB_PASSWORD",
    "dataguard123",
)


# ---------------------------------------------------------------------------
# LOAD DBT RESULTS
# ---------------------------------------------------------------------------

def load_results():
    if not DBT_RESULTS.exists():
        raise FileNotFoundError(
            f"dbt run_results.json not found: {DBT_RESULTS}"
        )

    with DBT_RESULTS.open(
        "r",
        encoding="utf-8",
    ) as file:
        return json.load(file)


# ---------------------------------------------------------------------------
# STATUS NORMALIZATION
# ---------------------------------------------------------------------------

def normalize_status(status):
    status = (status or "").lower()

    if status in ("pass", "success"):
        return "PASS"

    if status in ("fail", "error"):
        return "FAIL"

    if status == "warn":
        return "WARN"

    if status in ("skip", "skipped"):
        return "SKIP"

    return status.upper() or "UNKNOWN"


# ---------------------------------------------------------------------------
# SUMMARY
# ---------------------------------------------------------------------------

def calculate_summary(results):
    summary = {
        "total": len(results),
        "passed": 0,
        "failed": 0,
        "warnings": 0,
        "skipped": 0,
    }

    for result in results:
        status = normalize_status(
            result.get("status")
        )

        if status == "PASS":
            summary["passed"] += 1

        elif status == "FAIL":
            summary["failed"] += 1

        elif status == "WARN":
            summary["warnings"] += 1

        elif status == "SKIP":
            summary["skipped"] += 1

    return summary


# ---------------------------------------------------------------------------
# DATE PARSING
# ---------------------------------------------------------------------------

def parse_generated_at(value):
    if not value:
        return datetime.now(
            timezone.utc
        ).replace(tzinfo=None)

    try:
        return datetime.fromisoformat(
            value.replace("Z", "+00:00")
        ).replace(tzinfo=None)

    except ValueError:
        return datetime.now(
            timezone.utc
        ).replace(tzinfo=None)


# ---------------------------------------------------------------------------
# TEST TYPE
# ---------------------------------------------------------------------------

def extract_test_type(unique_id):
    """
    Examples:

    test.dataguard.not_null_customers_id.xxxxx
        -> not_null

    test.dataguard.unique_customers_id.xxxxx
        -> unique

    test.dataguard.customer_email_format
        -> email_format
    """

    parts = unique_id.split(".")

    if len(parts) < 3:
        return "generic"

    test_name = parts[2]

    if test_name.startswith("not_null"):
        return "not_null"

    if test_name.startswith("unique"):
        return "unique"

    if test_name.startswith("accepted_values"):
        return "accepted_values"

    if test_name.startswith("relationships"):
        return "relationships"

    if "email" in test_name.lower():
        return "email_format"

    return "generic"


# ---------------------------------------------------------------------------
# MODEL NAME
# ---------------------------------------------------------------------------

def extract_model_name(unique_id):
    """
    Extracts the dbt model/table from common DataGuard
    dbt test naming conventions.
    """

    parts = unique_id.split(".")

    if len(parts) < 3:
        return None

    test_name = parts[2]

    prefixes = [
        "not_null_",
        "unique_",
        "accepted_values_",
        "relationships_",
    ]

    known_models = [
        "customers",
        "orders",
        "order_items",
        "payments",
        "products",
        "customer_order_summary",
        "order_payment_summary",
        "product_sales_summary",
    ]

    for prefix in prefixes:
        if test_name.startswith(prefix):
            remainder = test_name[len(prefix):]

            for model in known_models:
                if remainder.startswith(model):
                    return model

    # Custom customer email test.
    if test_name == "customer_email_format":
        return "customers"

    return None


# ---------------------------------------------------------------------------
# COLUMN NAME
# ---------------------------------------------------------------------------

def extract_column_name(unique_id):
    """
    Extracts the column name from common DataGuard dbt test IDs.
    """

    parts = unique_id.split(".")

    if len(parts) < 3:
        return None

    test_name = parts[2]

    prefixes = [
        "not_null_",
        "unique_",
    ]

    known_columns = [
        "customer_id",
        "total_order_value",
        "total_orders",
        "id",
        "order_id",
        "product_id",
        "product_name",
        "email",
    ]

    for prefix in prefixes:
        if test_name.startswith(prefix):
            remainder = test_name[len(prefix):]

            for column in known_columns:

                if remainder.endswith(
                    "_" + column
                ):
                    return column

                if remainder == column:
                    return column

    # Custom email format test.
    if test_name == "customer_email_format":
        return "email"

    return None


# ---------------------------------------------------------------------------
# CREATE RUN
# ---------------------------------------------------------------------------

def create_run(conn, metadata, summary):
    invocation_id = metadata.get(
        "invocation_id"
    )

    if not invocation_id:
        raise ValueError(
            "run_results.json does not contain invocation_id"
        )

    started_at = parse_generated_at(
        metadata.get("generated_at")
    )

    overall_status = (
        "PASS"
        if summary["failed"] == 0
        else "FAIL"
    )

    with conn.cursor() as cursor:

        cursor.execute(
            """
            INSERT INTO dq_runs (
                run_id,
                invocation_id,
                started_at,
                completed_at,
                dbt_version,
                total_tests,
                passed_tests,
                failed_tests,
                warning_tests,
                skipped_tests,
                overall_status
            )
            VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s, %s
            )
            ON CONFLICT (run_id)
            DO UPDATE SET
                invocation_id = EXCLUDED.invocation_id,
                completed_at = EXCLUDED.completed_at,
                dbt_version = EXCLUDED.dbt_version,
                total_tests = EXCLUDED.total_tests,
                passed_tests = EXCLUDED.passed_tests,
                failed_tests = EXCLUDED.failed_tests,
                warning_tests = EXCLUDED.warning_tests,
                skipped_tests = EXCLUDED.skipped_tests,
                overall_status = EXCLUDED.overall_status
            RETURNING run_id
            """,
            (
                invocation_id,
                invocation_id,
                started_at,
                datetime.now(
                    timezone.utc
                ).replace(tzinfo=None),
                metadata.get("dbt_version"),
                summary["total"],
                summary["passed"],
                summary["failed"],
                summary["warnings"],
                summary["skipped"],
                overall_status,
            ),
        )

        return cursor.fetchone()[0]


# ---------------------------------------------------------------------------
# SAVE TEST RESULTS
# ---------------------------------------------------------------------------

def save_test_results(
    conn,
    run_id,
    results,
):
    with conn.cursor() as cursor:

        for result in results:

            unique_id = result.get(
                "unique_id",
                "unknown",
            )

            status = normalize_status(
                result.get("status")
            )

            execution_time = result.get(
                "execution_time",
                0,
            )

            failure_count = result.get(
                "failures",
                0,
            )

            if failure_count is None:
                failure_count = 0

            test_type = extract_test_type(
                unique_id
            )

            model_name = extract_model_name(
                unique_id
            )

            compiled_sql = result.get(
                "compiled_code"
            )

            cursor.execute(
                """
                INSERT INTO dq_test_results (
                    run_id,
                    test_name,
                    test_type,
                    model_name,
                    status,
                    execution_time_seconds,
                    failure_count,
                    compiled_sql,
                    database_name,
                    schema_name
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
                """,
                (
                    run_id,
                    unique_id,
                    test_type,
                    model_name,
                    status,
                    execution_time,
                    failure_count,
                    compiled_sql,
                    "dataguard",
                    "public",
                ),
            )


# ---------------------------------------------------------------------------
# SAVE FAILURES
# ---------------------------------------------------------------------------

def save_failures(
    conn,
    run_id,
    results,
):
    failures = [
        result
        for result in results
        if normalize_status(
            result.get("status")
        ) in (
            "FAIL",
            "WARN",
        )
    ]

    if not failures:
        return

    with conn.cursor() as cursor:

        for result in failures:

            unique_id = result.get(
                "unique_id",
                "unknown",
            )

            failure_count = result.get(
                "failures",
                0,
            ) or 0

            model_name = extract_model_name(
                unique_id
            )

            column_name = extract_column_name(
                unique_id
            )

            failure_type = extract_test_type(
                unique_id
            )

            cursor.execute(
                """
                SELECT id
                FROM dq_test_results
                WHERE run_id = %s
                  AND test_name = %s
                ORDER BY id DESC
                LIMIT 1
                """,
                (
                    run_id,
                    unique_id,
                ),
            )

            row = cursor.fetchone()

            test_result_id = (
                row[0]
                if row
                else None
            )

            cursor.execute(
                """
                INSERT INTO dq_failures (
                    run_id,
                    test_result_id,
                    model_name,
                    column_name,
                    failure_type,
                    failure_count
                )
                VALUES (
                    %s, %s, %s, %s, %s, %s
                )
                """,
                (
                    run_id,
                    test_result_id,
                    model_name,
                    column_name,
                    failure_type,
                    failure_count,
                ),
            )


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

def main():

    print("=" * 70)
    print("DATAGUARD AI - DQ MONITORING SERVICE")
    print("=" * 70)

    print("\nReading dbt results:")
    print(DBT_RESULTS)

    data = load_results()

    metadata = data.get(
        "metadata",
        {},
    )

    results = data.get(
        "results",
        [],
    )

    summary = calculate_summary(
        results
    )

    print("\nDBT SUMMARY")
    print("-" * 70)

    print(
        f"dbt version : "
        f"{metadata.get('dbt_version')}"
    )

    print(
        f"invocation  : "
        f"{metadata.get('invocation_id')}"
    )

    print(
        f"total tests : "
        f"{summary['total']}"
    )

    print(
        f"passed      : "
        f"{summary['passed']}"
    )

    print(
        f"failed      : "
        f"{summary['failed']}"
    )

    print(
        f"warnings    : "
        f"{summary['warnings']}"
    )

    print(
        f"skipped     : "
        f"{summary['skipped']}"
    )

    overall_status = (
        "PASS"
        if summary["failed"] == 0
        else "FAIL"
    )

    print(
        f"\nOVERALL STATUS: "
        f"{overall_status}"
    )

    print(
        "\nConnecting to PostgreSQL..."
    )

    with psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    ) as conn:

        run_id = create_run(
            conn,
            metadata,
            summary,
        )

        save_test_results(
            conn,
            run_id,
            results,
        )

        save_failures(
            conn,
            run_id,
            results,
        )

        conn.commit()

        print(
            f"\nSaved monitoring run ID: "
            f"{run_id}"
        )

        print(
            f"Saved test results: "
            f"{len(results)}"
        )

        print(
            f"Saved failures: "
            f"{summary['failed']}"
        )

    print(
        "\nMonitoring run completed successfully."
    )

    print("=" * 70)

    return 0


if __name__ == "__main__":
    sys.exit(main())
