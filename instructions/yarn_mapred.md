# YARN and Mapreduce components of Hadoop

**Important remark**: Before proceeding to this guide, complete all steps from instruction hdfs_cluster.md with deployment of Hadoop cluster!

Let's define some variables which will be used during this instruction:
- REMOTE_USER_NAME:
    - Description: name of the user on all nodes (must be given by instructor)
    - Default: 'team'
- REMOTE_USER_PASS
    - Description: password of user above (must be given by instructor)
- HADOOP_USER_PASS
    - Description: password for the hadoop user for all nodes (simply generate hard password for hadoop user yourself)
- All variables from config.yaml (i.e. external, jump_node.name, etc.)

Remarks:
- One's SSH public key must be previously put into the JumpNode by the instructor
- If 'sudo' is used, then value of REMOTE_USER_PASS must be passed, if required
- If after some commands execution one will be asked to press 'Enter' or pass "yes", please, do so
- When notation \$(variable_name) is used, it means that you should pass the value of this variable, i.e:
```bash
REMOTE_USER_NAME    = team
external            = 91.142.74.206

ssh $(REMOTE_USER_NAME)@$(external)
# The commmand above must be replaced with values of variables
ssh team@91.142.74.206
```

Let's start!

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

Please ensure that your hadoop instance is stopped before proceeding. If you followed the first instruction till the end, it should be already stopped. Otherwise:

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

Replace the content of file _configs/hadoop/generated/mapred-site.xml_ from your local machine to the _mapred-site.xml_ on NameNode to the current directory

Replace the content of file _configs/hadoop/generated/yarn-site.xml_ from your local machine to the _yarn-site.xml_ on NameNode to the current directory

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

Get to the /hadoop-3.4.0 directory:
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

Now you can access:
- YARN service interface by: http://\$(external):8088/
- NodeManager for DataNode on NameNode service interface by: http://\$(external):8042/
- NodeManager for DataNode on DataNode0 service interface by: http://\$(external):8043/
- NodeManager for DataNode on DataNode1 service interface by: http://\$(external):8044/
- HistoryServer service interface by: http://\$(external):19888/

Remark: to authenticate, one should pass a username and password:
- username: hadoop
- password: HADOOP_USER_PASS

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

Also must be noted one important problem that can arise. Yarn may require access to some files in _/tmp_ directory, so, let's give permissions to this directory.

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
