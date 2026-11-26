---
name: Customers
description: Number of distinct customers.
type: Metric
aliases:
- customer count
- 客户数
- 买家数
---

# Definition

Count of distinct `customer_unique_id` in `olist_customers_dataset`. The table has one row per order, not per customer.

# Computation

```sql
SELECT COUNT(DISTINCT customer_unique_id) AS customers FROM olist_customers_dataset;
```

`olist_customers_dataset` has one row per order (`customer_id`), not per customer; count distinct `customer_unique_id`.

# Dimensions

- [Customer first order date](/metrics/dimensions/customer-first-order-date.md)
- [Customer type](/metrics/dimensions/customer-type.md)

# Notes

- Full-period baseline: 96,096 customers.

# Related metrics

- [Repeat Customer Rate](/metrics/repeat-customer-rate.md)
- [Average Customer Value](/metrics/average-customer-value.md)
