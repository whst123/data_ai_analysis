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
df_clean  = df.drop_duplicates().copy()

df1 = df_clean[df_clean["status"] == 'paid'].copy()

medium_amount = df1["pay_amount"].median()
df1["pay_amount"] = df1["pay_amount"].fillna(medium_amount)

summary = (
    df1.groupby("city",as_index=False)
    .agg(
        order_count=("user_id", "count"),
        total_amount=("pay_amount", "sum"),
    )
    .sort_values(by="total_amount", ascending=False)
)
print(summary)

# 订单表
orders = pd.DataFrame({
    "order_id": ["O1", "O2", "O3"],
    "city": ["南京", "上海", "北京"],
})

# 支付表（注意：O2 有两笔支付记录，O3 还没支付）
payments = pd.DataFrame({
    "order_id": ["O1", "O2", "O2"],
    "pay_amount": [100, 200, 50],
})

# 左连接（对应 SQL 的 LEFT JOIN）
merged = pd.merge(
    orders,
    payments,
    on="order_id",
    how="left",
)
print(merged)
