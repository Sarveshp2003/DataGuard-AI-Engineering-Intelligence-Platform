from datetime import datetime, timedelta
from pathlib import Path
from airflow import DAG
from airflow.operators.python import PythonOperator
import sys
sys.path.insert(0, '/opt/project')
sys.path.insert(0, str(Path(__file__).resolve().parent))

DAGS_FOLDER = Path(__file__).resolve().parent

default_args = {
    "owner": "dataguard",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="customer_data_pipeline",
    default_args=default_args,
    description="Customer data pipeline: extract -> validate -> transform -> load -> dbt -> report",
    schedule_interval=None,
    start_date=datetime(2026, 1, 1),
    catchup=False,
    max_active_runs=1,
) as dag:

    # Use PythonOperator to call module main() functions directly
    from ingestion.mysql_to_minio import main as extract_main
    from airflow_task_validate import main as validate_main
    from airflow_task_transform import main as transform_main
    from airflow_task_load import main as load_main
    from airflow_task_run_dbt import main as run_dbt_main
    from ai.ai_analyzer import main as ai_main

    extract = PythonOperator(
        task_id="extract_mysql_to_minio",
        python_callable=extract_main,
    )

    validate = PythonOperator(
        task_id="validate_minio_data",
        python_callable=validate_main,
    )

    transform = PythonOperator(
        task_id="transform_and_store",
        python_callable=transform_main,
    )

    load = PythonOperator(
        task_id="load_minio_to_postgres",
        python_callable=load_main,
    )

    run_dbt = PythonOperator(
        task_id="run_dbt",
        python_callable=run_dbt_main,
    )

    generate_report = PythonOperator(
        task_id="generate_ai_report",
        python_callable=ai_main,
    )

    extract >> validate >> transform >> load >> run_dbt >> generate_report
