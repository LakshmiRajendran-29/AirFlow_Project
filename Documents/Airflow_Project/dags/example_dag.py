from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def hello():
    print("Hello, Airflow!")

with DAG(
    dag_id="example_dag",
    start_date=datetime(2025, 9, 24),
    schedule_interval="@daily",
    catchup=False
) as dag:
    task1 = PythonOperator(
        task_id="say_hello",
        python_callable=hello
    )
