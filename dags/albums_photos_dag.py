from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta

default_args = {
    'retries' : 4,
    'retry_delay' : timedelta(minutes=5)}

with DAG(
    dag_id = 'albums_photos_dag',
    schedule = None,
    start_date = datetime(2026,1,1),
    catchup = False,
    default_args = default_args
) as dag:
    
    start_task = EmptyOperator(
        task_id = 'start_task')
    
    extract_albums_task = BashOperator(
        task_id = 'extract_albums_task',
        bash_command = 'python /home/marek/albums_photos_pipeline/scripts/extract_albums.py')
    
    extract_photos_task = BashOperator(
        task_id = 'extract_photos_task',
        bash_command = 'python /home/marek/albums_photos_pipeline/scripts/extract_photos.py')
    
    transform_albums_task = BashOperator(
        task_id = 'transform_albums_task',
        bash_command = 'python /home/marek/albums_photos_pipeline/scripts/transform_albums.py')
    
    transform_photos_task = BashOperator(
        task_id = 'transform_photos_task',
        bash_command = 'python /home/marek/albums_photos_pipeline/scripts/transform_photos.py')
    
    load_albums_task = BashOperator(
        task_id = 'load_albums_task',
        bash_command = 'python /home/marek/albums_photos_pipeline/scripts/load_albums.py')
    
    load_photos_task = BashOperator(
        task_id = 'load_photos_task',
        bash_command = 'python /home/marek/albums_photos_pipeline/scripts/load_photos.py')
    
    dbt_run_task = BashOperator(
        task_id = 'dbt_run_task',
        bash_command = 'cd /home/marek/albums_photos_pipeline/dbt_project && dbt run')
    
    dbt_test_task = BashOperator(
        task_id = 'dbt_test_task',
        bash_command = 'cd /home/marek/albums_photos_pipeline/dbt_project && dbt test')
    
    end_task = EmptyOperator(
        task_id = 'end_task')
    
    start_task >> [extract_albums_task, extract_photos_task]

    extract_albums_task >> transform_albums_task >> load_albums_task

    extract_photos_task >> transform_photos_task >> load_photos_task

    load_albums_task >> load_photos_task >> dbt_run_task >> dbt_test_task >> end_task