# Business and Analytical Questions

## 1. Purpose

This document contains the proposed business and analytical questions for the Brazilian E-Commerce Public Dataset by Olist.
These questions will guide the project's historical analysis, statistical exploration, visualization, and predictive modeling.
All questions are initially proposed and will be validated against the actual dataset before implementation.

# 2. Historical Analytical Questions

These questions focus on understanding historical business performance, customer behavior, sales trends, delivery operations, and business relationships.

### A. Business Growth and Sales Performance

1. How fast is the business growing, and is its growth continuing or flattening?
2. How do sales and order volumes change over time, including seasonal and peak-demand periods?
3. Which product categories generate the most revenue, and how concentrated is revenue across categories?
4. Which product categories have the highest average order value?
5. Which states or regions drive the most sales and orders?
6. What is the average order value, and how does it vary over time?
7. Do customers with more purchases spend more overall?
8. How do different product categories contribute to overall business revenue?

### B. Customer Behavior and Purchasing Patterns

9. What proportion of customers place repeat orders?
10. Is a good first purchasing experience associated with repeat purchasing?
11. When do customers place orders by day of the week and hour?
12. Which payment methods and installment patterns do customers use?
13. Are payment methods and installment patterns associated with customer satisfaction?

### C. Order and Delivery Performance

14. What proportion of orders are cancelled or unavailable?
15. How often are orders delivered late, and where are late deliveries concentrated?
16. Which states or regions have the longest delivery times?
17. How strongly are late deliveries associated with lower review scores?
18. Are estimated delivery dates realistic compared with actual delivery times?
19. Does the distance between sellers and customers relate to delivery time and lateness?
20. Do a small number of sellers account for a disproportionate share of late deliveries and poor reviews?
21. How does delivery performance vary across sellers and regions?

### D. Customer Satisfaction and Business Relationships

22. Which product categories receive the highest and lowest customer ratings?
23. What factors are associated with customer review scores?
24. Are order value, freight cost, delivery time, and review score related?
25. Are payment methods associated with differences in customer review scores?

### E. Seller and Product Performance

26. Who are the top-performing sellers based on sales and order volume?
27. Which sellers have the highest and lowest delivery performance?
28. Which product categories have the highest and lowest sales performance?

### F. Seasonal and Special-Event Analysis

29. How did peak demand, particularly Black Friday in November 2017, affect order volumes and delivery performance?
30. How do sales, order volumes, and delivery performance change during December and other peak-demand periods?

# 3. Predictive Analytical Questions

These questions focus on identifying suitable business outcomes that can be predicted using machine learning and forecasting techniques.

## A. Classification

1. Can we predict at purchase time whether an order will arrive late?
2. Can we predict which orders are likely to receive a low review score (1–2 stars)?
3. Can we identify orders that are likely to be cancelled?
4. Can we identify customers who are likely to make repeat purchases?

## B. Regression

5. Can we predict how many days an order will take to be delivered?
6. Can we estimate more accurate delivery promises using predicted delivery times?
7. Can we predict the expected order value?

## C. Forecasting

8. How many orders should we expect each month over the next six months?
9. How much revenue should we expect each month over the next six months?
10. How much additional order volume and revenue might Black Friday and December peak demand generate?
11. What late-delivery rate should we expect during peak months, and how many low-review orders might result?
12. Which product categories are likely to gain or lose sales share, helping businesses plan inventory?

# 4. Question Validation Criteria

Before finalizing any question, we must verify:

1. Whether the required columns and information are available.
2. Whether the necessary tables can be connected reliably.
3. Whether sufficient records are available for meaningful analysis.
4. Whether the question has a clearly defined analytical objective.
5. Whether the prediction target can be defined correctly.
6. Whether the prediction uses only information available at the intended prediction time.
7. Whether data leakage can be avoided.
8. Whether the proposed analysis or model can produce meaningful business insights.

# 5. Question Categorization

| Category | Analytical Approach |
|---|---|
| Historical Questions | Python, SQL, Statistics, EDA |
| Historical Visualization | Power BI Dashboard 1 |
| Classification | Machine Learning |
| Regression | Machine Learning |
| Forecasting | Time Series Forecasting |
| Prediction Storage | SQL |
| Predictive Visualization | Power BI Dashboard 2 |



