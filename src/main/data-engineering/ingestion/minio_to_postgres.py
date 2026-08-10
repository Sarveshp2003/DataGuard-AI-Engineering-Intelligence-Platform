import os
from pathlib import Path
from datetime import datetime
from decimal import Decimal

import psycopg2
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


def get_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.getenv(
            "POSTGRES_DATABASE",
            "dataguard",
        ),
        user=os.getenv(
            "POSTGRES_USER",
            "postgres",
        ),
        password=os.getenv(
            "POSTGRES_PASSWORD",
            "",
        ),
    )


def create_staging_schema(connection) -> None:

    with connection.cursor() as cursor:

        cursor.execute(
            "CREATE SCHEMA IF NOT EXISTS staging"
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS staging.customers (
                id BIGINT,
                first_name VARCHAR(100),
                last_name VARCHAR(100),
                email VARCHAR(255),
                phone VARCHAR(30),
                city VARCHAR(100),
                state VARCHAR(100),
                country VARCHAR(100),
                created_at TIMESTAMP,
                updated_at TIMESTAMP,
                loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS staging.products (
                id BIGINT,
                product_name VARCHAR(255),
                category VARCHAR(100),
                price NUMERIC(12,2),
                stock_quantity INTEGER,
                created_at TIMESTAMP,
                updated_at TIMESTAMP,
                loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS staging.orders (
                id BIGINT,
                customer_id BIGINT,
                order_date TIMESTAMP,
                status VARCHAR(50),
                total_amount NUMERIC(12,2),
                created_at TIMESTAMP,
                updated_at TIMESTAMP,
                loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS staging.order_items (
                id BIGINT,
                order_id BIGINT,
                product_id BIGINT,
                quantity INTEGER,
                unit_price NUMERIC(12,2),
                total_price NUMERIC(12,2),
                loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS staging.payments (
                id BIGINT,
                order_id BIGINT,
                payment_method VARCHAR(50),
                payment_status VARCHAR(50),
                amount NUMERIC(12,2),
                transaction_date TIMESTAMP,
                loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

    connection.commit()


def clear_staging_table(
    connection,
    table_name: str,
) -> None:

    with connection.cursor() as cursor:

        cursor.execute(
            f"TRUNCATE TABLE staging.{table_name}"
        )

    connection.commit()


def load_customers(connection, records):

    sql = """
        INSERT INTO staging.customers (
            id,
            first_name,
            last_name,
            email,
            phone,
            city,
            state,
            country,
            created_at,
            updated_at
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """

    rows = [
        (
            record.get("id"),
            record.get("first_name"),
            record.get("last_name"),
            record.get("email"),
            record.get("phone"),
            record.get("city"),
            record.get("state"),
            record.get("country"),
            record.get("created_at"),
            record.get("updated_at"),
        )
        for record in records
    ]

    with connection.cursor() as cursor:
        cursor.executemany(sql, rows)

    connection.commit()


def load_products(connection, records):

    sql = """
        INSERT INTO staging.products (
            id,
            product_name,
            category,
            price,
            stock_quantity,
            created_at,
            updated_at
        )
        VALUES (
            %s, %s, %s, %s,
            %s, %s, %s
        )
    """

    rows = [
        (
            record.get("id"),
            record.get("product_name"),
            record.get("category"),
            record.get("price"),
            record.get("stock_quantity"),
            record.get("created_at"),
            record.get("updated_at"),
        )
        for record in records
    ]

    with connection.cursor() as cursor:
        cursor.executemany(sql, rows)

    connection.commit()


def load_orders(connection, records):

    sql = """
        INSERT INTO staging.orders (
            id,
            customer_id,
            order_date,
            status,
            total_amount,
            created_at,
            updated_at
        )
        VALUES (
            %s, %s, %s, %s,
            %s, %s, %s
        )
    """

    rows = [
        (
            record.get("id"),
            record.get("customer_id"),
            record.get("order_date"),
            record.get("status"),
            record.get("total_amount"),
            record.get("created_at"),
            record.get("updated_at"),
        )
        for record in records
    ]

    with connection.cursor() as cursor:
        cursor.executemany(sql, rows)

    connection.commit()


def load_order_items(connection, records):

    sql = """
        INSERT INTO staging.order_items (
            id,
            order_id,
            product_id,
            quantity,
            unit_price,
            total_price
        )
        VALUES (
            %s, %s, %s,
            %s, %s, %s
        )
    """

    rows = [
        (
            record.get("id"),
            record.get("order_id"),
            record.get("product_id"),
            record.get("quantity"),
            record.get("unit_price"),
            record.get("total_price"),
        )
        for record in records
    ]

    with connection.cursor() as cursor:
        cursor.executemany(sql, rows)

    connection.commit()


def load_payments(connection, records):

    sql = """
        INSERT INTO staging.payments (
            id,
            order_id,
            payment_method,
            payment_status,
            amount,
            transaction_date
        )
        VALUES (
            %s, %s, %s,
            %s, %s, %s
        )
    """

    rows = [
        (
            record.get("id"),
            record.get("order_id"),
            record.get("payment_method"),
            record.get("payment_status"),
            record.get("amount"),
            record.get("transaction_date"),
        )
        for record in records
    ]

    with connection.cursor() as cursor:
        cursor.executemany(sql, rows)

    connection.commit()


LOADERS = {
    "customers": load_customers,
    "products": load_products,
    "orders": load_orders,
    "order_items": load_order_items,
    "payments": load_payments,
}


def main() -> None:

    print("=" * 60)
    print("DataGuard AI - MinIO to PostgreSQL")
    print("=" * 60)

    storage = MinioStorage()
    connection = get_connection()

    try:

        print()
        print("Creating staging schema...")

        create_staging_schema(connection)

        print("Staging schema ready.")

        for table_name in TABLES:

            object_name = (
                f"processed/mysql/{table_name}.json"
            )

            print()
            print(
                f"Loading: {table_name}"
            )

            records = storage.download_json(
                BUCKET_NAME,
                object_name,
            )

            print(
                f"Records read from MinIO: "
                f"{len(records)}"
            )

            clear_staging_table(
                connection,
                table_name,
            )

            loader = LOADERS[table_name]

            loader(
                connection,
                records,
            )

            print(
                f"Loaded {len(records)} "
                f"records into "
                f"staging.{table_name}"
            )

        print()
        print("=" * 60)
        print("MINIO → POSTGRESQL COMPLETED")
        print("=" * 60)

    finally:
        connection.close()


if __name__ == "__main__":
    main()