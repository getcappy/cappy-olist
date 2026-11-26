---
name: metrics
description: Olist 数据集的口径目录：14 个指标、5 个维度，按业务主题分组。
---

# Olist 指标层

指标与维度的口径以本目录下的概念文件为准；表结构、粒度和关联关系见 `/tables/`。

# Metrics

## Revenue & orders

* [GMV](/metrics/gmv.md) - Gross merchandise value: item prices plus freight, in BRL.
* [Merchandise value](/metrics/merchandise-value.md) - Item prices excluding freight, in BRL.
* [Freight value](/metrics/freight-value.md) - Freight charged to customers, in BRL.
* [Average order value (AOV)](/metrics/average-order-value.md) - GMV divided by the number of orders.
* [Cancellation rate](/metrics/cancellation-rate.md) - Canceled orders divided by all orders, in percent.

## Delivery performance

* [Late delivery rate](/metrics/late-delivery-rate.md) - Late delivered orders divided by delivered orders, in percent.
* [Average delivery days](/metrics/average-delivery-days.md) - Average days from purchase to delivery for delivered orders.
* [Average late days](/metrics/average-late-days.md) - Average number of days late among late delivered orders.

## Customers

* [Customers](/metrics/customers.md) - Number of distinct customers.
* [Repeat customer rate](/metrics/repeat-customer-rate.md) - Repeat customers divided by all customers, in percent.
* [Average customer value](/metrics/average-customer-value.md) - Average lifetime GMV per customer.

## Payments

* [Payment value](/metrics/payment-value.md) - Total value collected through payments.

## Reviews

* [Average review score](/metrics/average-review-score.md) - Average customer review score from 1 to 5.
* [Low review rate](/metrics/low-review-rate.md) - Low reviews divided by all reviews, in percent.

# Dimensions

* [Order date](/metrics/dimensions/date.md) - Date the order was placed (purchase timestamp).
* [Product category](/metrics/dimensions/category.md) - Product category in English.
* [Customer type](/metrics/dimensions/customer-type.md) - Repeat versus one-time customer.
* [Delivery timeliness](/metrics/dimensions/delivery-timeliness.md) - Whether a delivered order arrived late.
* [Customer first order date](/metrics/dimensions/customer-first-order-date.md) - Month of the customer's first order.

# Conventions

- Every concept carries `name` and `description`; `type` (Metric/Dimension) and `aliases` are kept when present.
- `# Computation` is the sanctioned SQL. Adapt filters and `GROUP BY`, but keep the aggregation formula.
- `# Notes` records baselines and caveats; treat them as part of the definition.
- Dimension files show the SQL expression under `# SQL` and the tables they work on under `# Available in`.
