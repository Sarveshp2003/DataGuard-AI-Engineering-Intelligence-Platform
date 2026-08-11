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
SELECT
    run_id,
    started_at,
    total_tests,
    passed_tests,
    failed_tests,
    warning_tests,
    skipped_tests,
    overall_status
FROM dq_runs
ORDER BY started_at DESC
LIMIT 5
""")

for row in cur.fetchall():
    print(row)

cur.close()
conn.close()
