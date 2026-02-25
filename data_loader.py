from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, LongType, StringType, DoubleType

def load_events(spark, path="data/events.csv"):
    """
    Loads the events.csv file into a Spark DataFrame.
    Format: timestamp,visitorid,event,itemid,transactionid
    """
    # Define schema for better performance and type safety
    schema = StructType([
        StructField("timestamp", LongType(), True),
        StructField("visitorid", LongType(), True),
        StructField("event", StringType(), True),
        StructField("itemid", LongType(), True),
        StructField("transactionid", DoubleType(), True) # transactionalid can be null (represented as double/float in some CSV parsers)
    ])
    
    df = spark.read.csv(path, header=True, schema=schema)
    return df

def load_category_tree(spark, path="data/category_tree.csv"):
    return spark.read.csv(path, header=True, inferSchema=True)

def load_item_properties(spark, paths=["data/item_properties_part1.csv", "data/item_properties_part2.csv"]):
    return spark.read.csv(paths, header=True, inferSchema=True)
