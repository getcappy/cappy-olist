---
name: Late delivery rate
description: Late delivered orders divided by delivered orders, in percent.
type: Metric
aliases:
- delay rate
- 延迟率
- 延迟交付率
---

# Definition

`late_delivery_rate = late_orders / delivered_orders`. The denominator is delivered orders only.

# Computation

```sql
SELECT
    100.0 * SUM(CASE WHEN order_status = 'delivered'
              AND order_delivered_customer_date > order_estimated_delivery_date
             THEN 1 ELSE 0 END)
    / NULLIF(SUM(CASE WHEN order_status = 'delivered' THEN 1 ELSE 0 END), 0) AS late_delivery_rate
FROM olist_orders_dataset;
```

One row per order; aggregate the numerator and denominator before dividing.

# Dimensions

- [Order date](/metrics/dimensions/date.md)
- [Delivery timeliness](/metrics/dimensions/delivery-timeliness.md)

# Notes

- Full-period baseline: 8.11% (7,826 / 96,478).

# Related metrics

- [Average Delivery Days](/metrics/average-delivery-days.md)
