# Hadoop cluster on 3 nodes with separate jump node

Let's define some variables which will be used during this instruction:
- REMOTE_USER_NAME - name of the user on all nodes (must be given by instructor)
- REMOTE_USER_PASS - password of user above (must be given by instructor)
- HADOOP_USER_PASS - password for the hadoop user for all nodes (simply generate hard password for hadoop user yourself)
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

2. Create hadoop user and switch to it:
```bash
sudo adduser hadoop
sudo -i -u hadoop
```

3. Generate SSH key (let's name this key SSH_JUMPNODE) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id
cat .ssh/$(ssh_id).pub # Copy and save this key
```

4. Run the following command and wait till hadoop is downloaded:
```bash
wget https://dlcdn.apache.org/hadoop/common/hadoop-3.4.0/hadoop-3.4.0.tar.gz
```

5. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on JumpNode

6. Connect to NameNode:
```bash
ssh $(REMOTE_USER_NAME)@$(name_node.ip)
```

7. Create hadoop user and switch to it:
```bash
sudo adduser hadoop
sudo -i -u hadoop
```

8. Generate SSH key (let's name this key SSH_NAMENODE) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id
cat .ssh/$(ssh_id).pub # Copy and save this key
```

9. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on NameNode

10. Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on NameNode
exit
# Return to JumpNode
exit
```

11. Connect to DataNode0:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_00.ip)
```

12. Create hadoop user and switch to it:
```bash
sudo adduser hadoop
sudo -i -u hadoop
```

13. Generate SSH key (let's name this key SSH_DATANODE0) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id
cat .ssh/$(ssh_id).pub # Copy and save this key
```

14. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on DataNode0

15. Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on DataNode0
exit
# Return to JumpNode
exit
```

16. Connect to DataNode1:
```bash
ssh $(REMOTE_USER_NAME)@$(data_node_01.ip)
```

17. Create hadoop user and switch to it:
```bash
sudo adduser hadoop
sudo -i -u hadoop
```

18. Generate SSH key (let's name this key SSH_DATANODE1) and save it for further usage:
```bash
ssh-keygen # Then SSH key will be created with certain ssh_id

# Open the file by this ssh_id
cat .ssh/$(ssh_id).pub # Copy and save this key
```

19. Copy the content of file _configs/hadoop/generated/hosts_ from your local machine to the _/etc/hosts_ on DataNode1

20. Return to JumpNode by running:
```bash
# Exit to user $(REMOTE_USER_NAME) on DataNode1
exit
# Return to JumpNode
exit
```

21. Switch to hadoop user:
```bash
sudo -i -u hadoop
```

22. Open the file with authorized ssh keys and pass all newly created ssh keys:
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

23. This file with ssh keys and Hadoop package must be copied to the all other nodes:
```bash
# Paste to NameNode
scp .ssh/authorized_keys $(name_node.name):home/hadoop/.ssh/
# Paste to DataNode0
scp .ssh/authorized_keys $(data_node_00.name):home/hadoop/.ssh/
# Paste to DataNode1
scp .ssh/authorized_keys $(data_node_01.name):home/hadoop/.ssh/

# Paste to NameNode
scp hadoop-3.4.0.tar.gz $(name_node.name):home/hadoop/
# Paste to DataNode0
scp hadoop-3.4.0.tar.gz $(data_node_00.name):home/hadoop/
# Paste to DataNode1
scp hadoop-3.4.0.tar.gz $(data_node_01.name):home/hadoop/
```

24. Connect to NameNode, unarchive hadoop package and return to JumpNode:
```bash
# Connect to NameNode
ssh $(REMOTE_USER_NAME)@$(name_node.ip)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

25. Connect to DataNode0, unarchive hadoop package and return to JumpNode:
```bash
# Connect to DataNode0
ssh $(REMOTE_USER_NAME)@$(data_node_00.ip)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

26. Connect to DataNode1, unarchive hadoop package and return to JumpNode:
```bash
# Connect to DataNode1
ssh $(REMOTE_USER_NAME)@$(data_node_01.ip)
# Unarchive hadoop package
tar -xvzf hadoop-3.4.0.tar.gz
# Return to JumpNode
exit
```

27. Connect to NameNode and switch to hadoop user:
```bash
# Connect to NameNode
ssh $(REMOTE_USER_NAME)@$(name_node.ip)
# Switch to hadop user
sudo -i -u hadoop
```

28. Copy the content of file _configs/hadoop/generated/.profile_ from your local machine to the _~/.profile_ on NameNode

29. Activate ~/.profile:
```bash
source ~/.profile
```

30. Transfer the file to all other nodes:
```bash
# Paste to DataNode0
scp ~/.profile $(data_node_00.name):home/hadoop
# Paste to DataNode1
scp ~/.profile $(data_node_01.name):home/hadoop
```

31. Connect to DataNode0, activate ~/.profile and return to NameNode:
```bash
# Connect to DataNode0
ssh $(REMOTE_USER_NAME)@$(data_node_00.ip)
# Activate ~/.profile
source ~/.profile
# Return to NameNode
exit
```

32. Connect to DataNode1, activate ~/.profile and return to NameNode:
```bash
# Connect to DataNode1
ssh $(REMOTE_USER_NAME)@$(data_node_01.ip)
# Activate ~/.profile
source ~/.profile
# Return to NameNode
exit
```

33. Get to the following directory:
```bash
cd hadoop-3.4.0/etc/hadoop
```

34. Copy the content of file _configs/hadoop/generated/hadoop-env.sh_ from your local machine to the _hadoop-env.sh_ on NameNode to the current directory

35. Transfer the file to all other nodes:
```bash
# Paste to DataNode0
scp hadoop-env.sh $(data_node_00.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
# Paste to DataNode1
scp hadoop-env.sh $(data_node_01.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
```

36. Copy the content of file _configs/hadoop/generated/core-site.xml_ from your local machine to the _core-site.xml_ on NameNode to the current directory

37. Copy the content of file _configs/hadoop/generated/hdfs-site.xml_ from your local machine to the _hdfs-site.xml_ on NameNode to the current directory

38. Copy the content of file _configs/hadoop/generated/workers_ from your local machine to the _workers_ on NameNode to the current directory


39. Transfer all the files to all other nodes:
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

40. Get to the /hadoop-3.4.0 directory:
```bash
cd ../../
```

41. Format the namenode:
```bash
bin/hdfs namenode -format
```

42. Start the Hadoop by running the following:
```bash
sbin/start-dfs.sh
```

43. Return to JumpNode:
```bash
# Return to JumpNode
exit
# Exit to user $(REMOTE_USER_NAME) on JumpNode
exit
```

44. Copy the content of file _configs/nginx/generated/nn_ from your local machine to the _/etc/nginx/sites-available/nn_ on JumpNode

45. Create the link and restart the nginx
```bash
# Create the link
sudo ln -s /etc/nginx/sites-available/nn /etc/nginx/sites-enabled/nn
# Restart the nginx
sudo systemctl reload nginx
```

The setup is finished!

Now you can access the Hadoop service interface by: https://\$(external):9870/

To stop the cluster, do the following:
```bash
# Connect to NameNode
ssh $(REMOTE_USER_NAME)@$(name_node.ip)
# Switch to hadop user
sudo -i -u hadoop
# Get to the /hadoop-3.4.0 directory
cd /hadoop-3.4.0
# Stop the Hadoop by running the command below
sbin/stop-dfs.sh
```
