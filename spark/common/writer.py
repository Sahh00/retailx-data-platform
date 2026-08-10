from pyspark.sql import DataFrame
from common.config import pg_config

class SparkWriter:

    @staticmethod
    def write_to_s3(df: DataFrame, path: str, format: str = "parquet", mode: str = "overwrite", partition_by: list = None):
        writer = df.write.format(format).mode(mode)
        if partition_by:
            writer = writer.partitionBy(*partition_by)
        writer.save(path)

    @staticmethod
    def write_to_postgres(df: DataFrame, table_name: str, mode: str = "append"):
        df.write.format("jdbc") \
            .option("url", pg_config.jdbc_url) \
            .option("dbtable", table_name) \
            .option("user", pg_config.user) \
            .option("password", pg_config.password) \
            .option("driver", "org.postgresql.Driver") \
            .mode(mode) \
            .save()