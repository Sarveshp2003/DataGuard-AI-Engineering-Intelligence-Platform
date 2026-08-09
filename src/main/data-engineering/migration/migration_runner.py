import os
import sys
from migration.mysql_reader import MySQLReader
from migration.postgres_reader import PostgreSQLReader
from migration.data_validator import DataValidator
from migration.data_migrator import DataMigrator
from migration.migration_validator import MigrationValidator
from migration.report_generator import ReportGenerator
from migration.reconciler import compare_all as reconciler_compare_all

def main():
    print("========================================")
    print(" DataGuard Migration Validation")
    print("========================================")

    print("\n[1/5] Reading MySQL source data...")

    try:
        mysql_reader = MySQLReader()
        source_tables = mysql_reader.read_all_tables()
    except Exception as e:
        print(f"ERROR: Failed to connect to MySQL database")
        print(f"Details: {str(e)}")
        print("\nPlease ensure:")
        print(f"  - MySQL server is running and accessible at {os.getenv('MYSQL_HOST', 'localhost')}:{os.getenv('MYSQL_PORT', '3307')}")
        print(f"  - Database '{os.getenv('MYSQL_DATABASE', 'dataguard_legacy')}' exists")
        print(f"  - Credentials in .env file are correct")
        sys.exit(1)

    for table, dataframe in source_tables.items():
        print(f"  {table}: {len(dataframe)} rows")

    print("\n[2/5] Validating source data...")

    data_validator = DataValidator()
    validation_errors = data_validator.validate(source_tables)

    if validation_errors:
        print("Source validation FAILED:")

        for error in validation_errors:
            print(f"  - {error}")

        sys.exit(1)

    print("Source validation PASSED")

    print("\n[3/5] Migrating data to PostgreSQL...")

    try:
        data_migrator = DataMigrator()
        data_migrator.migrate(source_tables)
    except Exception as e:
        print(f"ERROR: Failed to migrate data to PostgreSQL")
        print(f"Details: {str(e)}")
        sys.exit(1)

    print("\n[4/5] Reading PostgreSQL target data...")

    try:
        postgres_reader = PostgreSQLReader()
        target_tables = postgres_reader.read_all_tables()
    except Exception as e:
        print(f"ERROR: Failed to connect to PostgreSQL database")
        print(f"Details: {str(e)}")
        print("\nPlease ensure:")
        print(f"  - PostgreSQL server is running and accessible at {os.getenv('POSTGRES_HOST', 'localhost')}:{os.getenv('POSTGRES_PORT', '5432')}")
        print(f"  - Database '{os.getenv('POSTGRES_DATABASE', 'dataguard')}' exists")
        print(f"  - Credentials in .env file are correct")
        sys.exit(1)

    for table, dataframe in target_tables.items():
        print(f"  {table}: {len(dataframe)} rows")

    # Row-level reconciliation
    recon_results = reconciler_compare_all(source_tables, target_tables)
    issues = {t: r for t, r in recon_results.items() if r.get("mismatched_count") or r.get("missing_in_target_count")}
    extras = {t: r for t, r in recon_results.items() if r.get("extra_in_target_count")}
    recon_issues_found = False
    if issues:
        print("\n[4.5/5] Row-level reconciliation issues found:")
        for t, r in issues.items():
            print(f"  {t}: missing={r['missing_in_target_count']} mismatched={r['mismatched_count']} extra={r['extra_in_target_count']}")
        recon_issues_found = True

    if extras:
        print("\n[4.6/5] Extra rows present in target (warning):")
        for t, r in extras.items():
            if r.get('extra_in_target_count'):
                print(f"  {t}: extra={r['extra_in_target_count']} (sample: {r.get('extra_sample')})")

    print("\n[5/5] Comparing source and target...")

    migration_validator = MigrationValidator()

    results = migration_validator.validate(
        source_tables,
        target_tables,
    )

    overall_status = migration_validator.overall_status(results)
    if 'recon_issues_found' in locals() and recon_issues_found:
        overall_status = "FAILED"

    for table, result in results.items():
        status = result["status"]

        if status == "PASSED":
            print(
                f"  {table}: PASSED "
                f"({result['source_count']} rows)"
            )
        else:
            print(
                f"  {table}: FAILED - "
                f"{result.get('reason')}"
            )

    report_generator = ReportGenerator()

    migration_payload = {
        "table_results": results,
        "reconciliation": recon_results,
    }

    report_path = report_generator.generate(
        validation_errors,
        migration_payload,
        overall_status,
    )

    print("\n========================================")
    print(f"Migration validation: {overall_status}")
    print(f"Report: {report_path}")
    print("========================================")

if __name__ == "__main__":
    main()
