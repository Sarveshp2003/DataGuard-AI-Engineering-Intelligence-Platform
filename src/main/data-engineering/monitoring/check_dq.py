import os
import psycopg

DB_HOST = os.getenv("DATAGUARD_DB_HOST", "localhost")
DB_PORT = int(os.getenv("DATAGUARD_DB_PORT", "5432"))
DB_NAME = os.getenv("DATAGUARD_DB_NAME", "dataguard")
DB_USER = os.getenv("DATAGUARD_DB_USER", "postgres")
DB_PASSWORD = os.getenv("DATAGUARD_DB_PASSWORD")

print("=" * 70)
print("DATAGUARD AI - DQ DATABASE VERIFICATION")
print("=" * 70)

print()
print("Database:")
print(f"Host     : {DB_HOST}")
print(f"Port     : {DB_PORT}")
print(f"Database : {DB_NAME}")
print(f"User     : {DB_USER}")

if not DB_PASSWORD:
    print()
    print("ERROR: DATAGUARD_DB_PASSWORD is not set.")
    print()
    print("Run:")
    print('$env:DATAGUARD_DB_PASSWORD="YOUR_DATABASE_PASSWORD"')
    raise SystemExit(1)

conn = psycopg.connect(
    host=DB_HOST,
    port=DB_PORT,
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
)

cur = conn.cursor()

print()
print("LATEST DQ RUN")
print("-" * 70)

cur.execute("""
    SELECT
        run_id,
        total_tests,
        passed_tests,
        failed_tests,
        warning_tests,
        skipped_tests,
        overall_status
    FROM dq_runs
    ORDER BY started_at DESC
    LIMIT 1
""")

run = cur.fetchone()

if run:
    print(f"Run ID       : {run[0]}")
    print(f"Total tests  : {run[1]}")
    print(f"Passed       : {run[2]}")
    print(f"Failed       : {run[3]}")
    print(f"Warnings     : {run[4]}")
    print(f"Skipped      : {run[5]}")
    print(f"Status       : {run[6]}")
else:
    print("No DQ runs found.")

print()
print("DQ TEST RESULTS")
print("-" * 70)

cur.execute("""
    SELECT status, COUNT(*)
    FROM dq_test_results
    GROUP BY status
    ORDER BY status
""")

for status, count in cur.fetchall():
    print(f"{status:10} : {count}")

print()
print("DQ FAILURES")
print("-" * 70)

cur.execute("""
    SELECT
        model_name,
        column_name,
        failure_type,
        failure_count
    FROM dq_failures WHERE run_id = %s
    
    LIMIT 10
""", (run[0],))

failures = cur.fetchall()

if failures:
    for row in failures:
        print(
            f"Model={row[0]} | "
            f"Column={row[1]} | "
            f"Type={row[2]} | "
            f"Count={row[3]}"
        )
else:
    print("No failures found.")

print()
print("=" * 70)
print("VALIDATION")
print("=" * 70)

if run:
    expected = (32, 20, 2, 0, 10, "FAIL")

    actual = (
        run[1],
        run[2],
        run[3],
        run[4],
        run[5],
        run[6],
    )

    if actual == expected:
        print("SUCCESS: DQ SUMMARY IS CORRECT")
        print()
        print("32 total")
        print("20 passed")
        print("2 failed")
        print("0 warnings")
        print("10 skipped")
        print("Overall status: FAIL")
    else:
        print("ERROR: DQ SUMMARY DOES NOT MATCH")
        print()
        print("Actual  :", actual)
        print("Expected:", expected)

cur.close()
conn.close()
