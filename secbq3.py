from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, count
import os

def main():
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("CustomerTransactionETL") \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .getOrCreate()

    # Set log level to ERROR to reduce verbose output
    spark.sparkContext.setLogLevel("ERROR")

    # Define file paths
    customers_path = "customer_shopping_data.csv"
    transactions_path = "flattened_customer_account_balance.csv"  # Corrected filename

    # Check if files exist
    if not os.path.exists(customers_path):
        print(f"Error: {customers_path} not found!")
        print("Please make sure the file exists in the current directory")
        spark.stop()
        return

    if not os.path.exists(transactions_path):
        print(f"Error: {transactions_path} not found!")
        print("Please run the JSON flattening script first to generate this file")
        spark.stop()
        return
    
    try:
        print("Reading customer data...")
        customers = spark.read.option("header", True).option("inferSchema", True).csv(customers_path)
        
        print("Reading transaction data...")
        transactions = spark.read.option("header", True).option("inferSchema", True).csv(transactions_path)

        customers.printSchema()
        customers.show(5)

        transactions.printSchema()
        transactions.show(5)

        print("\nPerforming join operation...")
        joined_df = customers.join(transactions, on="customer_id", how="inner")
        
        print("Joined data sample:")
        joined_df.show(5)

        # Calculate transaction amount
        joined_df = joined_df.withColumn("transaction_amount", col("price") * col("quantity"))
        
        print("Data with transaction amount:")
        joined_df.select("customer_id", "price", "quantity", "transaction_amount").show(5)

        # Filter transactions above 5000
        filtered_df = joined_df.filter(col("transaction_amount") > 5000)
        
        print(f"Filtered transactions (>5000): {filtered_df.count()} records")
        filtered_df.select("customer_id", "transaction_amount", "account_type").show(5)

        # Aggregate by account type
        aggregated_df = filtered_df.groupBy("account_type").agg(
            sum("transaction_amount").alias("total_spent"),
            count("*").alias("transaction_count")
        )

        aggregated_df.show()

        
    finally:
        # Stop Spark session
        spark.stop()
        print("\n Spark session stopped successfully")

if __name__ == "__main__":
    main()