from pyspark.sql import SparkSession
from common.config import minio_config, pg_config

def get_spark_session(app_name: str = "RetailX-Spark-Job") -> SparkSession:
    builder = (
        SparkSession.builder.appName(app_name)
        # Suporte S3 / MinIO
        .config("spark.hadoop.fs.s3a.endpoint", f"http://{minio_config.endpoint}")
        .config("spark.hadoop.fs.s3a.access.key", minio_config.access_key)
        .config("spark.hadoop.fs.s3a.secret.key", minio_config.secret_key)
        .config("spark.hadoop.fs.s3a.path.style.access", "true")
        .config("spark.jars.packages",",".join(["org.postgresql:postgresql:42.7.3","org.apache.hadoop:hadoop-aws:3.3.4","io.delta:delta-spark_2.12:3.2.0"])
)
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
        .config("spark.sql.extensions","io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog","org.apache.spark.sql.delta.catalog.DeltaCatalog")
        .config("spark.sql.execution.arrow.pyspark.enabled", "true")
    )
    return builder.getOrCreate()