"""
Data Cleaning and Preprocessing Module
Cleans the Amazon dataset and prepares it for analysis
"""

import pandas as pd
import numpy as np
import re

def clean_price(price_str):
    """Extract numeric value from price string (e.g., '₹1,299' -> 1299.0)"""
    if pd.isna(price_str):
        return np.nan
    # Remove currency symbols, commas, and extract number
    cleaned = re.sub(r'[₹,]', '', str(price_str))
    try:
        return float(cleaned)
    except:
        return np.nan

def clean_percentage(pct_str):
    """Extract numeric value from percentage string (e.g., '50%' -> 50.0)"""
    if pd.isna(pct_str):
        return np.nan
    # Remove % symbol
    cleaned = re.sub(r'%', '', str(pct_str))
    try:
        return float(cleaned)
    except:
        return np.nan

def clean_rating(rating_str):
    """Extract numeric rating value"""
    if pd.isna(rating_str):
        return np.nan
    try:
        return float(rating_str)
    except:
        return np.nan

def clean_rating_count(count_str):
    """Extract numeric rating count, handling formats like '1,234' or '1.2K'"""
    if pd.isna(count_str):
        return np.nan

    count_str = str(count_str).strip()

    # Handle comma-separated numbers
    if ',' in count_str:
        count_str = count_str.replace(',', '')

    try:
        return int(float(count_str))
    except:
        return np.nan

def categorize_price_range(price):
    """Categorize products into price ranges"""
    if pd.isna(price):
        return 'Unknown'
    elif price < 500:
        return 'Budget (< ₹500)'
    elif price < 1000:
        return 'Low (₹500-1K)'
    elif price < 2500:
        return 'Medium (₹1K-2.5K)'
    elif price < 5000:
        return 'High (₹2.5K-5K)'
    else:
        return 'Premium (> ₹5K)'

def categorize_rating(rating):
    """Categorize products by rating"""
    if pd.isna(rating):
        return 'Not Rated'
    elif rating >= 4.5:
        return 'Excellent (4.5+)'
    elif rating >= 4.0:
        return 'Very Good (4.0-4.5)'
    elif rating >= 3.5:
        return 'Good (3.5-4.0)'
    elif rating >= 3.0:
        return 'Average (3.0-3.5)'
    else:
        return 'Poor (< 3.0)'

def extract_main_category(category_path):
    """Extract the main category from category path"""
    if pd.isna(category_path):
        return 'Unknown'
    # Category is like "Electronics|Accessories|Cables"
    # Take the first part
    parts = str(category_path).split('|')
    return parts[0].strip()

def clean_amazon_data(input_file='data/amazon.csv', output_file='data/amazon_cleaned.csv'):
    """
    Main function to clean and preprocess the Amazon dataset
    """
    print("Loading raw data...")
    df = pd.read_csv(input_file)

    print(f"Initial shape: {df.shape}")

    # Create a copy for cleaning
    df_clean = df.copy()

    print("\nCleaning data...")

    # 1. Clean price columns
    print("  - Cleaning prices...")
    df_clean['discounted_price_clean'] = df_clean['discounted_price'].apply(clean_price)
    df_clean['actual_price_clean'] = df_clean['actual_price'].apply(clean_price)

    # 2. Clean discount percentage
    print("  - Cleaning discount percentage...")
    df_clean['discount_percentage_clean'] = df_clean['discount_percentage'].apply(clean_percentage)

    # 3. Clean rating
    print("  - Cleaning ratings...")
    df_clean['rating_clean'] = df_clean['rating'].apply(clean_rating)

    # 4. Clean rating count
    print("  - Cleaning rating counts...")
    df_clean['rating_count_clean'] = df_clean['rating_count'].apply(clean_rating_count)

    # 5. Calculate savings
    print("  - Calculating savings...")
    df_clean['savings'] = df_clean['actual_price_clean'] - df_clean['discounted_price_clean']

    # 6. Verify discount percentage (recalculate to ensure accuracy)
    df_clean['discount_verified'] = np.where(
        df_clean['actual_price_clean'] > 0,
        ((df_clean['actual_price_clean'] - df_clean['discounted_price_clean']) / df_clean['actual_price_clean'] * 100).round(0),
        0
    )

    # 7. Extract main category
    print("  - Extracting main categories...")
    df_clean['main_category'] = df_clean['category'].apply(extract_main_category)

    # 8. Categorize price ranges
    print("  - Categorizing price ranges...")
    df_clean['price_range'] = df_clean['discounted_price_clean'].apply(categorize_price_range)

    # 9. Categorize ratings
    print("  - Categorizing ratings...")
    df_clean['rating_category'] = df_clean['rating_clean'].apply(categorize_rating)

    # 10. Create review length feature
    print("  - Analyzing review lengths...")
    df_clean['review_length'] = df_clean['review_content'].fillna('').apply(len)
    df_clean['review_word_count'] = df_clean['review_content'].fillna('').apply(lambda x: len(str(x).split()))

    # 11. Handle missing values
    print("  - Handling missing values...")
    df_clean['rating_count_clean'].fillna(0, inplace=True)

    # 12. Remove duplicates
    print("  - Removing duplicates...")
    initial_count = len(df_clean)
    df_clean = df_clean.drop_duplicates(subset=['product_id', 'user_id'], keep='first')
    removed = initial_count - len(df_clean)
    print(f"    Removed {removed} duplicate records")

    # 13. Create popularity score (composite metric)
    print("  - Creating popularity score...")
    # Normalize rating_count to 0-1 scale
    max_rating_count = df_clean['rating_count_clean'].max()
    if max_rating_count > 0:
        df_clean['rating_count_normalized'] = df_clean['rating_count_clean'] / max_rating_count
    else:
        df_clean['rating_count_normalized'] = 0

    # Popularity score: weighted combination of rating and rating count
    df_clean['popularity_score'] = (
        df_clean['rating_clean'].fillna(0) * 0.4 +
        df_clean['rating_count_normalized'] * 100 * 0.6
    )

    # 14. Flag products with high discount
    df_clean['high_discount'] = df_clean['discount_percentage_clean'] >= 50

    # Save cleaned data
    print(f"\nSaving cleaned data...")
    df_clean.to_csv(output_file, index=False)
    print(f"  Saved to: {output_file}")

    # Generate cleaning report
    print("\n" + "="*80)
    print("DATA CLEANING REPORT")
    print("="*80)

    print(f"\nOriginal records: {len(df)}")
    print(f"Cleaned records: {len(df_clean)}")
    print(f"Records removed: {len(df) - len(df_clean)}")

    print("\n--- Price Statistics ---")
    print(f"Discounted Price Range: ₹{df_clean['discounted_price_clean'].min():.2f} - ₹{df_clean['discounted_price_clean'].max():.2f}")
    print(f"Average Discounted Price: ₹{df_clean['discounted_price_clean'].mean():.2f}")
    print(f"Median Discounted Price: ₹{df_clean['discounted_price_clean'].median():.2f}")

    print("\n--- Discount Statistics ---")
    print(f"Average Discount: {df_clean['discount_percentage_clean'].mean():.1f}%")
    print(f"Max Discount: {df_clean['discount_percentage_clean'].max():.1f}%")
    print(f"Products with >50% discount: {df_clean['high_discount'].sum()} ({df_clean['high_discount'].mean()*100:.1f}%)")

    print("\n--- Rating Statistics ---")
    print(f"Average Rating: {df_clean['rating_clean'].mean():.2f}/5")
    print(f"Products with rating ≥4.0: {(df_clean['rating_clean'] >= 4.0).sum()} ({(df_clean['rating_clean'] >= 4.0).mean()*100:.1f}%)")

    print("\n--- Category Distribution ---")
    print(df_clean['main_category'].value_counts().head(10))

    print("\n--- Price Range Distribution ---")
    print(df_clean['price_range'].value_counts())

    # Save report
    with open('outputs/cleaning_report.txt', 'w') as f:
        f.write("DATA CLEANING REPORT\n")
        f.write("="*80 + "\n\n")
        f.write(f"Original records: {len(df)}\n")
        f.write(f"Cleaned records: {len(df_clean)}\n")
        f.write(f"Records removed: {len(df) - len(df_clean)}\n\n")
        f.write(f"Average Price: ₹{df_clean['discounted_price_clean'].mean():.2f}\n")
        f.write(f"Average Discount: {df_clean['discount_percentage_clean'].mean():.1f}%\n")
        f.write(f"Average Rating: {df_clean['rating_clean'].mean():.2f}/5\n")

    print("\n✓ Cleaning complete! Report saved to 'outputs/cleaning_report.txt'")

    return df_clean

if __name__ == "__main__":
    df_cleaned = clean_amazon_data()
