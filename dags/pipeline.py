from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG("mlops_iris", start_date=datetime(2024, 1, 1), schedule="@daily", catchup=False) as dag:
    data = BashOperator(task_id="data_pipeline", bash_command="cd /opt/airflow && python src/data_pipeline.py")
    train = BashOperator(task_id="train", bash_command="cd /opt/airflow && python src/train.py")
    data >> train
