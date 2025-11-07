import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set up plotting style
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

def load_and_prepare_data():
    """Load and prepare the customer shopping dataset"""
    # Load dataset
    df = pd.read_csv('customer_shopping_data.csv')
    
    # Display first few rows
    print("First 5 rows of the dataset:")
    print(df.head())
    
    # Check dataset shape and info
    print("\nDataset shape:", df.shape)
    print("\nDataset info:")
    df.info()
    
    # Check for missing or duplicate values
    print("\nMissing values per column:")
    print(df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    
    # Check memory usage
    mem_mb = df.memory_usage(deep=True).sum() / 1e6
    print(f"Memory usage after optimization: {mem_mb:.2f} MB")
    
    return df

def feature_engineering(df):
    """Perform feature engineering on the dataset"""
    # Compute Total Spent
    df['total_spent'] = df['quantity'] * df['price']
    print("\nFeature Engineering - Total Spent:")
    print(df[['invoice_no', 'customer_id', 'quantity', 'price', 'total_spent']].head())
    
    return df

def perform_aggregations(df):
    """Perform various aggregations on the dataset"""
    # Aggregation - Total Spend per Customer
    customer_spend = (
        df.groupby('customer_id')['total_spent']
        .sum()
        .reset_index()
        .sort_values('total_spent', ascending=False)
    )
    
    # Display top 5 spenders
    top5_spenders = customer_spend.head(5)
    print("\nTop 5 Spenders:")
    print(top5_spenders)
    
    # Aggregations by Different Segments
    # Average spending per gender
    avg_spend_gender = df.groupby('gender')['total_spent'].mean().reset_index()
    
    # Average spending per category
    avg_spend_category = df.groupby('category')['total_spent'].mean().reset_index()
    
    # Total quantity & spend by payment method
    payment_summary = (
        df.groupby('payment_method')
        .agg({'quantity': 'sum', 'total_spent': 'sum'})
        .reset_index()
    )
    
    # Display summaries
    print("\nAverage Spend by Gender:")
    print(avg_spend_gender)
    print("\nAverage Spend by Category:")
    print(avg_spend_category.head())
    print("\nPayment Summary:")
    print(payment_summary)
    
    # Identifying Top Categories per Gender
    top_cat_gender = (
        df.groupby(['gender', 'category'])['total_spent']
        .sum()
        .reset_index()
        .sort_values(['gender', 'total_spent'], ascending=[True, False])
        .groupby('gender')
        .head(3)
    )
    print("\nTop 3 Categories by Gender:")
    print(top_cat_gender)
    
    return avg_spend_gender, avg_spend_category, payment_summary, top_cat_gender

def create_visualizations(avg_spend_gender, avg_spend_category):
    """Create visualizations for the analysis"""
    # Bar: average spending by gender
    plt.figure()
    sns.barplot(x='gender', y='total_spent', data=avg_spend_gender)
    plt.title("Average Spending by Gender")
    plt.ylabel("Average Total Spent")
    plt.tight_layout()
    plt.show()
    
    # Bar: average spending by category
    plt.figure(figsize=(12, 6))
    sns.barplot(x='category', y='total_spent', data=avg_spend_category)
    plt.title("Average Spending by Category")
    plt.xticks(rotation=45)
    plt.ylabel("Average Total Spent")
    plt.tight_layout()
    plt.show()

def main():
    """Main function to run the complete analysis"""
    print("=== Customer Shopping Data Analysis ===\n")
    
    # Load and prepare data
    df = load_and_prepare_data()
    
    # Feature engineering
    df = feature_engineering(df)
    
    # Perform aggregations
    avg_spend_gender, avg_spend_category, payment_summary, top_cat_gender = perform_aggregations(df)
    
    # Create visualizations
    print("\n=== Creating Visualizations ===")
    create_visualizations(avg_spend_gender, avg_spend_category)
    
    print("\n=== Analysis Complete ===")

if __name__ == "__main__":
    main()