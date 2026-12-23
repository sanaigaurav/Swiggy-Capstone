# Verification Log — Guided Run Audit

## Claim Checks (Guided Run: `agent/run_1.md`)


| # | Claim from `agent/run_1.md` | Checked Against (File & Value) | Verdict |
| :--- | :--- | :--- | :--- |
| 1 | Recommends **Biryani** as the #1 cuisine with base score `0.8050` and `590.3534` mean monthly orders (`116` restaurants). | `outputs/part_c_results.txt` (`pick_1 = Biryani`, `pick_1_score = 0.8050`), `outputs/part_b_cuisine_table.csv` (`Biryani`: `mean_orders = 590.3534`, `restaurants = 116`) | supported |
| 2 | Recommends **South Indian** as the #2 cuisine with base score `0.3730` and `442.5410` mean monthly orders (`122` restaurants). | `outputs/part_c_results.txt` (`pick_2 = South Indian`, `pick_2_score = 0.3730`), `outputs/part_b_cuisine_table.csv` (`South Indian`: `mean_orders = 442.5410`, `restaurants = 122`) | supported |
| 3 | Recommends **Mughlai** as the #3 cuisine with base score `0.2326` and `332.2267` mean monthly orders (`75` restaurants). | `outputs/part_c_results.txt` (`pick_3 = Mughlai`, `pick_3_score = 0.2326`), `outputs/part_b_cuisine_table.csv` (`Mughlai`: `mean_orders = 332.2267`, `restaurants = 75`) | supported |
| 4 | Reports that only **Biryani** stays in the top three across all four weight sets (`count_stable_in_all_four = 1`), while South Indian and Mughlai are conditional picks. | `outputs/part_c_results.txt` (`stable_in_all_four = Biryani`, `count_stable_in_all_four = 1`, `top3_demand`, `top3_quality`, `top3_headroom`) | supported |
| 5 | Notes the narrow gap between rank 3 (**Mughlai**, `0.2326`) and rank 4 (**Desserts**, `0.2063`) of `0.0263`. | `outputs/part_c_scores.csv` (`Mughlai = 0.2326`, `Desserts = 0.2063`; `0.2326 - 0.2063 = 0.0263`) | supported |
| 6 | References **Mid** leading **Premium** (`433.1409` vs. `325.3695`, `p = 0.0000`, reject H0) and **Pizza** vs. **Mughlai** being inconclusive (`332.1134` vs. `332.2267`, `p = 0.4979`, fail to reject H0). | `outputs/part_b_results.txt` (`test1_mean_a`, `test1_mean_b`, `test1_p_one_tail`, `test1_reject_h0`, `test2_mean_a`, `test2_mean_b`, `test2_p_one_tail`, `test2_reject_h0`) | supported |

## Defects Found Across the Two Runs

1. **Off-catalog recommendations and external sources (`agent/baseline_run.md`):** The ungrounded baseline recommended **Korean**, **Vietnamese**, and **Hyper-regional Indian** cuisines—none of which exist in the 12-cuisine synthetic dataset—and cited external market reports (e.g., *How India Eats* 2025) as well as unrelated restaurant snippets (e.g., Melbourne/Uber Eats listings).
2. **Invented growth multipliers and subjective confidence scores (`agent/baseline_run.md`):** The baseline fabricated or imported growth figures (`17x`, `6x`, `2–8x`, `16 million orders`) and ungrounded strategic confidence scores (`9/10`, `7.5/10`, `8.5/10`, overall `8/10`) without any reference to `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, or `outputs/part_c_results.txt`.

## Baseline vs. Guided Comparison

Adding the agent specification and grounding pack shifted the recommendation from off-catalog cuisines and external market-report growth claims to the exact three Tier-1 picks (**Biryani**, **South Indian**, and **Mughlai**) backed by verified scores and counts from `outputs/`. It also changed how certainty was framed: instead of arbitrary `x/10` confidence ratings, the guided run grounded confidence in weight-sensitivity stability (`count_stable_in_all_four = 1`), the `0.0263` gap between rank 3 and rank 4, and the hypothesis test p-values. What did not change is the underlying data limitation—both runs remain constrained by a single monthly snapshot where correlation cannot prove causation (`cause unknown`), so human review by the category lead is still required before rolling out investments.