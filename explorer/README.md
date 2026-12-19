# Interactive explorer

Interactive view of the archived results of the 27 domains and 135 paired runs: Pareto fronts of strategies A, B and C, decisions under a cost allowance, variation across seeds and the physical routes on the Barcelona street network.

## How to open it

The explorer is a static web page; it needs no server or installation.

- **Locally:** download or clone the repository and open `explorer/index.html` in a browser. Some browsers block local scripts loaded by file; if the explorer stays empty, run `python -m http.server` in the repository folder and open `http://localhost:8000/explorer/`.
- **Online:** if GitHub Pages is enabled for the repository, at `https://<user>.github.io/<repository>/explorer/`.

## Contents

| File or folder | Content |
|---|---|
| `index.html`, `*.js`, `*.css` | The application |
| `final/` | Archived fronts and route geometries of each run (compressed) |
| `reporting/` | Per-run and per-domain selections, seed identities and comparison layers |
| `assets/` | Figures 2 and 4 of the article |
| `budget_results.csv` | 540 rows (135 runs × 4 cost allowances), each with the selections of B and C |
| `aggregates.json` | Data behind the result charts |

No objective is recomputed in the browser: all values are read from the archived results of the final campaign. Map data © OpenStreetMap contributors (ODbL); crash data from Open Data BCN.

Adapted from the research explorer built by S. Tejada for the project.
