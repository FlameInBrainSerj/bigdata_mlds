# Running Spark on our cluster
- [Parameters and Parametrized Commands Notation](#parameters-and-parametrized-commands-notation)
- [Additional Remarks](#additional-remarks)
- [Configuring system](#configuring-system)
- [Setting up venv](#setting-up-venv)
- [Running spark job](#running-spark-job)

**IMPORTANT NOTE**: Before following this guide, ensure you have completed all steps in the [hdfs_cluster.md](hdfs_cluster.md), [yarn_mapred.md](yarn_mapred.md), [hive.md](hive.md) instructions for deploying components of the Hadoop cluster.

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

## Configuring system
Connect to JumpNode:
```bash
ssh -i path/to/ssh_key $(REMOTE_USER_NAME)@$(external)
```

Install venv package:
```bash
sudo apt install python3.12-venv
```

Switch to hadoop user:
```bash
sudo -i -u hadoop
```

Edit the `.profile`:
```bash
nano .profile
```

Ensure that you have these paths:
```bash
export HADOOP_HOME=/home/hadoop/hadoop-3.4.0
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin

export PATH=$JAVA_HOME/bin:$PATH
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop

export HIVE_HOME=/home/hadoop/apache-hive-4.0.0-alpha-2-bin
export HIVE_CONF_DIR=$HIVE_HOME/conf
export HIVE_AUX_JARS_PATH=$HIVE_HOME/lib/*
export PATH=$PATH:$HIVE_HOME/bin
```

Save the file and activate it:
```bash
source .profile
```

Now let's start the Hive metastore:
```bash
kill -9 $(pgrep -f Hive)
hive --service metastore 1>> /tmp/ms.log 2>> /tmp/ms.log &
```

## Setting up venv
After that we can create a python venv named `.spark-venv` and install required packages:
```bash
python3 -m venv .spark-venv
source .spark-venv/bin/activate

pip install pyspark onetl
```

## Running spark job
Lets go step-by-step in our script (`spark/jobs/spark_base_job.py`) to run the Spark Job:
```python
from onetl.connection import Hive, SparkHDFS
from onetl.db import DBWriter
from onetl.file import FileDFReader
from onetl.file.format import CSV
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import (
    DoubleType,
    IntegerType,
    StructField,
    StructType,
    TimestampType,
)
from pyspark.sql.window import Window

# Init the Spark session
spark = (
    SparkSession.builder.master("yarn")
    .appName("test")
    .config("spark.sql.warehouse.dir", "/user/hive/warehouse")
    .config("spark.hive.metastore.uris", "thrift://team-10-jn:9083")
    .enableHiveSupport()
    .getOrCreate()
)

# We need hdfs and hive connections
# That's where we have our data
hdfs = SparkHDFS(host="team-10-nn", port=9000, spark=spark, cluster="test")
hive = Hive(spark=spark, cluster="test")

# Define the schema
df_schema = StructType(
    [
        StructField("VendorID", IntegerType()),
        StructField("tpep_pickup_datetime", TimestampType()),
        StructField("tpep_dropoff_datetime", TimestampType()),
        StructField("passenger_count", IntegerType()),
        StructField("trip_distance", DoubleType()),
        StructField("payment_type", IntegerType()),
        StructField("tip_amount", DoubleType()),
        StructField("total_amount", DoubleType()),
        StructField("date_month", TimestampType()),
    ],
)

# Read the file
reader = FileDFReader(
    connection=hdfs,
    format=CSV(delimiter="\t", header=True),
    source_path="/input",
    df_schema=df_schema,
)
df = reader.run(["hadoop_data_taxi.csv"])

# Let's aggregate by day
df = df.withColumn("day", F.date_format(F.col("tpep_pickup_datetime"), "dd-MM-yyyy"))

# So basically the initial idea was to use "day" for partitioning
# Let's pretend and use Q1, Q2, etc now
# This reduces the amount of partitions as required
df = df.withColumn("quartile", F.quarter(F.col("tpep_pickup_datetime")))

# As one of transformations, let's get the most productive vendor
vendor_mode = df.groupBy("day", "VendorID").count()
most_frequent_vendor = (
    vendor_mode.withColumn(
        "rank", F.row_number().over(Window.partitionBy("day").orderBy(F.desc("count")))
    )
    .filter(F.col("rank") == 1)
    .select("day", F.col("VendorID").alias("most_frequent_vendor_id"))
)

# And here we calculate some metrics to get to 5+ functions over our data
full_report = (
    df.groupBy("day")
    .agg(
        F.max("total_amount").alias("max_total_amount"),            # Max total_amount
        F.min("total_amount").alias("min_total_amount"),            # Min total_amount
        F.sum("total_amount").alias("total_total_amount"),          # Sum total_amount
        F.mean("tip_amount").alias("mean_tip_amount"),              # Mean tip_amount
        F.mean("passenger_count").alias("mean_passenger_count"),    # Mean passenger_count
        F.first("quartile").alias("quartile"),                      # Add quartile number
    )
    .join(most_frequent_vendor, on="day", how="left")               # Get the most frequent vendor
)

# Repartition the table
full_report = full_report.repartition("quartile")

# Save it
writer = DBWriter(
    connection=hive,
    table="test.spark_taxi_data_partitioned",
    options={"if_exists": "replace_entire_table", "partitionBy": "quartile"},
)
writer.run(full_report)
```

Create the file `spark_base_job.py` and copy the content of file `spark/jobs/spark_base_job.py` from your local machine to it

Run the script:
```bash
python spark_base_job.py
```

Now you successfully run the Spark Job and have you transformed data stored in HDFS with Hive in partitioned format!
