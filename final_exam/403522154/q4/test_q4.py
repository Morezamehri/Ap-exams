# test_df1_unified.py
import re
import ast
import pandas as pd
import pytest

from q4 import build_df1

SALES_PATH = "sales_analysis.csv"

@pytest.fixture(scope="module")
def sales_df():
    df = pd.read_csv(SALES_PATH)
    for c in ["user_id", "name", "order_id", "amount", "product_id"]:
        assert c in df.columns
    return df

@pytest.fixture(scope="module")
def df1(sales_df):
    out = build_df1(sales_df.copy())
    cols = out.columns.tolist()
    assert cols[0] == "product_id"
    assert cols[-2] == "total_amount"
    assert cols[-1] == "orders_count"
    for c in cols[1:-2]:
        assert re.match(r"^user_id_\d+$", c)
    assert out.notna().all().all()
    return out

def _parse_user_cell(val):
    if isinstance(val, tuple):
        uid, units = val
    else:
        s = str(val).strip()
        if s == "unknown":
            return ("unknown", 0)
        uid, units = ast.literal_eval(s)
    return (uid, units)

def test_df1_no_name_column(df1):
    assert "name" not in df1.columns

def test_df1_values_and_consistency(df1, sales_df):
    cols = df1.columns.tolist()
    user_cols = cols[1:-2]

    orders_count_real = sales_df.groupby("product_id")["order_id"].size().to_dict()
    total_amount_real = sales_df.groupby("product_id")["amount"].sum().to_dict()
    units_by_user_real = (
        sales_df.groupby(["product_id", "user_id"])["order_id"].size().rename("units").reset_index()
    )

    for _, row in df1.iterrows():
        pid = row["product_id"]
        seen = set()
        units_sum = 0
        df1_map = {}
        for c in user_cols:
            uid, units = _parse_user_cell(row[c])
            if uid != "unknown":
                assert uid not in seen
                seen.add(uid)
                df1_map[uid] = units
                units_sum += units

        real_orders = int(orders_count_real.get(pid, 0))
        real_amount = float(total_amount_real.get(pid, 0.0))
        real_map = (
            units_by_user_real[units_by_user_real["product_id"] == pid]
            .set_index("user_id")["units"].to_dict()
        )

        assert int(row["orders_count"]) == real_orders
        assert float(row["total_amount"]) == pytest.approx(real_amount)
        assert units_sum == int(row["orders_count"])
        assert set(df1_map.keys()) == set(real_map.keys())
        for uid, units in df1_map.items():
            assert units == int(real_map[uid])

def test_df1_user_columns_order_by_first_purchase(df1, sales_df):
    cols = df1.columns.tolist()
    user_cols = cols[1:-2]

    for _, row in df1.iterrows():
        pid = row["product_id"]
        real = sales_df[sales_df["product_id"] == pid]
        expected_users = (
            real.groupby("user_id")["order_id"].min().sort_values().index.tolist()
        )
        users_in_df1 = []
        for c in user_cols:
            uid, units = _parse_user_cell(row[c])
            if uid != "unknown":
                users_in_df1.append(uid)
        assert users_in_df1 == expected_users

def test_df1_user_cells_are_tuples(df1, sales_df):
    cols = df1.columns.tolist()
    user_cols = cols[1:-2]
    for _, row in df1.iterrows():
        pid = row["product_id"]
        real_users = sales_df[sales_df["product_id"] == pid]["user_id"].nunique()

        # 1) “The first real_users columns must be actual tuples of the form (user_id: str, units: int ≥ 0).”
        for c in user_cols[:real_users]:
            assert isinstance(row[c], tuple), f"{pid}: {c} must be a tuple"
            assert row[c][0] is not None and str(row[c][0]), f"{pid}: {c}[0] must be a non-empty identifier"
            assert isinstance(row[c][1], int) and row[c][1] > 0, f"{pid}: {c}[1] must be a positive int"

        # 2) “The remaining columns must be 'unknown'.”
        for c in user_cols[real_users:]:
            assert isinstance(row[c], tuple), f"{pid}: {c} must be a tuple after real users"
            assert row[c][0] == "unknown", f"{pid}: {c}[0] must be 'unknown'"
            assert row[c][1] == 0, f"{pid}: {c}[1] must be 0"

def test_df1_user_columns_width_is_max(sales_df, df1):
    max_users = (
        sales_df.groupby("product_id")["user_id"].nunique().max()
    )
    cols = df1.columns.tolist()
    user_cols = cols[1:-2]
    assert len(user_cols) == int(max_users), \
        f"user_id_* column count must equal max unique buyers across products (= {max_users}), got {len(user_cols)}"



# test_df2_unified
import pandas as pd
import pytest

from q4 import build_df2

SALES_PATH = "sales_analysis.csv"

@pytest.fixture(scope="module")
def sales_df():
    df = pd.read_csv(SALES_PATH)
    for c in ["user_id", "name", "order_id", "amount", "product_id"]:
        assert c in df.columns
    return df

@pytest.fixture(scope="module")
def df2(sales_df):
    out = build_df2(sales_df.copy())
    assert len(out) == 5
    assert out.notna().all().all()
    expected_cols = ["product_id", "units_sold"]
    assert list(out.columns) == expected_cols
    return out

def test_df2_sorted_desc_and_unique(df2):
    units = df2["units_sold"].tolist()
    assert units == sorted(units, reverse=True)
    assert len(set(units)) == len(units)

def test_df2_values_match_sales_top5(sales_df, df2):
    units_per_product = (
        sales_df.groupby("product_id")["order_id"].size().sort_values(ascending=False)
    )
    assert len(units_per_product) >= 5
    true_top5 = units_per_product.head(5)

    assert list(df2["product_id"]) == list(true_top5.index)
    assert list(df2["units_sold"]) == list(true_top5.values)



