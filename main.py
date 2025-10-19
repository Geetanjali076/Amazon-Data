#!/usr/bin/env python3
"""
Amazon Sales Data ETL Pipeline
Simple script to run the complete ETL and visualization process
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("🚀 Starting Amazon Sales Data Pipeline...")
    print("=" * 50)
    
    try:
        # Step 1: Run ETL process
        print("\n1️⃣ Running ETL Process...")
        import etl
        print("✅ ETL completed successfully!")
        
        # Step 2: Run Visualization
        print("\n2️⃣ Creating Visualizations...")
        import visualize
        print("✅ Visualizations created successfully!")
        
        print("\n🎯 Pipeline completed successfully!")
        print("=" * 50)
        print("📊 Check the 'outputs' folder for generated charts")
        print("💾 Data is loaded in MySQL database 'amazon_sales_db'")
        print("📝 Check 'sql/analysis_queries.sql' for additional queries")
        
    except Exception as e:
        print(f"❌ Error in pipeline: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
