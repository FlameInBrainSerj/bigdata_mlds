# Deploying Hadoop Cluster (Big Data, HW1-5, team 10)
  - [Clone the Repository](#clone-repository)
  - [Meet Hardware Requirements](#meet-hardware-requirements)
  - [Generate Configs](#generate-configs)
  - [Deploy Hadoop Cluster](#deploy-hadoop-cluster)

## Clone Repository
First of all, clone this repository to your local machine using `git clone` as some files in this
repository are required for the deployment of Hadoop cluster.

## Meet Hardware Requirements
To deploy a Hadoop cluster using these guides, you will need 4 machines:
- Machine for JumpNode
- Machine for NameNode, SecondaryNameNode and DataNode
- Machine for DataNode0
- Machine for DataNode1

All the machines must be connected to one local/private net.

## Generate Configs
**You can skip this step if the cluster deployment is performed on team10 resources,
as all the necessary configuration files are already included in this repository.**

Before deploying Hadoop cluster, you need to generate several config files with node names,
IPs and some other parameters using templates from the repository. To do this,
place all required parameters in the `config.yaml` file (set external and local IPs
of machines, other variables can stay unchanged):

``` yaml
- external: external IP of the JumpNode
- jump_node:
    - name: name of the JumpNode in the local net (can stay unchanged)
    - ip: IP of the JumpNode in the local net
- name_node:
    - name: name of the NameNode in the local net (can stay unchanged)
    - ip: IP of the NameNode in the local net
- data_node_00:
    - name: name of the DataNode0 in the local net (can stay unchanged)
    - ip: IP of the DataNode0 in the local net
- data_node_01:
    - name: name of the DataNode1 in the local net (can stay unchanged)
    - ip: IP of the DataNode1 in the local net
- java_home: full path to the Java on the node
```

After all parameters are set run the following command in command line:
```bash
# If Python is not installed, run the following commands
sudo apt update
sudo apt install python3.11
sudo apt install python3-pip

# Install required packages
pip install -r requirements.txt

# Run the script to parse the templates of configs
python scripts/templates_parse.py
```

## Deploy Hadoop Cluster
After the script run, one can use following instructions to deploy Hadoop cluster.

All instructions are placed in directory /instructions:
- [hdfs_cluster.md](instructions/hdfs_cluster.md) - guide to deploy Hadoop cluster on 3 nodes + jump node for interaction with it (a.k.a. HW1)
- [yarn_mapred.md](instructions/yarn_mapred.md)  - guide to deploy YARN with MapRed components of Hadoop (a.k.a. HW2)
- [hive.md](instructions/hive.md) - guide to deploy Hive and upload data to Hive in partitioned format (a.k.a. HW3)
- [spark.md](instructions/spark.md) - guide to deploy Spark and execute Spark Job as python script (a.k.a. HW4)
- [airflow.md](instructions/airflow.md) - guide to deploy the Airflow and execute Spark Job using it (a.k.a. HW5)
