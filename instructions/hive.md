# Configuring Hive and Loading Data to a Hive Database
  - [Parameters and Parametrized Commands Notation](#parameters-and-parametrized-commands-notation)
  - [Additional Remarks](#additional-remarks)
  - [Install PostgreSQL and Create Metastore Database](#install-postgresql-and-create-metastore-database)
  - [Install and Configure Hive](#install-and-configure-hive)
  - [Load Data to Hive Database](#load-data-to-hive-database)
  - [Partitioning Data](#partitioning-data)

**IMPORTANT NOTE**: Before following this guide, ensure you have completed all steps in the
[hdfs_cluster.md](hdfs_cluster.md) and [yarn_mapred.md](yarn_mapred.md) instructions for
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

## Install PostgreSQL and Create Metastore Database
Connect to JumpNode:
```bash
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
```

Connect to NameNode:
```bash
# And pass REMOTE_USER_PASS after being asked to do so
ssh $(REMOTE_USER_NAME)@$(name_node.name)
```

Install postgresql-16:
```bash
sudo apt install postgresql-16
```

Switch to Postgres user:
```bash
sudo -i -u postgres
```

Enter Postgresql CLI:
```bash
psql
```

Run the following commands:
```bash
# Create a database for metadata
CREATE DATABASE metastore;
# Create a spcial user for hive
CREATE USER hive with PASSWORD 'hiveMegaPass';
# Give all privileges to this user
GRANT ALL PRIVILEGES ON DATABASE "metastore" TO hive;
# Make this user the owner of newly created database
# (required to give enough access)
ALTER DATABASE metastore OWNER to hive;
```

Exit the CLI:
```bash
\q
```

Switch back to user REMOTE_USER_NAME:
```bash
exit
```

Replace the content of `/etc/postgresql/16/main/postgresql.conf` on NameNode with the content
of `configs/postgres/generated/postgresql.conf` file from your local machine

Replace the content of `/etc/postgresql/16/main/pg_hba.conf` on NameNode with the content
of `configs/postgres/generated/pg_hba.conf` file from your local machine

Restart the Posttgresl:
```bash
sudo systemctl restart postgresql
```

Return to JumpNode:
```bash
exit
```

Install Postgresql client to make JumpNode interact with Postgresql on NameNode:
```bash
sudo apt install postgresql-client-16
```

## Install and Configure Hive
Switch to hadoop user:
```bash
sudo -i -u hadoop
```

Unarchive hadoop package on JumpNode since previous guide:
```bash
tar -xvzf hadoop-3.4.0.tar.gz
```

Connect to NameNode, transfer all modified hadoop configs to JumpNode and return to JumpNode:
```bash
# Connect to NameNode
ssh hadoop@$(name_node.name)

# Get to the hadoop configs directory
cd hadoop-3.4.0/etc/hadoop

# Transfer all modified hadoop configs to JumpNode
scp hadoop-env.sh $(jump_node.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
scp core-site.xml $(jump_node.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
scp hdfs-site.xml $(jump_node.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
scp workers $(jump_node.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
scp mapred-site.xml $(jump_node.name):/home/hadoop/hadoop-3.4.0/etc/hadoop
scp yarn-site.xml $(jump_node.name):/home/hadoop/hadoop-3.4.0/etc/hadoop

# Return to JumpNode
exit
```

Run the following command and wait till hive package is downloaded:
```bash
wget https://archive.apache.org/dist/hive/hive-4.0.0-alpha-2/apache-hive-4.0.0-alpha-2-bin.tar.gz
```

Unarchive hive package:
```bash
tar -xvzf apache-hive-4.0.0-alpha-2-bin.tar.gz
```

Get to the following directory:
```bash
cd apache-hive-4.0.0-alpha-2-bin/bin
```

Install JDBC driver to allow hive to connect to postgresql:
```bash
wget https://jdbc.postgresql.org/download/postgresql-42.7.4.jar
```

Get to the following directory:
```bash
cd ../conf/
```

Create `hive-site.xml` on JumpNode in the current directory and copy the content of file
`configs/hadoop/generated/hive-site.xml` from your local machine to it

Replace the content of `~/.profile` on JumpNode with the content
of `configs/hadoop/generated/jn_.profile` file from your local machine

Activate `~/.profile`:
```bash
source ~/.profile
```

Create folders for Hive in Hadoop file system and give required permissions (_please note that all Hadoop services
must be started before you proceed; you can look at how to start them in the [previous guide about YARN](yarn_mapred.md)_):

```bash
# Create folders
hdfs dfs -mkdir -p /user/hive/warehouse
hdfs dfs -mkdir -p /tmp
# Give required permissions
hdfs dfs -chmod g+w /tmp
hdfs dfs -chmod g+w /user/hive/warehouse
```

Get to the following directory:
```bash
cd ../
```

Init Hive schema
```bash
bin/schematool -dbType postgres -initSchema
```

Start the Hive
```bash
hive --hiveconf hive.server2.enable.doAs=false --hiveconf hive.security.authorization.enabled=false --service hiveserver2 1>> /tmp/hs2.log 2>> /tmp/hs2.log &
```

Let's try to connect to beeline (Hive CLI):
```bash
beeline -u jdbc:hive2://$(jump_node.name):5433
```

Create test database for further usage in beeline and exit the CLI:
```bash
CREATE DATABASE test;

# Exit beeline
!q
```

The setup is finished!

Now you can access:
- Hive service interface by: http://\$(external):10002/

## Load Data to Hive Database
Now as we have Hive set, we can enrich our Hadoop system with data and store it in SQL-like form! (finally :))

Data can be found on Yandex Disk by following link: [data](https://disk.yandex.ru/d/V01PHJaNheU_pg)

Create folder in hdfs for input data and give required permissions:
```bash
# Since last step, you are currently on JumpNode under hadoop user
hdfs dfs -mkdir /input
hdfs dfs -chmod g+w /input
```

Put downloaded data to HDFS:
```bash
# Put data to HDFS
hdfs dfs -put path/to/data/hadoop_data_taxi.csv /input

# Get info about the data
hdfs fsck /input/hadoop_data_taxi.csv
```

Now let's transform this file to relational data.

Connect to beeline (Hive CLI):
```bash
beeline -u jdbc:hive2://$(jump_node.name):5433
```

Run the following commands:
```bash
# Use earlier created database
USE test;

# Create temporary table for the data
CREATE TABLE IF NOT EXISTS test.taxi_data_temp (
    VendorID                    INT,
    tpep_pickup_datetime        TIMESTAMP,
    tpep_dropoff_datetime       TIMESTAMP,
    passenger_count             INT,
    trip_distance               DECIMAL(5, 2),
    payment_type                INT,
    tip_amount                  DECIMAL(5, 2),
    total_amount                DECIMAL(7, 2),
    date_month                  STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '\t'
;

# Load data to Hive
LOAD DATA INPATH '/input/hadoop_data_taxi.csv' INTO TABLE test.taxi_data_temp;
```

Run typical SQL command on newly created table (just for testing purposes):
```bash
SELECT COUNT(*) FROM test.taxi_data_temp;
```
## Partitioning Data
It's better to store data in partitioned format, so, let's do so:
```bash
# Create table with partitioning
CREATE TABLE IF NOT EXISTS test.taxi_data_partitioned (
    VendorID                    INT,
    tpep_pickup_datetime        TIMESTAMP,
    tpep_dropoff_datetime       TIMESTAMP,
    passenger_count             INT,
    trip_distance               DECIMAL(5, 2),
    payment_type                INT,
    tip_amount                  DECIMAL(5, 2),
    total_amount                DECIMAL(7, 2)
)
PARTITIONED BY (date_month STRING)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '\t'
;

# Load data to this table from temporary table
INSERT OVERWRITE TABLE test.taxi_data_partitioned
PARTITION(date_month)
    SELECT
        VendorID,
        tpep_pickup_datetime,
        tpep_dropoff_datetime,
        passenger_count,
        trip_distance,
        payment_type,
        tip_amount,
        total_amount,
        date_month
    FROM test.taxi_data_temp
;

# Drop temporary table
DROP TABLE IF EXISTS test.taxi_data_temp;

# Exit beeline
!q
```

Now data is stored in HDFS with Hive in partitioned format!
