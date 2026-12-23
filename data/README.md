# Data files

All files are plain CSV (comma-separated, UTF-8, header in the first row) or JSON. Values keep their original floating-point precision; the documents in [`../docs/`](../docs/) round them for presentation.

## Common conventions

| Term | Meaning |
|---|---|
| `case` | Domain identifier `N{size}-{area}-{mode}`, e.g. `N20-B10-cycling`. Sizes: N8, N20, N50 customers. Areas: B04 (Sant Pere, Santa Caterina i la Ribera), B08 (l'Antiga Esquerra de l'Eixample), B10 (Sant Antoni). Modes: `driving` (van), `cycling` (cargo bicycle), `walking`. |
| `seed` | Optimization seed: 101, 202, 303, 404 or 505. Each `case` × `seed` is one paired run (135 in total). |
| `strategy` | A (cost only), B (plan of A, paths changed) or C (integrated planning). |
| `C`, `C_A` | Operating cost in euros; `_A` refers to the cost-only plan of strategy A in the same run. |
| `H`, `H_A` | Historical crash-involvement index (annual historical equivalents). Not comparable across modes. |
| `premium_budget` | Cost allowance as a fraction of `C_A`: 0, 0.01, 0.05 or 0.10. |
| `relative_H_reduction` | (H_A − H) / H_A, as a fraction. Columns ending in `_pp` are percentage points. |
| `id`, `physical`, `best_id` | Hash identifiers of a solution (`id`) and of its physical routes (`physical`); they link rows across files. |

## Files

### Inputs and crash model

| File | Rows | Content |
|---|---|---|
| `FINAL_INVENTORY.csv` | 27 | One row per domain: `size`, `area`, `mode`, number of `parcels`, and `reference` (type of epsilon reference front: exact for N8, preliminary for N20 and N50). |
| `SEEDS_AND_COSTS_27.csv` | 27 | Seeds and operating rules per domain. `instance_sha256`: hash of the instance file. `address_seed`, `demand_seed`: seeds used to draw delivery points and parcels. `optimization_seeds`: the five run seeds. `preliminary_seed`: seed of the run used to build the epsilon reference (empty for N8). `instance_master_seed`: master seed of the instance generator. Operating columns as in `OPERATIONAL_PARAMETERS.csv`. |
| `OPERATIONAL_PARAMETERS.csv` | 27 | Per domain: vehicle `capacity` (parcels), `preparation_min` per tour, `service_min` per stop, `maximum_duration_min` of a tour, `cost_per_km` (EUR) and `labor_per_hour` (EUR). |
| `MODEL_METADATA.csv` | 6 | One row per crash model (`unit`: corridor or intersection; `group`: `motorised` (motorized), cycling or pedestrian crashes): `years` of data, `n` units, `events` (crash count used), `dispersion_k` of the negative binomial, `converged`, `log_likelihood`. |
| `MODEL_PARAMETERS.csv` | 45 | Coefficients of each model: `variable`, estimate `beta`, standard error `se` and p-value `p`. Variable names match Supplementary Table S4. |
| `TEMPORAL_VALIDATION_6.csv` | 6 | Temporal validation of each model (fitted to 2024, evaluated on 2025; Table S5): mean absolute error (`_MAE`) and mean log-likelihood (`_mean_loglik`) for the SPF, the Empirical Bayes estimate (`EB`), raw counts (`raw`) and raw counts with a floor of 0.5 (`raw_floor05`). |
| `VALIDATION_METRICS_ORIGINAL.csv` | 54 | Validation metrics per `unit`, `group`, `test` (temporal or spatial) and `model`: number of `units`, observed `crashes`, `mean_loglik`, `mae` and `total_predicted`. |
| `VALIDATION_COMPARISONS_ORIGINAL.csv` | 42 | Pairwise comparisons of `model_a` against `model_b`: `difference` in mean log-likelihood, `ci95_half_width` of its 95% interval, `verdict` (better / not distinguishable) and the MAE of each model. |

### Search

| File | Rows | Content |
|---|---|---|
| `INITIAL_POOLS.csv` | 135 | Shared initialization of each run: `shared_pool_count` (plans in the pool), `charged_plans` (plan evaluations charged to every optimizer), and two consistency flags (`individual_initial_not_inferred`, `available_before_scalarizations`). |
| `RUN_BASES_AND_METRICS.csv` | 1,215 | One row per run and search (`job`: A-cost, C-weighted-0…4, C-epsilon-0…2). `method`, `alpha`, `epsilon`; starting plan (`initial_C`, `initial_H`, `initial_plan` as customer orders per tour, `initial_admissible` for epsilon searches); `retained_certified` and `admissible_retained` solutions in the archive; `ND_physical` nondominated solutions; normalized hypervolume `HV` with reference point (`reference_C`, `reference_H`); `initialization_charge` and `new_budget_units` (plans evaluated in the search); `search_seconds`. |
| `EPSILON_ORIGINAL.csv` | 405 | One row per run and epsilon bound (`q` = 0.25, 0.5, 0.75): reference values `H_min_ref` and `H_C_ref` (H of the cheapest reference solution), the bound `epsilon`, `reference_seed`, whether it was `attained`, `best_C` found, reference point (`reference_C`, `reference_H`), and for missed bounds the number of certified solutions elsewhere that satisfy it (`external_admissible_physical`) and their lowest cost (`external_best_C`). |
| `EPSILON_SEARCHES.csv` | 405 | Same 405 searches from the search side: `admissible_witnesses` (archived solutions within the bound), `exploratory_witnesses` (solutions seen during the search within the bound), best solution (`best_C`, `best_H`, `best_id`) and, for N8, the exact optimum under the bound (`exact_admissible_C`) and the gap to it (`exact_cost_gap`). |

### Results

| File | Rows | Content |
|---|---|---|
| `FINAL_RESULTS_135.csv` | 135 | One row per run: cost and H of A, number of nondominated solutions of B and C, weighted-sum and epsilon-feasible solutions, lowest-H solution of C (`C_at_min_H_EUR`, `min_H_…`), `execution_seconds_excluding_load` and peak memory (`peak_process_RSS_bytes`). |
| `ALLOWANCE_RESULTS.csv` | 1,080 | Selection of B and C in every run under each cost allowance: cost cap `C_cap` = (1 + allowance)·`C_A`, whether a solution within the cap exists (`available`), the selected solution (`C`, `H`, `distance_m`, `duration_min`, `tours`, `corridor_H`, `intersection_H`), its H reduction and cost premium (absolute and relative), and for C the extra reduction over B (`additional_integrated_H_benefit`). |
| `PAIRED_COMPARISONS.csv` | 270 | Lowest-H endpoint of B and C in each run, without a cost limit: `C_at_min_H`, `min_H`, H reduction and cost premium relative to A. |
| `PAIRED_5PCT_135.csv` | 135 | Paired B and C selections at a 5% allowance: reductions of H in percentage points, their difference `C_minus_B_pp`, and the selected solutions (`id_B`, `id_C`). |
| `DOMAIN_AGGREGATES_27.csv` | 27 | Main estimator per domain at 5%: median over the five seeds of the B and C reductions and of their paired difference. |
| `DOMAIN_STATISTICS.json` | – | Domain-level statistics: main estimator, cluster-bootstrap interval, exact Wilcoxon signed-rank test over the 27 domains, and the smallest and largest domain differences. |
| `SEED_ROBUSTNESS.csv` | 648 | Per domain, strategy, allowance and `metric`: distribution over the five seeds (`n`, `median`, `q1`, `q3`, `IQR`, `mean`, `minimum`, `maximum`). |
| `BY_SIZE.csv` | 72 | Same summary by instance size (N8, N20, N50) instead of by domain. |
| `H_COMPONENTS_5PCT_270.csv` | 270 | H of the B and C selections at 5% split into corridor and intersection parts, absolute and as fractions. |
| `H_COMPONENT_SUMMARY.csv` | 6 | Median corridor and intersection H and intersection share by mode and strategy. |
| `CYCLING_BC_5PCT.csv` | 45 | Original selected cycling B/C physical IDs at 5%, corridor and signal-flagged/other intersection H, signed B-minus-C differences, accepted visit counts and source-completion hashes (Section S11; Table S26). |
| `SELECTED_OPERATIONAL_SUMMARY.csv` | 6 | Median tours, distance and duration of the selected solutions by mode and strategy. |
| `FINAL_STATUS.json` | – | Completion summary of the experimental campaign: domains, paired comparisons, exact and preliminary references, certificates checked and completion time. |
| `CATALOGUE_PATH_COUNTS.csv` | 27 | Retained ordered stop-pair and path counts, per-pair maxima, counts above four, and frozen catalog/manifest paths and SHA-256 identities. Descriptive inventory of existing catalogs, not a new acquisition. |
| `CLAIM_TRACEABILITY.csv` | 15 | Key numbers of the article, with the file, field and operation that reproduce each one. |

## Paired cycling decomposition (S11)

[CYCLING_BC_5PCT.csv](CYCLING_BC_5PCT.csv) retains the official physical selections without reselecting ties. Its `delta_*` fields are B minus C in annual historical-involvement equivalents; positive values indicate lower H contributions in C. The five seeds are algorithmic repetitions. `semaforo` is a physical-group feature, not a verified inventory of lights crossed; `carril_bici` does not measure actual cycleway distance. See [S11](../docs/S11-cycling-intersection-decomposition.md) and the [reproducibility README](../reproducibility/cycling-decomposition/README.md) for formulas, all column definitions, frozen-source requirements and limitations. The existing marginal component summaries and original results are unchanged.
