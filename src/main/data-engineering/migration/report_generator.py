import json
import os
from datetime import datetime

class ReportGenerator:

    def __init__(self, output_directory="reports"):
        self.output_directory = output_directory

    def generate(
        self,
        validation_errors,
        migration_results,
        overall_status,
    ):
        os.makedirs(
            self.output_directory,
            exist_ok=True,
        )

        report = {
            "generated_at": datetime.now().isoformat(),
            "status": overall_status,
            "source_validation": {
                "status": (
                    "PASSED"
                    if not validation_errors
                    else "FAILED"
                ),
                "errors": validation_errors,
            },
            "migration_validation": migration_results,
        }

        file_path = os.path.join(
            self.output_directory,
            "migration_report.json",
        )

        with open(
            file_path,
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                report,
                file,
                indent=4,
                default=str,
            )

        return file_path

