---
name: Repeat customer rate
description: Repeat customers divided by all customers, in percent.
type: Metric
aliases:
- 复购率
- 回购率
---

# Definition

`repeat_customer_rate = repeat_customers / customers`.

# Computation

```sql
WITH customer_orders AS (
    SELECT c.customer_unique_id, COUNT(*) AS order_count
    FROM olist_customers_dataset AS c
    JOIN olist_orders_dataset AS o ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
)
SELECT
    100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END)
    / NULLIF((SELECT COUNT(DISTINCT customer_unique_id) FROM olist_customers_dataset), 0) AS repeat_customer_rate
FROM customer_orders;
```

Denominator is all distinct `customer_unique_id` values in `olist_customers_dataset` (96,096).

# Dimensions

- [Customer first order date](/metrics/dimensions/customer-first-order-date.md)
- [Customer type](/metrics/dimensions/customer-type.md)

# Notes

- Full-period baseline: 3.12%.
- The low rate is real for this marketplace and is not a query bug.

# Related metrics

- [Customers](/metrics/customers.md)
