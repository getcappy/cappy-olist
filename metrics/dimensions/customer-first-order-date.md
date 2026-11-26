---
name: Customer first order date
description: Month of the customer's first order.
type: Dimension
---

# Definition

First order timestamp per customer; use it for cohort-style slices. Truncate to month for cohorts.

# SQL

```sql
DATE_TRUNC('month', MIN(o.order_purchase_timestamp)) AS first_order_month
```

# Available in

- [olist_customers_dataset](/tables/type=duckdb/database=olist/schema=main/table=olist_customers_dataset.md)
- [olist_orders_dataset](/tables/type=duckdb/database=olist/schema=main/table=olist_orders_dataset.md)

# Notes

- A customer is counted in their first-order month, not the month of later orders.
- Join `olist_customers_dataset.customer_id` → `olist_orders_dataset.customer_id`, group by `customer_unique_id`.
