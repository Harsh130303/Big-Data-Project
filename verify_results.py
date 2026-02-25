from spark_setup import get_spark_session
import data_loader
import preprocessor
import analytics
from pyspark.sql import functions as F

def verify():
    spark = get_spark_session("Final_Verification")
    try:
        print("Loading and cleaning data...")
        df = data_loader.load_events(spark)
        df = preprocessor.clean_events(df)
        
        print(f"Total Cleaned Records: {df.count():,}")
        
        print("\n--- Project Results: Conversion Funnel ---")
        funnel = analytics.get_conversion_funnel(df)
        funnel.show()
        
        print("\n--- Project Results: Top Products ---")
        pop = analytics.get_product_popularity(df)
        pop.filter(F.col("event") == "view").show(5)
        
        # Test if we can write a single small CSV as a summary
        print("\nGenerating final CSV summary...")
        funnel.toPandas().to_csv("summary_funnel.csv", index=False)
        print("Summary saved to 'summary_funnel.csv'")
        
    finally:
        spark.stop()

if __name__ == "__main__":
    verify()
