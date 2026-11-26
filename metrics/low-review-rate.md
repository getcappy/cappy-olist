---
name: Low review rate
description: Low reviews divided by all reviews, in percent.
type: Metric
aliases:
- 差评率
- negative review rate
---

# Definition

`low_review_rate = low_reviews / reviews`, where low means score 1 or 2.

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
SELECT
    100.0 * SUM(CASE WHEN review_score <= 2 THEN 1 ELSE 0 END)
    / NULLIF(COUNT(*), 0) AS low_review_rate
FROM latest_review WHERE rn = 1;
```

Deduplicate reviews to the latest per order, then divide low reviews by all reviews.

# Notes

- Full-period baseline: 14.69% (14,494 / 98,673).
