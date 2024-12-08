from datetime import datetime, timedelta

from airflow.operators.python import PythonOperator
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

from airflow import DAG


def taxi_data_spark_job():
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
    df = df.withColumn(
        "day", F.date_format(F.col("tpep_pickup_datetime"), "dd-MM-yyyy")
    )

    # So basically the initial idea was to use "day" for partitioning
    # Let's pretend and use Q1, Q2, etc now
    # This reduces the amount of partitions as required
    df = df.withColumn("quartile", F.quarter(F.col("tpep_pickup_datetime")))

    # As one of transformations, let's get the most productive vendor
    vendor_mode = df.groupBy("day", "VendorID").count()
    most_frequent_vendor = (
        vendor_mode.withColumn(
            "rank",
            F.row_number().over(Window.partitionBy("day").orderBy(F.desc("count"))),
        )
        .filter(F.col("rank") == 1)
        .select("day", F.col("VendorID").alias("most_frequent_vendor_id"))
    )

    # And here we calculate some metrics to get to 5+ functions over our data
    full_report = (
        df.groupBy("day")
        .agg(
            F.max("total_amount").alias("max_total_amount"),  # Max total_amount
            F.min("total_amount").alias("min_total_amount"),  # Min total_amount
            F.sum("total_amount").alias("total_total_amount"),  # Sum total_amount
            F.mean("tip_amount").alias("mean_tip_amount"),  # Mean tip_amount
            F.mean("passenger_count").alias(
                "mean_passenger_count"
            ),  # Mean passenger_count
            F.first("quartile").alias("quartile"),  # Add quartile number
        )
        .join(
            most_frequent_vendor, on="day", how="left"
        )  # Get the most frequent vendor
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


with DAG(
    "process_taxi_data_dag",
    default_args={
        "owner": "airflow",
        "depends_on_past": False,
        "email_on_failure": False,
        "email_on_retry": False,
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
    },
    description="DAG to process taxi data using Spark and save to Hive",
    schedule_interval=None,
    start_date=datetime(2024, 12, 8),
    catchup=False,
) as dag:
    PythonOperator(
        task_id="taxi_data_spark_job",
        python_callable=taxi_data_spark_job,
    )
