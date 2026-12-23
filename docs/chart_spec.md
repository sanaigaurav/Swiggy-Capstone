# Chart Specification — Catalog Investment Decision

## Chart 1 — Investment Score by Cuisine (Base Ranking)
- **Question answered:** Which cuisines rank highest under the base catalog investment formula?
- **Chart type & rule:** Horizontal bar chart (comparison rule: ranks 12 discrete categories cleanly without label overlap).
- **Axes & units:** X-axis: composite z-score (`score`, dimensionless); Y-axis: cuisine (`12` Tier-1 cuisines, sorted descending).
- **Baseline:** Zero baseline is included so positive vs. negative scores and relative magnitudes are not distorted (avoiding a lie factor above 1).
- **Colour:** Colour-blind-safe Okabe-Ito-style palette (no rainbow): highlight the top-3 picks (`Biryani`, `South Indian`, `Mughlai`) in one accent hue and remaining cuisines in muted slate; saturation is not used to encode a second variable.
- **Table of values (`outputs/part_c_scores.csv`):**
  | cuisine | z_mean_orders | z_mean_rating | z_restaurants | score |
  | :--- | ---: | ---: | ---: | ---: |
  | Biryani | 1.7766 | -0.0978 | 0.2697 | 0.8050 |
  | South Indian | 0.7182 | 0.3220 | 0.4136 | 0.3730 |
  | Mughlai | -0.0717 | 0.4192 | -0.7133 | 0.2326 |
  | Desserts | -0.8798 | 2.0143 | -0.2098 | 0.2063 |
  | Bakery | -0.7167 | 1.1836 | -0.8332 | 0.1634 |
  | North Indian | 1.1897 | -0.2835 | 2.0920 | 0.0914 |
  | Pizza | -0.0725 | -0.5402 | -0.1858 | -0.1612 |
  | Healthy Bowls | -1.3747 | 0.6958 | -1.1689 | -0.2448 |
  | Fast Food | 0.8845 | -1.5470 | 1.2048 | -0.2628 |
  | Street Food | -0.4281 | -0.7859 | -0.7852 | -0.2928 |
  | Chinese | 0.2725 | -1.1554 | 0.8692 | -0.3842 |
  | Continental | -1.2979 | -0.2251 | -0.9531 | -0.5259 |

## Chart 2 — Demand vs. Crowding Across Cuisines
- **Question answered:** Do high-volume cuisines simply have more restaurants, or do some deliver high orders per listing with less crowding?
- **Chart type & rule:** Scatter plot (relationship rule: shows two continuous measures simultaneously with listing count as point size).
- **Axes & units:** X-axis: `restaurants` (count of Tier-1 listings); Y-axis: `mean_orders` (monthly orders per restaurant); baseline at `0` on both axes so crowding gaps are honest.
- **Colour:** Sequential blue saturation for `mean_rating` (colour-blind-safe, no rainbow), with direct text labels on `Biryani`, `South Indian`, `Mughlai`, and `North Indian`.
- **Table of values (`outputs/part_b_cuisine_table.csv`):**
  | cuisine | restaurants | total_orders | mean_orders | mean_rating |
  | :--- | ---: | ---: | ---: | ---: |
  | North Indian | 192 | 97609 | 508.3802 | 4.0635 |
  | Fast Food | 155 | 72194 | 465.7677 | 3.8124 |
  | Biryani | 116 | 68481 | 590.3534 | 4.1004 |
  | South Indian | 122 | 53990 | 442.5410 | 4.1838 |
  | Chinese | 141 | 53622 | 380.2979 | 3.8902 |
  | Pizza | 97 | 32215 | 332.1134 | 4.0125 |
  | Mughlai | 75 | 24917 | 332.2267 | 4.2032 |
  | Desserts | 96 | 21060 | 219.3750 | 4.5202 |
  | Street Food | 72 | 20337 | 282.4583 | 3.9636 |
  | Bakery | 70 | 16951 | 242.1571 | 4.3551 |
  | Continental | 65 | 10464 | 160.9846 | 4.0751 |
  | Healthy Bowls | 56 | 8415 | 150.2679 | 4.2581 |

## Chart 3 — Mean Monthly Orders by Price Tier
- **Question answered:** Which INR price tier achieves the highest average order volume per restaurant?
- **Chart type & rule:** Vertical column chart (comparison rule: compares four ordered price tiers cleanly).
- **Axes & units:** X-axis: `price_tier` (`Budget`, `Mid`, `Premium`, `Luxe`); Y-axis: `mean_orders` (monthly orders per restaurant); zero baseline required to avoid exaggerating the `Mid` vs. `Premium` gap (`433.1409` vs. `325.3695`).
- **Colour:** Single muted teal hue across tiers, with a darker shade on `Mid` to mark the leader (no rainbow).
- **Table of values (`outputs/part_b_results.txt`):**
  | price_tier | mean_orders |
  | :--- | ---: |
  | Budget | 361.4941 |
  | Mid | 433.1409 |
  | Premium | 325.3695 |
  | Luxe | 172.4222 |

## Dashboard Layout
On one dashboard, use a **tiled** layout with Chart 1 on the left, Chart 2 top-right, and Chart 3 bottom-right so panes do not overlap. **Chart 1** acts as the cross-filter for Charts 2 and 3 when a user clicks a cuisine, and the reader gets a single **price-tier filter** (`All`, `Budget`, `Mid`, `Premium`, `Luxe`) in the header.