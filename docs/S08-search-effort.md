# S8. Search effort and computational interpretation

The experiment records search times, initialization accounting, archive sizes and peak memory. [FINAL_RESULTS_135.csv](../data/FINAL_RESULTS_135.csv) records per-domain-seed execution time excluding loading and peak process RSS. [RUN_BASES_AND_METRICS.csv](../data/RUN_BASES_AND_METRICS.csv) records individual search jobs and their budgets. These are descriptive computational-effort measures, not normalized wall-clock comparisons across heterogeneous hardware or equivalent total work across strategies.

| Size | Cases | Median execution time excl. load (s) | Median peak RSS (MiB) |
|:-----|:------|:-------------------------------------|:----------------------|
| N8   | 45    | 11.52                                | 650.3                 |
| N20  | 45    | 46.77                                | 910.3                 |
| N50  | 45    | 354.21                               | 2968.9                |

Table S14. Descriptive effort of original executions.

The summed execution time of the 135 runs is 37,794.10 seconds (about 10.5 hours of computation, not calendar time); runs were executed sequentially. Runs used a Windows-based HP laptop with an AMD Ryzen 5 3450U processor (four cores, eight logical processors). A subsequent hardware inventory recorded 20 GiB of installed RAM; the preserved environment validation reports Python 3.12.2. The exact RAM configuration and Windows build during execution were not recorded. The recorded times describe these executions rather than a hardware-normalized benchmark.

## Software and network provenance

The archived OSRM data-file fingerprint identifies preprocessing version **5.26.0**, with a valid checksum. This observation concerns the producer of the archived file, not a successful version query of the routing executable; the latter could not be verified. Routing identity is recorded by container-image SHA-256:

`af5d4a83fb90086a43b1ae2ca22872e6768766ad5fcbb07a29ff90ec644ee409`

The image tag `latest` is not treated as an immutable version. The fingerprint structure and compatibility rules are documented in the [OSRM source](https://github.com/Project-OSRM/osrm-backend/blob/v5.26.0/src/util/fingerprint.cpp).

The Barcelona OSM PBF is identified by SHA-256:

`407dad74926b90f367fdaeb022fe4e38b1deab388e7c00c63cf47516b15d09c7`

Its header records `osmium/1.15.0` as the writing program but retains no replication timestamp; the archived OSRM timestamp entry is also empty. The exact date of the Barcelona extract was not recovered. A timestamp from a separate national PBF or a file modification date is not used as a substitute.

The preserved environment records list Python 3.12.2, statsmodels 0.15.0, NumPy 1.26.2, SciPy 1.13.0, pandas 3.0.5, Shapely 2.1.2, pyproj 3.7.2 and the Python osmium package 4.3.2. These records describe the delivery-reception environment and subsequent local verification; they do not establish the original statistical fitting environment or the versions used in every experimental execution. The Python osmium package version is distinct from the PBF writing-program version. [Reproduction notes](../reproducibility/README.md) identify the source records and the scope of these observations.
