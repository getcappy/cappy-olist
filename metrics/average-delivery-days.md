---
name: Average delivery days
description: Average days from purchase to delivery for delivered orders.
type: Metric
aliases:
- delivery time
- 平均交付天数
- 平均配送时长
---

# Definition

Average of `DATE_DIFF('day', order_purchase_timestamp, order_delivered_customer_date)` over delivered orders that have a delivery timestamp.

# Computation

```sql
SELECT AVG(date_diff('day', order_purchase_timestamp, order_delivered_customer_date)) AS average_delivery_days
FROM olist_orders_dataset
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL;
```

One row per delivered order with a delivery timestamp.

# Dimensions

- [Order date](/metrics/dimensions/date.md)
- [Delivery timeliness](/metrics/dimensions/delivery-timeliness.md)

# Notes

- Full-period baseline: 12.50 days over 96,470 delivered orders with a delivery timestamp.
- Undelivered orders have no delivery timestamp and must never be included.

# Related metrics

- [Late Delivery Rate](/metrics/late-delivery-rate.md)
