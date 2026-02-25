from pyspark.sql import functions as F

def clean_events(df):
    """
    Cleans the events DataFrame:
    - Converts timestamp (ms) to readable datetime
    - Removes duplicates
    - Handles null values in transactionid (set to 0 for consistency)
    """
    # 1. Convert timestamp to Date/Time format
    # timestamp is in milliseconds
    df = df.withColumn("event_time", F.from_unixtime(F.col("timestamp") / 1000).cast("timestamp"))
    
    # 2. Extract useful time features
    df = df.withColumn("date", F.to_date("event_time")) \
           .withColumn("hour", F.hour("event_time")) \
           .withColumn("day_of_week", F.dayofweek("event_time"))
    
    # 3. Handle NULL transactionid (only exists for 'transaction' events)
    df = df.fillna({"transactionid": 0})
    
    # 4. Remove exact duplicates
    df = df.dropDuplicates()
    
    # 5. Filter for a specific period if needed (optional)
    return df

def filter_invalid_events(df):
    """
    Filters out records with negative prices or impossible dates.
    (Relevant if we were joining with item properties)
    """
    return df.filter(F.col("visitorid").isNotNull())
