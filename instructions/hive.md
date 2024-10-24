# Hive and storage of data in the Hive database

**Important remark**: Before proceeding to this guide, complete all steps from instruction hdfs_cluster.md and yarn_mapred.md with deployment of Hadoop cluster!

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

2. Connect to NameNode:
```bash
# And pass REMOTE_USER_PASS after being asked to do so
ssh $(REMOTE_USER_NAME)@$(name_node.name)
```

3. Install postgresql-16:
```bash
sudo apt install postgresql-16
```

4. Switch to Postgres user:
```bash
sudo -i -u postgres
```

5. Enter Postgresql CLI:
```bash
psql
```

6. Run the following commands:
```bash
# Create a database for metadata
CREATE DATABASE metastore;
# Create a spcial user for hive
CREATE USER hive with PASSWORD 'hiveMegaPass';
# Give all privileges to this user
GRANT ALL PRIVILEGES ON DATABASE "metastore" TO 'hive';
# Make this user the owner of newly created database
# (required to give enough access)
ALTER DATABASE metastore OWNER to hive;
```

7. Exit the CLI:
```bash
\q
```

8. Switch back to user team:
```bash
exit
```

9. Copy the content of file _configs/postgres/generated/postgresql.conf_ from your local machine to the _/etc/postgresql/16/main/postgresql.conf_ on NameNode

10. Copy the content of file _configs/postgres/generated/pg_hba.conf_ from your local machine to the _/etc/postgresql/16/main/pg_hba.conf_ on NameNode

11. Restart the Posttgresl:
```bash
sudo systemctl restart postgresql
```

12. Return to JumpNode:
```bash
exit
```

13. Install Postgresql client to make JumpNode interact with Postgresql on NameNode:
```bash
sudo apt install postgresql-client-16
```

14. Switch to hadoop user:
```bash
sudo -i -u hadoop
```

15. Run the following command and wait till hive package is downloaded:
```bash
wget https://dlcdn.apache.org/hive/hive-4.0.1/apache-hive-4.0.1-bin.tar.gz
```

16. Unarchive hive package:
```bash
tar -xvzf apache-hive-4.0.1-bin.tar.gz
```

17. Get to the following directory:
```bash
cd apache-hive-4.0.1-bin/lib/
```

18. Install JDBC driver to allow hive to connect to postgresql:
```bash
wget https://jdbc.postgresql.org/download/postgresql-42.7.4.jar
```

19. Get to the following directory:
```bash
cd ../conf/
```

20. Copy the content of file _configs/hadoop/generated/hive-site.xml_ from your local machine to the _hive-site.xml_ on JumpNode in the current directory

21. Copy the content of file _configs/hadoop/generated/jn\_.profile_ from your local machine to the _~/.profile_ on JumpNode

22. Activate ~/.profile:
```bash
source ~/.profile
```

23. Create folders for Hive in Hadoop system and give required permissions:
```bash
# Create foder
hdfs dfs -mkdir -p user/hive/warehouse
# Give required permissions
hdfs dfs -chmod g+w /tmp
hdfs dfs -chmod g+w user/hive/warehouse
```

24. Get to the following directory:
```bash
cd ../
```

25. Init Hive schema
```bash
bin/schematool -dbType postgres -initSchema
```

26. Start the Hive
```bash
hive --hiveconf hive.server2.enable.doAs=false --hiveconf hive.security.authorization.enabled=false --service hiveserver2 1>> /tmp/hs2.log 2>> /tmp/hs2.log &
```

27. Let's try to connect to Hive CLI: beeline:
```bash
beeline -u jdbc:hive2://$(jump_node.name):5433
```

28. Create test database for furter usage in beeline and exit the CLI:
```bash
CREATE DATABASE test;

\q
```

The setup is finished!

Now you can access:
- Hive service interface by: https://\$(external):10002/

Now as we have Hive set, we can enrich our Hadoop system with data! (finally :))

Data can be found on Yandex Disk by following link: [data](https://www.kaggle.com/datasets/microize/newyork-yellow-taxi-trip-data-2020-2019/data?select=yellow_tripdata_2019-08.csv)

**TODO:**
- Preprocess data
- Write guide for pushing data to Hadoop and then to Hive
- Realize partitioning
