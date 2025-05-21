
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


# from docker.types import Mount
# from datetime import datetime, timedelta
# import airflow
# from airflow import DAG
# from airflow.operators.python_operator import ShortCircuitOperator
# from airflow.providers.docker.operators.docker import DockerOperator

# default_args = {
#     'owner': 'TheSpamDetectors',
#     'depends_on_past': False,
#     'start_date': datetime(2025, 1, 1),
#     'email_on_failure': False,
#     'email_on_retry': False,
#     'retries': 1,
#     'retry_delay': timedelta(minutes=3),
# }

# def condition_check(ti):
#     # Retrieve the result of the condition check from XCom
#     condition_result = ti.xcom_pull(task_ids='condition_check_drift', key='return_value')
#     # Convert the result from string to boolean if necessary
#     condition_result = condition_result.lower() == 'true'
#     return condition_result

# # Define the DAG
# dag = DAG(
#     'spam_detector_weekly_retraining',  # New name reflecting weekly schedule
#     default_args=default_args,
#     description='A DAG for weekly check and model retrain every Tuesday at 12:20',
#     schedule_interval='20 12 * * 2',  # At 12:20 on Tuesdays
#     catchup=False
# )

# # Task to check the condition using DockerOperator
# drift_check_task = DockerOperator(
#     task_id='condition_check_drift',
#     image='drift_detection_env:1.0',
#     command="python /opt/airflow/scripts/project_spam_classifier/drift_detection.py",
#     docker_url="unix://var/run/docker.sock",
#     network_mode="bridge",
#     do_xcom_push=True,
#     dag=dag,
#     mount_tmp_dir=False,
#     mounts=[Mount(source='C:/Users/Oscar/OneDrive - ZHAW/s - FS 2025/MLOps/Project/docker_airflow/scripts', # must be absolute path 
#                   target='/opt/airflow/scripts', 
#                   type='bind')]
    
# )

# # ShortCircuitOperator to decide whether to proceed
# retraining_decision = ShortCircuitOperator(
#     task_id='retraining_decision',
#     python_callable=condition_check,
#     provide_context=True,
#     dag=dag,
# )

# # Task to run if the condition is True
# model_retrain_task = DockerOperator(
#     task_id='model_retrain_task',
#     image='drift_detection_env:1.0',
#     api_version='auto',
#     auto_remove=True,
#     command="python /opt/airflow/scripts/project_spam_classifier/model_retrain.py",
#     docker_url="unix://var/run/docker.sock",
#     network_mode="bridge",
#     dag=dag,
#     mount_tmp_dir=False,
#         mounts=[
#         Mount(source='C:/Users/Oscar/OneDrive - ZHAW/s - FS 2025/MLOps/Project/storage', # must be absolute path  
#               target='/opt/airflow/storage', 
#               type='bind'),
#         Mount(source='C:/Users/Oscar/OneDrive - ZHAW/s - FS 2025/MLOps/Project/docker_airflow/scripts', # must be absolute path  
#                   target='/opt/airflow/scripts', 
#                   type='bind')  


#     ]
# )

# # Set the task dependencies
# drift_check_task >> retraining_decision >> model_retrain_task