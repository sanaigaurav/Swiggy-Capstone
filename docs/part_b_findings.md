# Part B Findings — Order Volume Diagnosis and Hypothesis Tests

## (a) Top Cuisine by Total Orders vs. Mean Orders per Restaurant

Across Tier-1 cities, **North Indian** ranks first by total monthly orders with **97609** orders (`outputs/part_b_results.txt`), while **Biryani** ranks first by average monthly orders per restaurant with **590.3534** orders (`outputs/part_b_results.txt`). The two rankings differ because North Indian has a larger listing base (**192** restaurants vs. **116** for Biryani in `outputs/part_b_cuisine_table.csv`), allowing cumulative volume to overtake Biryani even though each Biryani restaurant averages more orders.

## (b) Leading Price Tier and Best Cuisine-and-Price Cell

Among the four price tiers, **Mid** leads in average monthly orders per restaurant at **433.1409** (ahead of Budget at **361.4941**, Premium at **325.3695**, and Luxe at **172.4222**; `outputs/part_b_results.txt`). Across the **26** cuisine-and-price cells with at least 10 restaurants, **Biryani | Mid** is the best-performing cell with a mean of **627.2469** monthly orders (`outputs/part_b_results.txt`).

## (c) Test 1 — Premium vs. Mid Price Tier

For Test 1 (`alpha = 0.05`, one-tailed Welch test in `helpers.welch_test`), the hypotheses are **H0: mean(Premium) >= mean(Mid)** against **H1: mean(Premium) < mean(Mid)** (using INR price tiers). With `test1_mean_a = 325.3695`, `test1_mean_b = 433.1409`, `test1_t = -6.6342`, `test1_df = 414.6393`, and `test1_p_one_tail = 0.0000`, we reject H0 (`test1_reject_h0 = yes`), finding statistically significant evidence that Premium restaurants average fewer monthly orders than Mid-tier restaurants rather than driving the bulk of per-listing volume. A Type I error here would mean falsely concluding that Premium restaurants average fewer orders than Mid-tier restaurants when their true mean is equal or higher, risking an unwarranted pullback from Premium catalog listings.

## (d) Test 2 — Pizza vs. Mughlai

For Test 2 (`alpha = 0.05`, one-tailed Welch test), the hypotheses are **H0: mean(Pizza) >= mean(Mughlai)** against **H1: mean(Pizza) < mean(Mughlai)**, where `test2_mean_a = 332.1134`, `test2_mean_b = 332.2267`, `test2_t = -0.0053`, `test2_df = 159.8311`, and `test2_p_one_tail = 0.4979`. Because `test2_p_one_tail` is not below `0.05`, we do not reject H0 (`test2_reject_h0 = no`). Failing to reject H0 is not proof that Pizza does at least as well as Mughlai, nor that the two cuisines have identical true mean orders—it only indicates that this sample does not provide enough evidence for the one-sided shortfall tested (`mean_a < mean_b`). A Type II error here would mean failing to detect a true lower mean order volume for Pizza relative to Mughlai when such a shortfall actually exists, potentially misallocating catalog attention toward Pizza.

## (e) Lurking Variable on Price Tiers

A lurking variable such as city size or restaurant location density could explain why Mid-tier restaurants average more orders than Luxe or Budget listings without price tier itself causing the difference.