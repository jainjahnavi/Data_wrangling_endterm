from airflow.decorators import task

@task.bash
def process():
    return 'echo "Processing {{ ds }}: {{ data_interval_start }} to {{ data_interval_end }}"'

