# S11. Cycling: paired decomposition of intersection contributions

This section decomposes the paired B-to-C differences in the cycling selections at the 5% allowance, extending the stored-component summaries in S6 (Tables S12 and S23).

## Scope and physical-solution selection

The analysis comprises the nine cycling domains (three neighborhoods and N8, N20 and N50) and five optimization seeds (101, 202, 303, 404 and 505), giving 45 paired comparisons and 90 selected B/C records. The allowance is 5% of the economic reference cost of A in the same domain and seed. B retains the grouping and visit orders of A and changes physical paths; C permits integrated changes in grouping, orders and paths. These are planning strategies, not names of scalarization methods.

The analysis uses the official selected physical IDs in [CYCLING_BC_5PCT.csv](../data/CYCLING_BC_5PCT.csv), copied from the original allowance selections. The original selector minimizes H among archived alternatives with C at most 1.05 C_A (implemented cost-comparison allowance: 1e-9 EUR), breaking ties by C and then solution ID. No alternative is reselected for this analysis. This matters because distinct physical solutions can share an objective vector. The conclusions apply to the selected physical alternatives, not necessarily every tied alternative. The N8/B08 selections are the same physical solution for B and C in all five seeds; their component differences are zero.

## Exact accounting identity

For selected solution X, define

$$L_X=\sum_{p\in X}^{\text{occurrences}}\sum_u \frac{\ell_{pu}}{1000}\lambda_u,\qquad
J_X^{sig}=\sum_{g:s_g=1}n_{Xg}\rho_g,\qquad
J_X^{other}=\sum_{g:s_g=0}n_{Xg}\rho_g.$$

Here, the stored path contribution $\ell_{pu}$ is measured in metres; $\lambda_u$ is the frozen cycling corridor coefficient per kilometre per year; $n_{Xg}$ is the number of accepted visits to physical-intersection group g; $\rho_g$ is its annual coefficient; and $s_g$ is its archived signal flag. Thus $H_X=L_X+J_X^{sig}+J_X^{other}$, in annual historical-involvement equivalents. These are components of the modelled indicator, not predicted crashes on a delivery trip or individual crash probabilities.

Repeated path occurrences and repeated accepted visits retain their multiplicity. Corridor lengths are read from the final stored `unit_lengths_m`, with the existing partition and approximations preserved. Intersection counts are read from `tours[].accepted_visits`, after full-tour boundary-state composition. Summing isolated path-level intersection counts would not reproduce that convention. A physical group's rate is used once per visit, not once for every constituent J identifier. All constituent rates must agree; missing required rates cause verification failure.

For every pair, the signed accounting difference is

$$\Delta H=H_B-H_C=\Delta L+\Delta J^{sig}+\Delta J^{other}.$$

A positive contribution indicates a smaller component in C; a negative contribution offsets the total reduction. This is an exact accounting identity, not a causal decomposition. The independent read-only reconstruction agrees with official H in all 90 records, with a maximum absolute discrepancy of 1.42e-14 H units.

## Paired results

Each row below first averages the five **within-seed paired differences** in its domain. The final row gives equal weight to the nine domain means. Arithmetic means are used here so that the component contributions add to the total; component medians would not generally add. These are descriptive benchmark summaries, without treating seeds as independent physical observations or conducting a new significance test.

| Size | Neighborhood | Corridor delta | Signal-flagged intersection delta | Other intersection delta | Total H delta |
|:---|:---|---:|---:|---:|---:|
| N8 | B04: Ribera | 0.0442 | 0.4210 | 0.0217 | 0.4870 |
| N8 | B08: Antiga Esquerra | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| N8 | B10: Sant Antoni | -0.1775 | 1.6046 | -0.0962 | 1.3309 |
| N20 | B04: Ribera | 0.1471 | 1.9661 | -0.2560 | 1.8571 |
| N20 | B08: Antiga Esquerra | 0.5865 | 7.0821 | -0.7252 | 6.9434 |
| N20 | B10: Sant Antoni | 0.8833 | 5.4775 | 0.1577 | 6.5185 |
| N50 | B04: Ribera | 0.0453 | 1.9307 | 0.0511 | 2.0271 |
| N50 | B08: Antiga Esquerra | -0.5913 | 10.6470 | -0.0442 | 10.0115 |
| N50 | B10: Sant Antoni | 0.8911 | 10.1700 | -0.5144 | 10.5467 |
| Equal-domain mean | All nine domains | **0.2032** | **4.3666** | **-0.1562** | **4.4136** |

**Table S26.** Signed paired differences B minus C at the 5% allowance, in annual historical-involvement equivalents. Positive values favor C. Values are rounded only for presentation; small apparent addition discrepancies can result from rounding.

C has lower H in 40 comparisons and the same H in five. The total intersection difference exceeds the corridor difference in every improving pair, accounting for 77.13% to 126.47% of its reduction. Contributions above 100% arise where an intersection reduction offsets a corridor increase. Corridor H decreases in 24 pairs, increases in 16 and is unchanged in five. Signal-flagged intersection H decreases in all 40 improving pairs; other-intersection H decreases in 13, increases in 27 and is unchanged in five.

As an aggregate accounting summary, intersections account for 95.40% of the sum of the 45 H differences, and corridors for 4.60%. This is a ratio of sums, not the median of pair-specific shares. It pools different problem sizes and is not an exposure-normalized comparison. Five-seed means are reported within domains before any aggregation; the seeds measure algorithmic variation on the same physical problem.

## Visit quantity and composition

The exact physical-group identity is

$$J_B-J_C=\sum_g(n_{Bg}-n_{Cg})\rho_g.$$

The coefficients remain fixed; differences result from the physical groups visited and their visit multiplicities. C makes more total accepted intersection visits in 24 pairs, the same number in 12, and fewer in nine. Lower nodal H therefore does not generally mean fewer intersection visits.

For a quantity/composition decomposition, let $N_X$ be total accepted visits and $\bar\rho_X=J_X/N_X$. For the selected solutions, $N_X$ is positive. One exact symmetric convention is

$$J_B-J_C=(N_B-N_C)\frac{\bar\rho_B+\bar\rho_C}{2}
+(\bar\rho_B-\bar\rho_C)\frac{N_B+N_C}{2}.$$

The two terms average -0.3694 and +4.5798, respectively, summing to the mean nodal reduction of 4.2104. The second term is positive in all 40 improving pairs. Unlike the underlying physical-group accounting, this division into quantity and composition depends on the chosen symmetric convention. It does not indicate changes to the estimated rates or identify causal mechanisms. No mean rate is assigned to an empty signal-flagged stratum.

## Counterexample: N8, Sant Antoni, seed 101

| Quantity | B | C |
|:---|---:|---:|
| Operating cost, EUR | 19.381316 | 19.388774 |
| Corridor H | 2.537631 | 2.715150 |
| Signal-flagged intersection H | 7.795704 | 6.191142 |
| Other intersection H | 3.482205 | 3.578369 |
| Total H | 13.815540 | 12.484662 |
| Accepted physical-intersection visits | 56 | 63 |
| Accepted visits to signal-flagged groups | 28 | 28 |

C lowers H by 1.330878 despite increasing corridor H and total intersection visits, with no change in the number of signal-flagged visits. The mean coefficient among those signal-flagged visits decreases from 0.278418 to 0.221112. This is consistent with a change in which groups are visited rather than a reduction in their count. For example, group P-1491c57ca2feefbc, with frozen annual rate 2.1661969142744453, is visited once by B and not by C. The total difference includes all added and removed visits.

## Interpretation and limitations

The archived `semaforo` flag identifies physical groups with a member near a network element tagged `crossing=traffic_signals`, using the statistical feature construction's 30 m neighborhood. It is not a verified inventory of traffic lights crossed or stops made. There is no separate signal penalty added to H: the split classifies existing annual intersection contributions.

Similarly, `carril_bici` identifies a corridor with a non-rejected association to a segment tagged `highway=cycleway`; it does not measure distance actually ridden on cycling infrastructure. The decomposition describes changes in statistical-unit contributions under the existing spatial assignments and their documented approximations. It neither isolates the effect of cycleway use nor propagates historical-coefficient or spatial-association uncertainty. H remains a historical indicator rather than individual crash risk.

## Reproducibility

[CYCLING_BC_5PCT.csv](../data/CYCLING_BC_5PCT.csv) provides all 45 paired records, original physical and solution IDs, signed components, visit counts and source-completion hashes. [verify_cycling_decomposition.py](../reproducibility/cycling-decomposition/verify_cycling_decomposition.py) reconstructs them from frozen path lengths, accepted tour visits and rates, checks catalog/source identities and agreement with official H, and compares the delivered CSV. It does not run optimization, OSRM, statistical estimation or physical certification. See the [reproducibility README](../reproducibility/cycling-decomposition/README.md) for commands and field definitions. The full physical catalogs and certificate databases are required; the public supplementary tables alone are insufficient for this reconstruction.
