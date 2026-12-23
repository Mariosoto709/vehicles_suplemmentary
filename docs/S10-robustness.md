# S10. Additional robustness checks

These post hoc comparisons examine search-method selection, cost allowances and the economic reference used for pairing. Unless stated otherwise, values are median paired differences between C and B, or the indicated variant and B, in percentage points at the 5% allowance.

| Variant                                                      | Per run (135) | Per domain (27)     | Domains    |
|:-------------------------------------------------------------|:--------------|:--------------------|:-----------|
| Main result (C$-$B)                                          | 4.27          | 4.14 \[2.01; 8.05\] | 23 / 4 / 0 |
| Weighted-sum optimizer only (same budget ceiling as A)               | 4.17          | 4.14                | 23 / 4 / 0 |
| Epsilon-constraint optimizer only (128 runs with a solution) | 4.35          | -                   | 24 / 3 / 0 |
| Allowance 1%                                                 | 1.98          | 2.15                | 21 / 6 / 0 |
| Allowance 10%                                                | 4.27          | 4.14                | 24 / 3 / 0 |
| Common reference: cheapest A of the five seeds               | -             | 3.96                | 22 / 4 / 1 |
| Common reference: A with median H                            | -             | 5.22                | 23 / 4 / 0 |

Table S25. Robustness of the benefit of integrated planning over rerouting. Domain counts are better / equal / worse.

#### Common reference.

In the main analysis each seed is compared with its own A. In the two common-reference variants, one A per domain (the cheapest of the five seeds, or the one with median H) defines the cost limit and the starting value of H for all five seeds, and B is the rerouting of that common plan. With the cheapest A, seven runs and one domain (N50, B04, driving) are negative: in that domain some seeds did not find C solutions as cheap as the common A. With the A of median H, two runs are negative and no domain is. The reported domain medians remain about 4-5 percentage points, while the signs of individual differences depend on the pairing reference.

#### Weighted-sum share.

With the same budget ceiling as A, the weighted-sum optimizer keeps 98.4% of the sum of C$-$B over all runs. In practice it evaluated more new plans than A (median 670 against 193), because A stops after 20 non-improving iterations in 116 of 135 runs.

<figure id="supp:fig:exact">
<img src="../figures/search-exact.png" />
<figcaption>Figure S2. Weighted-sum and epsilon-constraint archives for Sant Antoni, N8, driving, seed 101, compared with the exact front within the path catalog. Squares mark exact solutions, circles weighted-sum solutions and crosses epsilon-constraint solutions; markers are nested where methods coincide.</figcaption>
</figure>
