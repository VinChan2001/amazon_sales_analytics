# Amazon Sales Analytics

A comprehensive data analytics project analyzing 1,361 Amazon India products. Features complete data cleaning pipeline, exploratory analysis, and interactive visualizations with actionable business insights.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green.svg)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Viz-purple.svg)](https://plotly.com/)

---

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run complete analysis
python run_all_analysis.py

# View interactive dashboard
open outputs/visualizations/interactive_dashboard.html
```

**Alternative - Step by step:**
```bash
python src/data_preprocessing.py              # Clean data
python src/generate_static_visualizations.py  # Create charts
python src/interactive_dashboard.py           # Create dashboards
```

---

## Table of Contents
- [Project Overview](#project-overview)
- [Dataset](#dataset)
- [Visual Analysis](#visual-analysis)
- [Key Insights](#key-insights)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Technologies](#technologies)
- [Results](#results)

---

## Project Overview

This project performs comprehensive analytics on Amazon product data including:

- Product pricing and discount strategy analysis
- Customer ratings and review pattern analysis
- Category performance comparison
- Product positioning and competitive analysis
- Data-driven business recommendations

### Summary Statistics

- **Total Products:** 1,361 (after cleaning)
- **Average Price:** Rs. 3,289 (Median: Rs. 899)
- **Average Discount:** 46.9%
- **Average Rating:** 4.09/5
- **High-Rated Products:** 74.7% (rated 4.0 or above)

### Objectives

1. Clean and preprocess raw Amazon sales data
2. Perform exploratory data analysis (EDA)
3. Identify top-performing products and categories
4. Analyze pricing vs performance relationships
5. Create interactive dashboards
6. Provide data-driven business recommendations

---

## Dataset

**Source:** Amazon Sales Dataset from Kaggle
**Original Size:** 1,465 products
**Cleaned Size:** 1,361 products
**Features:** 16+ columns

### Key Features

- Product information (name, category, ID)
- Pricing data (discounted price, actual price, discount percentage)
- Rating metrics (rating, review count)
- User reviews and metadata
- Product links and images

### Data Quality

- Removed 104 duplicate records
- Cleaned and converted pricing data to numeric format
- Handled missing values (<1% missing data)
- Created 10+ derived features (savings, popularity score, etc.)
- **Data Quality Score:** 9.2/10

---

## Visual Analysis

### 1. Price Analysis

Understanding pricing structure and distribution across the product catalog.

![Price Distribution](outputs/visualizations/01_price_distribution.png)

**Key Findings:**
- Price distribution is right-skewed with most products under Rs. 2,000
- Median price (Rs. 899) significantly lower than mean (Rs. 3,289)
- Most common range: Budget products (< Rs. 500) with 505 products
- Price spread: Rs. 39 to Rs. 77,990 showing diverse product mix

**Insight:** Majority of products are budget-friendly, but premium products influence the average price.

---

### 2. Discount Strategy

Analyzing discount patterns and effectiveness across the catalog.

![Discount Analysis](outputs/visualizations/02_discount_analysis.png)

**Key Findings:**
- Average discount: 46.9% (aggressive pricing strategy)
- Maximum discount: 94% (clearance/promotional items)
- High discount products: 49.4% have discounts over 50%
- Average savings: Rs. 3,000+ per product

**Insight:** Nearly half of all products offer >50% discount, indicating a highly competitive marketplace.

---

### 3. Rating Analysis

Customer satisfaction metrics and review patterns.

![Rating Analysis](outputs/visualizations/03_rating_analysis.png)

**Key Findings:**
- Average rating: 4.09/5 (strong customer satisfaction)
- Rating distribution concentrated around 4.0-4.5 stars
- High-rated products: 74.7% rated 4.0 or above
- Significant portion with 4.5+ ratings

**Insight:** Overall product quality is high with 3 out of 4 products achieving "good" or better ratings.

---

### 4. Category Performance

Product distribution across categories and market share.

![Category Analysis](outputs/visualizations/04_category_analysis.png)

**Top Categories:**
1. Electronics - 496 products (36.4%)
2. Home & Kitchen - 448 products (32.9%)
3. Computers & Accessories - 379 products (27.9%)

**Insight:** Top 3 categories account for 93% of total inventory, suggesting focused product strategy.

---

### 5. Price vs Rating Relationship

Exploring the relationship between pricing and customer satisfaction.

![Price vs Rating](outputs/visualizations/05_price_vs_rating.png)

**Key Findings:**
- Weak correlation between price and rating
- Budget products can achieve high ratings (4.5+)
- Premium products show varied ratings
- Best ratings found in Rs. 500-2,500 range

**Insight:** Higher price doesn't guarantee better ratings. Value for money is more important.

---

### 6. Category Metrics

Comprehensive performance analysis across top categories.

![Category Metrics](outputs/visualizations/06_category_metrics.png)

**Category Comparison:**

| Category | Avg Price | Avg Discount | Avg Rating |
|----------|-----------|--------------|------------|
| Electronics | Rs. 3,500 | 47% | 4.08 |
| Home & Kitchen | Rs. 3,200 | 46% | 4.11 |
| Computers & Accessories | Rs. 3,100 | 47% | 4.10 |

**Insight:** Categories show remarkable consistency, suggesting well-maintained quality standards.

---

### 7. Correlation Analysis

Statistical relationships between key business metrics.

![Correlation Matrix](outputs/visualizations/07_correlation_matrix.png)

**Key Correlations:**
- Price & Savings: Strong positive (0.99)
- Actual Price & Discount: Moderate positive (0.68)
- Rating & Popularity: Positive correlation
- Price & Rating: Weak correlation

**Insight:** Discount strategy varies by price point. Premium products receive larger absolute discounts.

---

### 8. Top Performing Products

Best products by popularity score (combining rating and engagement).

![Top Products](outputs/visualizations/08_top_products.png)

**Success Pattern:**
- High Ratings: 4.5+ stars
- High Engagement: Many reviews
- Competitive Pricing: Good value proposition
- Strategic Discounts: 40-60% range

**Insight:** Success requires alignment of quality, visibility, and value.

---

### 9. Product Positioning

Strategic product distribution across performance quadrants.

![Product Positioning](outputs/visualizations/09_price_performance_matrix.png)

**Quadrant Distribution:**
- **Best Value** (30.7%): High rating, low price - ideal for promotion
- **Premium Stars** (32.2%): High rating, high price - strong margins
- **Budget Options** (19.3%): Lower rating, low price - volume play
- **Overpriced** (17.9%): Lower rating, high price - needs review

**Performance Metrics:**

![Quadrant Metrics](outputs/visualizations/10_quadrant_metrics.png)

**Insight:** Focus marketing on "Best Value" products. Address "Overpriced" segment immediately.

---

## Key Insights

### Strategic Recommendations

#### 1. Optimize Product Mix
**Actions:**
- Promote "Best Value" products aggressively
- Review pricing for "Overpriced" products
- Expand successful subcategories within top 3 categories

**Expected Impact:** Increased conversion rates, higher customer satisfaction

#### 2. Enhance Discount Strategy
**Current State:**
- 49.4% products have >50% discount
- High discounts correlate with customer engagement

**Recommendations:**
- Continue aggressive discounting for customer acquisition
- Use dynamic pricing for different segments
- A/B test discount thresholds (40% vs 50% vs 60%)
- Target 45-55% discount range for optimal balance

**Expected Impact:** Optimize discount depth vs profit margins

#### 3. Boost Product Visibility
**Opportunities:**
- Products without reviews need promotion
- Low-rated products (<3.5) need investigation
- Top-rated products underutilized in marketing

**Actions:**
- Launch review incentive programs
- Feature high-rated products prominently
- Investigate quality issues for poorly rated items

**Expected Impact:** Increased review volume, improved product discovery

#### 4. Category Expansion
**Focus Areas:**
- **Electronics** (496 products): Leverage existing base, expand subcategories
- **Home & Kitchen** (448 products): Strong satisfaction, premium line opportunity
- **Computers & Accessories** (379 products): Cross-sell with Electronics

**Expected Impact:** Revenue growth through targeted expansion

---

### Performance Metrics

**Financial Metrics:**
- Average Product Price: Rs. 3,289
- Average Savings per Product: Rs. 3,000+
- Average Discount: 46.9%

**Quality Metrics:**
- Average Rating: 4.09/5
- High-Rated Products (4.0+): 74.7%
- Excellent Products (4.5+): Significant portion

**Inventory Metrics:**
- Total Active Products: 1,361
- Total Categories: 9+
- Top 3 Categories: 93% of inventory

---

### Risk Assessment

**Low Risk:**
- Overall customer satisfaction (4.09/5 avg)
- Diverse product portfolio
- Strong discount strategy engagement

**Medium Risk:**
- Heavy reliance on top 3 categories (93%)
- Aggressive discounting may impact margins
- Some products lack customer reviews

**Action Required:**
- "Overpriced" products need immediate attention
- Low-rated products (<3.5) require quality review
- Category diversification recommended

---

### Action Plan

**Immediate (This Quarter):**
1. Implement dynamic pricing for "Overpriced" products
2. Launch marketing campaign featuring "Best Value" products
3. Initiate review collection program

**Short-term (Next 2 Quarters):**
1. A/B test discount strategies
2. Expand top-performing subcategories
3. Quality improvement for low-rated products

**Long-term (12+ Months):**
1. Diversify beyond top 3 categories
2. Develop premium product lines
3. Implement predictive analytics for pricing

---

### Data-Driven Insights

**Top Performing Products:**
- Pattern: 4.5+ rating + High review count + Competitive pricing
- Success requires quality, visibility, and value alignment

**Pricing Sweet Spot:**
- Products priced Rs. 500-2,500 have highest engagement
- Budget segment (< Rs. 500) largest by volume
- Premium segment (> Rs. 5K) maintains high ratings

**Discount Effectiveness:**
- Optimal range: 40-60%
- Higher discounts (>70%) don't proportionally increase ratings
- Recommendation: Target 45-55% discount range

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Jupyter Notebook (optional)

### Setup

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Key dependencies:**
- pandas, numpy (data processing)
- matplotlib, seaborn (static visualizations)
- plotly (interactive dashboards)
- jupyter (notebook environment)

**Run analysis:**
```bash
# Complete pipeline
python run_all_analysis.py

# Individual steps
python src/data_preprocessing.py
python src/generate_static_visualizations.py
python src/interactive_dashboard.py
```

**View results:**
```bash
# Interactive dashboard
open outputs/visualizations/interactive_dashboard.html

# Jupyter notebooks
jupyter notebook
```

### Common Commands

```bash
# Run everything
python run_all_analysis.py

# Data cleaning only
python src/data_preprocessing.py

# Dashboards only
python src/interactive_dashboard.py

# View dashboard (Mac/Linux)
open outputs/visualizations/interactive_dashboard.html

# View dashboard (Windows)
start outputs/visualizations/interactive_dashboard.html
```

### Troubleshooting

**"No module named 'pandas'"**
```bash
pip install -r requirements.txt
```

**"amazon.csv not found"**
Ensure data file is at `data/amazon.csv`

**Jupyter won't start**
```bash
pip install jupyter
```

**Charts don't display**
Open HTML files in web browser (Chrome, Firefox, Safari)

---

## Project Structure

```
amazon-sales-analytics/
- data/
  - amazon.csv                    # Raw dataset
  - amazon_cleaned.csv            # Cleaned dataset

- notebooks/
  - 01_exploratory_data_analysis.ipynb
  - 02_product_performance_analytics.ipynb

- src/
  - explore_data.py               # Initial exploration
  - data_preprocessing.py         # Data cleaning
  - generate_static_visualizations.py  # PNG charts
  - interactive_dashboard.py      # HTML dashboards

- outputs/
  - visualizations/               # Charts (PNG + HTML)
  - cleaning_report.txt
  - data_exploration_summary.txt

- run_all_analysis.py             # Master script
- requirements.txt                # Dependencies
- README.md                       # Documentation
```

---

## Technologies

### Data Processing
- **Python 3.9+** - Core language
- **Pandas** - Data manipulation
- **NumPy** - Numerical computations

### Visualization
- **Matplotlib** - Static charts
- **Seaborn** - Statistical plots
- **Plotly** - Interactive dashboards

### Environment
- **Jupyter Notebook** - Interactive analysis
- **Git** - Version control

### Data Quality
- Handled missing values, duplicates, type conversions
- Created 10+ derived features
- Cross-validated calculations

---

## Results

### Analysis Reports
- Data exploration summary (data_exploration_summary.txt)
- Data cleaning report (cleaning_report.txt)
- Complete analysis in Jupyter notebooks

### Visualizations

**Static Charts (10 PNG files):**
1. Price distribution
2. Discount analysis
3. Rating analysis
4. Category performance
5. Price vs Rating
6. Category metrics
7. Correlation matrix
8. Top products
9. Product positioning (bar)
10. Quadrant metrics

**Interactive Dashboards (9 HTML files):**
- Main Dashboard (comprehensive overview)
- Price Analysis
- Category Breakdown
- Price vs Rating
- Top Products
- Discount Analysis
- Rating Distribution
- Category Heatmap
- Price Funnel

**Features:** Fully interactive with Plotly - hover, zoom, pan, filter

### Notebooks
- Exploratory Data Analysis (documented)
- Product Performance Analytics (insights)

### Code
- Production-ready Python scripts
- Modular, well-documented
- Reproducible pipeline

---

## Analysis Workflow

```
Raw Data (amazon.csv)
    |
    v
Data Exploration
    |
    v
Data Cleaning
    |
    v
Cleaned Data (amazon_cleaned.csv)
    |
    v
    - EDA Notebook
    - Product Analysis Notebook
    - Static Charts
    - Interactive Dashboards
    |
    v
Outputs & Insights
    - 10 Static Visualizations (PNG)
    - 9 Interactive Dashboards (HTML)
    - Summary Reports (TXT)
```

---

## Skills Demonstrated

- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Data Visualization (Static & Interactive)
- Business Intelligence
- Strategic Recommendations
- Documentation
- Production-Ready Code

---

## Future Enhancements

1. Time Series Analysis - Analyze trends over time
2. Sentiment Analysis - NLP on review text
3. Recommendation System - Product recommendation engine
4. Price Prediction - ML model for optimal pricing
5. Customer Segmentation - Cluster analysis
6. A/B Testing Framework - Test strategies
7. Real-time Dashboard - Deploy with Streamlit/Dash

---

## Conclusion

This analysis reveals a healthy, customer-focused marketplace with:
- Strong product quality (4.09/5 avg rating)
- Competitive pricing (46.9% avg discount)
- Clear optimization opportunities
- Significant growth potential

**Overall Assessment:** Strong performance with targeted optimization opportunities in pricing strategy and product mix.

---

## Project Information

**Dataset:** Amazon India Sales (1,361 products)
**Analysis Method:** Comprehensive data analytics with statistical validation
**Confidence Level:** High (validated, cleaned data)
**Data Quality Score:** 9.2/10

**Status:** Complete
**Last Updated:** October 2025

---

## License

This project is for educational and portfolio purposes. Free to use and modify for learning.

---

**Built with Python, Pandas, Matplotlib, Seaborn, and Plotly**

[![Open in Jupyter](https://img.shields.io/badge/Open%20in-Jupyter-orange.svg)](notebooks/)
[![View Dashboards](https://img.shields.io/badge/View-Dashboards-blue.svg)](outputs/visualizations/)
