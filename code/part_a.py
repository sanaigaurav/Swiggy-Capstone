import sys
sys.path.insert(0, ".")

import os
from Swiggy_Capstone.helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1_CITIES = {
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad"
}

CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(val):
    if val is None or (isinstance(val, float) and val != val):
        return val
    s = str(val).strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(val):
    if val is None or (isinstance(val, float) and val != val):
        return val
    s = str(val).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_is_chain(val):
    if val is None or (isinstance(val, float) and val != val):
        return 0
    s = str(val).strip().lower()
    return 1 if s in ("yes", "y") else 0


def run_part_a(raw_path="data/restaurants_raw.csv"):
    raw_df = load_csv(raw_path)
    raw_rows = int(len(raw_df))

    dedup_df = drop_exact_duplicates(raw_df).copy()
    rows_after_dedupe = int(len(dedup_df))
    duplicate_rows = int(raw_rows - rows_after_dedupe)

    # Step 2: Count defects after dedupe, before any replacement
    blank_rating = int(dedup_df["rating"].isna().sum())
    impossible_rating = int((dedup_df["rating"].notna() & (dedup_df["rating"] > 5)).sum())
    impossible_price = int((dedup_df["price_for_two"] > 3000).sum())
    negative_orders = int((dedup_df["monthly_orders"] < 0).sum())
    distinct_city_spellings_before = int(count_distinct(dedup_df["city"]))
    distinct_cuisine_spellings_before = int(count_distinct(dedup_df["cuisine"]))

    # Step 3: Standardise text
    dedup_df["city"] = dedup_df["city"].map(clean_city)
    dedup_df["cuisine"] = dedup_df["cuisine"].map(clean_cuisine)
    dedup_df["is_chain"] = dedup_df["is_chain"].map(clean_is_chain)

    distinct_city_after = int(count_distinct(dedup_df["city"]))
    distinct_cuisine_after = int(count_distinct(dedup_df["cuisine"]))

    # Step 4: Medians of valid values on de-duplicated table (all cities) before replacement
    valid_rating_mask = dedup_df["rating"].notna() & (dedup_df["rating"] <= 5)
    valid_price_mask = dedup_df["price_for_two"] <= 3000
    valid_orders_mask = dedup_df["monthly_orders"] >= 0

    median_valid_rating = float(dedup_df.loc[valid_rating_mask, "rating"].median())
    median_valid_price = float(dedup_df.loc[valid_price_mask, "price_for_two"].median())
    median_valid_orders = float(dedup_df.loc[valid_orders_mask, "monthly_orders"].median())

    dedup_df.loc[dedup_df["rating"].notna() & (dedup_df["rating"] > 5), "rating"] = median_valid_rating
    dedup_df.loc[dedup_df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    dedup_df.loc[dedup_df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # Step 5: Fill blank ratings with mean of non-blank ratings after step 4
    mean_rating_observed = float(dedup_df["rating"].dropna().mean())
    dedup_df["rating"] = dedup_df["rating"].fillna(mean_rating_observed)

    # Step 6: Scope to Tier-1 cities
    is_tier1 = dedup_df["city"].isin(TIER1_CITIES)
    tier1_rows = int(is_tier1.sum())
    tier2_rows_excluded = int((~is_tier1).sum())
    t1_df = dedup_df[is_tier1].copy()

    # Step 7: Price tier
    def assign_tier(p):
        if p < 300:
            return "Budget"
        elif p < 600:
            return "Mid"
        elif p < 1000:
            return "Premium"
        return "Luxe"

    t1_df["price_tier"] = t1_df["price_for_two"].map(assign_tier)

    chain_restaurants = int((t1_df["is_chain"] == 1).sum())
    tier_Budget = int((t1_df["price_tier"] == "Budget").sum())
    tier_Mid = int((t1_df["price_tier"] == "Mid").sum())
    tier_Premium = int((t1_df["price_tier"] == "Premium").sum())
    tier_Luxe = int((t1_df["price_tier"] == "Luxe").sum())

    total_monthly_orders = int(t1_df["monthly_orders"].sum())
    mean_monthly_orders = float(t1_df["monthly_orders"].mean())
    mean_rating_clean = float(t1_df["rating"].mean())

    results = [
        ("raw_rows", raw_rows),
        ("duplicate_rows", duplicate_rows),
        ("rows_after_dedupe", rows_after_dedupe),
        ("blank_rating", blank_rating),
        ("impossible_rating", impossible_rating),
        ("impossible_price", impossible_price),
        ("negative_orders", negative_orders),
        ("distinct_city_spellings_before", distinct_city_spellings_before),
        ("distinct_cuisine_spellings_before", distinct_cuisine_spellings_before),
        ("distinct_city_after", distinct_city_after),
        ("distinct_cuisine_after", distinct_cuisine_after),
        ("median_valid_rating", median_valid_rating),
        ("median_valid_price", median_valid_price),
        ("median_valid_orders", median_valid_orders),
        ("mean_rating_observed", mean_rating_observed),
        ("tier1_rows", tier1_rows),
        ("tier2_rows_excluded", tier2_rows_excluded),
        ("chain_restaurants", chain_restaurants),
        ("tier_Budget", tier_Budget),
        ("tier_Mid", tier_Mid),
        ("tier_Premium", tier_Premium),
        ("tier_Luxe", tier_Luxe),
        ("total_monthly_orders", total_monthly_orders),
        ("mean_monthly_orders", mean_monthly_orders),
        ("mean_rating_clean", mean_rating_clean),
    ]
    return t1_df, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, res = run_part_a()
    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as f:
        for k, v in res:
            f.write(f"{k} = {fmt(v)}\n")
