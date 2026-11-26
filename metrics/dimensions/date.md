---
name: Order date
description: Date the order was placed (purchase timestamp).
type: Dimension
---

# Definition

Order purchase date from `olist_orders_dataset.order_purchase_timestamp`. Slice monthly with `DATE_TRUNC('month', order_purchase_timestamp)`, yearly with `DATE_TRUNC('year', ...)`.

# SQL

```sql
DATE_TRUNC('month', order_purchase_timestamp) AS month
```

# Available in

- [olist_orders_dataset](/tables/type=duckdb/database=olist/schema=main/table=olist_orders_dataset.md)

# Notes

- Data spans 2016-09-04 to 2018-10-17.
- Items/payments/reviews have no purchase date; join `olist_orders_dataset` on `order_id` first.
