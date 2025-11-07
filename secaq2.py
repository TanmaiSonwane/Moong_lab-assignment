from pandas import json_normalize
import pandas as pd
import json

def flatten_json():
    # Load nested JSON
    with open("customer_account_balance_updated.json", "r") as f:
        data = json.load(f)

    # Show sample structure
    print("Sample JSON structure:\n")
    print(json.dumps(data[0], indent=4) if isinstance(data, list) else "Data loaded successfully")

    # Flatten JSON
    df = json_normalize(data, record_path=["accounts"], meta=[["customer", "id"]])
    df.rename(columns={"customer.id": "customer_id"}, inplace=True)
    df = df[["customer_id", "account_type", "balance"]]

    # Save to CSV
    df.to_csv("flattened_customer_account_balance.csv", index=False)
    print("\n✅ Flattened data saved to 'flattened_customer_account_balance.csv'\n")
    print(df.head())
    return df

def main():
    df = flatten_json()
    print(f"\nRecords: {len(df)}, Unique Customers: {df['customer_id'].nunique()}")
    print(f"Account Types: {df['account_type'].unique().tolist()}")
    print(f"Balance Range: {df['balance'].min():.2f} - {df['balance'].max():.2f}")

if __name__ == "__main__":
    main()
