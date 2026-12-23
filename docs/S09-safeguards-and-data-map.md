# S9. Numerical safeguards, limitations and data map

Reported objectives are retained at original precision for dominance, epsilon admissibility and certification. Display rounding must not alter decisions. The largest raw shortfall of C relative to B within an allowance is $1.58\times10^{-9}$ H units, below the diagnostic comparison tolerance of $10^{-9}$ relative units. Six C zero-premium selections are unavailable, with economic gaps approximately EUR 0.018-0.395 above A.

The nine exact N8 references apply only to their path catalogs and operating models. The 18 N20/N50 references are heuristic. A combined reference front across compatible seeds may be useful descriptively, but it is not the independent achievement of any one search or proof of global Pareto optimality. Historical involvement is not measured crash risk or an expected causal effect.

| Artifact                                        | Role                                                |
|:------------------------------------------------|:----------------------------------------------------|
| [FINAL_INVENTORY.csv](../data/FINAL_INVENTORY.csv)                       | 27 domain identities and reference classes          |
| [OPERATIONAL_PARAMETERS.csv](../data/OPERATIONAL_PARAMETERS.csv)                      | Operational constraints and costs                   |
| [MODEL_METADATA.csv](../data/MODEL_METADATA.csv) / [MODEL_PARAMETERS.csv](../data/MODEL_PARAMETERS.csv)       | Six statistical model summaries and coefficients    |
| [PAIRED_COMPARISONS.csv](../data/PAIRED_COMPARISONS.csv)                   | 135 paired B/C endpoint comparisons                 |
| [SEED_ROBUSTNESS.csv](../data/SEED_ROBUSTNESS.csv)                           | Domain-level seed variability and cost allowances   |
| [EPSILON_ORIGINAL.csv](../data/EPSILON_ORIGINAL.csv) / [EPSILON_SEARCHES.csv](../data/EPSILON_SEARCHES.csv) | Original epsilon targets, attainment and provenance |
| [INITIAL_POOLS.csv](../data/INITIAL_POOLS.csv) / [RUN_BASES_AND_METRICS.csv](../data/RUN_BASES_AND_METRICS.csv)   | Initialization, search budgets, metrics and timing  |
| [CLAIM_TRACEABILITY.csv](../data/CLAIM_TRACEABILITY.csv)                          | Source mapping for key published claims             |
| [FINAL_RESULTS_135.csv](../data/FINAL_RESULTS_135.csv) / [FINAL_STATUS.json](../data/FINAL_STATUS.json)       | Sealed completion summary and audit manifest        |

Table S15. Original supporting artifacts and roles.

Data availability note. This repository provides the analysis tables and the completion summary. It does not reproduce the underlying physical route-certificate SQLite databases, the full acquired road network or the full original optimization journals. Budget-selection microdata are included in [ALLOWANCE_RESULTS.csv](../data/ALLOWANCE_RESULTS.csv). The [paired cycling table](../data/CYCLING_BC_5PCT.csv) and [read-only reconstruction procedure](../reproducibility/cycling-decomposition/README.md) support Section S11 and Table S26; reconstruction requires the original local physical archives described above.

#### Archive interpretation.

Complete certified physical archives can contain distinct routes with coincident objective vectors and alternatives dominated under their final archived objectives. Strictly nondominated graphical views preserve those original archives, certificates and official metrics. Dominance uses original objective precision, not display rounding.

#### Additional backing tables.

The repository also includes [ALLOWANCE_RESULTS.csv](../data/ALLOWANCE_RESULTS.csv), with the original 1,080 strategy–budget selections (1,074 available), and [BY_SIZE.csv](../data/BY_SIZE.csv), with the archived size-level summaries. The tables retain the archived numerical values and selected-solution identifiers; the allowance selections remain distinct from the endpoint tables.

## Scope of the 50 m contextual association

The 50 m value is an engineering bound chosen by the authors for associating existing modal paths to supported statistical units, not an empirically validated spatial-identity threshold. It creates no physical street connection. The implementation uses a 50 m lateral search limit and a 50 m short-fragment condition. Longer parallel pieces may qualify under applicable name, evidence and alignment checks; unnamed aligned pieces can also be approximated. The scope is broader than short microhub connectors alone.

Missing rates remain unknown. Modal access tags are screened; prohibited/private access and unsupported bicycle steps are rejected. Corridor candidates are ranked by name/evidence and geometric distance, with identifier tie-breaks rather than rate values. Literal level signatures are normally matched, with recorded short-fragment exceptions for parking aisles and walking footways, steps or paths. Short crossing pieces can be projected to physical intersections under the implemented crossing/footprint rules. These remain approximations, not confirmed identity or a field inspection of buildings, barriers or legal accessibility.

The archived rule adds zero physical distance and time: it changes the statistical association of movement already present in an OSRM path. Some certified partitions are inherited, so the number of newly recorded approximation checks does not measure the total number of approximations in a domain. The reported results use the archived spatial rules; no independent tolerance-sensitivity result is available.

## Electronic supplementary tables

The following formal tables are editable machine-readable files in the same project, not additional optimization runs.

#### Table S16. Original epsilon bounds and attainment.

[EPSILON_ORIGINAL.csv](../data/EPSILON_ORIGINAL.csv).

#### Table S17. Certified common initial pools.

[INITIAL_POOLS.csv](../data/INITIAL_POOLS.csv).

#### Table S18. Original jobs, budgets, timing and accounting.

[RUN_BASES_AND_METRICS.csv](../data/RUN_BASES_AND_METRICS.csv).

#### Table S19. Original epsilon outcomes.

[EPSILON_SEARCHES.csv](../data/EPSILON_SEARCHES.csv).

#### Table S20. Original minimum-H endpoint records.

[PAIRED_COMPARISONS.csv](../data/PAIRED_COMPARISONS.csv).

#### Table S21. Original 1,080 strategy-budget selections.

[ALLOWANCE_RESULTS.csv](../data/ALLOWANCE_RESULTS.csv).

#### Table S22. Domain-level aggregates for 27 domains.

[DOMAIN_AGGREGATES_27.csv](../data/DOMAIN_AGGREGATES_27.csv).

#### Table S23. Stored components for 270 selected alternatives.

[H_COMPONENTS_5PCT_270.csv](../data/H_COMPONENTS_5PCT_270.csv).

#### Table S24. Original validation metrics.

[VALIDATION_METRICS_ORIGINAL.csv](../data/VALIDATION_METRICS_ORIGINAL.csv).
