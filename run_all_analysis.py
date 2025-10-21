"""
Master Script - Run Complete Analytics Pipeline
Executes all analysis steps in sequence
"""

import subprocess
import sys
import os
from datetime import datetime

def print_section(title):
    """Print formatted section header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")

def run_script(script_path, description):
    """Run a Python script and handle errors"""
    print(f"Running: {description}...")
    print(f"Script: {script_path}")
    print("-" * 80)

    try:
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
        if result.stderr:
            print("Warnings:", result.stderr)
        print(f"[SUCCESS] {description} completed successfully!\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Error in {description}")
        print(f"Error output:\n{e.stderr}")
        return False

def main():
    """Run complete analysis pipeline"""
    start_time = datetime.now()

    print_section("AMAZON SALES ANALYTICS - COMPLETE PIPELINE")
    print(f"Started at: {start_time.strftime('%Y-%m-%d %H:%M:%S')}\n")

    # Check if data file exists
    if not os.path.exists('data/amazon.csv'):
        print("ERROR: data/amazon.csv not found!")
        print("Please ensure the Amazon dataset is in the data/ directory.")
        sys.exit(1)

    # Step 1: Data Exploration
    print_section("STEP 1: DATA EXPLORATION")
    success = run_script('src/explore_data.py', 'Initial Data Exploration')
    if not success:
        print("WARNING: Exploration failed, but continuing...")

    # Step 2: Data Preprocessing
    print_section("STEP 2: DATA CLEANING & PREPROCESSING")
    success = run_script('src/data_preprocessing.py', 'Data Cleaning Pipeline')
    if not success:
        print("ERROR: Data cleaning failed. Cannot continue.")
        sys.exit(1)

    # Check if cleaned data was created
    if not os.path.exists('data/amazon_cleaned.csv'):
        print("ERROR: Cleaned data file not created!")
        sys.exit(1)

    # Step 3: Interactive Dashboards
    print_section("STEP 3: GENERATING INTERACTIVE VISUALIZATIONS")
    success = run_script('src/interactive_dashboard.py', 'Interactive Dashboard Creation')
    if not success:
        print("WARNING: Dashboard generation had issues, but continuing...")

    # Step 4: Summary
    print_section("ANALYSIS COMPLETE!")

    end_time = datetime.now()
    duration = end_time - start_time

    print(f"Finished at: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total duration: {duration.seconds // 60} minutes, {duration.seconds % 60} seconds\n")

    print("Generated Outputs:")
    print("-" * 80)
    print("[CLEANED DATA]")
    print("  - data/amazon_cleaned.csv")
    print()
    print("[REPORTS]")
    print("  - outputs/data_exploration_summary.txt")
    print("  - outputs/cleaning_report.txt")
    print()
    print("[INTERACTIVE DASHBOARDS - HTML]")
    print("  - outputs/visualizations/interactive_dashboard.html (MAIN)")
    print("  - outputs/visualizations/interactive_price_distribution.html")
    print("  - outputs/visualizations/interactive_category_sunburst.html")
    print("  - outputs/visualizations/interactive_price_rating.html")
    print("  - outputs/visualizations/interactive_top_products.html")
    print("  - outputs/visualizations/interactive_discount_box.html")
    print("  - outputs/visualizations/interactive_rating_pie.html")
    print("  - outputs/visualizations/interactive_category_heatmap.html")
    print("  - outputs/visualizations/interactive_price_funnel.html")
    print()
    print("[STATIC VISUALIZATIONS - PNG]")
    print("  - outputs/visualizations/ (10 chart files)")
    print()
    print("[DOCUMENTATION]")
    print("  - README.md")
    print()
    print("=" * 80)
    print("SUCCESS! All analysis completed.")
    print("=" * 80)
    print()
    print("NEXT STEPS:")
    print("  1. Open 'outputs/visualizations/interactive_dashboard.html' in your browser")
    print("  2. Review 'README.md' for key insights")
    print("  3. Explore Jupyter notebooks for detailed analysis:")
    print("     - jupyter notebook")
    print("     - Open: notebooks/01_exploratory_data_analysis.ipynb")
    print("     - Open: notebooks/02_product_performance_analytics.ipynb")
    print()
    print("TIP: All HTML visualizations are interactive - hover, zoom, and click!")
    print()

if __name__ == "__main__":
    main()
