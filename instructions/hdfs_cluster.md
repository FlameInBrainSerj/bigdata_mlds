# Hadoop cluster on 3 nodes with separate jump node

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

1. Connect to JumpNode:
```bash
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
```

2. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on JumpNode
2. Copy the content of file _configs/hadoop/generated/sudoers_ from your local machine to the _/etc/sudoers_ on JumpNode

3. Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Add sudo rights for hadoop user
sudo usermod -aG sudo hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

4. Generate SSH key (let's name this key SSH_JUMPNODE) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

5. Run the following command and wait till hadoop package is downloaded:
```bash
wget https://dlcdn.apache.org/hadoop/common/hadoop-3.4.0/hadoop-3.4.0.tar.gz
```

6. Connect to NameNode:
```bash
ssh $(REMOTE_USER_NAME)@$(name_node.name)
```

7. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on NameNode
7. Copy the content of file _configs/hadoop/generated/sudoers_ from your local machine to the _/etc/sudoers_ on NameNode

8. Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Add sudo rights for hadoop user
sudo usermod -aG sudo hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

9. Generate SSH key (let's name this key SSH_NAMENODE) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

10. Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on NameNode
exit
# Return to JumpNode
exit
```

11. Connect to DataNode0:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_00.name)
```

12. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on DataNode0
12. Copy the content of file _configs/hadoop/generated/sudoers_ from your local machine to the _/etc/sudoers_ on DataNode0

13. Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Add sudo rights for hadoop user
sudo usermod -aG sudo hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

14. Generate SSH key (let's name this key SSH_DATANODE0) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

15. Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on DataNode0
exit
# Return to JumpNode
exit
```

16. Connect to DataNode1:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_01.name)
```

12. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on DataNode1
12. Copy the content of file _configs/hadoop/generated/sudoers_ from your local machine to the _/etc/sudoers_ on DataNode1

18. Create hadoop user with password \$(HADOOP_USER_PASS) and switch to it:
```bash
# Use $(HADOOP_USER_PASS) for hadoop user
sudo adduser hadoop
# Add sudo rights for hadoop user
sudo usermod -aG sudo hadoop
# Switch to hadoop user
sudo -i -u hadoop
```

19. Generate SSH key (let's name this key SSH_DATANODE1) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id (i.e. id_ed25519)
cat .ssh/$(ssh_id).pub # Copy and save this key
```

20. Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on DataNode1
exit
# Return to JumpNode
exit
```

21. Open the file with authorized ssh keys and pass all newly created ssh keys:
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

22. The with ssh keys and Hadoop package must be copied to the all other nodes:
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

23. Connect to NameNode, unarchive hadoop package and return to JumpNode:
```bash
# Connect to NameNode
ssh hadoop@$(name_node.name)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

24. Connect to DataNode0, unarchive hadoop package and return to JumpNode:
```bash
# Connect to DataNode0
ssh hadoop@$(data_node_00.name)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

25. Connect to DataNode1, unarchive hadoop package and return to JumpNode:
```bash
# Connect to DataNode1
ssh hadoop@$(data_node_01.name)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

26. Connect to NameNode and switch to hadoop user:
```bash
# Connect to NameNode
ssh hadoop@$(name_node.name)
```

27. Copy the content of file _configs/hadoop/generated/.profile_ from your local machine to the _~/.profile_ on NameNode

28. Activate ~/.profile:
```bash
source ~/.profile
```

29. Transfer the file to all other nodes:
```bash
# Paste to DataNode0
scp ~/.profile $(data_node_00.name):/home/hadoop
# Paste to DataNode1
scp ~/.profile $(data_node_01.name):/home/hadoop
```

30. Connect to DataNode0, activate ~/.profile and return to NameNode:
```bash
# Connect to DataNode0
ssh hadoop@$(data_node_00.name)
# Activate ~/.profile
source ~/.profile
# Return to NameNode
exit
```

31. Connect to DataNode1, activate ~/.profile and return to NameNode:
```bash
# Connect to DataNode1
ssh hadoop@$(data_node_01.name)
# Activate ~/.profile
source ~/.profile
# Return to NameNode
exit
```

32. Get to the following directory:
```bash
cd hadoop-3.4.0/etc/hadoop
```

33. Copy the content of file _configs/hadoop/generated/hadoop-env.sh_ from your local machine to the _hadoop-env.sh_ on NameNode to the current directory

34. Transfer the file to all other nodes:
```bash
# Paste to DataNode0
scp hadoop-env.sh $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste to DataNode1
scp hadoop-env.sh $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
```

35. Copy the content of file _configs/hadoop/generated/core-site.xml_ from your local machine to the _core-site.xml_ on NameNode to the current directory

36. Copy the content of file _configs/hadoop/generated/hdfs-site.xml_ from your local machine to the _hdfs-site.xml_ on NameNode to the current directory

37. Copy the content of file _configs/hadoop/generated/workers_ from your local machine to the _workers_ on NameNode to the current directory


38. Transfer all the files to all other nodes:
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

39. Get to the /hadoop-3.4.0 directory:
```bash
cd ../../
```

40. Format the namenode:
```bash
bin/hdfs namenode -format
```

41. Start the Hadoop by running the following:
```bash
sbin/start-dfs.sh
```

42. Return to JumpNode:
```bash
# Return to JumpNode
exit
# Exit to user $(REMOTE_USER_NAME) on JumpNode
exit
```

43. Copy the content of file _configs/nginx/generated/nn_ from your local machine to the _/etc/nginx/sites-available/nn_ on JumpNode
44. Copy the content of file _configs/nginx/generated/snn_ from your local machine to the _/etc/nginx/sites-available/snn_ on JumpNode
45. Copy the content of file _configs/nginx/generated/dn_nn_ from your local machine to the _/etc/nginx/sites-available/dn_nn_ on JumpNode
46. Copy the content of file _configs/nginx/generated/dn_00_ from your local machine to the _/etc/nginx/sites-available/dn_00_ on JumpNode
47. Copy the content of file _configs/nginx/generated/dn_01_ from your local machine to the _/etc/nginx/sites-available/dn_01_ on JumpNode

48. Create the link and restart the nginx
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

Now you can access:
- Hadoop service interface by: https://\$(external):9870/
- SecondaryNameNode interface by: https://\$(external):9868/
- DataNode (on NameNode) interface by: https://\$(external):9864/
- DataNode0 interface by: https://\$(external):9865/
- DataNode1 interface by: https://\$(external):9866/

49. To stop the cluster, do the following:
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
