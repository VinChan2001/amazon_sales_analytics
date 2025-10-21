"""
Quick exploration script to understand the Amazon dataset structure
"""

import pandas as pd
import numpy as np

# Load the data
print("Loading Amazon dataset...")
df = pd.read_csv('data/amazon.csv')

print("\n" + "="*80)
print("DATASET OVERVIEW")
print("="*80)

print(f"\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

print("\n" + "-"*80)
print("COLUMN INFORMATION")
print("-"*80)
print("\nColumn Names and Types:")
print(df.dtypes)

print("\n" + "-"*80)
print("FIRST FEW ROWS")
print("-"*80)
print(df.head(10))

print("\n" + "-"*80)
print("BASIC STATISTICS")
print("-"*80)
print(df.describe())

print("\n" + "-"*80)
print("MISSING VALUES")
print("-"*80)
missing = df.isnull().sum()
missing_pct = (missing / len(df)) * 100
missing_df = pd.DataFrame({
    'Missing Count': missing,
    'Percentage': missing_pct
})
print(missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False))

print("\n" + "-"*80)
print("UNIQUE VALUES PER COLUMN")
print("-"*80)
for col in df.columns:
    unique_count = df[col].nunique()
    print(f"{col:30s}: {unique_count:8d} unique values")

print("\n" + "-"*80)
print("SAMPLE DATA PREVIEW")
print("-"*80)
print(df.sample(5))

# Save info to file
with open('outputs/data_exploration_summary.txt', 'w') as f:
    f.write("AMAZON DATASET EXPLORATION SUMMARY\n")
    f.write("="*80 + "\n\n")
    f.write(f"Shape: {df.shape}\n")
    f.write(f"Columns: {', '.join(df.columns)}\n\n")
    f.write("Data Types:\n")
    f.write(str(df.dtypes) + "\n\n")
    f.write("Missing Values:\n")
    f.write(str(missing_df[missing_df['Missing Count'] > 0]) + "\n")

print("\n✓ Exploration summary saved to 'outputs/data_exploration_summary.txt'")
