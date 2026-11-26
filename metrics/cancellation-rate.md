---
name: Cancellation rate
description: Canceled orders divided by all orders, in percent.
type: Metric
aliases:
- cancel rate
- 取消率
---

# Definition

`cancellation_rate = canceled_orders / orders`. The denominator is all orders.

# Computation

```sql
SELECT
    100.0 * SUM(CASE WHEN order_status = 'canceled' THEN 1 ELSE 0 END)
    / NULLIF(COUNT(*), 0) AS cancellation_rate
FROM olist_orders_dataset;
```

One row per order.

# Dimensions

- [Order date](/metrics/dimensions/date.md)

# Notes

- Full-period baseline: 0.63% (625 / 99,441).
- `unavailable` is not counted as canceled.
