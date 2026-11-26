---
name: Average late days
description: Average number of days late among late delivered orders.
type: Metric
aliases:
- average delay days
- 平均延迟天数
- 平均晚到天数
---

# Definition

Average days late among orders that were delivered after `order_estimated_delivery_date`. It answers "when an order is late, how late is it?", not "how early is delivery on average?".

# Computation

```sql
SELECT AVG(date_diff('day', order_estimated_delivery_date, order_delivered_customer_date)) AS average_late_days
FROM olist_orders_dataset
WHERE order_status = 'delivered'
  AND order_delivered_customer_date > order_estimated_delivery_date;
```

Filter to late delivered orders, then average the day difference between the estimated and actual delivery dates.

# Dimensions

- [Order date](/metrics/dimensions/date.md)

# Notes

- Full-period baseline: 8.8669 days over 7,826 late orders.
- 1,292 late orders have a day difference of 0 because they were delivered later on the estimated date; they are genuinely late by hours and are included.
- Do not average the signed delay over all delivered orders: early orders would offset late ones and produce a negative number.
- Use `late_delivery_rate` for the share of orders that are late.

# Related metrics

- [Late Delivery Rate](/metrics/late-delivery-rate.md)
- [Average Delivery Days](/metrics/average-delivery-days.md)
