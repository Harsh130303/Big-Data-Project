# Large-Scale E-Commerce User Behavior Analysis (Big Data)

## 🎯 Overview
This project is a high-performance data pipeline built with **Apache Spark** (PySpark) to analyze millions of user events from an e-commerce platform. It transforms raw traffic logs into actionable business insights, visualizing them through an **Interactive Streamlit Dashboard**.

## 🚀 Key Features
- **Scalable Processing**: Handles millions of rows (views, cart adds, purchases) using distributed computing.
- **Conversion Funnel**: Tracks the customer journey from landing to final checkout.
- **Deduplication & Cleaning**: Automated ETL pipeline to normalize timestamps and handle missing data.
- **Performance Optimized**: Uses **Parquet** columnar storage for 10x faster data retrieval than CSV.
- **Interactive UI**: A live dashboard built with Streamlit to filter products and analyze trends.

## 🛠️ Tech Stack
- **Engine**: Apache Spark (PySpark)
- **Dashboard**: Streamlit, Plotly
- **Storage**: Apache Parquet
- **Environment**: Java 17, Python 3.12+

## 📁 Structure
- `main.py`: The core Spark pipeline orchestrator.
- `dashboard.py`: Interactive Streamlit application.
- `preprocessor.py`: Cleaning and Feature Engineering logic.
- `analytics.py`: Distributed aggregation logic.
- `spark_setup.py`: Environment configuration (JVM/Hadoop shim).
- `data_loader.py`: Ingestion logic for various data formats.

## 📊 Sample Insights
- **Conversion Rate**: ~0.8% overall conversion from View to Purchase.
- **Active Hours**: Peak user activity identified during UTC midnight hours.
- **Top Products**: Real-time identification of trending items based on engagement score.

## ⚙️ How to Run
1. **Prerequisites**: Ensure you have Java 17 and Python installed.
2. **Setup**:
   ```bash
   pip install pyspark streamlit pandas plotly
   ```
3. **Run Pipeline**:
   ```bash
   python main.py
   ```
4. **Launch Dashboard**:
   ```bash
   streamlit run dashboard.py
   ```

---
*Developed as a Big Data Engineering showcase.*
