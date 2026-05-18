#Sample data
sales_data = [
    ("T1", "P1", "US", 100.0, "ACTIVE", "2024-01-01"),
    ("T2", "P1", "US", 200.0, "ACTIVE", "2024-01-01"),
    ("T3", "P2", "EU", 150.0, "INACTIVE", "2024-01-01"),
    ("T4", "P2", "EU", None, "ACTIVE", "2024-01-01"),
    ("T5", "P3", "IN", 300.0, "ACTIVE", "2024-01-02")
]
from pyspark.sql import SparkSession
import os

os.environ["PYSPARK_PYTHON"] = "python"
os.environ["PYSPARK_DRIVER_PYTHON"] = "python"

spark = SparkSession.builder.appName("RetailTest").master("local").getOrCreate()
for row in sales_data:
    for element in row:
        print(element, end=" | ")

columns = ["transaction_id", "product_id", "region", "amount", "status", "date"]
print(columns)
print(sales_data)

sales_df = spark.createDataFrame(sales_data, columns)
sales_df.show(1)