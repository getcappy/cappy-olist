---
name: Payment value
description: Total value collected through payments.
type: Metric
aliases:
- collected revenue
- 支付金额
- 收款金额
---

# Definition

Sum of `payment_value` over payment transactions. It is a cash-collection measure, not GMV.

# Computation

```sql
SELECT SUM(payment_value) AS payment_value FROM olist_order_payments_dataset;
```

One row per payment transaction; an order can have several.

# Dimensions

- [Order date](/metrics/dimensions/date.md)

# Notes

- Full-period baseline: 16,008,872.12 BRL.
- Aggregate payments per order before joining other tables.

# Related metrics

- [Gmv](/metrics/gmv.md)
