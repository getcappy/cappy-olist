---
name: Freight value
description: Freight charged to customers, in BRL.
type: Metric
aliases:
- shipping revenue
- 运费
- 运费收入
---

# Definition

Sum of freight charged on order items.

# Computation

```sql
SELECT SUM(freight_value) AS freight_value FROM olist_order_items_dataset;
```

One row per order item. Freight is charged per item; for order-grain slices, aggregate `SUM(freight_value) GROUP BY order_id` first.

# Dimensions

- [Order date](/metrics/dimensions/date.md)
- [Delivery timeliness](/metrics/dimensions/delivery-timeliness.md)

# Notes

- Full-period baseline: 2,251,909.54 BRL.
- Zero for orders without items.

# Related metrics

- [Gmv](/metrics/gmv.md)
- [Merchandise Value](/metrics/merchandise-value.md)
- [Average Order Value](/metrics/average-order-value.md)
