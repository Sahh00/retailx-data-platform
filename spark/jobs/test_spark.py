from pyspark.sql import SparkSession


spark = (
    SparkSession.builder
    .appName("RetailX-Spark-Test")
    .getOrCreate()
)

df = spark.range(10)

df.show()

spark.stop()