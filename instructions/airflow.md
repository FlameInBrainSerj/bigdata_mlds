# Deploying Airflow and creating DAG for Spark job
  - [Parameters and Parametrized Commands Notation](#parameters-and-parametrized-commands-notation)
  - [Additional Remarks](#additional-remarks)
  - [Give sudo to hadoop user](#give-sudo-to-hadoop-user)
  - [Deploy Airflow](#deploy-airflow)
  - [DAG for Spark Job](#dag-for-spark-job)
  - [Trigger the DAG](#trigger-the-dag)

**IMPORTANT NOTE**: Before following this guide, ensure you have completed all steps in the [hdfs_cluster.md](hdfs_cluster.md), [yarn_mapred.md](yarn_mapred.md), [hive.md](hive.md), [spark.md](spark.md) instructions for deploying components of the Hadoop cluster.

## Parameters and Parametrized Commands Notation
Some commands in this manual include parameters like IPs, usernames, etc.
When you see a command like this:
```
ssh $(REMOTE_USER_NAME)@$(external)
```
you should replace `$(REMOTE_USER_NAME)` and `$(external)` with the actual values
(e.g. `team` and `91.142.74.206`). So the resulting command will be:

```bash
ssh team@91.142.74.206
```

Throughout this manual, we use some variables, defined in `config.yaml` (i.e. external,
jump_node.name, etc.). We also use the following parameters:
```yaml
- REMOTE_USER_NAME:
    - Description: name of the user on all nodes (must be given by instructor)
    - Default: 'team'
- REMOTE_USER_PASS:
    - Description: password of user above (must be given by instructor)
- HADOOP_USER_PASS:
    - Description: password for the hadoop user for all nodes (simply generate hard password for hadoop user yourself)
```

## Additional Remarks
While proceeding with this manual, please note that:
- your SSH public key must be previously put into the JumpNode by the instructor;
- wherever `sudo` is used the REMOTE_USER_PASS value must be passed, if required;
- whenever you're asked to press 'Enter' or pass "yes" in order to proceed with a command execution,
please, do so;
- some steps of the manual might require you to copy the content of previously generated configuration files
from your local machine (_you can learn more on generating config files in [readme](../README.md#generate-configs)_).
For brevity, we specify paths on the local machine relatively to the directory where
you cloned this repository. So, the path `configs/hadoop/generated/` refers to the directory
`<repo_root>/configs/hadoop/generated/`.

**Let's start!**

We will deploy Airflow in local environment as we do not have enough compute to deploy it in docker.

## Give sudo to hadoop user
In order to run some commands, hadoop user will need sudo rights, let's do so.

Run command:
```bash
sudo visudo
```

Find the row with `root    ALL=(ALL:ALL) ALL` and write right under it:
```bash
hadoop  ALL=(ALL:ALL) ALL
```

Switch to hadoop user
```bash
sudo -i -u hadoop
```

## DAG for Spark Job
By the path `airflow/dags/dag_spark_base_job.py` one can find DAG with task in the form of PythonOperator, which executes commands that were presented during [spark.md](spark.md) in [spark_base_job.py](../spark/jobs/spark_base_job.py) script, but now we will execute them using Airflow orchestrator. We set `execution_time` to None, as we do not want DAG to be executed regularly in our case, but triggered manually.

## Deploy Airflow
Create some required folders:
```bash
mkdir -p airflow/dags/
mkdir -p airflow/plugins/
```

Create the file by the path `airflow/dags/dag_spark_base_job.py` and copy the content of file `airflow/dags/dag_spark_base_job.py` from your local machine to it

For airflow we will create separate Python venv:
```bash
python3 -m venv .airflow-venv
source .airflow-venv/bin/activate

pip install pyspark onetl apache-airflow[sqlite]
```

Run the following command to give required rights on `airflow` folder:
```bash
sudo chmod 777 -R airflow/
```

Run the following commands to set configs:
```bash
export AIRFLOW_HOME=/home/hadoop/airflow
export AIRFLOW__CORE__LOAD_EXAMPLES=False
export AIRFLOW__CORE__DAGS_FOLDER=/home/hadoop/airflow/dags
```

Init sqlite db for airflow metadata:
```bash
airflow db init
```

Create the airflow user:
```bash
airflow users create \
    --username airflow \
    --firstname airflow \
    --lastname airflow \
    --role Admin \
    --email airflow@test.com \
    --password airflow
```

Run Airflow webserver and scheduler:
```bash
nohup airflow webserver --port 8084 > ~/airflow/logs/webserver.log 2>&1 &
nohup airflow scheduler > ~/airflow/logs/scheduler.log 2>&1 &
```

## Trigger the DAG
Now you can access Airflow Webserver by: http://\$(external):8084/

Follow these steps:
1. Go to http://\$(external):8084/
2. Enter username `airflow` and password `airflow`
3. You will see DAG named `process_taxi_data_dag`. Trigger it using icon with arrow under `Actions`
4. Wait for the DAG to finish it run

Now you successfully run the Spark Job using Airflow orchestrator and have you transformed data stored in HDFS with Hive in partitioned format!
