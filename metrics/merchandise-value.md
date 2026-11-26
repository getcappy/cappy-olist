---
name: Merchandise value
description: Item prices excluding freight, in BRL.
type: Metric
aliases:
- product revenue
- item revenue
- 商品收入
- 商品销售额
---

# Definition

Sum of item prices (`merchandise_value`), excluding freight.

# Computation

```sql
SELECT SUM(price) AS merchandise_value FROM olist_order_items_dataset;
```

One row per order item. For order-grain slices, aggregate `SUM(price) GROUP BY order_id` first and join the order attributes afterwards.

# Dimensions

- [Order date](/metrics/dimensions/date.md)
- [Delivery timeliness](/metrics/dimensions/delivery-timeliness.md)

# Notes

- Full-period baseline: 13,591,643.70 BRL.
- For category-level revenue, sum `olist_order_items_dataset.price` directly.

# Related metrics

- [Gmv](/metrics/gmv.md)
- [Freight Value](/metrics/freight-value.md)
