---
name: Delivery timeliness
description: Whether a delivered order arrived late.
type: Dimension
---

# Definition

`late` when the order was delivered after `order_estimated_delivery_date`, else `on_time`. Non-delivered orders are `on_time` and must be excluded from late-rate denominators.

# SQL

```sql
CASE WHEN order_status = 'delivered'
          AND order_delivered_customer_date > order_estimated_delivery_date
     THEN 'late' ELSE 'on_time' END AS delivery_timeliness
```

# Available in

- [olist_orders_dataset](/tables/type=duckdb/database=olist/schema=main/table=olist_orders_dataset.md)

# Notes

- `order_delivered_customer_date` is null for undelivered orders.
