# 🧠 Amazon Sales Data Engineering Project

**Goal:** Build a simple ETL pipeline that extracts, cleans, and visualizes Amazon sales data.

## 🧩 Tools Used
- Python (pandas, sqlalchemy, matplotlib, seaborn)
- MySQL
- GitHub for version control

## 🚀 Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Run complete pipeline
python main.py
```

## 📁 Project Structure
```
├── data/
│   └── amazon_sales_data.csv          # Source data
├── src/
│   ├── etl.py                         # Extract, Transform, Load
│   └── visualize.py                   # Data visualization
├── sql/
│   └── analysis_queries.sql           # SQL analysis queries
├── outputs/                           # Generated charts
├── main.py                           # Main pipeline runner
└── requirements.txt                   # Dependencies
```

## 🔄 Pipeline Steps
1. **Extract** → Read CSV data from `data/` folder
2. **Transform** → Clean prices, ratings, create categories
3. **Load** → Store in MySQL table `amazon_sales`
4. **Visualize** → Generate dashboard and analysis charts

## 📊 Generated Outputs
- `amazon_sales_dashboard.png` - Complete analysis dashboard
- `price_vs_rating.png` - Price vs rating correlation

## 💡 Key Insights
- Monthly revenue patterns
- Product category performance
- Price vs rating analysis
- Customer satisfaction trends

## 🗄️ Database Schema
Table: `amazon_sales`
- Product details (ID, name, category)
- Pricing (discounted, actual, savings)
- Ratings and reviews
- Derived metrics (profit margin, categories)
