import pandas as pd

def build_df1(df):
    # 1) حذف ستون name
    df = df.# TODO

    # دیکشنری کمکی برای نگه‌داشتن داده‌ها
    product_users = {}
    product_total_amount = {}
    product_orders_count = {}
    max_users = 0

    # مرتب‌سازی داده‌ها بر اساس product_id و سپس order_id برای نظم در هر محصول
    df_sorted = df.# TODO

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
        product_users[pid] = # TODO
        max_users = max(max_users, len(users_info))

        # کل مبلغ و تعداد سفارش‌ها
        product_total_amount[pid] = # TODO
        product_orders_count[pid] = len(sub)

    # ساخت df1
    rows = []
    for pid, users in product_users.items():
        row_data = {"product_id": pid}
        for i in range(max_users):
            if i < len(users):
                row_data[f"user_id_{i}"] = # TODO
            else:
                row_data[f"user_id_{i}"] = ("unknown", 0)
        row_data["total_amount"] = # TODO
        row_data["orders_count"] = # TODO
        rows.# TODO

    df1 = # TODO
    return df1


def build_df2(df):
    df1 = # TODO

    # محاسبه تعداد کل فروش هر محصول (units_sold)
    user_cols = [c for c in df1.columns if c.startswith("user_id_")]
    df1["units_sold"] = # TODO

    # انتخاب 5 محصول پرفروش
    df2 = df1[["product_id", "units_sold"]]. # TODO

    return df2
