import pandas as pd
import psycopg


class DataMigrator:

    TABLE_ORDER = [
        "customers",
        "products",
        "orders",
        "order_items",
        "payments",
    ]

    COLUMNS = {
        "customers": [
            "id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "city",
            "state",
            "country",
            "created_at",
            "updated_at",
        ],
        "products": [
            "id",
            "product_name",
            "category",
            "price",
            "stock_quantity",
            "created_at",
            "updated_at",
        ],
        "orders": [
            "id",
            "customer_id",
            "order_date",
            "status",
            "total_amount",
            "created_at",
            "updated_at",
        ],
        "order_items": [
            "id",
            "order_id",
            "product_id",
            "quantity",
            "unit_price",
            "total_price",
        ],
        "payments": [
            "id",
            "order_id",
            "payment_method",
            "payment_status",
            "amount",
            "transaction_date",
        ],
    }

    def __init__(self):
        import os

        self.host = os.getenv("POSTGRES_HOST", "localhost")
        self.port = int(os.getenv("POSTGRES_PORT", "5432"))
        self.database = os.getenv("POSTGRES_DATABASE", "dataguard")
        self.username = os.getenv("POSTGRES_USER", "dataguard")
        self.password = os.getenv("POSTGRES_PASSWORD", "dataguard123")

    def _get_connection(self):
        return psycopg.connect(
            host=self.host,
            port=self.port,
            dbname=self.database,
            user=self.username,
            password=self.password,
        )

    def migrate(self, source_tables):
        connection = self._get_connection()

        try:
            with connection.cursor() as cursor:

                for table_name in self.TABLE_ORDER:
                    df = source_tables[table_name]

                    print(
                        f"Migrating {table_name}: "
                        f"{len(df)} rows..."
                    )

                    self._migrate_table(
                        cursor,
                        table_name,
                        df,
                    )

                    print(
                        f"  {table_name}: "
                        f"{len(df)} rows migrated"
                    )

                self._reset_sequences(cursor)

            connection.commit()

            print("\nData migration completed successfully.")

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def _migrate_table(self, cursor, table_name, df):
        columns = self.COLUMNS[table_name]

        column_sql = ", ".join(
            f'"{column}"'
            for column in columns
        )

        placeholders = ", ".join(
            ["%s"] * len(columns)
        )

        update_columns = [
            column
            for column in columns
            if column != "id"
        ]

        update_sql = ", ".join(
            f'"{column}" = EXCLUDED."{column}"'
            for column in update_columns
        )

        sql = f"""
            INSERT INTO "{table_name}"
            ({column_sql})
            VALUES ({placeholders})
            ON CONFLICT ("id") DO NOTHING
        """

        rows = []

        for row in df[columns].itertuples(
            index=False,
            name=None,
        ):
            converted_row = tuple(
                self._convert_value(value)
                for value in row
            )

            rows.append(converted_row)

        if rows:
            cursor.executemany(sql, rows)

    def _convert_value(self, value):
        if pd.isna(value):
            return None

        if isinstance(value, pd.Timestamp):
            return value.to_pydatetime()

        return value

    def _reset_sequences(self, cursor):
        for table_name in self.TABLE_ORDER:
            cursor.execute(
                f"""
                SELECT setval(
                    pg_get_serial_sequence(
                        '"{table_name}"',
                        'id'
                    ),
                    COALESCE(
                        (SELECT MAX(id) FROM "{table_name}"),
                        1
                    ),
                    true
                )
                """
            )