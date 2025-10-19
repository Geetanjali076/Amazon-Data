import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
from sqlalchemy import create_engine
from urllib.parse import quote_plus
import numpy as np

print("📊 Starting visualization process...")

# MySQL connection
user = "root"
password = "#My$ql@80see"
host = "localhost"
database = "amazon_sales_db"

# Encode password to handle special characters
encoded_password = quote_plus(password)
engine = create_engine(f"mysql+pymysql://{user}:{encoded_password}@{host}/{database}")

# Set consistent rendering parameters
mpl.rcParams['figure.dpi'] = 120
mpl.rcParams['savefig.dpi'] = 120
mpl.rcParams['font.size'] = 11
mpl.rcParams['axes.titlesize'] = 12
mpl.rcParams['axes.labelsize'] = 11
mpl.rcParams['xtick.labelsize'] = 10
mpl.rcParams['ytick.labelsize'] = 10
mpl.rcParams['legend.fontsize'] = 10

# Set style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

try:
    # Query 1: Monthly revenue trend
    print("📈 Creating monthly revenue trend...")
    monthly_query = """
    SELECT 
        sale_month,
        SUM(discounted_price) AS monthly_revenue,
        COUNT(*) AS product_count,
        AVG(discounted_price) AS avg_price
    FROM amazon_sales
    GROUP BY sale_month
    ORDER BY sale_month;
    """
    
    df_monthly = pd.read_sql(monthly_query, engine)
    
    # Create subplots with constrained layout
    fig, axes = plt.subplots(2, 2, figsize=(15, 12), constrained_layout=True)
    fig.suptitle('Amazon Sales Data Analysis Dashboard', fontsize=16, fontweight='bold')
    
    # 1. Monthly Revenue Trend
    axes[0, 0].plot(df_monthly['sale_month'], df_monthly['monthly_revenue'], 
                    marker='o', linewidth=2, markersize=6)
    axes[0, 0].set_title('Monthly Revenue Trend', fontweight='bold')
    axes[0, 0].set_xlabel('Month')
    axes[0, 0].set_ylabel('Revenue (₹)')
    axes[0, 0].tick_params(axis='x', rotation=45)
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. Product Count by Month
    axes[0, 1].bar(df_monthly['sale_month'], df_monthly['product_count'], 
                   color='skyblue', alpha=0.7)
    axes[0, 1].set_title('Products Sold by Month', fontweight='bold')
    axes[0, 1].set_xlabel('Month')
    axes[0, 1].set_ylabel('Number of Products')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].grid(True, alpha=0.3)
    
    # Query 2: Category analysis
    print("📊 Analyzing product categories...")
    category_query = """
    SELECT 
        category,
        COUNT(*) as product_count,
        AVG(discounted_price) as avg_price,
        AVG(rating) as avg_rating,
        SUM(discounted_price) as total_revenue
    FROM amazon_sales
    GROUP BY category
    ORDER BY total_revenue DESC
    LIMIT 10;
    """
    
    df_category = pd.read_sql(category_query, engine)
    
    # 3. Top Categories by Revenue
    axes[1, 0].barh(df_category['category'], df_category['total_revenue'], 
                    color='lightcoral', alpha=0.7)
    axes[1, 0].set_title('Top Categories by Revenue', fontweight='bold')
    axes[1, 0].set_xlabel('Total Revenue (₹)')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Query 3: Rating distribution
    print("⭐ Analyzing rating distribution...")
    rating_query = """
    SELECT 
        rating_category,
        COUNT(*) as count,
        AVG(discounted_price) as avg_price
    FROM amazon_sales
    WHERE rating_category IS NOT NULL
    GROUP BY rating_category
    ORDER BY count DESC;
    """
    
    df_rating = pd.read_sql(rating_query, engine)
    
    # 4. Rating Distribution - Better approach to avoid overlapping
    colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
    
    # Filter out very small segments and combine them
    df_rating_filtered = df_rating[df_rating['count'] > 0].copy()
    
    # If we have very small segments, combine them
    if len(df_rating_filtered) > 2:
        small_segments = df_rating_filtered[df_rating_filtered['count'] < df_rating_filtered['count'].sum() * 0.05]
        if len(small_segments) > 0:
            # Create "Others" category for small segments
            others_count = small_segments['count'].sum()
            df_rating_filtered = df_rating_filtered[df_rating_filtered['count'] >= df_rating_filtered['count'].sum() * 0.05]
            if others_count > 0:
                others_row = pd.DataFrame({
                    'rating_category': ['Others'],
                    'count': [others_count]
                })
                df_rating_filtered = pd.concat([df_rating_filtered, others_row], ignore_index=True)
    
    # Create pie chart with better positioning
    wedges, texts, autotexts = axes[1, 1].pie(
        df_rating_filtered['count'], 
        labels=df_rating_filtered['rating_category'], 
        autopct=lambda pct: f'{pct:.1f}%' if pct > 1 else '',  # Only show % for segments > 1%
        colors=colors[:len(df_rating_filtered)], 
        startangle=90,
        textprops={'fontsize': 11, 'fontweight': 'bold'},
        pctdistance=0.85
    )
    
    # Add legend for better clarity
    axes[1, 1].legend(wedges, [f'{cat}: {count}' for cat, count in 
                              zip(df_rating_filtered['rating_category'], df_rating_filtered['count'])],
                     title="Rating Categories", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))
    
    axes[1, 1].set_title('Product Rating Distribution', fontweight='bold')
    
    # Save first, then show for consistent rendering
    fig.savefig("outputs/amazon_sales_dashboard.png", bbox_inches='tight')
    plt.show()
    
    print("✅ Dashboard saved to outputs/amazon_sales_dashboard.png")
    
    # Create additional detailed charts
    print("📈 Creating detailed analysis charts...")
    
    # Price vs Rating scatter plot
    price_rating_query = """
    SELECT discounted_price, rating, rating_count, category
    FROM amazon_sales
    WHERE rating > 0 AND discounted_price > 0
    LIMIT 1000;
    """
    
    df_scatter = pd.read_sql(price_rating_query, engine)
    
    # Create figure with constrained layout
    fig = plt.figure(figsize=(12, 8), constrained_layout=True)
    scatter = plt.scatter(df_scatter['discounted_price'], df_scatter['rating'], 
                         c=df_scatter['rating_count'], cmap='viridis', 
                         alpha=0.6, s=50)
    plt.colorbar(scatter, label='Rating Count')
    plt.xlabel('Discounted Price (₹)')
    plt.ylabel('Rating')
    plt.title('Price vs Rating Analysis', fontweight='bold', fontsize=14)
    plt.grid(True, alpha=0.3)
    
    # Save first, then show for consistent rendering
    fig.savefig("outputs/price_vs_rating.png", bbox_inches='tight')
    plt.show()
    
    print("✅ Price vs Rating chart saved to outputs/price_vs_rating.png")
    
    # Print summary statistics
    print("\n📊 Analysis Summary:")
    print(f"Total products analyzed: {len(df_scatter)}")
    print(f"Average price: ₹{df_scatter['discounted_price'].mean():.2f}")
    print(f"Average rating: {df_scatter['rating'].mean():.2f}")
    print(f"Price range: ₹{df_scatter['discounted_price'].min():.2f} - ₹{df_scatter['discounted_price'].max():.2f}")
    
except Exception as e:
    print(f"❌ Error creating visualizations: {e}")

print("🎯 Visualization process completed successfully!")
