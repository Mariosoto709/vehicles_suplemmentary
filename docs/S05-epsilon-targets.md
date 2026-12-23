# S5. Epsilon target recovery and provenance

| Instance size | Attained | Targets | Rate   | Missed |
|:--------------|:---------|:--------|:-------|:-------|
| N8            | 135      | 135     | 100.0% | 0      |
| N20           | 119      | 135     | 88.1%  | 16     |
| N50           | 122      | 135     | 90.4%  | 13     |

Table S7. Original epsilon-target attainment by size.

The 29 unattained targets occur in four domain-mode combinations. For each missed bound, a certified solution satisfying it exists elsewhere in the archives of the same domain; it is reported in the provenance table but not credited to the search that missed the bound.

| Domain          | Missed targets |
|:----------------|:---------------|
| N20-B04-driving | 13             |
| N20-B04-walking | 3              |
| N50-B08-driving | 2              |
| N50-B10-driving | 11             |

Table S8. Domains with originally unattained epsilon targets.

In all 135 N8 constrained subproblems, the best cost found by the epsilon searches equals the exact constrained optimum within the path catalog. Attainment at these three bounds is distinct from recovery of the complete exact Pareto front.
