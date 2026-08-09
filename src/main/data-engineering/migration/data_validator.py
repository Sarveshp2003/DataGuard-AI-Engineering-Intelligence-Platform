from typing import Dict, List

import pandas as pd


class DataValidator:
    REQUIRED_COLUMNS = {
        "customers": [
            "id",
            "first_name",
            "last_name",
            "email",
            "created_at",
        ],
        "products": [
            "id",
            "product_name",
            "price",
            "stock_quantity",
            "created_at",
        ],
        "orders": [
            "id",
            "customer_id",
            "order_date",
            "status",
            "total_amount",
            "created_at",
        ],
        "order_items": [
            "id",
            "order_id",
            "product_id",
            "quantity",
            "unit_price",
            "total_price",
        ],
        "payments": [
            "id",
            "order_id",
        ],
    }

    def validate(self, tables: Dict[str, pd.DataFrame]) -> List[str]:
        errors = []

        for table_name, required_columns in self.REQUIRED_COLUMNS.items():
            if table_name not in tables:
                errors.append(f"Missing table: {table_name}")
                continue

            df = tables[table_name]

            missing_columns = [
                column
                for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                errors.append(
                    f"{table_name}: missing columns {missing_columns}"
                )

        self._validate_primary_keys(tables, errors)
        self._validate_foreign_keys(tables, errors)
        self._validate_nulls(tables, errors)
        self._validate_numeric_values(tables, errors)

        return errors

    def _validate_primary_keys(self, tables, errors):
        for table_name, df in tables.items():
            if "id" not in df.columns:
                continue

            if df["id"].isnull().any():
                errors.append(f"{table_name}: NULL primary key found")

            if df["id"].duplicated().any():
                errors.append(f"{table_name}: duplicate primary key found")

    def _validate_foreign_keys(self, tables, errors):
        if "orders" in tables and "customers" in tables:
            invalid = ~tables["orders"]["customer_id"].isin(
                tables["customers"]["id"]
            )

            if invalid.any():
                errors.append(
                    f"orders: {invalid.sum()} invalid customer_id values"
                )

        if "order_items" in tables and "orders" in tables:
            invalid = ~tables["order_items"]["order_id"].isin(
                tables["orders"]["id"]
            )

            if invalid.any():
                errors.append(
                    f"order_items: {invalid.sum()} invalid order_id values"
                )

        if "order_items" in tables and "products" in tables:
            invalid = ~tables["order_items"]["product_id"].isin(
                tables["products"]["id"]
            )

            if invalid.any():
                errors.append(
                    f"order_items: {invalid.sum()} invalid product_id values"
                )

        if "payments" in tables and "orders" in tables:
            invalid = ~tables["payments"]["order_id"].isin(
                tables["orders"]["id"]
            )

            if invalid.any():
                errors.append(
                    f"payments: {invalid.sum()} invalid order_id values"
                )

    def _validate_nulls(self, tables, errors):
        required_not_null = {
            "customers": [
                "first_name",
                "last_name",
                "email",
                "created_at",
            ],
            "products": [
                "product_name",
                "price",
                "stock_quantity",
                "created_at",
            ],
            "orders": [
                "customer_id",
                "order_date",
                "status",
                "total_amount",
                "created_at",
            ],
            "order_items": [
                "order_id",
                "product_id",
                "quantity",
                "unit_price",
                "total_price",
            ],
        }

        for table_name, columns in required_not_null.items():
            if table_name not in tables:
                continue

            df = tables[table_name]

            for column in columns:
                if column in df.columns and df[column].isnull().any():
                    errors.append(
                        f"{table_name}.{column}: NULL values found"
                    )

    def _validate_numeric_values(self, tables, errors):
        if "products" in tables:
            products = tables["products"]

            if (products["price"] < 0).any():
                errors.append("products.price: negative values found")

            if (products["stock_quantity"] < 0).any():
                errors.append(
                    "products.stock_quantity: negative values found"
                )

        if "orders" in tables:
            orders = tables["orders"]

            if (orders["total_amount"] < 0).any():
                errors.append(
                    "orders.total_amount: negative values found"
                )

        if "order_items" in tables:
            items = tables["order_items"]

            if (items["quantity"] <= 0).any():
                errors.append(
                    "order_items.quantity: values must be greater than zero"
                )

            if (items["unit_price"] < 0).any():
                errors.append(
                    "order_items.unit_price: negative values found"
                )

            if (items["total_price"] < 0).any():
                errors.append(
                    "order_items.total_price: negative values found"
                )