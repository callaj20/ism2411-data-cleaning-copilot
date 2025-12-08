"""
Purpose: 
Data cleaning utilities for preprocessing datasets and exporting the
cleaned version of the csv. It demonstrates beginner cleaning techniques
in python to better understand cleaning in python.
"""

import pandas as pd

# Function: load_data
# Purpose: Load a CSV file into a pandas DataFrame.
# Why: Centralizes the file loading logic so that other scripts can reuse it easily.
def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df


# Function: clean_column_names
# Purpose: Standardize column names by stripping whitespace, converting to lowercase, and replacing spaces with underscores.
# Why: Consistent column names prevent errors and make data manipulation easier.
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df


# Function: handle_missing_values
# Purpose: Handle missing values in price and quantity columns.
# Why: Missing values can distort analysis. Here we fill prices with the median and quantities with zero.
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    if "price" in df.columns:
        df["price"] = df["price"].fillna(df["price"].median())
    if "quantity" in df.columns:
        df["quantity"] = df["quantity"].fillna(0)
    return df


# Function: remove_invalid_rows
# Purpose: Remove rows with invalid values (negative price or quantity).
# Why: Negative values are data entry errors and not valid for sales data.
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    df = df[(df["price"] >= 0) & (df["quantity"] >= 0)]
    return df


# Example usage (pipeline)
if __name__ == "__main__":
    # Load raw data
    data = load_data("data/raw/sales_data.csv")

    # Clean column names
    data = clean_column_names(data)

    # Handle missing values
    data = handle_missing_values(data)

    # Remove invalid rows
    data = remove_invalid_rows(data)

    # Save cleaned data
    data.to_csv("data/processed/sales_data_clean.csv", index=False)
    print("Cleaning complete. First few rows:")
    print(data.head())


