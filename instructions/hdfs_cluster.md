# Deploying Hadoop Cluster on Three Nodes with Separate Jump Node
- [Parameters and Parametrized Commands Notation](#Parameters-and-Parametrized-Commands-Notation)
- [Additional Remarks](#Additional-Remarks)
- [Hadoop Cluster Setup](#Hadoop-Cluster-Setup)
- [Publish Hadoop Services with Nginx](#Publish-Hadoop-Services-with-Nginx)
- [Review the Results](#Review-the-Results)
- [Stop the Cluster](#Stop-the-Cluster)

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

## Hadoop Cluster Setup
Connect to JumpNode:
```bash
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
```

Replace the content of `/etc/hosts` on JumpNode with the content of `configs/hadoop/generated/hosts` file from your local machine


Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

Generate SSH key (let's name this key SSH_JUMPNODE) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

Run the following command and wait till hadoop package is downloaded:
```bash
wget https://dlcdn.apache.org/hadoop/common/hadoop-3.4.0/hadoop-3.4.0.tar.gz
```

Connect to NameNode:
```bash
ssh $(REMOTE_USER_NAME)@$(name_node.name)
```

Replace the content of `/etc/hosts` on NameNode with the content of `configs/hadoop/generated/hosts` file from your local machine 

Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

Generate SSH key (let's name this key SSH_NAMENODE) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on NameNode
exit
# Return to JumpNode
exit
```

Connect to DataNode0:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_00.name)
```

Replace the content of `/etc/hosts` on DataNode0 with the content of `configs/hadoop/generated/hosts` file from your local machine

Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

Generate SSH key (let's name this key SSH_DATANODE0) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on DataNode0
exit
# Return to JumpNode
exit
```

Connect to DataNode1:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_01.name)
```
Replace the content of `/etc/hosts` on DataNode1 with the content of `configs/hadoop/generated/hosts` file from your local machine

Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

Generate SSH key (let's name this key SSH_DATANODE1) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on DataNode1
exit
# Return to JumpNode
exit
```

Open the file with authorized ssh keys and pass all newly created ssh keys:
```bash
nano .ssh/authorized_keys
```
```bash
# With file authorized_keys file open paste all the keys in the end of the file:
$(SSH_JUMPNODE)
$(SSH_NAMENODE)
$(SSH_DATANODE0)
$(SSH_DATANODE1)
# All these keys must be pasted into the end of the file
```

The file with ssh keys and Hadoop package must be copied to the all other nodes:
```bash
# Paste to NameNode
scp .ssh/authorized_keys $(name_node.name):/home/hadoop/.ssh/
# Paste to DataNode0
scp .ssh/authorized_keys $(data_node_00.name):/home/hadoop/.ssh/
# Paste to DataNode1
scp .ssh/authorized_keys $(data_node_01.name):/home/hadoop/.ssh/

# Paste to NameNode
scp hadoop-3.4.0.tar.gz $(name_node.name):/home/hadoop/
# Paste to DataNode0
scp hadoop-3.4.0.tar.gz $(data_node_00.name):/home/hadoop/
# Paste to DataNode1
scp hadoop-3.4.0.tar.gz $(data_node_01.name):/home/hadoop/
```

Connect to NameNode, unarchive hadoop package and return to JumpNode:
```bash
# Connect to NameNode
ssh hadoop@$(name_node.name)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

Connect to DataNode0, unarchive hadoop package and return to JumpNode:
```bash
# Connect to DataNode0
ssh hadoop@$(data_node_00.name)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

Connect to DataNode1, unarchive hadoop package and return to JumpNode:
```bash
# Connect to DataNode1
ssh hadoop@$(data_node_01.name)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

Connect to NameNode and switch to hadoop user:
```bash
# Connect to NameNode
ssh hadoop@$(name_node.name)
```

Replace the content of `~/.profile` on NameNode with the content of `configs/hadoop/generated/.profile` from your local machine

Activate `~/.profile`:
```bash
source ~/.profile
```

Transfer the file to all other nodes:
```bash
# Paste to DataNode0
scp ~/.profile $(data_node_00.name):/home/hadoop
# Paste to DataNode1
scp ~/.profile $(data_node_01.name):/home/hadoop
```

Connect to DataNode0, activate `~/.profile` and return to NameNode:
```bash
# Connect to DataNode0
ssh hadoop@$(data_node_00.name)
# Activate ~/.profile
source ~/.profile
# Return to NameNode
exit
```

Connect to DataNode1, activate `~/.profile` and return to NameNode:
```bash
# Connect to DataNode1
ssh hadoop@$(data_node_01.name)
# Activate ~/.profile
source ~/.profile
# Return to NameNode
exit
```

Get to the following directory:
```bash
cd hadoop-3.4.0/etc/hadoop
```

Replace the content of `hadoop-env.sh` file located in current directory on NameNode with the content 
of `configs/hadoop/generated/hadoop-env.sh` file from your local machine

Transfer the file to all other nodes:
```bash
# Paste to DataNode0
scp hadoop-env.sh $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste to DataNode1
scp hadoop-env.sh $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
```

Replace the content of `core-site.xml` file located in current directory on NameNode with the content 
of `configs/hadoop/generated/core-site.xml` file from your local machine

Replace the content of `hdfs-site.xml` file located in current directory on NameNode with the content 
of `configs/hadoop/generated/hdfs-site.xml` file from your local machine

Replace the content of `workers` file located in current directory on NameNode with the content 
of `configs/hadoop/generated/workers` file from your local machine

Transfer all the files to all other nodes:
```bash
# Paste core-site.xml to DataNode0
scp core-site.xml $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste core-site.xml to DataNode1
scp core-site.xml $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop

# Paste hdfs-site.xml to DataNode0
scp hdfs-site.xml $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste hdfs-site.xml to DataNode1
scp hdfs-site.xml $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop

# Paste workers to DataNode0
scp workers $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste workers to DataNode1
scp workers $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
```

Get to the `/hadoop-3.4.0` directory:
```bash
cd ../../
```

Format the namenode:
```bash
bin/hdfs namenode -format
```

Start the Hadoop by running the following script:
```bash
sbin/start-dfs.sh
```

Return to JumpNode:
```bash
# Return to JumpNode
exit
# Exit to user $(REMOTE_USER_NAME) on JumpNode
exit
```

## Publish Hadoop Services with Nginx
To add authentication for hadoop services, do the following:
```bash
# Install auxiliary package
sudo apt install apache2-utils
# Create user hadoop with password $(HADOOP_USER_PASS)
sudo htpasswd -c /etc/nginx/.htpasswd hadoop
```

Create the file `/etc/nginx/sites-available/nn` on JumpNode and copy the content of file `configs/nginx/generated/nn` from your local machine to it

Create the file `/etc/nginx/sites-available/snn` on JumpNode and copy the content of file `configs/nginx/generated/snn` from your local machine to it

Create the file `/etc/nginx/sites-available/dn_nn` on JumpNode and copy the content of file `configs/nginx/generated/dn_nn` from your local machine to it

Create the file `/etc/nginx/sites-available/dn_00` on JumpNode and copy the content of file `configs/nginx/generated/dn_00` from your local machine to it

Create the file `/etc/nginx/sites-available/dn_01` on JumpNode and copy the content of file `configs/nginx/generated/dn_01` from your local machine to it

Create the links to enable the sites and restart the nginx
```bash
# Create the link for nn
sudo ln -s /etc/nginx/sites-available/nn /etc/nginx/sites-enabled/nn
# Create the link for snn
sudo ln -s /etc/nginx/sites-available/snn /etc/nginx/sites-enabled/snn
# Create the link for dn_nn
sudo ln -s /etc/nginx/sites-available/dn_nn /etc/nginx/sites-enabled/dn_nn
# Create the link for dn_00
sudo ln -s /etc/nginx/sites-available/dn_00 /etc/nginx/sites-enabled/dn_00
# Create the link for dn_01
sudo ln -s /etc/nginx/sites-available/dn_01 /etc/nginx/sites-enabled/dn_01

# Restart the nginx
sudo systemctl reload nginx
```

The setup is finished!

## Review the Results

Now you can access:
- Hadoop service interface by: http://\$(external):9870/
- SecondaryNameNode interface by: http://\$(external):9868/
- DataNode (on NameNode) interface by: http://\$(external):9864/
- DataNode0 interface by: http://\$(external):9865/
- DataNode1 interface by: http://\$(external):9866/

**Remark:** to authenticate, you should pass a username and password:
- username: hadoop
- password: HADOOP_USER_PASS


## Stop the Cluster
To stop the cluster, do the following:
```bash
# You are currently on the JumpNode since last step

# Switch to hadoop user
sudo -i -u hadoop
# Connect to NameNode
ssh hadoop@$(name_node.name)
# Get to the /hadoop-3.4.0 directory
cd hadoop-3.4.0/
# Stop the Hadoop by running the command below
sbin/stop-dfs.sh
```
