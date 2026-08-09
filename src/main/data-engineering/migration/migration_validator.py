from typing import Dict, List

import pandas as pd


class MigrationValidator:
    TABLES = [
        "customers",
        "products",
        "orders",
        "order_items",
        "payments",
    ]

    def validate(
        self,
        source_tables: Dict[str, pd.DataFrame],
        target_tables: Dict[str, pd.DataFrame],
    ) -> Dict:
        results = {}

        for table in self.TABLES:
            source = source_tables.get(table)
            target = target_tables.get(table)

            if source is None:
                results[table] = {
                    "status": "FAILED",
                    "reason": "Source table missing",
                }
                continue

            if target is None:
                results[table] = {
                    "status": "FAILED",
                    "reason": "Target table missing",
                }
                continue

            source_count = len(source)
            target_count = len(target)

            # Validate that target has at least all source data
            if target_count < source_count:
                results[table] = {
                    "status": "FAILED",
                    "source_count": source_count,
                    "target_count": target_count,
                    "reason": f"Target missing {source_count - target_count} rows",
                }
                continue

            results[table] = {
                "status": "PASSED",
                "source_count": source_count,
                "target_count": target_count,
            }

        return results

    def overall_status(self, results: Dict) -> str:
        for result in results.values():
            if result["status"] != "PASSED":
                return "FAILED"

        return "PASSED"