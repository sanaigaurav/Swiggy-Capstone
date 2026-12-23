import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd
from Swiggy_Capstone.helpers import fmt
from part_b import run_part_b


def z_score(series):
    return (series - series.mean()) / series.std()


def top3_str(df):
    return "; ".join(df.index[:3].tolist())


def run_part_c():
    cuisine_table, _, _, _ = run_part_b()

    # Compute z-scores on full-precision columns (pandas std() default ddof=1)
    scores_df = pd.DataFrame({
        "z_mean_orders": z_score(cuisine_table["mean_orders"]),
        "z_mean_rating": z_score(cuisine_table["mean_rating"]),
        "z_restaurants": z_score(cuisine_table["restaurants"]),
    }, index=cuisine_table.index)

    # Base score: 0.50 * z_mean_orders + 0.30 * z_mean_rating - 0.20 * z_restaurants
    scores_df["score"] = (
        0.50 * scores_df["z_mean_orders"]
        + 0.30 * scores_df["z_mean_rating"]
        - 0.20 * scores_df["z_restaurants"]
    )
    scores_df = scores_df.sort_values(by="score", ascending=False)

    base_top3 = scores_df.index[:3].tolist()
    pick_1, pick_2, pick_3 = base_top3[0], base_top3[1], base_top3[2]
    pick_1_score = float(scores_df.loc[pick_1, "score"])
    pick_2_score = float(scores_df.loc[pick_2, "score"])
    pick_3_score = float(scores_df.loc[pick_3, "score"])

    # Alternative weight sets: (w_mean_orders, w_mean_rating, w_restaurants)
    alt_weights = {
        "demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40),
    }

    alt_top3_lists = {}
    alt_top3_strs = {}
    for name, (wo, wr, wc) in alt_weights.items():
        alt_score = (
            wo * scores_df["z_mean_orders"]
            + wr * scores_df["z_mean_rating"]
            + wc * scores_df["z_restaurants"]
        )
        alt_sorted = alt_score.sort_values(ascending=False)
        alt_top3_lists[name] = set(alt_sorted.index[:3].tolist())
        alt_top3_strs[name] = "; ".join(alt_sorted.index[:3].tolist())

    # Stable in all four sets (base rank order)
    stable = [
        c for c in base_top3
        if all(c in alt_top3_lists[name] for name in alt_weights)
    ]
    stable_in_all_four = "; ".join(stable) if stable else "none"
    count_stable_in_all_four = int(len(stable))

    results = [
        ("pick_1", pick_1),
        ("pick_2", pick_2),
        ("pick_3", pick_3),
        ("pick_1_score", pick_1_score),
        ("pick_2_score", pick_2_score),
        ("pick_3_score", pick_3_score),
        ("top3_demand", alt_top3_strs["demand"]),
        ("top3_quality", alt_top3_strs["quality"]),
        ("top3_headroom", alt_top3_strs["headroom"]),
        ("stable_in_all_four", stable_in_all_four),
        ("count_stable_in_all_four", count_stable_in_all_four),
    ]
    return scores_df, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    scores_tbl, res = run_part_c()

    scores_tbl.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for k, v in res:
            f.write(f"{k} = {fmt(v)}\n")
