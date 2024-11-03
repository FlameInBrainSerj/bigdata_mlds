# Configuring YARN and MapReduce Components of Hadoop Cluster

- [Parameters and Parametrized Commands Notation](#parameters-and-parametrized-commands-notation)
- [Additional Remarks](#additional-remarks)
- [Configuring YARN and MapReduce Components](#configuring-yarn-and-mapreduce-components)
- [Publishing YARN and MapReduce Services with Nginx](#publishing-yarn-and-mapreduce-services-with-nginx)
- [Review the Results](#review-the-results)
- [Stopping YARN and MapReduce Components](#stopping-yarn-and-mapreduce-components)
- [Configuring access to `/tmp` directory](#configuring-access-to-tmp-directory)

**IMPORTANT NOTE**: Before following this guide, ensure you have completed all steps in the 
[hdfs_cluster.md](hdfs_cluster.md) instructions for deploying the Hadoop cluster.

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
- REMOTE_USER_PASS
    - Description: password of user above (must be given by instructor)
- HADOOP_USER_PASS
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

## Configuring YARN and MapReduce Components
Connect to JumpNode:
```bash
# Connect to JumpNode
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
# Switch to hadop user
sudo -i -u hadoop
```

Connect to NameNode:
```bash
ssh hadoop@$(name_node.name)
```

Please ensure that your hadoop instance is stopped before proceeding. If you followed 
the first instruction till the end, it should be already stopped. Otherwise:

```bash
# You are currently on the NameNode since last step
cd hadoop-3.4.0/
# Stop the Hadoop by running the command below
sbin/stop-dfs.sh
# Return back
cd ..
```

Get to the following directory:
```bash
cd hadoop-3.4.0/etc/hadoop
```

Replace the content of `mapred-site.xml` file located in current directory on NameNode with the content 
of `configs/hadoop/generated/mapred-site.xml` file from your local machine

Replace the content of `yarn-site.xml` file located in current directory on NameNode with the content
of `configs/hadoop/generated/yarn-site.xml` file from your local machine

Transfer all the files to all other nodes:
```bash
# Paste mapred-site.xml to DataNode0
scp mapred-site.xml $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste mapred-site.xml to DataNode1
scp mapred-site.xml $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop

# Paste yarn-site.xml to DataNode0
scp yarn-site.xml $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste yarn-site.xml to DataNode1
scp yarn-site.xml $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
```

Get to the `/hadoop-3.4.0` directory:
```bash
cd ../../
```

Start Hadoop and YARN by running the following:
```bash
sbin/start-dfs.sh
sbin/start-yarn.sh
```

Start the HistoryServer by running the following:
```bash
mapred --daemon start historyserver
```

Return to JumpNode:
```bash
# Return to JumpNode
exit
# Exit to user $(REMOTE_USER_NAME) on JumpNode
exit
```

## Publishing YARN and MapReduce Services with Nginx
Create the file _/etc/nginx/sites-available/ya_ on JumpNode and copy the content of file _configs/nginx/generated/ya_ from your local machine to it

Create the file _/etc/nginx/sites-available/dh_ on JumpNode and copy the content of file _configs/nginx/generated/dh_ from your local machine to it

Create the file _/etc/nginx/sites-available/nm_nn_ on JumpNode and copy the content of file _configs/nginx/generated/nm_nn_ from your local machine to it

Create the file _/etc/nginx/sites-available/nm_00_ on JumpNode and copy the content of file _configs/nginx/generated/nm_00_ from your local machine to it

Create the file _/etc/nginx/sites-available/nm_01_ on JumpNode and copy the content of file _configs/nginx/generated/nm_01_ from your local machine to it

Create the links and restart the nginx
```bash
# Create the links
sudo ln -s /etc/nginx/sites-available/ya /etc/nginx/sites-enabled/ya
sudo ln -s /etc/nginx/sites-available/dh /etc/nginx/sites-enabled/dh
sudo ln -s /etc/nginx/sites-available/nm_nn /etc/nginx/sites-enabled/nm_nn
sudo ln -s /etc/nginx/sites-available/nm_00 /etc/nginx/sites-enabled/nm_00
sudo ln -s /etc/nginx/sites-available/nm_01 /etc/nginx/sites-enabled/nm_01

# Restart the nginx
sudo systemctl reload nginx
```

The setup is finished!

## Review the Results
Now you can access:
- YARN service interface by: http://\$(external):8088/
- NodeManager for DataNode on NameNode service interface by: http://\$(external):8042/
- NodeManager for DataNode on DataNode0 service interface by: http://\$(external):8043/
- NodeManager for DataNode on DataNode1 service interface by: http://\$(external):8044/
- HistoryServer service interface by: http://\$(external):19888/

Remark: to authenticate, one should pass a username and password:
- username: hadoop
- password: HADOOP_USER_PASS


## Stopping YARN and MapReduce Components
To stop the YARN and HistoryServer, do the following:
```bash
# You are currently on the JumpNode since last step

# Switch to hadoop user
sudo -i -u hadoop
# Connect to NameNode
ssh haddop@$(name_node.name)
# Get to the /hadoop-3.4.0 directory
cd hadoop-3.4.0/
# Stop the HistorServer by running the command below
mapred --daemon stop historyserver
# Stop the YARN by running the command below
sbin/stop-yarn.sh
```

For instructions on how to stop the Hadoop instance please see the first instruction.


## Configuring access to `/tmp` directory
Also must be noted one important problem that can arise. Yarn may require access to some files 
in `/tmp` directory, so, let's give permissions to this directory.

Connect to JumpNode:
```bash
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
```

Give permissions:
```bash
# Download acl package
sudo apt install acl
# The following command automatically gives predefined permissions to all newly created files and directories in /tmp
sudo setfacl -Rdm u::rwx,g::rwx,o::rwx /tmp
# Give permission to all existing files and directories in /tmp
sudo chmod 777 /tmp /tmp/*
```

Connect to NameNode:
```bash
ssh $(REMOTE_USER_NAME)@$(name_node.name)
```

Give permissions and return to JumpNode:
```bash
# Download acl package
sudo apt install acl
# The following command automatically gives predefined permissions to all newly created files and directories in /tmp
sudo setfacl -Rdm u::rwx,g::rwx,o::rwx /tmp
# Give permission to all existing files and directories in /tmp
sudo chmod 777 /tmp /tmp/*

# Return to JumpNode
exit
```

Connect to DataNode0:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_00.name)
```

Give permissions and return to JumpNode:
```bash
# Download acl package
sudo apt install acl
# The following command automatically gives predefined permissions to all newly created files and directories in /tmp
sudo setfacl -Rdm u::rwx,g::rwx,o::rwx /tmp
# Give permission to all existing files and directories in /tmp
sudo chmod 777 /tmp /tmp/*

# Return to JumpNode
exit
```

Connect to DataNode1:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_01.name)
```

Give permissions and return to JumpNode:
```bash
# Download acl package
sudo apt install acl
# The following command automatically gives predefined permissions to all newly created files and directories in /tmp
sudo setfacl -Rdm u::rwx,g::rwx,o::rwx /tmp
# Give permission to all existing files and directories in /tmp
sudo chmod 777 /tmp /tmp/*

# Return to JumpNode
exit
```
