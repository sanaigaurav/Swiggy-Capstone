Grounding Pack — Swiggy Catalog Decision Pack

## Grounding Data
1. Cleaned Tier-1 listing count (`tier1_rows`): `1257` restaurants across 8 Tier-1 cities after dropping `45` exact duplicates from `1665` raw rows and excluding `363` Tier-2 rows (`outputs/part_a_results.txt`).
2. Total monthly orders (`total_monthly_orders`): `480255` across Tier-1 listings; mean monthly orders per restaurant (`mean_monthly_orders`): `382.0644`; clean mean rating (`mean_rating_clean`): `4.0872` (`outputs/part_a_results.txt`).
3. Top cuisine by total orders (`top_cuisine_by_total_orders`): `North Indian` with `97609` orders (`192` restaurants, `mean_orders = 508.3802`, `mean_rating = 4.0635`) (`outputs/part_b_results.txt`, `outputs/part_b_cuisine_table.csv`).
4. Top cuisine by mean orders (`top_cuisine_by_mean_orders`): `Biryani` with `590.3534` orders per restaurant (`116` restaurants, `total_orders = 68481`, `mean_rating = 4.1004`) (`outputs/part_b_results.txt`, `outputs/part_b_cuisine_table.csv`).
5. Leading price tier (`top_price_tier_by_mean_orders`): `Mid` (`433.1409`), ahead of `Budget` (`361.4941`), `Premium` (`325.3695`), and `Luxe` (`172.4222`), with INR price tiers (`outputs/part_b_results.txt`).
6. Best cuisine-and-price cell (`best_cell`): `Biryani | Mid` at `627.2469` mean monthly orders (among `26` cells with at least 10 restaurants) (`outputs/part_b_results.txt`).
7. Hypothesis Test 1 (Premium vs. Mid, one-tailed Welch H1: mean(Premium) < mean(Mid), alpha = 0.05): `test1_mean_a = 325.3695`, `test1_mean_b = 433.1409`, `test1_t = -6.6342`, `test1_p_one_tail = 0.0000`, `test1_reject_h0 = yes` (`outputs/part_b_results.txt`).
8. Hypothesis Test 2 (Pizza vs. Mughlai, one-tailed Welch H1: mean(Pizza) < mean(Mughlai), alpha = 0.05): `test2_mean_a = 332.1134`, `test2_mean_b = 332.2267`, `test2_t = -0.0053`, `test2_p_one_tail = 0.4979`, `test2_reject_h0 = no` (`outputs/part_b_results.txt`).
9. Base top-3 investment picks (`outputs/part_c_results.txt`, `outputs/part_c_scores.csv`): `Biryani` (`0.8050`), `South Indian` (`0.3730`, `442.5410` mean orders, `4.1838` rating, `122` restaurants), and `Mughlai` (`0.2326`, `332.2267` mean orders, `4.2032` rating, `75` restaurants); rank 4 is `Desserts` (`0.2063`).
10. Weight-sensitivity stability (`outputs/part_c_results.txt`): `top3_demand = Biryani; North Indian; South Indian`, `top3_quality = Desserts; Bakery; Biryani`, `top3_headroom = Biryani; Mughlai; Bakery`; only `Biryani` is stable across all four sets (`count_stable_in_all_four = 1`).

## Decision Guidelines
- Read rankings together with crowding and weight sensitivity: a cuisine is only unconditional for full rollout if it stays in the top three across all four weight sets.
- Treat non-significant hypothesis tests (`p_one_tail >= 0.05`) as insufficient evidence for a shortfall, never as proof of equality or superiority.
- Never recommend full catalog expansion on one metric alone (such as raw total orders or rating alone).
- State "cause unknown" wherever the pack shows correlation rather than causation, and note that the data is a single monthly snapshot.

## Guardrails
- **No invented numbers:** Never quote a metric, rank, p-value, or score outside the grounding pack; if asked for an ungrounded figure, state that it is not in the pack.
- **No external links or unverified claims:** Do not cite outside URLs, live Swiggy metrics, or unverified policies.
- **PII protection:** Never accept, repeat, store, or process personally identifiable information (names, emails, phone numbers, addresses, account IDs, or payment details) in prompts or outputs; if PII appears, refuse to process it and instruct redaction before continuing.