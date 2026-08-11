from pathlib import Path

p = Path(".\check_dq.py")
s = p.read_text()

s = s.replace(
'''FROM dq_failures WHERE run_id = %s

LIMIT 10
''',
'''FROM dq_failures
WHERE run_id = %s
ORDER BY detected_at DESC
LIMIT 10
'''
)

s = s.replace(
'''LIMIT 10
""")

failures = cur.fetchall()
''',
'''LIMIT 10
""", (run[0],))

failures = cur.fetchall()
'''
)

p.write_text(s)
print("SUCCESS: check_dq.py updated.")
