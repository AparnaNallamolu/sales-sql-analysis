# Sales Analysis using SQL

## Problem
How does revenue change month by month, and which customers buy repeatedly or only once?

## Data
Sample data created for practice (not from a real company):
12 orders, 6 customers, 4 products, January to April 2026.

| Column | Meaning |
|---|---|
| order_id | Order number |
| cust_id | Customer number |
| product | Product sold |
| amount | Order value |
| order_date | Date of the order |

## Approach
- Loaded the data into SQLite using Python and displayed results with pandas
- Grouped revenue by month using `GROUP BY` and `strftime`
- Compared each month with the previous one using a CTE and `LAG`
- Calculated a running total using `SUM() OVER`
- Ranked products within each month using `ROW_NUMBER`
- Found one-time customers using `HAVING`

## Results

### Monthly revenue
| Month | Revenue | Change | Running total |
|---|---|---|---|
| 2026-01 | 52,300 | - | 52,300 |
| 2026-02 | 65,500 | +13,200 | 117,800 |
| 2026-03 | 13,200 | -52,300 | 131,000 |
| 2026-04 | 61,350 | +48,150 | 192,350 |

### Top 2 products each month
| Month | First | Second |
|---|---|---|
| 2026-01 | Laptop (50,000) | Keyboard (1,500) |
| 2026-02 | Laptop (52,000) | Monitor (12,000) |
| 2026-03 | Monitor (11,500) | Mouse (1,700) |
| 2026-04 | Laptop (48,000) | Monitor (12,500) |

### Customers
- Repeat customers: 4 (101, 102, 103, 104)
- One-time customers: 2 (105, 106)

## Recommendations
1. March revenue fell to 13,200 with no laptop sales. Test a laptop offer next March and compare the results.
2. Customers 105 and 106 bought only once. Send them a short feedback form with a coupon for their next order.

**Limitation:** the data is very small. Customers 105 and 106 bought in March and April, so they may not have had time to return.

## Improvements
- Add more months of data and track how revenue and customer behaviour change
- Add columns such as city, product category and cost to study why sales change and which products are profitable
