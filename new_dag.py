from datetime import timedelta
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from airflow.utils.dates import days_ago
from datetime import datetime

from news_api.etl import run_news_etl


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2020, 11, 8),
    'email': ['airflow@example.com'],
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}


dag = DAG(
    'news_dag',
    default_args=default_args,
    description='NewsAPI ETL Pipeline'
)


run_etl = PythonOperator(
    task_id='complete_news_etl',
    python_callable=run_news_etl,
    dag=dag,
)

run_etl
