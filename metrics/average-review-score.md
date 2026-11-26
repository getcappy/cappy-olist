---
name: Average review score
description: Average customer review score from 1 to 5. aliase names - avg rating, 平均评分, 满意度
type: Metric
---

# Definition

Average `review_score` over reviews. Orders without a review are excluded.

# Computation

```sql
WITH latest_review AS (
    SELECT review_score,
           row_number() OVER (
               PARTITION BY order_id
               ORDER BY review_answer_timestamp DESC NULLS LAST, review_creation_date DESC
           ) AS rn
    FROM olist_order_reviews_dataset
)
SELECT AVG(review_score) AS average_review_score FROM latest_review WHERE rn = 1;
```

`olist_order_reviews_dataset` can have multiple reviews per order; deduplicate to the latest review per order before averaging.

# Notes

- Full-period baseline: 4.086.
- 768 orders have no review and are not in `olist_order_reviews_dataset`.

# Related metrics

- [Low Review Rate](/metrics/low-review-rate.md)
