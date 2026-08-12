import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from validation.migration_validator import run_quality_checks


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Expected a JSON file path")

    payload_path = Path(sys.argv[1])
    with payload_path.open("r", encoding="utf-8-sig") as handle:
        payload = json.load(handle)

    report = run_quality_checks(payload, required_columns=["id", "first_name", "email"], key_columns=["id"])
    print(json.dumps(report))


if __name__ == "__main__":
    main()
