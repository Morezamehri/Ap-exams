import pandas as pd

def build_df1(df):
    # 1) حذف ستون name
    df = df.drop(columns=["name"])

    # دیکشنری کمکی برای نگه‌داشتن داده‌ها
    product_users = {}
    product_total_amount = {}
    product_orders_count = {}
    max_users = 0

    # مرتب‌سازی داده‌ها بر اساس product_id و سپس order_id برای نظم در هر محصول
    df_sorted = df.sort_values(["product_id", "order_id"])

    # پیمایش روی هر محصول
    for pid, sub in df_sorted.groupby("product_id"):
        users_info = []
        seen = set()
        for _, row in sub.iterrows():
            uid = row["user_id"]
            if uid not in seen:
                # شمارش تعداد خرید کاربر uid از pid
                units = int((sub["user_id"] == uid).sum())
                users_info.append((uid, units))
                seen.add(uid)
        product_users[pid] = users_info
        max_users = max(max_users, len(users_info))

        # کل مبلغ و تعداد سفارش‌ها
        product_total_amount[pid] = sub["amount"].sum()
        product_orders_count[pid] = len(sub)

    # ساخت df1
    rows = []
    for pid, users in product_users.items():
        row_data = {"product_id": pid}
        for i in range(max_users):
            if i < len(users):
                row_data[f"user_id_{i}"] =  users[i]
            else:
                row_data[f"user_id_{i}"] = ("unknown", 0)
        row_data["total_amount"] = product_total_amount[pid]
        row_data["orders_count"] = product_orders_count[pid]
        rows.append(row_data)

    df1 = pd.DataFrame(rows)
    return df1

def build_df2(df):
    df1 = build_df1(df)

    user_cols = [c for c in df1.columns if c.startswith("user_id_")]
    df1["units_sold"] = df1[user_cols].apply(lambda satr: sum(i[1] for i in satr), axis=1)

    df2 = df1[["product_id", "units_sold"]].sort_values(by="units_sold", ascending=False).head(5)

    return df2
