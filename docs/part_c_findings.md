# Part C Findings — Cuisine Investment Recommendation

## (a) Recommended Cuisines for Catalog Investment

Using the base investment score (`0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants`) computed on the 12 Tier-1 cuisines from `outputs/part_b_cuisine_table.csv` and `outputs/part_c_scores.csv`, the top three cuisines recommended for more catalog investment are:

| Rank | Cuisine | Mean Orders | Mean Rating | Restaurants | Base Score |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Biryani leads by a wide margin because it achieves the highest average orders per restaurant while maintaining a solid rating and moderate listing count; South Indian pairs above-average demand with strong ratings; and Mughlai earns its third-place spot through a high customer rating and relatively low crowding (75 restaurants).

## (b) Stability Under Alternative Weight Sets

When the weights are shifted across the three alternative scenarios in `outputs/part_c_results.txt`, the top three cuisines are:

- **Demand-weighted (`0.70, 0.20, −0.10`):** Biryani; North Indian; South Indian
- **Quality-weighted (`0.30, 0.50, −0.20`):** Desserts; Bakery; Biryani
- **Headroom-weighted (`0.40, 0.20, −0.40`):** Biryani; Mughlai; Bakery

- **Stable in all four weight sets (`count_stable_in_all_four = 1`):** Biryani
- **Unstable picks:** South Indian (drops out under the quality and headroom sets) and Mughlai (drops out under the demand and quality sets).

Because only **Biryani** stays in the top three under every weighting scheme, it is the only unconditional priority for immediate catalog expansion. **South Indian** and **Mughlai** should be treated as **conditional recommendations**: pilot a smaller batch of new listings in each—choosing South Indian if the team prioritizes order volume and Mughlai if it prioritizes low-crowding headroom—and monitor performance before committing to a full rollout.

## (c) Gap Between Rank 3 and Rank 4

The score gap between the third-ranked cuisine (**Mughlai**, `0.2326`) and the fourth-ranked cuisine (**Desserts**, `0.2063`) is `0.2326 − 0.2063 = 0.0263`. This narrow gap implies that the third slot is a close call and sensitive to small shifts in objective weights—for example, putting more weight on customer rating immediately lifts Desserts ahead of Mughlai.

## (d) Caveat and Data Limitation

- **Correlation is not causation:** Strong average orders and ratings in Biryani, South Indian, or Mughlai reflect the performance of existing listings, not a guarantee that newly onboarded restaurants in those cuisines will achieve the same volume; unobserved factors such as location, delivery speed, or promotions may explain part of the observed averages.
- **Single monthly snapshot:** The dataset captures only one month of Tier-1 listings, so seasonality, growth trends, and restaurant churn are unobserved and could change both demand levels and rankings over time.