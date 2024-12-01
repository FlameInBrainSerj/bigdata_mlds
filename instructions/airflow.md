# Deploying Airflow and creating DAG for Spark job
  - [Parameters and Parametrized Commands Notation](#parameters-and-parametrized-commands-notation)
  - [Additional Remarks](#additional-remarks)
  - [Install Docker](#install-docker)
  - [Deploy Airflow using Docker](#deploy-airflow-using-docker)
  - [Create DAG for Spark Job](#create-dag-for-spark-job)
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

## Install Docker

// TODO: взять офиц инструкцию, там можно не думать

## Deploy Airflow using Docker

// TODO: добавить необходимые requirements
// TODO: расписать суть + docker compose команды

## Create DAG for Spark Job

// TODO: написать даг заранее, а здесь оставить пояснения к нему

## Schedule and run DAG

// TODO: ну, тут все ясно (по сути, заключение)
