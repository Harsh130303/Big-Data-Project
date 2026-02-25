from spark_setup import get_spark_session
from pyspark.sql import functions as F
import data_loader

def main():
    # 1. Initialize Spark
    print("Initializing Spark...")
    spark = get_spark_session("ECommerce_Verification")
    
    try:
        # 2. Load Events
        print("Loading events data...")
        raw_events_df = data_loader.load_events(spark)
        
        # 3. Preprocessing & Cleaning
        print("Cleaning and preprocessing data...")
        import preprocessor
        events_df = preprocessor.clean_events(raw_events_df)
        events_df.cache() # Cache the cleaned data as it will be used multiple times
        
        # 4. Core Analytics
        import analytics
        print("\n--- Project Milestone: Scalable Analytics ---")
        
        print("\n1. Conversion Funnel (Unique Visitors):")
        funnel = analytics.get_conversion_funnel(events_df)
        funnel.show()
        
        print("\n2. Top 10 Most Viewed Products:")
        pop = analytics.get_product_popularity(events_df)
        pop.filter(F.col("event") == "view").show(10)
        
        print("\n3. Peak Activity Times (Hourly):")
        peak = analytics.get_peak_activity(events_df)
        peak.show(24)
        
        # 5. Saving Results (Optimization Part)
        print("\nSaving processed results to Parquet for optimization...")
        events_df.write.mode("overwrite").parquet("data/processed_events.parquet")
        print("Done! Data saved to 'data/processed_events.parquet'")
        
    finally:
        # 4. Cleanup
        print("Stopping Spark session...")
        spark.stop()

if __name__ == "__main__":
    main()
