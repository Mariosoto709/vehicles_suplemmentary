# Integrating Road Safety into Last-Mile Distribution Planning - Supplementary Material

Supplementary material for the article *Integrating Road Safety into Last-Mile Distribution Planning: A Multi-Objective Optimization Approach Using Open Data from Barcelona* (Santiago Tejada-Orozco, Mario Soto-Ramos, Angel A. Juan and Elena Perez-Bernabeu), for *Vehicles* (MDPI).

The [compiled supplement](supplementary.pdf) and the editable section sources present the same material. The repository contains the supplementary documents and data (`docs/`, `data/`, `figures/`), and an interactive explorer (`explorer/`). The article cites its sections, tables and figures as S1-S11, Tables S1-S26 and Figures S1-S2; the tables below show where each one is.

## Interactive explorer

[`explorer/`](explorer/) contains an interactive web page with the archived results: the 27-domain summary, the Pareto fronts of A, B and C for every domain and seed, the selection under each cost allowance and the routes on the street network. Open `explorer/index.html` in a browser; see [`explorer/README.md`](explorer/README.md).

## Sections

| Section | Content |
|---|---|
| [S1](docs/S01-scope.md) | Scope, evidence and interpretation |
| [S2](docs/S02-domains-and-inputs.md) | Experimental domains and operational inputs |
| [S3](docs/S03-crash-indicator.md) | Historical crash-involvement indicator |
| [S4](docs/S04-strategies-and-search.md) | Planning strategies and search methods |
| [S5](docs/S05-epsilon-targets.md) | Epsilon target recovery and provenance |
| [S6](docs/S06-paired-comparisons.md) | Paired comparisons and cost sensitivity |
| [S7](docs/S07-n50-sensitivity.md) | N50 neighborhood and mode sensitivity |
| [S8](docs/S08-search-effort.md) | Search effort and computational interpretation |
| [S9](docs/S09-safeguards-and-data-map.md) | Numerical safeguards, limitations and data map |
| [S10](docs/S10-robustness.md) | Additional robustness checks |
| [S11](docs/S11-cycling-intersection-decomposition.md) | Cycling: paired decomposition of intersection contributions |

## Tables

| Table | Content | Location |
|---|---|---|
| S1 | Scope and completion of the original experiment | [S01-scope.md](docs/S01-scope.md) |
| S2 | Benchmark domains and operating inputs | [S02-domains-and-inputs.md](docs/S02-domains-and-inputs.md) |
| S3 | Production model metadata; dispersion is the NB2 parameter k | [S03-crash-indicator.md](docs/S03-crash-indicator.md) |
| S4 | Estimated coefficients and HC0 standard errors of the six SPFs | [S03-crash-indicator.md](docs/S03-crash-indicator.md) |
| S5 | 2024-to-2025 validation | [S03-crash-indicator.md](docs/S03-crash-indicator.md) |
| S6 | Search settings, from the campaign configuration and source code | [S04-strategies-and-search.md](docs/S04-strategies-and-search.md) |
| S7 | Original epsilon-target attainment by size | [S05-epsilon-targets.md](docs/S05-epsilon-targets.md) |
| S8 | Domains with originally unattained epsilon targets | [S05-epsilon-targets.md](docs/S05-epsilon-targets.md) |
| S9 | Minimum-H endpoints, not budget-conditioned selections | [S06-paired-comparisons.md](docs/S06-paired-comparisons.md) |
| S10 | Size-level median H reductions at a 5% allowance | [S06-paired-comparisons.md](docs/S06-paired-comparisons.md) |
| S11 | Secondary domain-level summaries at the 5% allowance, in percentage points | [S06-paired-comparisons.md](docs/S06-paired-comparisons.md) |
| S12 | Stored H contributions at 5%, in annual historical-involvement equivalents | [S06-paired-comparisons.md](docs/S06-paired-comparisons.md) |
| S13 | Median operational descriptors at 5%, pooling the three studied sizes within each mode | [S06-paired-comparisons.md](docs/S06-paired-comparisons.md) |
| S14 | Descriptive effort of original executions | [S08-search-effort.md](docs/S08-search-effort.md) |
| S15 | Original supporting artifacts and roles | [S09-safeguards-and-data-map.md](docs/S09-safeguards-and-data-map.md) |
| S16 | Original epsilon bounds and attainment | [EPSILON_ORIGINAL.csv](data/EPSILON_ORIGINAL.csv) |
| S17 | Certified common initial pools | [INITIAL_POOLS.csv](data/INITIAL_POOLS.csv) |
| S18 | Original jobs, budgets, timing and accounting | [RUN_BASES_AND_METRICS.csv](data/RUN_BASES_AND_METRICS.csv) |
| S19 | Original epsilon outcomes | [EPSILON_SEARCHES.csv](data/EPSILON_SEARCHES.csv) |
| S20 | Original minimum-H endpoint records | [PAIRED_COMPARISONS.csv](data/PAIRED_COMPARISONS.csv) |
| S21 | Original 1,080 strategy-budget selections | [ALLOWANCE_RESULTS.csv](data/ALLOWANCE_RESULTS.csv) |
| S22 | Domain-level aggregates for 27 domains | [DOMAIN_AGGREGATES_27.csv](data/DOMAIN_AGGREGATES_27.csv) |
| S23 | Stored components for 270 selected alternatives | [H_COMPONENTS_5PCT_270.csv](data/H_COMPONENTS_5PCT_270.csv) |
| S24 | Original validation metrics | [VALIDATION_METRICS_ORIGINAL.csv](data/VALIDATION_METRICS_ORIGINAL.csv) |
| S25 | Robustness of the benefit of integrated planning over rerouting | [S10-robustness.md](docs/S10-robustness.md) |
| S26 | Signed paired cycling B-to-C contributions at the 5% cost allowance | [S11-cycling-intersection-decomposition.md](docs/S11-cycling-intersection-decomposition.md) |

## Figures

| Figure | Content | Location |
|---|---|---|
| S1 | N50 historical-index reduction relative to strategy A under additional-cost allowances 0, 1, 5 and 10%, stratified by neighborhood and travel mode | [S07-n50-sensitivity.md](docs/S07-n50-sensitivity.md) |
| S2 | Weighted-sum and epsilon-constraint archives for Sant Antoni, N8, driving, seed 101, compared with the exact front within the path catalogue | [S10-robustness.md](docs/S10-robustness.md) |

Figures are in [`figures/`](figures/) as PNG (for viewing) and PDF (vector).

## Data files

All CSV and JSON files are in [`data/`](data/); [`data/README.md`](data/README.md) describes each file and its columns. They keep the original floating-point values; the documents in `docs/` round them for presentation. [`data/CLAIM_TRACEABILITY.csv`](data/CLAIM_TRACEABILITY.csv) links key statements of the article to their source files.

The paired cycling decomposition is provided in [CYCLING_BC_5PCT.csv](data/CYCLING_BC_5PCT.csv). Its [read-only verifier and reproduction instructions](reproducibility/cycling-decomposition/README.md) require the original local E1 physical archives, which are not distributed in this repository.

## Data sources

Crash records, street network and addresses come from Open Data BCN (Ajuntament de Barcelona). Paths were obtained with OSRM on OpenStreetMap data (© OpenStreetMap contributors, ODbL).

## License and citation

No repository-wide license file is included. Municipal data and OpenStreetMap retain their source attributions. Cite the article title and identify the repository version used.

## Rebuild and verify

See [reproducibility/README.md](reproducibility/README.md) for the Markdown-to-PDF build and non-optimization checks. The inventory is in [INVENTORY.json](INVENTORY.json). [Section S8](docs/S08-search-effort.md) documents the verified preprocessing version and the limits of the recovered routing, OSM and environment provenance. Tables S16-S24 are electronic CSV tables linked from S9; the PDF contains their descriptions and the remaining formatted tables.
