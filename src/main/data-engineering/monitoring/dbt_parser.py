import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[4]

DBT_RESULTS = (
    PROJECT_ROOT
    / "src"
    / "main"
    / "data-engineering"
    / "dbt"
    / "dataguard"
    / "target"
    / "run_results.json"
)


def load_results():
    if not DBT_RESULTS.exists():
        raise FileNotFoundError(
            f"dbt run_results.json not found: {DBT_RESULTS}"
        )

    with DBT_RESULTS.open("r", encoding="utf-8") as file:
        return json.load(file)


def summarize(data):
    results = data.get("results", [])

    summary = {
        "total": len(results),
        "passed": 0,
        "failed": 0,
        "warned": 0,
        "skipped": 0,
        "other": 0,
    }

    for result in results:
        status = result.get("status", "").lower()

        if status in ("pass", "success"):
            summary["passed"] += 1
        elif status in ("fail", "error"):
            summary["failed"] += 1
        elif status == "warn":
            summary["warned"] += 1
        elif status == "skip":
            summary["skipped"] += 1
        else:
            summary["other"] += 1

    return summary


def main():
    print("=" * 60)
    print("DATAGUARD AI - DBT RESULT PARSER")
    print("=" * 60)

    print("\nReading:")
    print(DBT_RESULTS)

    data = load_results()

    metadata = data.get("metadata", {})
    summary = summarize(data)

    print("\nDBT VERSION:")
    print(metadata.get("dbt_version"))

    print("\nINVOCATION ID:")
    print(metadata.get("invocation_id"))

    print("\nGENERATED AT:")
    print(metadata.get("generated_at"))

    print("\nRESULT SUMMARY:")
    print(f"Total:   {summary['total']}")
    print(f"Passed:  {summary['passed']}")
    print(f"Failed:  {summary['failed']}")
    print(f"Warned:  {summary['warned']}")
    print(f"Skipped: {summary['skipped']}")
    print(f"Other:   {summary['other']}")

    print("\nTEST RESULTS:")

    for result in data.get("results", []):
        print(
            f"{result.get('status', 'unknown'):8} "
            f"{result.get('unique_id', 'unknown')} "
            f"({result.get('execution_time', 0):.3f}s)"
        )

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
