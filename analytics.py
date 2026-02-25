from pyspark.sql import functions as F

def get_product_popularity(df):
    """
    Calculates popularity based on event types.
    """
    return df.groupBy("itemid", "event").count() \
             .sort(F.desc("count"))

def get_conversion_funnel(df):
    """
    Calculates the funnel: unique visitors per stage.
    """
    return df.groupBy("event").agg(
        F.countDistinct("visitorid").alias("unique_visitors")
    ).sort(F.desc("unique_visitors"))

def get_peak_activity(df):
    """
    Analyzes activity by hour.
    """
    return df.groupBy("hour").count().sort(F.asc("hour"))

def get_top_selling_products(df):
    """
    Finds products with the most 'transaction' events.
    """
    return df.filter(F.col("event") == "transaction") \
             .groupBy("itemid").count() \
             .sort(F.desc("count"))
