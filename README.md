# Big Data (team 10)
In order to deploy Hadoop cluster following these guides, one needs to have 4 machines:
- Machine for JumpNode
- Machine for NameNode, SecondaryNameNode and DataNode
- Machine for DataNode0
- Machine for DataNode1

All these machines must be connected to one local/private net.

For your convenience, there is a config.yaml file, where all required information for configs can be placed:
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

One must set external and local IPs of machines, other variables can stay unchanged.

After all variables were set in config.yaml file, one should run the following command in command line:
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

After the script run, one can start following instructions to deploy Hadoop cluster.

All instructions are placed in directory /instructions:
- [hdfs_cluster.md](instructions/hdfs_cluster.md) - guide to deploy Hadoop cluster on 3 nodes + jump node for interaction with it (a.k.a. HW1)
- [yarn_mapred.md](instructions/yarn_mapred.md)  - guide to deploy YARN with Mapred components of Hadoop (a.k.a. HW2)
- [hive.md](instructions/hive.md) - guide to deploy Hive and upload data to Hive in partitioned format (a.k.a. HW3)
