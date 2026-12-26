import numpy as np
import pandas as pd

# 1. 构造 6 行订单表（包含 1 条重复行、1 个缺失金额、1 条 refunded 记录）
data = {
    "user_id": [1001, 1002, 1003, 1004, 1005, 1001],
    "city": ["南京", "上海", "南京", "北京", "上海", "南京"],
    "pay_amount": [120.0, 260.0, np.nan, 180.0, 300.0, 120.0],
    "status": ["paid", "paid", "paid", "refunded", "paid", "paid"],
}
df = pd.DataFrame(data)

# 2. 去重
df_clean = df.drop_duplicates().copy()

# 3. 过滤掉 refunded（只保留有效订单）
df_paid = df_clean[df_clean["status"] == "paid"].copy()

# 4. 用有效订单金额的中位数填补缺失值
median_amount = df_paid["pay_amount"].median()
df_paid["pay_amount"] = df_paid["pay_amount"].fillna(median_amount)

# 5. 按 city 分组汇总并降序排列
summary = (
    df_paid.groupby("city", as_index=False)
    .agg(
        order_count=("user_id", "count"),
        total_amount=("pay_amount", "sum"),
    )
    .sort_values(by="total_amount", ascending=False)
)

print(summary)
