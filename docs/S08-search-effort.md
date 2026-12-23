# S8. Search effort and computational interpretation

The experiment records search times, initialization accounting, archive sizes and peak memory. [FINAL_RESULTS_135.csv](../data/FINAL_RESULTS_135.csv) records per-domain-seed execution time excluding loading and peak process RSS. [RUN_BASES_AND_METRICS.csv](../data/RUN_BASES_AND_METRICS.csv) records individual search jobs and their budgets. These are descriptive computational-effort measures, not normalized wall-clock comparisons across heterogeneous hardware or equivalent total work across strategies.

| Size | Cases | Median execution time excl. load (s) | Median peak RSS (MiB) |
|:-----|:------|:-------------------------------------|:----------------------|
| N8   | 45    | 11.52                                | 650.3                 |
| N20  | 45    | 46.77                                | 910.3                 |
| N50  | 45    | 354.21                               | 2968.9                |

Table S14. Descriptive effort of original executions.

The summed execution time of the 135 runs is 37,794.10 seconds (about 10.5 hours of computation, not calendar time); runs were executed sequentially. Runs used a Windows-based HP laptop with an AMD Ryzen 5 3450U processor (four cores, eight logical processors). A subsequent hardware inventory recorded 20 GiB of installed RAM; the preserved environment validation reports Python 3.12.2. The exact RAM configuration and Windows build during execution were not recorded. The recorded times describe these executions rather than a hardware-normalized benchmark.
