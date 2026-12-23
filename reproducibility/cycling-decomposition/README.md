# Reproducing the cycling B-to-C decomposition

This directory supports [Section S11 and Table S26](../../docs/S11-cycling-intersection-decomposition.md). It documents a secondary accounting analysis of the frozen E1 physical solutions selected at the 5% cost allowance. It does not generate delivery alternatives, fit statistical models, acquire OSRM paths, or perform new physical certification.

## Files and evidence boundary

| File | Role |
|---|---|
| [CYCLING_BC_5PCT.csv](../../data/CYCLING_BC_5PCT.csv) | 45 paired records, covering nine cycling domains and five optimization seeds; original selected physical IDs and signed B-minus-C components. |
| [verify_cycling_decomposition.py](verify_cycling_decomposition.py) | Read-only reconstruction from the original E1 physical archives and comparison with the CSV. |
| [VALIDATION.json](VALIDATION.json) | Unmodified report of the source reconstruction performed on 22 December 2026: 90 selections, nine catalogues, no mismatches. It is not a new certification receipt. |
| [PROVENANCE.json](PROVENANCE.json) | Hashes linking the CSV, script and validation report to the validated source package. |

The original acquired catalogues, certificate SQLite databases, frozen RateBundles, physical-group mapping and original statistical delivery are **not included**. They require authorized access to the complete local E1 computational archives. Public supplementary tables alone cannot reproduce the physical accounting. No customer coordinates, original statistical delivery, optimization journals or large databases have been added here.

Scoped `.gitattributes` entries preserve the original bytes of the CSV, verifier and recorded validation report across Windows/Linux checkouts, preventing automatic line-ending conversion from invalidating their provenance hashes. Other repository files retain their existing Git settings.

## Selection and column definitions

The official source is `docs/scientific-final/analysis/RESULTADOS_PRESUPUESTOS.csv` in the E1 computational archive. Retain the B/C records with `case` ending in `-cycling` and `premium_budget=0.05`. The selected physical and solution IDs are preserved, including ties. No new selection is performed. The original selector minimizes `(H, C, id)` under the run-specific cost cap `1.05*C_A`, with a 1e-9 EUR comparison allowance.

| Columns | Definition |
|---|---|
| `case,size,area,mode,seed,premium_budget` | Domain and optimization repetition: nine cycling domains, five seeds (101, 202, 303, 404, 505), 5% allowance. Seeds are algorithmic repetitions, not independent sampled neighborhoods. |
| `C_cap,C_B,C_C` | Cost cap and selected operating costs, in EUR. |
| `id_B,id_C,physical_B,physical_C` | Original selected solution and physical-route identities. |
| `H_corridor_B/C` | Corridor contribution: archived path-occurrence metres / 1000 multiplied by frozen cycling corridor coefficients. |
| `H_signal_B/C,H_other_B/C` | Accepted full-tour physical-intersection visits multiplied by annual group rates, split by the archived `semaforo` flag. |
| `H_intersection_B/C` | Sum of signal-flagged and other intersection contributions. Do not add this redundant total to those two parts again. |
| `H_total_B/C` | Official archived selected H, retained at its original floating-point precision. |
| `delta_corridor,delta_signal,delta_other,delta_intersection,delta_total` | Corresponding B-minus-C differences. Positive values indicate a lower contribution in C. |
| `visits_B/C,signal_visits_B/C` | Accepted physical-intersection episode counts, with multiplicity; not counts of unique groups. |
| `primary_component` | Larger signed corridor/intersection contribution in an improving pair, or `unchanged` within the reconstruction's 1e-8 H-unit agreement tolerance. All five unchanged pairs here have exactly zero component differences. |
| `source_COMPLETE,source_sha256` | Relative original completion file and its SHA-256, linking to the actual archived database and domain identity. |

All H components have units of annual historical-involvement equivalents. Corridor coefficients are per km per year and intersection coefficients per year. Original total and corridor values are retained in the delivered CSV; reconstruction from stored occurrences may differ by floating-point roundoff. Display rounding does not affect the calculations or original selections.

Repeated path occurrences and genuine repeated visits retain their multiplicity. The script uses `tours[].accepted_visits`, not a sum of independent path-level counts that could duplicate boundary episodes. Member J identifiers sharing a physical group P must have identical rates; the group coefficient is charged once per accepted visit. Missing required rates cause failure, never zero or mean substitution.

## Required local E1 sources

Relative to the supplied computational repository root:

- `docs/scientific-final/analysis/RESULTADOS_PRESUPUESTOS.csv` and `INVENTARIO_DEFINITIVO.csv`;
- `docs/scientific-final/source/FINAL_RESULTS_135.csv`, pointing to the actual sealed `COMPLETE.json` for each domain and seed;
- the manifests and physical catalogues identified by the inventory, including recovery roots where applicable;
- the original certificate SQLite databases identified by each completion's `cache` and `cache_domain`;
- `outputs/arc/scientific-final-20261205/inputs/rates/rate_bundle_corredores_cycling.json`, `rate_bundle_cruces_cycling.json`, and `cruces_fisicos.json`;
- `outputs/rates/cruces_fisicos_variables.csv` and `outputs/rates/delivery/rates-original.zip`, used to verify the physical-group feature file against the original statistical delivery.

The verifier checks completion and catalogue hashes, database/domain metadata, frozen rate identity, the original feature bytes and agreement with official C and H. Databases are opened with `mode=ro&immutable=1`; use frozen, quiescent archives, not an actively written database. The source manifest in `VALIDATION.json` records the checked SHA-256 identities. The script rebases archived paths onto the explicitly supplied repository root and rejects paths outside that root.

## Run the verification

Requirements: Python 3.10+ and `ijson`. The remaining modules are from the Python standard library. No optimizer, OSRM service, statistical-fitting environment or network connection is required. Use an existing suitable Python environment; this supplementary repository does not install dependencies automatically.

From the supplementary repository root in PowerShell:

```powershell
$supp = (Get-Location).Path
$repo = 'C:\path\to\pareto_project'  # Complete, authorized local E1 archive
$python = 'python'                  # Or the path to a suitable Python executable
& $python -B "$supp\reproducibility\cycling-decomposition\verify_cycling_decomposition.py" --repo $repo --csv "$supp\data\CYCLING_BC_5PCT.csv"
if ($LASTEXITCODE -ne 0) { throw 'Cycling decomposition verification failed.' }
```

The explicit `--csv` path is required for this repository layout; the original verifier is preserved byte for byte. It prints catalogue progress to stderr and a JSON report to stdout. Expected results: `status: PASSED`, `csv_verified: true`, 45 paired rows, 90 selected records, nine checked catalogues and no mismatches. It exits nonzero on missing archives, invalid identities, rates, path evidence or numerical disagreement. It writes no files. The optional `--emit-csv` prints reconstructed rows instead of comparing the supplied CSV; do not redirect this output onto an original E1 file or the reviewed data table.

Source-objective agreement is checked at absolute tolerance 1e-8 H units and CSV numerical agreement at 1e-10. The recorded maximum total-H residual is 1.4210854715202004e-14. These tolerances only check reconstruction: they do not alter objectives, dominance, epsilon admissibility, selections or certification. CSV comparison checks reject altered component values, substituted physical IDs and null numeric values; these checks do not constitute physical certification.

## Interpretation

Table S26 averages signed paired differences over five seeds within each domain before averaging domains. Means preserve component additivity; marginal medians do not. No new inferential test is performed. The quantity/composition identity in S11 is an exact equality under its stated symmetric convention, not a causal attribution.

The `semaforo` feature is not a verified inventory of lights crossed or stops made. The corridor `carril_bici` feature is not actual cycling-facility distance. Existing spatial assignments and approved approximations remain unchanged. The results describe contributions to the historical indicator, not individual crash probabilities, causal safety improvements or accidents prevented.
