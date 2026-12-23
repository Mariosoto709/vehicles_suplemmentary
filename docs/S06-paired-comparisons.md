# S6. Paired comparisons and cost sensitivity

[PAIRED_COMPARISONS.csv](../data/PAIRED_COMPARISONS.csv) contains 270 records, one for B and one for C in each of the 135 runs. Each row reports the A reference, the minimum-H solution of the strategy and its cost premium. These endpoint comparisons differ from selecting the lowest H within a 5% cost allowance. In this benchmark the size medians of the two selections coincide (Tables S9 and S10), but the selections themselves do not always coincide. The minimum-H solution costs at most 5% more than A in 216 of the 270 records, and its median cost premium is 1.62%, 0.19% and 0.14% for B and 4.14%, 2.28% and 1.54% for C in N8, N20 and N50. For cycling, however, the minimum-H solution of C costs more than 5% above A in 44 of 45 runs and more than 10% in 27, so the 5% allowance truncates the cycling trade-off.

| Size | B rows | C rows | Median endpoint H reduction B | Median endpoint H reduction C |
|:-----|:-------|:-------|:------------------------------|:------------------------------|
| N8   | 45     | 45     | 11.32%                        | 12.85%                        |
| N20  | 45     | 45     | 6.45%                         | 8.04%                         |
| N50  | 45     | 45     | 5.31%                         | 9.93%                         |

Table S9. Minimum-H endpoints, not budget-conditioned selections.

With a 5% cost allowance, the median H reductions are 5.95% for B and 9.75% for C over the 135 runs, and the median within-pair difference is 4.27 percentage points; the latter is computed from paired differences, not by subtracting the marginal medians. The underlying selections are in [ALLOWANCE_RESULTS.csv](../data/ALLOWANCE_RESULTS.csv).

| Size | B median at 5% | C median at 5% |
|:-----|:---------------|:---------------|
| N8   | 11.32%         | 12.85%         |
| N20  | 6.45%          | 8.04%          |
| N50  | 5.31%          | 9.93%          |

Table S10. Size-level median H reductions at a 5% allowance.

The size-level values match [BY_SIZE.csv](../data/BY_SIZE.csv) and are computed from the budget selections, not from the endpoint file. They describe the benchmark sizes and do not establish that the number of customers causes a particular H reduction. The detailed 0/1/5/10% per-domain seed summaries remain in [SEED_ROBUSTNESS.csv](../data/SEED_ROBUSTNESS.csv).

## Domain-level paired summaries at a 5% allowance

This analysis uses the budget selections, not the minimum-H endpoints. Let $$R_{kds}=100(H_{Ads}-H_{kds}^{(5\%)})/H_{Ads},\quad\Delta_{ds}=R_{Cds}-R_{Bds},\quad D_d=\operatorname{median}_s\Delta_{ds}.$$ The domain-level contrast is the median of the 27 values $D_d$. It differs from the median over the 135 runs and from the difference of marginal medians. B and C domain summaries are their separate within-domain seed medians.

One two-sided Wilcoxon signed-rank comparison excludes exact zeros and assigns average ranks to tied absolute values. Its conditional probability uses all sign assignments of those ranks through integer convolution. The paired rank-biserial effect is $(W_+-W_-)/(W_++W_-)$. Twenty thousand paired domain bootstrap resamples, analysis seed 20261209, yield percentile 95% intervals. Each resampled domain retains its five-seed aggregate; individual searches are not independent physical replicates.

| Quantity                        | Median | 95% lower | 95% upper |
|:--------------------------------|:-------|:----------|:----------|
| B reduction                     | 6.16   | 1.04      | 9.75      |
| C reduction                     | 9.93   | 7.58      | 17.71     |
| Paired additional C-B reduction | 4.14   | 2.01      | 8.05      |

Table S11. Domain-level summaries at the 5% allowance, in percentage points. These are medians of 27 domain aggregates, not the original 135-pair summaries.

There are 23 positive and four zero domain differences, none negative. With 23 nonzero pairs, $W=0$, conditional two-sided $p=2.384185791015625\times10^{-7}$, and rank-biserial effect 1.00. The effect summarizes signed-rank consistency, not percentage H reduction. The test assumes independent signs under a symmetric zero-centered null. Domains share neighborhoods, network data and rates and were not randomly sampled. Accordingly, p-values and bootstrap intervals describe this fixed benchmark and have limited population-wide interpretation. They do not propagate coefficient, temporal or new-demand uncertainty. The 4.27-point contrast over the 135 runs is reported alongside, not replaced.

## Stored historical components and operational descriptors

All 270 B/C alternatives selected at 5% retain corridor and intersection H. Their sums reproduce archived H to floating-point precision, without spatial reevaluation or recertification. Shares are computed per selected solution before taking medians. Component medians need not sum to median total H. The components are read from the selected physical records. Paired component changes must be calculated within runs rather than inferred from marginal medians. [Section S11](S11-cycling-intersection-decomposition.md) provides the exact paired cycling decomposition and separates signal-flagged and other physical-intersection contributions (Table S26).

| Mode    | Strategy | Cases | Corridor H | Intersection H | Intersection share |
|:--------|:---------|:------|:-----------|:---------------|:-------------------|
| cycling | B        | 45    | 4.06       | 12.60          | 76.84%             |
| cycling | C        | 45    | 3.84       | 10.73          | 74.61%             |
| driving | B        | 45    | 40.18      | 111.62         | 73.22%             |
| driving | C        | 45    | 39.00      | 112.46         | 74.43%             |
| walking | B        | 45    | 9.49       | 22.50          | 72.25%             |
| walking | C        | 45    | 9.56       | 21.74          | 70.71%             |

Table S12. Stored H contributions at 5%, in annual historical-involvement equivalents. The share is the median within-solution intersection fraction, not a ratio of component medians.

| Mode    | Strategy | Cases | Tours | km    | Minutes |
|:--------|:---------|:------|:------|:------|:--------|
| cycling | B        | 45    | 3     | 7.25  | 188.29  |
| cycling | C        | 45    | 3     | 7.49  | 192.84  |
| driving | B        | 45    | 1     | 9.45  | 144.89  |
| driving | C        | 45    | 1     | 9.69  | 145.20  |
| walking | B        | 45    | 8     | 13.99 | 308.27  |
| walking | C        | 45    | 8     | 14.50 | 314.38  |

Table S13. Median operational descriptors at 5%, pooling the three studied sizes within each mode. These are not matched real-world modal performance estimates.

## Customer grouping, visit order and physical ties

Using the official physical solutions selected at the 5% allowance, C changes customer grouping relative to B in 79 runs, changes only visit order in 43, and retains both in 13. Tour numbering is ignored, while visit direction is retained. The official selector minimizes H, then C, then solution ID among alternatives within the cost cap. These counts describe the selected physical witnesses; equal objective vectors can correspond to different customer orders. In N8/B08/walking with seed 404, selecting the first objective-tied record instead of the smallest ID changes the classification from order-only to unchanged, reproducing 79/42/14 without changing C or H. A structural change does not necessarily produce an additional H reduction. The original IDs remain in [ALLOWANCE_RESULTS.csv](../data/ALLOWANCE_RESULTS.csv).
