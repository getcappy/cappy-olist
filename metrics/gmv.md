---
name: GMV
description: 'Gross merchandise value: item prices plus freight, in BRL.'
type: Metric
aliases:
- revenue
- gross merchandise value
- 营收
- 销售额
- 成交总额
---

# Definition

Total value transacted on the marketplace: the sum of item prices and freight. `gmv = merchandise_value + freight_value`. This is the default meaning of "revenue" in this project.

# Computation

```sql
WITH order_gmv AS (
    SELECT o.order_id, COALESCE(SUM(i.price + i.freight_value), 0) AS gmv
    FROM olist_orders_dataset AS o
    LEFT JOIN olist_order_items_dataset AS i ON o.order_id = i.order_id
    GROUP BY o.order_id
)
SELECT SUM(gmv) AS gmv FROM order_gmv;
```

`olist_orders_dataset` is one row per order; the computation aggregates `olist_order_items_dataset` to order grain first, so orders without items contribute 0.

# Dimensions

- [Order date](/metrics/dimensions/date.md)
- [Delivery timeliness](/metrics/dimensions/delivery-timeliness.md)

# Notes

- Full-period baseline: 15,843,553.24 BRL.

# Related metrics

- [Merchandise Value](/metrics/merchandise-value.md)
- [Freight Value](/metrics/freight-value.md)
- [Average Order Value](/metrics/average-order-value.md)
- [Payment Value](/metrics/payment-value.md)
