from pyspark.sql import SparkSession

def get_spark():
    spark = (
        SparkSession.builder
        .appName("RetailDataPlatform")
        .master("local[*]")
        .getOrCreate()
    )
    return spark