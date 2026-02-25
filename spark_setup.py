import os
import sys
from pyspark.sql import SparkSession

def get_spark_session(app_name="ECommerceAnalysis"):
    """
    Initializes a Spark session with the necessary configurations.
    """
    # Set JAVA_HOME specifically for this session if not already in environment
    java_home = r"C:\Program Files\Eclipse Adoptium\jdk-17.0.18.8-hotspot"
    if os.path.exists(java_home):
        os.environ["JAVA_HOME"] = java_home
        os.environ["PATH"] = os.path.join(java_home, "bin") + os.pathsep + os.environ.get("PATH", "")
    
    # Set HADOOP_HOME to the local directory containing winutils.exe
    project_root = os.getcwd()
    hadoop_home = os.path.join(project_root, "hadoop")
    if os.path.exists(hadoop_home):
        os.environ["HADOOP_HOME"] = hadoop_home
        os.environ["PATH"] = os.path.join(hadoop_home, "bin") + os.pathsep + os.environ.get("PATH", "")
    
    spark = SparkSession.builder \
        .appName(app_name) \
        .config("spark.sql.shuffle.partitions", "4") \
        .config("spark.driver.memory", "2g") \
        .getOrCreate()
    
    return spark

if __name__ == "__main__":
    # Test session creation
    session = get_spark_session()
    print("Spark Session Created Successfully!")
    print(f"Spark Version: {session.version}")
    session.stop()
