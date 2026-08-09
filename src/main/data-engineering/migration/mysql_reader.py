import os
from typing import Dict
from pathlib import Path
from dotenv import load_dotenv

import mysql.connector
import pandas as pd
from sqlalchemy import create_engine

load_dotenv(Path(__file__).parent.parent / ".env")


class MySQLReader:
    TABLES = [
        "customers",
        "products",
        "orders",
        "order_items",
        "payments",
    ]

    def __init__(self):
        self.host = os.getenv("MYSQL_HOST", "localhost")
        self.port = int(os.getenv("MYSQL_PORT", "3307"))
        self.database = os.getenv("MYSQL_DATABASE", "dataguard_legacy")
        self.username = os.getenv("MYSQL_USER", "root")
        self.password = os.getenv("MYSQL_PASSWORD", "")
        from sqlalchemy import create_engine
        self.connection_string = f"mysql+mysqlconnector://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
        self.engine = create_engine(self.connection_string, pool_pre_ping=True)

    def _get_connection(self):
        return mysql.connector.connect(
            host=self.host,
            port=self.port,
            database=self.database,
            user=self.username,
            password=self.password,
        )

    def read_table(self, table_name: str) -> pd.DataFrame:
        if table_name not in self.TABLES:
            raise ValueError(f"Unsupported table: {table_name}")

        query = f"SELECT * FROM `{table_name}`"
        return pd.read_sql(query, self.engine)

    def read_all_tables(self) -> Dict[str, pd.DataFrame]:
        return {
            table: self.read_table(table)
            for table in self.TABLES
        }