import os
from typing import Dict
from pathlib import Path
from dotenv import load_dotenv

import pandas as pd
import psycopg
from sqlalchemy import create_engine

load_dotenv(Path(__file__).parent.parent / ".env")


class PostgreSQLReader:
    TABLES = [
        "customers",
        "products",
        "orders",
        "order_items",
        "payments",
    ]

    def __init__(self):
        self.host = os.getenv("POSTGRES_HOST", "localhost")
        self.port = int(os.getenv("POSTGRES_PORT", "5432"))
        self.database = os.getenv("POSTGRES_DATABASE", "dataguard")
        self.username = os.getenv("POSTGRES_USER", "dataguard")
        self.password = os.getenv("POSTGRES_PASSWORD", "dataguard123")
        self.connection_string = f"postgresql+psycopg://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
        self.engine = create_engine(self.connection_string, pool_pre_ping=True)

    def _get_connection(self):
        return psycopg.connect(
            host=self.host,
            port=self.port,
            dbname=self.database,
            user=self.username,
            password=self.password,
        )

    def read_table(self, table_name: str) -> pd.DataFrame:
        if table_name not in self.TABLES:
            raise ValueError(f"Unsupported table: {table_name}")

        query = f'SELECT * FROM "{table_name}"'
        return pd.read_sql(query, self.engine)

    def read_all_tables(self) -> Dict[str, pd.DataFrame]:
        return {
            table: self.read_table(table)
            for table in self.TABLES
        }

    def get_table_counts(self) -> Dict[str, int]:
        connection = self._get_connection()

        try:
            counts = {}

            with connection.cursor() as cursor:
                for table in self.TABLES:
                    cursor.execute(
                        f'SELECT COUNT(*) FROM "{table}"'
                    )
                    counts[table] = cursor.fetchone()[0]

            return counts
        finally:
            connection.close()