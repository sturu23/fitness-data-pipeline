from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
from typing import Callable

sys.path.append("/opt/airflow")

from extractors import extractor
from transformers import transformer
from loaders import loader


default_args = {
    "owner": "airflow",
    "depends_on_past": False
}


def run_etl(extract: Callable, transform: Callable, load: Callable):
    """Generic ETL runner"""
    df = extract()
    df = transform(df)
    load(df)


with DAG(
    dag_id="fitness_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["etl", "fitness"],
) as dag:

    daily_activity_task = PythonOperator(
        task_id="daily_activity_etl",
        python_callable=run_etl,
        op_kwargs={
            "extract": extractor.extract_daily_activity,
            "transform": transformer.transform_daily_activity,
            "load": loader.load_daily_activity,
        },
    )

    sleep_day_task = PythonOperator(
        task_id="sleep_day_etl",
        python_callable=run_etl,
        op_kwargs={
            "extract": extractor.extract_sleep_day,
            "transform": transformer.transform_sleep_day,
            "load": loader.load_sleep_day,
        },
    )

    weight_log_info_task = PythonOperator(
        task_id="weight_log_info_etl",
        python_callable=run_etl,
        op_kwargs={
            "extract": extractor.extract_weight_log_info,
            "transform": transformer.transform_weight_log_info,
            "load": loader.load_weight_log_info,
        },
    )

    hourly_calories_task = PythonOperator(
        task_id="hourly_calories_etl",
        python_callable=run_etl,
        op_kwargs={
            "extract": extractor.extract_hourly_calories,
            "transform": transformer.transform_hourly_calories,
            "load": loader.load_hourly_calories,
        },
    )

    (
        daily_activity_task
        >> sleep_day_task
        >> weight_log_info_task
        >> hourly_calories_task
    )