
from docker.types import Mount
from datetime import datetime, timedelta
import airflow
from airflow import DAG
from airflow.operators.python_operator import ShortCircuitOperator
from airflow.providers.docker.operators.docker import DockerOperator

pipeline_config = {
    'owner': 'HamSpamTeam',
    'depends_on_past': False,
    'start_date': datetime(2025, 2, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

def evaluate_drift_condition(ti):
    # Extract the drift detection outcome from XCom
    drift_detected = ti.xcom_pull(task_ids='drift_evaluation', key='return_value')
    # Transform string result to boolean value
    drift_detected = drift_detected.lower() == 'true'
    return drift_detected

# Configure the DAG
dag = DAG(
    'ham_spam_classifier_tuesday_update',  # Updated name for clarity
    default_args=pipeline_config,
    description='A pipeline for Tuesday drift checking and model updating at 12:20',
    schedule_interval='20 12 * * 2',  # Tuesday at 12:20
    catchup=False
)

# Task that evaluates model drift using Docker
model_drift_evaluation = DockerOperator(
    task_id='drift_evaluation',
    image='drift_detection_env:1.0',
    command="python /opt/airflow/scripts/project_spam_classifier/drift_detection.py",
    docker_url="unix://var/run/docker.sock",
    network_mode="bridge",
    do_xcom_push=True,
    dag=dag,
    mount_tmp_dir=False,
    mounts=[Mount(source='C:/Users/Oscar/OneDrive - ZHAW/s - FS 2025/MLOps/Project/docker_airflow/scripts', 
                  target='/opt/airflow/scripts', 
                  type='bind')]
    
)

# Decision gateway to determine if retraining is needed
training_gateway = ShortCircuitOperator(
    task_id='training_gateway',
    python_callable=evaluate_drift_condition,
    provide_context=True,
    dag=dag,
)

# Task that performs model retraining when needed
model_update_process = DockerOperator(
    task_id='model_update_process',
    image='drift_detection_env:1.0',
    api_version='auto',
    auto_remove=True,
    command="python /opt/airflow/scripts/project_spam_classifier/model_retrain.py",
    docker_url="unix://var/run/docker.sock",
    network_mode="bridge",
    dag=dag,
    mount_tmp_dir=False,
        mounts=[
        Mount(source='C:/Users/Oscar/OneDrive - ZHAW/s - FS 2025/MLOps/Project/storage', 
              target='/opt/airflow/storage', 
              type='bind'),
        Mount(source='C:/Users/Oscar/OneDrive - ZHAW/s - FS 2025/MLOps/Project/docker_airflow/scripts', 
                  target='/opt/airflow/scripts', 
                  type='bind')
    ]
)

# Define workflow sequence
model_drift_evaluation >> training_gateway >> model_update_process