from datetime import datetime
from zoneinfo import ZoneInfo
import pendulum
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.timetables.interval import CronDataIntervalTimetable


IST = ZoneInfo("Asia/Kolkata")


def extract_rides(**context):
    data_interval_start = context["data_interval_start"]
    data_interval_end = context["data_interval_end"]

    start_ist = data_interval_start.in_timezone("Asia/Kolkata")
    end_ist = data_interval_end.in_timezone("Asia/Kolkata")

    sql = f"""
    SELECT *
    FROM rides
    WHERE ride_date >= '{start_ist.isoformat()}'
      AND ride_date < '{end_ist.isoformat()}';
    """.strip()

    print("Executing SQL query:")
    print(sql)

    return {
        "rows": 120,
        "day": str(start_ist.date()),
    }


def transform_rides(**context):
    extracted = context["ti"].xcom_pull(task_ids="extract")
    rows = extracted["rows"]
    transformed_rows = rows - 5
    print(f"Received from XCom: {extracted} -> Transformed rows: {transformed_rows}")
    return transformed_rows


with DAG(
    dag_id="rides_incremental_load",
    schedule=CronDataIntervalTimetable("@daily", timezone="Asia/Kolkata"),
    start_date=pendulum.datetime(2026, 12, 1, 0, 0, tz="Asia/Kolkata"),
    end_date=pendulum.datetime(2026, 12, 4, 23, 59, tz="Asia/Kolkata"),
    catchup=True,
    tags=["rides", "incremental", "etl"],
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=extract_rides,
    )

    transform = PythonOperator(
        task_id="transform",
        python_callable=transform_rides,
    )