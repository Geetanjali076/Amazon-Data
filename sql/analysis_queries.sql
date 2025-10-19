-- Monthly revenue trend
SELECT 
    sale_month,
    SUM(discounted_price) AS monthly_revenue,
    COUNT(*) AS product_count,
    AVG(discounted_price) AS avg_price
FROM amazon_sales
GROUP BY sale_month
ORDER BY sale_month;

-- Top 10 best-selling products by revenue
SELECT 
    product_name,
    category,
    SUM(discounted_price) AS total_revenue,
    AVG(rating) AS avg_rating,
    COUNT(*) AS review_count
FROM amazon_sales
GROUP BY product_name, category
ORDER BY total_revenue DESC
LIMIT 10;

-- Category performance analysis
SELECT 
    category,
    COUNT(*) AS product_count,
    AVG(discounted_price) AS avg_price,
    AVG(rating) AS avg_rating,
    SUM(discounted_price) AS total_revenue,
    AVG(profit_margin) AS avg_profit_margin
FROM amazon_sales
GROUP BY category
ORDER BY total_revenue DESC;

-- Rating distribution analysis
SELECT 
    rating_category,
    COUNT(*) AS product_count,
    AVG(discounted_price) AS avg_price,
    SUM(discounted_price) AS total_revenue
FROM amazon_sales
WHERE rating_category IS NOT NULL
GROUP BY rating_category
ORDER BY product_count DESC;

-- Price category analysis
SELECT 
    price_category,
    COUNT(*) AS product_count,
    AVG(rating) AS avg_rating,
    SUM(discounted_price) AS total_revenue
FROM amazon_sales
WHERE price_category IS NOT NULL
GROUP BY price_category
ORDER BY total_revenue DESC;
