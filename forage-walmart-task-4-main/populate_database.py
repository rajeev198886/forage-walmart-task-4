import sqlite3
import pandas as pd

# Database file
DATABASE = "shipment_database.db"

# CSV files
CSV0 = "data/shipping_data_0.csv"
CSV1 = "data/shipping_data_1.csv"
CSV2 = "data/shipping_data_2.csv"

try:
    # Connect to the database
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    print("Database connected successfully!")

    # Read CSV files
    print("Reading shipping_data_0.csv...")
    df0 = pd.read_csv(CSV0)
    print("✓ shipping_data_0.csv loaded")

    print("Reading shipping_data_1.csv...")
    df1 = pd.read_csv(CSV1)
    print("✓ shipping_data_1.csv loaded")

    print("Reading shipping_data_2.csv...")
    df2 = pd.read_csv(CSV2)
    print("✓ shipping_data_2.csv loaded")

    # Display first 5 rows
    print("\n========== Spreadsheet 0 ==========")
    print(df0.head())

    print("\n========== Spreadsheet 1 ==========")
    print(df1.head())

    print("\n========== Spreadsheet 2 ==========")
    print(df2.head())

    # Close database
    conn.close()

    print("\nDatabase connection closed successfully.")

except Exception as e:
    print("ERROR:", e)