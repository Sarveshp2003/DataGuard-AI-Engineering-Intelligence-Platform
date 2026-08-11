import psycopg

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="dataguard",
    user="dataguard",
    password="dataguard123",
)

cur = conn.cursor()

cur.execute("""
    SELECT column_name, data_type
    FROM information_schema.columns
    WHERE table_name = 'dq_failures'
    ORDER BY ordinal_position
""")

for row in cur.fetchall():
    print(row)

cur.close()
conn.close()
