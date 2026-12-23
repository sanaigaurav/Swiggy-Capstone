import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from Swiggy_Capstone.helpers import welch_test, fmt
from part_a import run_part_a


def run_part_b():
    t1_df, _ = run_part_a()

    # 1. Cuisine table (sorted by total_orders descending)
    cuisine_table = pd.DataFrame({
        "restaurants": t1_df.groupby("cuisine")["restaurant_id"].count(),
        "total_orders": t1_df.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": t1_df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": t1_df.groupby("cuisine")["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    # 2. Price tier table (sorted by mean_orders descending)
    tier_table = pd.DataFrame({
        "restaurants": t1_df.groupby("price_tier")["restaurant_id"].count(),
        "total_orders": t1_df.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": t1_df.groupby("price_tier")["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    # 3. Cuisine | Price tier cell table (>= 10 restaurants, sorted by mean_orders descending)
    t1_df["cell"] = t1_df["cuisine"] + " | " + t1_df["price_tier"]
    cell_all = pd.DataFrame({
        "restaurants": t1_df.groupby("cell")["restaurant_id"].count(),
        "mean_orders": t1_df.groupby("cell")["monthly_orders"].mean(),
    })
    cell_table = cell_all[cell_all["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)

    # Summary keys
    top_cuisine_by_total_orders = cuisine_table.index[0]
    top_cuisine_total_orders = int(cuisine_table.loc[top_cuisine_by_total_orders, "total_orders"])

    cuisine_by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)
    top_cuisine_by_mean_orders = cuisine_by_mean.index[0]
    top_cuisine_mean_orders = float(cuisine_by_mean.loc[top_cuisine_by_mean_orders, "mean_orders"])

    top_price_tier_by_mean_orders = tier_table.index[0]
    mean_orders_Budget = float(tier_table.loc["Budget", "mean_orders"])
    mean_orders_Mid = float(tier_table.loc["Mid", "mean_orders"])
    mean_orders_Premium = float(tier_table.loc["Premium", "mean_orders"])
    mean_orders_Luxe = float(tier_table.loc["Luxe", "mean_orders"])

    cells_with_10_or_more = int(len(cell_table))
    best_cell = cell_table.index[0]
    best_cell_mean_orders = float(cell_table.loc[best_cell, "mean_orders"])

    # Test 1: Premium (a) vs Mid (b), H1: mean(Premium) < mean(Mid)
    prem_orders = t1_df[t1_df["price_tier"] == "Premium"]["monthly_orders"]
    mid_orders = t1_df[t1_df["price_tier"] == "Mid"]["monthly_orders"]
    t1_ma, t1_mb, t1_t, t1_df_val, t1_p = welch_test(prem_orders, mid_orders)
    t1_reject = t1_p < 0.05

    # Test 2: Pizza (a) vs Mughlai (b), H1: mean(Pizza) < mean(Mughlai)
    pizza_orders = t1_df[t1_df["cuisine"] == "Pizza"]["monthly_orders"]
    mughlai_orders = t1_df[t1_df["cuisine"] == "Mughlai"]["monthly_orders"]
    t2_ma, t2_mb, t2_t, t2_df_val, t2_p = welch_test(pizza_orders, mughlai_orders)
    t2_reject = t2_p < 0.05

    results = [
        ("top_cuisine_by_total_orders", top_cuisine_by_total_orders),
        ("top_cuisine_total_orders", top_cuisine_total_orders),
        ("top_cuisine_by_mean_orders", top_cuisine_by_mean_orders),
        ("top_cuisine_mean_orders", top_cuisine_mean_orders),
        ("top_price_tier_by_mean_orders", top_price_tier_by_mean_orders),
        ("mean_orders_Budget", mean_orders_Budget),
        ("mean_orders_Mid", mean_orders_Mid),
        ("mean_orders_Premium", mean_orders_Premium),
        ("mean_orders_Luxe", mean_orders_Luxe),
        ("cells_with_10_or_more", cells_with_10_or_more),
        ("best_cell", best_cell),
        ("best_cell_mean_orders", best_cell_mean_orders),
        ("test1_mean_a", t1_ma),
        ("test1_mean_b", t1_mb),
        ("test1_t", t1_t),
        ("test1_df", t1_df_val),
        ("test1_p_one_tail", t1_p),
        ("test1_reject_h0", t1_reject),
        ("test2_mean_a", t2_ma),
        ("test2_mean_b", t2_mb),
        ("test2_t", t2_t),
        ("test2_df", t2_df_val),
        ("test2_p_one_tail", t2_p),
        ("test2_reject_h0", t2_reject),
    ]
    return cuisine_table, tier_table, cell_table, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    cuisine_tbl, tier_tbl, cell_tbl, res = run_part_b()

    cuisine_tbl.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier_tbl.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell_tbl.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for k, v in res:
            f.write(f"{k} = {fmt(v)}\n")
