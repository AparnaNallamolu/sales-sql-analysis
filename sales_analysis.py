"""Sales Analysis using SQL (sample data)."""
import sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")

con.executescript("""
CREATE TABLE sales (
    order_id INTEGER, cust_id INTEGER, product TEXT,
    amount INTEGER, order_date TEXT
);
INSERT INTO sales VALUES
(1,101,'Laptop',50000,'2026-01-05'),
(2,102,'Mouse',800,'2026-01-12'),
(3,103,'Keyboard',1500,'2026-01-25'),
(4,101,'Monitor',12000,'2026-02-03'),
(5,104,'Laptop',52000,'2026-02-14'),
(6,102,'Keyboard',1500,'2026-02-20'),
(7,105,'Mouse',900,'2026-03-02'),
(8,101,'Mouse',800,'2026-03-10'),
(9,104,'Monitor',11500,'2026-03-18'),
(10,106,'Laptop',48000,'2026-04-06'),
(11,102,'Monitor',12500,'2026-04-15'),
(12,103,'Mouse',850,'2026-04-28');
""")


def show(question, query):
    """Print the question and then its answer."""
    print("\n" + "=" * 60)
    print(question)
    print("=" * 60)
    print(pd.read_sql(query, con).to_string(index=False))


# Q1: GROUP BY
show("Q1. What is the revenue of each month?", """
SELECT strftime('%Y-%m', order_date) AS month,
       SUM(amount) AS revenue
FROM sales
GROUP BY month
ORDER BY month
""")

# Q2: CTE + LAG
show("Q2. How much did revenue change from the previous month?", """
WITH monthly AS (
    SELECT strftime('%Y-%m', order_date) AS month,
           SUM(amount) AS revenue
    FROM sales
    GROUP BY month
)
SELECT month,
       revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
       revenue - LAG(revenue) OVER (ORDER BY month) AS change
FROM monthly
ORDER BY month
""")

# Q3: running total
show("Q3. What is the running total of revenue?", """
WITH monthly AS (
    SELECT strftime('%Y-%m', order_date) AS month,
           SUM(amount) AS revenue
    FROM sales
    GROUP BY month
)
SELECT month,
       revenue,
       SUM(revenue) OVER (ORDER BY month) AS running_total
FROM monthly
ORDER BY month
""")

# Q4: ROW_NUMBER
show("Q4. Which are the top 2 products in each month?", """
WITH product_sales AS (
    SELECT strftime('%Y-%m', order_date) AS month,
           product,
           SUM(amount) AS revenue
    FROM sales
    GROUP BY month, product
),
ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY month ORDER BY revenue DESC) AS rnk
    FROM product_sales
)
SELECT month, product, revenue, rnk
FROM ranked
WHERE rnk <= 2
ORDER BY month, rnk
""")

# Q5: HAVING
show("Q5. Which customers placed only one order?", """
SELECT cust_id,
       COUNT(*) AS order_count
FROM sales
GROUP BY cust_id
HAVING COUNT(*) = 1
ORDER BY cust_id
""")

# Q6: business recommendations
print("\n" + "=" * 60)
print("Q6. What should the business do?")
print("=" * 60)
print("1. March revenue fell to 13,200 with no laptop sales.")
print("   Test a laptop offer next March and compare the results.")
print("2. Customers 105 and 106 bought only once. Send a short")
print("   feedback form with a coupon for their next order.")

con.close()
