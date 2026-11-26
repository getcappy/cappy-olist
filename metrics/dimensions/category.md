---
name: Product category
description: Product category in English.
type: Dimension
---

# Definition

English product category, derived from `olist_products_dataset.product_category_name` and `product_category_name_translation.product_category_name_english`. `unknown` groups products with no category.

# SQL

```sql
COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS category_en
```

# Available in

- [olist_order_items_dataset](/tables/type=duckdb/database=olist/schema=main/table=olist_order_items_dataset.md)
- [olist_products_dataset](/tables/type=duckdb/database=olist/schema=main/table=olist_products_dataset.md)
- [product_category_name_translation](/tables/type=duckdb/database=olist/schema=main/table=product_category_name_translation.md)

# Notes

- 610 products have no category; their 1,603 order-item rows map to `unknown`.
- A further 24 order-item rows have a Portuguese `product_category_name` that is missing from the translation table; they keep the Portuguese value instead of `unknown` (1,627 rows in total have no English category).
- Join path: `olist_order_items_dataset.product_id` → `olist_products_dataset.product_id` → `product_category_name_translation.product_category_name`.
- For item/revenue metrics use this expression on `olist_order_items_dataset`; for catalogue counts use it on `olist_products_dataset`.
