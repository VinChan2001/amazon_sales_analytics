"""
Generate Clean Static PNG Visualizations
Creates simplified, easy-to-read charts with minimal clutter
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

# Set clean, minimal style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette('Set2')

# Global font settings for better readability
plt.rcParams['font.size'] = 14
plt.rcParams['axes.titlesize'] = 18
plt.rcParams['axes.labelsize'] = 14
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12
plt.rcParams['legend.fontsize'] = 12
plt.rcParams['figure.titlesize'] = 20

def load_data():
    """Load cleaned data"""
    return pd.read_csv('data/amazon_cleaned.csv')

def create_price_distribution(df):
    """Clean price distribution chart"""
    fig, ax = plt.subplots(figsize=(14, 8))

    # Simple histogram
    ax.hist(df['discounted_price_clean'], bins=40, color='steelblue',
            edgecolor='white', alpha=0.8, linewidth=1.5)

    # Mean and median lines
    mean_price = df['discounted_price_clean'].mean()
    median_price = df['discounted_price_clean'].median()

    ax.axvline(mean_price, color='red', linestyle='--', linewidth=3,
               label=f'Mean: ₹{mean_price:,.0f}')
    ax.axvline(median_price, color='green', linestyle='--', linewidth=3,
               label=f'Median: ₹{median_price:,.0f}')

    ax.set_xlabel('Price (₹)', fontweight='bold', fontsize=16)
    ax.set_ylabel('Number of Products', fontweight='bold', fontsize=16)
    ax.set_title('Price Distribution of Amazon Products', fontweight='bold',
                fontsize=20, pad=20)
    ax.legend(loc='upper right', fontsize=14, frameon=True, shadow=True)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig('outputs/visualizations/01_price_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 01_price_distribution.png")

def create_discount_analysis(df):
    """Clean discount analysis"""
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))

    # Discount distribution
    axes[0].hist(df['discount_percentage_clean'], bins=30, color='coral',
                edgecolor='white', alpha=0.8, linewidth=1.5)
    mean_discount = df['discount_percentage_clean'].mean()
    axes[0].axvline(mean_discount, color='darkred', linestyle='--', linewidth=3,
                   label=f'Average: {mean_discount:.1f}%')
    axes[0].set_xlabel('Discount %', fontweight='bold', fontsize=16)
    axes[0].set_ylabel('Number of Products', fontweight='bold', fontsize=16)
    axes[0].set_title('Discount Distribution', fontweight='bold', fontsize=18)
    axes[0].legend(fontsize=14, frameon=True, shadow=True)
    axes[0].grid(axis='y', alpha=0.3)

    # High discount pie
    high_discount = (df['discount_percentage_clean'] >= 50).sum()
    normal_discount = len(df) - high_discount

    colors = ['#66b3ff', '#ff9999']
    explode = (0.05, 0.05)

    axes[1].pie([normal_discount, high_discount],
               labels=['< 50% Discount', '≥ 50% Discount'],
               autopct='%1.1f%%', startangle=90, colors=colors,
               explode=explode, textprops={'fontsize': 14, 'fontweight': 'bold'},
               shadow=True)
    axes[1].set_title('Products by Discount Level', fontweight='bold', fontsize=18)

    plt.tight_layout()
    plt.savefig('outputs/visualizations/02_discount_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 02_discount_analysis.png")

def create_rating_analysis(df):
    """Clean rating analysis"""
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))

    # Rating distribution
    axes[0].hist(df['rating_clean'], bins=25, color='gold',
                edgecolor='white', alpha=0.8, linewidth=1.5)
    mean_rating = df['rating_clean'].mean()
    axes[0].axvline(mean_rating, color='darkgoldenrod', linestyle='--', linewidth=3,
                   label=f'Average: {mean_rating:.2f}')
    axes[0].set_xlabel('Rating (out of 5)', fontweight='bold', fontsize=16)
    axes[0].set_ylabel('Number of Products', fontweight='bold', fontsize=16)
    axes[0].set_title('Product Rating Distribution', fontweight='bold', fontsize=18)
    axes[0].set_xlim(0, 5)
    axes[0].legend(fontsize=14, frameon=True, shadow=True)
    axes[0].grid(axis='y', alpha=0.3)

    # Rating categories
    rating_cat = df['rating_category'].value_counts().head(5)
    colors_cat = sns.color_palette('YlOrRd_r', len(rating_cat))

    bars = axes[1].barh(rating_cat.index, rating_cat.values, color=colors_cat,
                       edgecolor='white', linewidth=2)
    axes[1].set_xlabel('Number of Products', fontweight='bold', fontsize=16)
    axes[1].set_title('Products by Rating Category', fontweight='bold', fontsize=18)
    axes[1].grid(axis='x', alpha=0.3)

    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, rating_cat.values)):
        axes[1].text(val + 20, i, f'{val}', va='center', fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('outputs/visualizations/03_rating_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 03_rating_analysis.png")

def create_category_analysis(df):
    """Clean category analysis"""
    fig, ax = plt.subplots(figsize=(14, 8))

    # Top 8 categories
    top_cats = df['main_category'].value_counts().head(8)
    colors = sns.color_palette('Set2', len(top_cats))

    bars = ax.barh(range(len(top_cats)), top_cats.values, color=colors,
                   edgecolor='white', linewidth=2)
    ax.set_yticks(range(len(top_cats)))
    ax.set_yticklabels(top_cats.index, fontsize=14)
    ax.set_xlabel('Number of Products', fontweight='bold', fontsize=16)
    ax.set_title('Top Product Categories', fontweight='bold', fontsize=20, pad=20)
    ax.grid(axis='x', alpha=0.3)

    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, top_cats.values)):
        ax.text(val + 10, i, f'{val}', va='center', fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('outputs/visualizations/04_category_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 04_category_analysis.png")

def create_price_vs_rating(df):
    """Clean price vs rating scatter"""
    fig, ax = plt.subplots(figsize=(14, 8))

    # Scatter with transparency
    scatter = ax.scatter(df['discounted_price_clean'], df['rating_clean'],
                        alpha=0.4, s=80, c='steelblue', edgecolors='white', linewidth=0.5)

    ax.set_xlabel('Price (₹)', fontweight='bold', fontsize=16)
    ax.set_ylabel('Rating (out of 5)', fontweight='bold', fontsize=16)
    ax.set_title('Price vs Rating Relationship', fontweight='bold', fontsize=20, pad=20)
    ax.set_ylim(0, 5.5)
    ax.grid(alpha=0.3, linestyle='--')

    # Add trend line
    z = np.polyfit(df['discounted_price_clean'], df['rating_clean'], 1)
    p = np.poly1d(z)
    x_trend = np.linspace(df['discounted_price_clean'].min(),
                         df['discounted_price_clean'].max(), 100)
    ax.plot(x_trend, p(x_trend), "r--", linewidth=2, alpha=0.8, label='Trend')
    ax.legend(fontsize=14, frameon=True, shadow=True)

    plt.tight_layout()
    plt.savefig('outputs/visualizations/05_price_vs_rating.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 05_price_vs_rating.png")

def create_category_metrics(df):
    """Clean category metrics comparison"""
    top_5_cats = df['main_category'].value_counts().head(5).index
    df_top = df[df['main_category'].isin(top_5_cats)]

    metrics = df_top.groupby('main_category').agg({
        'discounted_price_clean': 'mean',
        'discount_percentage_clean': 'mean',
        'rating_clean': 'mean'
    }).round(1)

    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    # Average Price
    colors = sns.color_palette('Blues_r', len(metrics))
    bars = axes[0].barh(metrics.index, metrics['discounted_price_clean'],
                       color=colors, edgecolor='white', linewidth=2)
    axes[0].set_xlabel('Average Price (₹)', fontweight='bold', fontsize=14)
    axes[0].set_title('Avg Price by Category', fontweight='bold', fontsize=16)
    axes[0].grid(axis='x', alpha=0.3)
    for i, val in enumerate(metrics['discounted_price_clean'].values):
        axes[0].text(val + 100, i, f'₹{val:,.0f}', va='center', fontsize=11, fontweight='bold')

    # Average Discount
    colors = sns.color_palette('Oranges_r', len(metrics))
    bars = axes[1].barh(metrics.index, metrics['discount_percentage_clean'],
                       color=colors, edgecolor='white', linewidth=2)
    axes[1].set_xlabel('Average Discount (%)', fontweight='bold', fontsize=14)
    axes[1].set_title('Avg Discount by Category', fontweight='bold', fontsize=16)
    axes[1].grid(axis='x', alpha=0.3)
    for i, val in enumerate(metrics['discount_percentage_clean'].values):
        axes[1].text(val + 1, i, f'{val:.1f}%', va='center', fontsize=11, fontweight='bold')

    # Average Rating
    colors = sns.color_palette('YlOrRd_r', len(metrics))
    bars = axes[2].barh(metrics.index, metrics['rating_clean'],
                       color=colors, edgecolor='white', linewidth=2)
    axes[2].set_xlabel('Average Rating', fontweight='bold', fontsize=14)
    axes[2].set_title('Avg Rating by Category', fontweight='bold', fontsize=16)
    axes[2].set_xlim(0, 5)
    axes[2].grid(axis='x', alpha=0.3)
    for i, val in enumerate(metrics['rating_clean'].values):
        axes[2].text(val + 0.1, i, f'{val:.2f}', va='center', fontsize=11, fontweight='bold')

    plt.tight_layout()
    plt.savefig('outputs/visualizations/06_category_metrics.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 06_category_metrics.png")

def create_correlation_matrix(df):
    """Clean correlation heatmap"""
    numeric_cols = ['discounted_price_clean', 'actual_price_clean',
                    'discount_percentage_clean', 'rating_clean',
                    'rating_count_clean', 'savings']

    corr = df[numeric_cols].corr()

    # Rename for cleaner labels
    labels = ['Disc. Price', 'Actual Price', 'Discount %',
              'Rating', 'Review Count', 'Savings']
    corr.index = labels
    corr.columns = labels

    fig, ax = plt.subplots(figsize=(12, 10))

    sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdYlGn', center=0,
                square=True, linewidths=2, cbar_kws={"shrink": 0.8},
                annot_kws={'fontsize': 13, 'fontweight': 'bold'},
                ax=ax)

    ax.set_title('Correlation Matrix of Key Metrics', fontweight='bold',
                fontsize=20, pad=20)

    plt.tight_layout()
    plt.savefig('outputs/visualizations/07_correlation_matrix.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 07_correlation_matrix.png")

def create_top_products(df):
    """Clean top products chart"""
    top_10 = df.nlargest(10, 'popularity_score')

    fig, ax = plt.subplots(figsize=(14, 9))

    # Truncate long names
    names = [name[:40] + '...' if len(name) > 40 else name
             for name in top_10['product_name'].values]

    colors = sns.color_palette('viridis', len(top_10))
    bars = ax.barh(range(len(top_10)), top_10['popularity_score'].values,
                   color=colors, edgecolor='white', linewidth=2)

    ax.set_yticks(range(len(top_10)))
    ax.set_yticklabels(names, fontsize=12)
    ax.set_xlabel('Popularity Score', fontweight='bold', fontsize=16)
    ax.set_title('Top 10 Products by Popularity', fontweight='bold',
                fontsize=20, pad=20)
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)

    # Add value labels
    for i, (bar, score) in enumerate(zip(bars, top_10['popularity_score'].values)):
        ax.text(score + 1, i, f'{score:.1f}', va='center', fontsize=11, fontweight='bold')

    plt.tight_layout()
    plt.savefig('outputs/visualizations/08_top_products.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 08_top_products.png")

def create_price_performance_matrix(df):
    """Clean quadrant analysis"""
    median_price = df['discounted_price_clean'].median()
    median_rating = df['rating_clean'].median()

    def classify_quadrant(row):
        if row['discounted_price_clean'] >= median_price and row['rating_clean'] >= median_rating:
            return 'Premium Stars'
        elif row['discounted_price_clean'] < median_price and row['rating_clean'] >= median_rating:
            return 'Best Value'
        elif row['discounted_price_clean'] >= median_price and row['rating_clean'] < median_rating:
            return 'Overpriced'
        else:
            return 'Budget Options'

    df['quadrant'] = df.apply(classify_quadrant, axis=1)

    fig, ax = plt.subplots(figsize=(14, 10))

    # Color map
    colors = {'Premium Stars': '#FFD700', 'Best Value': '#32CD32',
              'Overpriced': '#FF6347', 'Budget Options': '#87CEEB'}

    for quadrant in df['quadrant'].unique():
        subset = df[df['quadrant'] == quadrant]
        ax.scatter(subset['discounted_price_clean'], subset['rating_clean'],
                  c=colors[quadrant], label=quadrant, alpha=0.6, s=100,
                  edgecolors='white', linewidth=1)

    # Median lines
    ax.axvline(median_price, color='black', linestyle='--', linewidth=2.5, alpha=0.7)
    ax.axhline(median_rating, color='black', linestyle='--', linewidth=2.5, alpha=0.7)

    # Quadrant labels
    ax.text(median_price * 2.5, median_rating + 0.6, 'Premium\nStars',
           fontsize=16, fontweight='bold', ha='center',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    ax.text(median_price * 0.3, median_rating + 0.6, 'Best\nValue',
           fontsize=16, fontweight='bold', ha='center',
           bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.5))
    ax.text(median_price * 2.5, median_rating - 0.6, 'Overpriced',
           fontsize=16, fontweight='bold', ha='center',
           bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.5))
    ax.text(median_price * 0.3, median_rating - 0.6, 'Budget\nOptions',
           fontsize=16, fontweight='bold', ha='center',
           bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))

    ax.set_xlabel('Price (₹)', fontweight='bold', fontsize=16)
    ax.set_ylabel('Rating (out of 5)', fontweight='bold', fontsize=16)
    ax.set_title('Price-Performance Matrix', fontweight='bold', fontsize=20, pad=20)
    ax.legend(loc='upper left', fontsize=13, frameon=True, shadow=True)
    ax.grid(alpha=0.3, linestyle='--')

    plt.tight_layout()
    plt.savefig('outputs/visualizations/09_price_performance_matrix.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Created: 09_price_performance_matrix.png")

def main():
    """Generate all clean visualizations"""
    print("="*80)
    print("GENERATING CLEAN VISUALIZATIONS")
    print("="*80)
    print()

    print("Loading data...")
    df = load_data()
    print(f"Loaded {len(df)} products\n")

    print("Creating clean visualizations...")
    print("-" * 80)

    create_price_distribution(df)
    create_discount_analysis(df)
    create_rating_analysis(df)
    create_category_analysis(df)
    create_price_vs_rating(df)
    create_category_metrics(df)
    create_correlation_matrix(df)
    create_top_products(df)
    create_price_performance_matrix(df)

    print("-" * 80)
    print()
    print("="*80)
    print("✓ ALL CLEAN VISUALIZATIONS CREATED!")
    print("="*80)
    print()
    print("Generated 9 clean, readable PNG files:")
    print("  01_price_distribution.png")
    print("  02_discount_analysis.png")
    print("  03_rating_analysis.png")
    print("  04_category_analysis.png")
    print("  05_price_vs_rating.png")
    print("  06_category_metrics.png")
    print("  07_correlation_matrix.png")
    print("  08_top_products.png")
    print("  09_price_performance_matrix.png")
    print()
    print("✨ Charts are now cleaner with:")
    print("  • Larger fonts for better readability")
    print("  • Less overlapping text")
    print("  • Simplified layouts")
    print("  • Better color schemes")
    print("  • More whitespace")
    print("  • Clearer labels")

if __name__ == "__main__":
    main()
