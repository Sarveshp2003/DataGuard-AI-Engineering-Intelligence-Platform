import os
from pathlib import Path
from dotenv import load_dotenv
import mysql.connector
import psycopg

load_dotenv(Path.cwd() / ".env")

print("Checking data counts in both databases...\n")

# Check MySQL
try:
    mysql_conn = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        port=int(os.getenv("MYSQL_PORT")),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )
    
    cursor = mysql_conn.cursor()
    print("MySQL Database:")
    tables = ["customers", "products", "orders", "order_items", "payments"]
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"  {table}: {count} rows")
    
    cursor.close()
    mysql_conn.close()
except Exception as e:
    print(f"MySQL error: {e}")

print()

# Check PostgreSQL
try:
    pg_conn = psycopg.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=int(os.getenv("POSTGRES_PORT")),
        dbname=os.getenv("POSTGRES_DATABASE"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )
    
    pg_cursor = pg_conn.cursor()
    print("PostgreSQL Database:")
    for table in tables:
        pg_cursor.execute(f'SELECT COUNT(*) FROM "{table}"')
        count = pg_cursor.fetchone()[0]
        print(f"  {table}: {count} rows")
    
    pg_cursor.close()
    pg_conn.close()
except Exception as e:
    print(f"PostgreSQL error: {e}")
