import json
import os
import sys
from pathlib import Path

import psycopg

# Handle various import scenarios: package, script, Airflow DAG
try:
    from .ollama_client import ask_ollama
except (ImportError, ValueError):
    try:
        from ollama_client import ask_ollama
    except ImportError:
        # Add AI directory to path for Airflow DAG execution
        ai_dir = Path(__file__).parent
        if str(ai_dir) not in sys.path:
            sys.path.insert(0, str(ai_dir))
        from ollama_client import ask_ollama


PROJECT_ROOT = Path(__file__).resolve().parents[4]

DBT_PROJECT = (
    PROJECT_ROOT
    / "src"
    / "main"
    / "data-engineering"
    / "dbt"
    / "dataguard"
)

DBT_RESULTS = (
    DBT_PROJECT
    / "target"
    / "run_results.json"
)

# Prefer project reports path when writable, otherwise use /tmp
_candidate_report = (
    PROJECT_ROOT
    / "src"
    / "main"
    / "data-engineering"
    / "reports"
    / "ai"
    / "latest_dq_analysis.md"
)
if _candidate_report.parent.exists() and os.access(str(_candidate_report.parent), os.W_OK):
    AI_REPORT = _candidate_report
else:
    AI_REPORT = Path(os.getenv("DATAGUARD_AI_REPORT", "/tmp/latest_dq_analysis.md"))


DB_HOST = os.getenv("DATAGUARD_DB_HOST", "localhost")
DB_PORT = os.getenv("DATAGUARD_DB_PORT", "5432")
DB_NAME = os.getenv("DATAGUARD_DB_NAME", "dataguard")
DB_USER = os.getenv("DATAGUARD_DB_USER", "dataguard")
DB_PASSWORD = os.getenv("DATAGUARD_DB_PASSWORD", "dataguard123")


def load_results():
    # Try the canonical path first, then fallback to known alternate locations
    candidates = [
        DBT_RESULTS,
        Path('/opt/airflow/dags') / 'dbt' / 'dataguard' / 'target' / 'run_results.json',
        Path('/opt/project') / 'src' / 'main' / 'data-engineering' / 'dbt' / 'dataguard' / 'target' / 'run_results.json',
    ]

    for path in candidates:
        if path and path.exists():
            with path.open('r', encoding='utf-8') as file:
                return json.load(file)

    raise FileNotFoundError(
        f"dbt run_results.json not found in candidates: {candidates}"
    )


def extract_failures(data):
    failures = []

    for result in data.get("results", []):
        status = (result.get("status") or "").lower()

        if status not in ("fail", "error"):
            continue

        unique_id = result.get("unique_id", "")
        test_name = unique_id.split(".")[-1] if unique_id else None

        failures.append(
            {
                "unique_id": unique_id,
                "status": result.get("status"),
                "message": result.get("message"),
                "execution_time": result.get("execution_time"),
                "failures": result.get("failures"),
                "compiled_path": result.get("compiled_path"),
                "compiled_code": result.get("compiled_code"),
                "original_file_path": result.get("original_file_path"),
                "name": test_name or result.get("name"),
            }
        )

    return failures


def load_compiled_sql(failure):
    compiled_code = failure.get("compiled_code")

    if compiled_code:
        return compiled_code

    compiled_path = failure.get("compiled_path")

    if not compiled_path:
        return None

    path = Path(compiled_path)

    if not path.is_absolute():
        path = DBT_PROJECT / path

    if not path.exists():
        return None

    return path.read_text(encoding="utf-8")


def execute_test_sql(sql):
    if not sql:
        return {
            "error": "Compiled SQL was not available.",
            "rows": [],
        }

    cleaned = sql.strip().lower()

    if not (
        cleaned.startswith("select")
        or cleaned.startswith("with")
    ):
        return {
            "error": "Refused to execute non-read-only test SQL.",
            "rows": [],
        }

    try:
        with psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
        ) as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql)

                columns = [
                    description.name
                    for description in cursor.description
                ]

                raw_rows = cursor.fetchall()

                rows = [
                    dict(zip(columns, row))
                    for row in raw_rows
                ]

                return {
                    "error": None,
                    "rows": rows[:20],
                    "row_count": len(rows),
                }

    except Exception as exc:
        return {
            "error": str(exc),
            "rows": [],
        }


def enrich_failures(failures):
    enriched = []

    for failure in failures:
        item = dict(failure)

        sql = load_compiled_sql(failure)
        item["compiled_sql"] = sql

        evidence = execute_test_sql(sql)

        item["evidence"] = evidence

        enriched.append(item)

    return enriched


def build_prompt(metadata, failures):
    return f"""
You are DataGuard AI, an expert data-quality analyst.

Analyze the following REAL dbt data-quality failures.

DBT VERSION:
{metadata.get("dbt_version")}

INVOCATION ID:
{metadata.get("invocation_id")}

FAILURES WITH DATABASE EVIDENCE:
{json.dumps(failures, indent=2, default=str)}

For every failure provide:

1. Failure
2. Exact affected row count
3. Actual affected values, when available
4. What the failure means
5. Likely root cause
6. Business/data impact
7. Recommended investigation
8. Recommended remediation

Important rules:

- Treat database evidence as factual.
- Do not invent values.
- Do not confuse NULL with non-NULL.
- If the evidence contains a NULL value, explicitly say that the value is NULL.
- If an email is invalid, identify the actual invalid value when provided.
- Clearly distinguish facts from hypotheses.
- Do not claim that any data was modified.
- Do not execute or suggest destructive SQL automatically.
- Keep recommendations practical.
- Prefer specific explanations over generic advice.

Return a professional DataGuard AI report.
"""


def main():
    data = load_results()

    metadata = data.get("metadata", {})
    failures = extract_failures(data)

    if not failures:
        report = """# DataGuard AI Analysis

## Status

PASS

No failed dbt data-quality tests were detected.
"""
    else:
        print()
        print("## DATAGUARD AI")
        print("-" * 60)
        print("Collecting database evidence for failed tests...")
        print()

        enriched_failures = enrich_failures(failures)

        for failure in enriched_failures:
            evidence = failure.get("evidence", {})

            print(
                f"Test: {failure.get('name')}"
            )
            print(
                f"Rows returned: "
                f"{evidence.get('row_count', 0)}"
            )

        prompt = build_prompt(
            metadata,
            enriched_failures,
        )

        print()
        print("Sending DQ failures and database evidence")
        print("to local Ollama model...")
        print()

        analysis = ask_ollama(prompt)

        report = f"""# DataGuard AI Analysis

## Run

- dbt version: {metadata.get("dbt_version")}
- invocation: {metadata.get("invocation_id")}
- failures: {len(failures)}
- AI model: qwen2.5:7b
- AI provider: Ollama (local)

## Database Evidence

"""

        for failure in enriched_failures:
            evidence = failure.get("evidence", {})

            report += f"""
### {failure.get("name")}

- Test ID: {failure.get("unique_id")}
- Status: {failure.get("status")}
- Affected rows: {evidence.get("row_count", 0)}

"""

            if evidence.get("error"):
                report += (
                    f"- Evidence query error: "
                    f"{evidence.get('error')}\n"
                )
            else:
                rows = evidence.get("rows", [])

                if rows:
                    report += "Affected records:\n\n"
                    report += "```json\n"
                    report += json.dumps(
                        rows,
                        indent=2,
                        default=str,
                    )
                    report += "\n```\n"
                else:
                    report += "No affected records returned.\n"

        report += f"""

## AI Diagnosis

{analysis}
"""

    AI_REPORT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with AI_REPORT.open(
        "w",
        encoding="utf-8",
    ) as file:
        file.write(report)

    print(report)

    print()
    print("AI report saved to:")
    print(AI_REPORT)


if __name__ == "__main__":
    main()
