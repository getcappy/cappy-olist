---
name: olist-raw-csv
description: 把 Olist 的 9 张原始表导出成 CSV，支持整表或按行采样，写到运行程序的当前目录；当用户要原始数据、导出 CSV、做离线核对或分享样本时使用。
---

# 导出 Olist 原始 CSV

数据在项目根目录的 `/olist.duckdb`，9 张表与 Kaggle CSV 同名。用 `execute_sandboxed_code` 跑 `context/playbooks/tools/sample_olist.py`（项目内路径 `/playbooks/tools/sample_olist.py`）：数据库默认 `context/olist.duckdb`，输出写到运行程序当前目录 `./`。

## 用法

```bash
# 9 张表各采样 1000 行
python context/playbooks/tools/sample_olist.py --rows 1000

# 只导一张表
python context/playbooks/tools/sample_olist.py --table olist_orders_dataset --rows 200

# 整表导出
python context/playbooks/tools/sample_olist.py --table olist_orders_dataset --full

# 指定输出目录
python context/playbooks/tools/sample_olist.py --rows 500 --out-dir ./exports
```

- 输出文件名：整表是 `<table>.csv`，采样是 `<table>.sample.csv`
- `--db` 换数据库，`--rows` 换采样行数，`--table` 可重复
- 采样是随机抽样，每次结果不同

## 操作步骤

1. `execute_sandboxed_code` 的 `packages` 带上 `duckdb`，执行上面的命令。
2. 脚本会打印导出的文件名和字节数，用它确认结果。

## 注意

- `context/` 只读，输出只能写 `./` 或 `/home/...`。
- 9 张原始表就在随仓库提交的 `/olist.duckdb` 里，导出的是原始列，不做加工。
- 大表先采样，避免体积过大。
