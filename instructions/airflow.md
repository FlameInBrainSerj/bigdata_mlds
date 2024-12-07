# Deploying Airflow and creating DAG for Spark job
  - [Parameters and Parametrized Commands Notation](#parameters-and-parametrized-commands-notation)
  - [Additional Remarks](#additional-remarks)
  - [Install Docker](#install-docker)
  - [Deploy Airflow using Docker](#deploy-airflow-using-docker)
  - [DAG for Spark Job](#dag-for-spark-job)
  - [Schedule and run DAG](#schedule-and-test-dag)

// TODO: add spark guide
**IMPORTANT NOTE**: Before following this guide, ensure you have completed all steps in the
[hdfs_cluster.md](hdfs_cluster.md), [yarn_mapred.md](yarn_mapred.md), [hive.md](hive.md) instructions for
deploying components of the Hadoop cluster.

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

We will deploy Airflow in docker containers for convenience.

## Install Docker
Connect to JumpNode:
```bash
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
```

Install Docker (instruction from the official site):
```bash
sudo apt-get update
sudo apt-get install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update

sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

## DAG for Spark Job

// TODO: добавить ссылку на гайд HW4
By the path `airflow/dags/spark_base.py` one can find DAG with task in the form of PythonOperator, which executes commands that were done during HW4 (ref), but now will execute them using Airflow orchestrator. We set `execution_time` to None, as we do not want DAG to be executed regularly in our case, but triggered manually.

## Deploy Airflow using Docker
Switch to hadoop user:
```bash
sudo -i -u hadoop
```

Create some required folders:
```bash
mkdir -p scripts/postgres_init_script/
mkdir -p dockerfiles/airflow/
mkdir -p airflow/dags/
```

Create the file `docker-compose.yml` and copy the content of file `docker-compose.yml` from your local machine to it

Create the file by the path `scripts/postgres_init_script/create-multiple-postgresql-databases.sh` and copy the content of file `scripts/postgres_init_script/create-multiple-postgresql-databases.sh` from your local machine to it

Create the file by the path `dockerfiles/airflow/Dockerfile` and copy the content of file `dockerfiles/airflow/Dockerfile` from your local machine to it

Create the file by the path `dockerfiles/airflow/requirements.txt` and copy the content of file `dockerfiles/airflow/requirements.txt` from your local machine to it

Create the file by the path `airflow/dags/spark_base.py` and copy the content of file `airflow/dags/spark_base.py` from your local machine to it

Run the following command:
```bash
docker compose up -d
```

Now, you will need to wait for about 5 minutes for all airflow services to start. Please, be patient!

## Schedule and run DAG

Now you can access Airflow Webserver by: http://\$(external):8084/

// TODO: Расписать пошагово, как триггернуть ДАГ
