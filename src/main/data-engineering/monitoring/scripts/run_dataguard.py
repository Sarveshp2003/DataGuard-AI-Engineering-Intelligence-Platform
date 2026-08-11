from pathlib import Path
import subprocess
import sys


# ============================================================
# DATAGUARD AI - AUTOMATED DQ PIPELINE
# ============================================================

# Hardcoded project root.
# This avoids filesystem-depth/path-resolution problems.

PROJECT_ROOT = Path(r"E:\dataguard-ai")

DBT_PROJECT = (
    PROJECT_ROOT
    / "src"
    / "main"
    / "data-engineering"
    / "dbt"
    / "dataguard"
)

DBT_EXECUTABLE = PROJECT_ROOT / ".venv" / "Scripts" / "dbt.exe"

MONITORING_SERVICE = (
    PROJECT_ROOT
    / "src"
    / "main"
    / "data-engineering"
    / "monitoring"
    / "monitoring_service.py"
)


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 60)
    print("DATAGUARD AI - AUTOMATED DQ PIPELINE")
    print("=" * 60)
    print()

    print("Project root:")
    print(PROJECT_ROOT)
    print()

    print("dbt project:")
    print(DBT_PROJECT)
    print()

    print("Monitoring service:")
    print(MONITORING_SERVICE)
    print()

    # --------------------------------------------------------
    # Validate paths
    # --------------------------------------------------------

    if not PROJECT_ROOT.exists():
        print("ERROR: Project root not found.")
        print(PROJECT_ROOT)
        return 1

    if not DBT_PROJECT.exists():
        print("ERROR: dbt project directory not found.")
        print(DBT_PROJECT)
        return 1

    if not MONITORING_SERVICE.exists():
        print("ERROR: Monitoring service not found.")
        print(MONITORING_SERVICE)
        return 1

    # --------------------------------------------------------
    # STEP 1 - dbt build
    # --------------------------------------------------------

    print("STEP 1 - Running dbt build")
    print("-" * 60)

    dbt_result = subprocess.run(
        [str(DBT_EXECUTABLE), "build"],
        cwd=DBT_PROJECT,
    )

    dbt_exit_code = dbt_result.returncode

    # --------------------------------------------------------
    # IMPORTANT:
    # dbt can fail because DQ tests failed.
    # We still process run_results.json.
    # --------------------------------------------------------

    if dbt_exit_code != 0:
        print()
        print("WARNING: dbt build failed.")
        print(
            "Continuing to monitoring service so "
            "DQ failures are recorded."
        )

    # --------------------------------------------------------
    # STEP 2 - Monitoring service
    # --------------------------------------------------------

    print()
    print("STEP 2 - Processing dbt results")
    print("-" * 60)

    monitoring_result = subprocess.run(
        [
            sys.executable,
            str(MONITORING_SERVICE),
        ],
        cwd=PROJECT_ROOT,
    )

    monitoring_exit_code = monitoring_result.returncode

    if monitoring_exit_code != 0:
        print()
        print("ERROR: Monitoring service failed.")
        print(
            f"Exit code: {monitoring_exit_code}"
        )
        return monitoring_exit_code

    # --------------------------------------------------------
    # STEP 3 - DataGuard AI Analysis
    # --------------------------------------------------------

    print()
    print("STEP 3 - DataGuard AI Analysis")
    print("-" * 60)

    AI_ANALYZER = (
        PROJECT_ROOT
        / "src"
        / "main"
        / "data-engineering"
        / "ai"
        / "ai_analyzer.py"
    )

    if not AI_ANALYZER.exists():
        print()
        print("WARNING: DataGuard AI analyzer not found.")
        print(AI_ANALYZER)
        ai_exit_code = 1
    else:
        ai_result = subprocess.run(
            [
                sys.executable,
                str(AI_ANALYZER),
            ],
            cwd=PROJECT_ROOT,
        )

        ai_exit_code = ai_result.returncode

        if ai_exit_code != 0:
            print()
            print("WARNING: DataGuard AI analysis failed.")
            print(f"AI exit code: {ai_exit_code}")
            print("Continuing with the original dbt status.")
        else:
            print()
            print("DataGuard AI analysis completed successfully.")
            print("AI model: qwen2.5:7b")
            print("AI provider: Ollama (local)")

    # --------------------------------------------------------
    # FINAL STATUS
    # --------------------------------------------------------

    print()

    if dbt_exit_code != 0:
        print("=" * 60)
        print("DATAGUARD PIPELINE COMPLETED WITH DQ FAILURES")
        print("=" * 60)
        print()
        print(
            "dbt detected one or more failed data-quality tests."
        )
        print(
            "The monitoring service successfully recorded "
            "the dbt results in PostgreSQL."
        )
        print()
        print(
            f"dbt exit code: {dbt_exit_code}"
        )
        print(
            "monitoring exit code: 0"
        )

        # DQ failures are expected monitoring results, not pipeline errors.
        return 0

    print("=" * 60)
    print("DATAGUARD PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())

