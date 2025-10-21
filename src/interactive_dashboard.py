"""
Interactive Dashboard using Plotly
Creates interactive visualizations for Amazon sales analytics
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings

warnings.filterwarnings('ignore')

def load_data():
    """Load cleaned data"""
    return pd.read_csv('data/amazon_cleaned.csv')

def create_price_distribution_chart(df):
    """Interactive price distribution histogram"""
    fig = px.histogram(
        df,
        x='discounted_price_clean',
        nbins=50,
        title='Distribution of Product Prices',
        labels={'discounted_price_clean': 'Discounted Price (₹)', 'count': 'Number of Products'},
        color_discrete_sequence=['steelblue']
    )
    fig.add_vline(x=df['discounted_price_clean'].mean(), line_dash="dash",
                  line_color="red", annotation_text=f"Mean: ₹{df['discounted_price_clean'].mean():.0f}")
    fig.add_vline(x=df['discounted_price_clean'].median(), line_dash="dash",
                  line_color="green", annotation_text=f"Median: ₹{df['discounted_price_clean'].median():.0f}")
    fig.update_layout(height=500, showlegend=False)
    return fig

def create_category_sunburst(df):
    """Interactive sunburst chart for category distribution"""
    category_counts = df['main_category'].value_counts().reset_index()
    category_counts.columns = ['Category', 'Count']

    fig = px.sunburst(
        category_counts,
        path=['Category'],
        values='Count',
        title='Product Category Distribution',
        color='Count',
        color_continuous_scale='Viridis'
    )
    fig.update_layout(height=600)
    return fig

def create_price_rating_scatter(df):
    """Interactive scatter plot: Price vs Rating"""
    fig = px.scatter(
        df,
        x='discounted_price_clean',
        y='rating_clean',
        size='rating_count_clean',
        color='main_category',
        hover_data=['product_name', 'discount_percentage_clean'],
        title='Price vs Rating Analysis (bubble size = review count)',
        labels={
            'discounted_price_clean': 'Discounted Price (₹)',
            'rating_clean': 'Rating',
            'main_category': 'Category'
        },
        opacity=0.7
    )
    fig.update_layout(height=600)
    return fig

def create_top_products_bar(df, n=15):
    """Interactive bar chart for top products by popularity"""
    top_products = df.nlargest(n, 'popularity_score')

    # Truncate long product names
    top_products['short_name'] = top_products['product_name'].apply(
        lambda x: x[:40] + '...' if len(x) > 40 else x
    )

    fig = px.bar(
        top_products,
        y='short_name',
        x='popularity_score',
        orientation='h',
        title=f'Top {n} Products by Popularity Score',
        labels={'short_name': 'Product', 'popularity_score': 'Popularity Score'},
        color='popularity_score',
        color_continuous_scale='Blues',
        hover_data=['product_name', 'rating_clean', 'discounted_price_clean']
    )
    fig.update_layout(height=600, yaxis={'categoryorder':'total ascending'})
    return fig

def create_discount_analysis_box(df):
    """Box plot for discount analysis by category"""
    top_5_cats = df['main_category'].value_counts().head(5).index
    df_filtered = df[df['main_category'].isin(top_5_cats)]

    fig = px.box(
        df_filtered,
        x='main_category',
        y='discount_percentage_clean',
        color='main_category',
        title='Discount Distribution by Top 5 Categories',
        labels={
            'main_category': 'Category',
            'discount_percentage_clean': 'Discount Percentage (%)'
        }
    )
    fig.update_layout(height=500, showlegend=False)
    return fig

def create_rating_distribution_pie(df):
    """Pie chart for rating categories"""
    rating_counts = df['rating_category'].value_counts().reset_index()
    rating_counts.columns = ['Rating Category', 'Count']

    fig = px.pie(
        rating_counts,
        values='Count',
        names='Rating Category',
        title='Product Distribution by Rating Category',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=500)
    return fig

def create_category_metrics_heatmap(df):
    """Heatmap of category metrics"""
    top_categories = df['main_category'].value_counts().head(8).index
    df_filtered = df[df['main_category'].isin(top_categories)]

    metrics = df_filtered.groupby('main_category').agg({
        'discounted_price_clean': 'mean',
        'discount_percentage_clean': 'mean',
        'rating_clean': 'mean',
        'rating_count_clean': 'mean'
    }).round(2)

    # Normalize for better visualization
    metrics_normalized = (metrics - metrics.min()) / (metrics.max() - metrics.min())

    fig = go.Figure(data=go.Heatmap(
        z=metrics_normalized.values.T,
        x=metrics_normalized.index,
        y=['Avg Price', 'Avg Discount %', 'Avg Rating', 'Avg Review Count'],
        colorscale='RdYlGn',
        text=metrics.values.T,
        texttemplate='%{text:.1f}',
        textfont={"size": 10},
        hoverongaps=False
    ))

    fig.update_layout(
        title='Category Performance Heatmap (Normalized)',
        xaxis_title='Category',
        yaxis_title='Metric',
        height=500
    )
    return fig

def create_price_range_funnel(df):
    """Funnel chart for price ranges"""
    price_range_order = ['Budget (< ₹500)', 'Low (₹500-1K)', 'Medium (₹1K-2.5K)', 'High (₹2.5K-5K)', 'Premium (> ₹5K)']
    price_counts = df['price_range'].value_counts().reindex(price_range_order)

    fig = go.Figure(go.Funnel(
        y=price_counts.index,
        x=price_counts.values,
        textposition="inside",
        textinfo="value+percent initial",
        marker={"color": ["lightblue", "skyblue", "steelblue", "navy", "darkblue"]},
    ))

    fig.update_layout(
        title='Product Distribution by Price Range',
        height=500
    )
    return fig

def create_composite_dashboard(df):
    """Create a comprehensive multi-chart dashboard"""
    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=(
            'Category Distribution', 'Rating Distribution',
            'Avg Price by Category (Top 5)', 'Avg Discount by Category (Top 5)',
            'Price Range Distribution', 'Discount vs Rating'
        ),
        specs=[
            [{'type': 'pie'}, {'type': 'bar'}],
            [{'type': 'bar'}, {'type': 'bar'}],
            [{'type': 'bar'}, {'type': 'scatter'}]
        ]
    )

    # 1. Category pie chart
    cat_counts = df['main_category'].value_counts().head(6)
    fig.add_trace(
        go.Pie(labels=cat_counts.index, values=cat_counts.values, name='Categories'),
        row=1, col=1
    )

    # 2. Rating distribution
    rating_counts = df['rating_category'].value_counts()
    fig.add_trace(
        go.Bar(x=rating_counts.index, y=rating_counts.values, name='Ratings', marker_color='gold'),
        row=1, col=2
    )

    # 3. Avg price by category
    top_5_cats = df['main_category'].value_counts().head(5).index
    cat_price = df[df['main_category'].isin(top_5_cats)].groupby('main_category')['discounted_price_clean'].mean().sort_values()
    fig.add_trace(
        go.Bar(x=cat_price.values, y=cat_price.index, orientation='h', name='Avg Price', marker_color='lightcoral'),
        row=2, col=1
    )

    # 4. Avg discount by category
    cat_discount = df[df['main_category'].isin(top_5_cats)].groupby('main_category')['discount_percentage_clean'].mean().sort_values()
    fig.add_trace(
        go.Bar(x=cat_discount.values, y=cat_discount.index, orientation='h', name='Avg Discount', marker_color='lightgreen'),
        row=2, col=2
    )

    # 5. Price range distribution
    price_counts = df['price_range'].value_counts()
    fig.add_trace(
        go.Bar(x=price_counts.index, y=price_counts.values, name='Price Ranges', marker_color='steelblue'),
        row=3, col=1
    )

    # 6. Discount vs Rating scatter
    sample_df = df.sample(min(500, len(df)))  # Sample for performance
    fig.add_trace(
        go.Scatter(
            x=sample_df['discount_percentage_clean'],
            y=sample_df['rating_clean'],
            mode='markers',
            name='Products',
            marker=dict(size=5, opacity=0.5, color='coral')
        ),
        row=3, col=2
    )

    fig.update_layout(height=1200, showlegend=False, title_text="Amazon Sales Analytics Dashboard")
    return fig

def main():
    """Generate all interactive visualizations"""
    print("Loading data...")
    df = load_data()

    print("Creating interactive visualizations...")

    # Create individual charts
    print("  - Price distribution chart...")
    fig1 = create_price_distribution_chart(df)
    fig1.write_html('outputs/visualizations/interactive_price_distribution.html')

    print("  - Category sunburst chart...")
    fig2 = create_category_sunburst(df)
    fig2.write_html('outputs/visualizations/interactive_category_sunburst.html')

    print("  - Price vs Rating scatter...")
    fig3 = create_price_rating_scatter(df)
    fig3.write_html('outputs/visualizations/interactive_price_rating.html')

    print("  - Top products bar chart...")
    fig4 = create_top_products_bar(df)
    fig4.write_html('outputs/visualizations/interactive_top_products.html')

    print("  - Discount analysis box plot...")
    fig5 = create_discount_analysis_box(df)
    fig5.write_html('outputs/visualizations/interactive_discount_box.html')

    print("  - Rating distribution pie...")
    fig6 = create_rating_distribution_pie(df)
    fig6.write_html('outputs/visualizations/interactive_rating_pie.html')

    print("  - Category metrics heatmap...")
    fig7 = create_category_metrics_heatmap(df)
    fig7.write_html('outputs/visualizations/interactive_category_heatmap.html')

    print("  - Price range funnel...")
    fig8 = create_price_range_funnel(df)
    fig8.write_html('outputs/visualizations/interactive_price_funnel.html')

    print("  - Composite dashboard...")
    fig9 = create_composite_dashboard(df)
    fig9.write_html('outputs/visualizations/interactive_dashboard.html')

    print("\n" + "="*80)
    print("✓ All interactive visualizations created successfully!")
    print("="*80)
    print("\nGenerated files:")
    print("  1. outputs/visualizations/interactive_price_distribution.html")
    print("  2. outputs/visualizations/interactive_category_sunburst.html")
    print("  3. outputs/visualizations/interactive_price_rating.html")
    print("  4. outputs/visualizations/interactive_top_products.html")
    print("  5. outputs/visualizations/interactive_discount_box.html")
    print("  6. outputs/visualizations/interactive_rating_pie.html")
    print("  7. outputs/visualizations/interactive_category_heatmap.html")
    print("  8. outputs/visualizations/interactive_price_funnel.html")
    print("  9. outputs/visualizations/interactive_dashboard.html (Main Dashboard)")
    print("\nOpen any HTML file in your browser to view interactive charts!")

if __name__ == "__main__":
    main()
