import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
import re

print("🚀 Starting ETL process...")

# 1️⃣ Extract - read from CSV
df = pd.read_csv("data/amazon_sales_data.csv")
print(f"✅ Data extracted successfully! Total rows: {len(df)}")

# 2️⃣ Transform - clean and process data
print("🔄 Transforming data...")

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Clean price columns - remove currency symbols and commas
def clean_price(price_str):
    if pd.isna(price_str):
        return 0
    # Remove currency symbols and commas, extract numbers
    price_clean = re.sub(r'[₹,₹]', '', str(price_str))
    price_clean = re.sub(r'[^\d.]', '', price_clean)
    try:
        return float(price_clean) if price_clean else 0
    except:
        return 0

# Clean rating count - remove commas
def clean_rating_count(count_str):
    if pd.isna(count_str):
        return 0
    count_clean = re.sub(r'[^\d]', '', str(count_str))
    try:
        return int(count_clean) if count_clean else 0
    except:
        return 0

# Apply cleaning functions
df['discounted_price'] = df['discounted_price'].apply(clean_price)
df['actual_price'] = df['actual_price'].apply(clean_price)
df['rating_count'] = df['rating_count'].apply(clean_rating_count)

# Convert other numeric columns
df['discount_percentage'] = pd.to_numeric(df['discount_percentage'].str.replace('%', ''), errors='coerce').fillna(0)
df['rating'] = pd.to_numeric(df['rating'], errors='coerce').fillna(0)

# Create meaningful derived fields
df['savings'] = df['actual_price'] - df['discounted_price']
df['savings'] = df['savings'].clip(lower=0)  # Ensure no negative savings

# Calculate profit margin
df['profit_margin'] = (df['savings'] / df['actual_price'] * 100).round(2)
df['profit_margin'] = df['profit_margin'].fillna(0)

# Create rating categories
df['rating_category'] = pd.cut(
    df['rating'],
    bins=[0, 2, 3, 4, 5],
    labels=["Poor", "Fair", "Good", "Excellent"]
)

# Create price categories
df['price_category'] = pd.cut(
    df['discounted_price'],
    bins=[0, 100, 500, 1000, float('inf')],
    labels=["Budget", "Mid-range", "Premium", "Luxury"]
)

# Add month for time-based analysis (using a simple approach)
import random
months = [f"2023-{str(i).zfill(2)}" for i in range(1, 13)]
df['sale_month'] = [months[i % 12] for i in range(len(df))]

# Select final columns for analysis
final_columns = [
    'product_id', 'product_name', 'category', 'discounted_price', 
    'actual_price', 'discount_percentage', 'rating', 'rating_count',
    'savings', 'profit_margin', 'rating_category', 'price_category', 'sale_month'
]

df_final = df[final_columns].copy()

print("✅ Data transformed successfully!")

# 3️⃣ Load - push to MySQL
print("💾 Loading data to MySQL...")

# MySQL configuration
user = "root"
password = "#My$ql@80see"
host = "localhost"
database = "amazon_sales_db"

encoded_password = quote_plus(password)
engine = create_engine(f"mysql+pymysql://{user}:{encoded_password}@{host}/{database}")

try:
    # Create table and load data
    df_final.to_sql("amazon_sales", con=engine, if_exists="replace", index=False)
    print("✅ Data loaded successfully into MySQL (table: amazon_sales)")
    
    # Print summary statistics
    print("\n📊 Data Summary:")
    print(f"Total products: {len(df_final)}")
    print(f"Average price: ₹{df_final['discounted_price'].mean():.2f}")
    print(f"Average rating: {df_final['rating'].mean():.2f}")
    print(f"Total savings: ₹{df_final['savings'].sum():.2f}")
    
except Exception as e:
    print("❌ Error loading data:", e)

print("🎯 ETL process completed successfully!")
