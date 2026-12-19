# S3. Historical crash-involvement indicator

The indicator H is an additive historical crash-involvement equivalent associated with traversed corridors and physical intersections. It is not a per-trip crash probability, a causal estimate of safety, or a forecast of collisions avoided by changing routes.

For the corridor count model, the NB2 safety performance function uses $\log\mu_e=\log \tau+\beta_0+\beta_L\log L_e+\boldsymbol{\beta}^{\mathsf T}\mathbf{x}_e$, with T = 2 years. The length elasticity is estimated. Empirical Bayes smoothing combines a fitted count mu with assigned history N using $w=(1+k\mu)^{-1}$, $N_{\mathrm{EB}}=w\mu+(1-w)N$, and $r_{\mathrm{EB}}=N_{\mathrm{EB}}/E$. E is a length/time normalization for corridors and a time normalization for intersections, not a measured traffic-exposure denominator.

| Physical unit | Participant group | Units (n) | Assigned events | Dispersion k |
|:--------------|:------------------|:----------|:----------------|:-------------|
| corridor      | motorized         | 2,689     | 1384.25         | 0.741        |
| corridor      | cycling           | 2,689     | 243.49          | 0.491        |
| corridor      | pedestrian        | 2,689     | 274.82          | 0.000        |
| intersection  | motorized         | 1,442     | 1541.75         | 2.109        |
| intersection  | cycling           | 1,442     | 252.00          | 1.679        |
| intersection  | pedestrian        | 1,442     | 222.00          | 1.104        |

Table S3. Production model metadata; dispersion is the NB2 parameter k.

The fitted SPFs improve on a null model under the likelihood in all twelve temporal and spatial tests. Empirical Bayes improves the likelihood comparison against raw history, while raw history has lower MAE in all six temporal comparisons. Fractional assignments warrant a quasi-likelihood interpretation; paired intervals do not model spatial dependence. These checks do not validate prospective route-level accident probabilities. Full coefficients, standard errors and p-values are provided in [MODEL_PARAMETERS.csv](../data/MODEL_PARAMETERS.csv).

## Assignment and production models

Each crash retains its year–identifier identity. Confirmed assignments receive weight one. Originally outside or unassignable records and unresolved level conflicts remain excluded. Eligible ambiguous records with one candidate receive its full mass; otherwise intersection candidates take precedence over corridors and the mass is shared uniformly within the selected type. Every assigned event contributes total mass one. The inventory retains 3,099 of 4,013 events: 1,565 original confirmed and 1,534 recovered fractional allocations. Participant groups overlap and must not be added as distinct crashes.

For group g, the corridor NB2 model is $$\log\mu_{eg}=\log \tau+\beta_{0g}+\beta_{Lg}\log L_e+\sum_a\beta_{ag}I_{ea}+\beta_{og}O_e+\beta_{bg}B_e,$$ with $\operatorname{Var}(N_{eg})=\mu_{eg}+k_g\mu_{eg}^2$, corrected length $L_e$ in kilometers and $\tau=2$ years. The three road indicators distinguish principal, connection and calmed classes from the local reference. The road class of a corridor is the class covering most of its length; O indicates a majority of linked length tagged one-way, and B an accepted cycling-facility relation. Length elasticity is estimated; speed limit is not a production covariate. Because shared assignments produce fractional counts, the models are estimated by quasi-likelihood with HC0 sandwich standard errors.

Physical intersections group nodes transitively at less than 15 m, with a shared roadway way and the same OpenStreetMap layer, level, bridge and tunnel tags. The group extent can exceed 15 m. External roadway ends define branches; internal links and area contours are excluded. The NB2 intersection model uses a year offset, road-class indicators relative to local, an indicator for at least four branches relative to three, and traffic-signal presence within 30 m of a member node. Of 1,496 physical groups, 1,442 enter estimation. The other 54 receive SPF predictions using the three-branch reference, without an EB count update. No production corridor rate was imputed; 675 remain unknown.

The EB update is $w=(1+k\mu)^{-1}$, $N_{\rm EB}=w\mu+(1-w)N$. Annual corridor and intersection coefficients are $N_{\rm EB}/(TL_e)$ and $N_{\rm EB}/T$, respectively. These normalizers are not traffic exposure. All coefficients follow; the row labeled alpha is the NB2 dispersion k. The pedestrian corridor dispersion is approximately 0.000493, not exactly zero, so the model is practically Poisson and its EB weights are close to one; the 2024-only fit used in the temporal validation can reach the Poisson boundary.

| Unit         | Group      | Term             |  Estimate |       SE |        p |
|:-------------|:-----------|:-----------------|----------:|---------:|---------:|
| corridor     | motorized  | constant         | -0.327193 | 0.233938 |    0.162 |
| corridor     | motorized  | principal        |  1.264218 | 0.101219 | 8.47e-36 |
| corridor     | motorized  | connector        |  0.781313 | 0.111169 | 2.09e-12 |
| corridor     | motorized  | calmed           | -0.142474 | 0.124700 |    0.253 |
| corridor     | motorized  | one-way          |  0.349057 | 0.126820 |  0.00592 |
| corridor     | motorized  | cycling facility |  0.457213 | 0.084776 | 6.92e-08 |
| corridor     | motorized  | log length       |  0.713672 | 0.062636 | 4.48e-30 |
| corridor     | motorized  | dispersion $k$   |  0.740814 | 0.079336 | 9.84e-21 |
| corridor     | cycling    | constant         | -2.594153 | 0.324476 |  1.3e-15 |
| corridor     | cycling    | principal        |  0.479971 | 0.190792 |   0.0119 |
| corridor     | cycling    | connector        | -0.099100 | 0.231376 |    0.668 |
| corridor     | cycling    | calmed           |  0.068564 | 0.218964 |    0.754 |
| corridor     | cycling    | one-way          |  0.744711 | 0.228940 |  0.00114 |
| corridor     | cycling    | cycling facility |  1.367821 | 0.159374 | 9.29e-18 |
| corridor     | cycling    | log length       |  0.677285 | 0.075705 | 3.67e-19 |
| corridor     | cycling    | dispersion $k$   |  0.490779 | 0.193113 |    0.011 |
| corridor     | pedestrian | constant         | -1.458570 | 0.383041 |  0.00014 |
| corridor     | pedestrian | principal        |  0.594567 | 0.180908 |  0.00101 |
| corridor     | pedestrian | connector        |  0.350130 | 0.187699 |   0.0621 |
| corridor     | pedestrian | calmed           |  0.418253 | 0.189940 |   0.0277 |
| corridor     | pedestrian | one-way          |  0.398582 | 0.194939 |   0.0409 |
| corridor     | pedestrian | cycling facility |  0.589029 | 0.147064 |  6.2e-05 |
| corridor     | pedestrian | log length       |  0.848353 | 0.099011 | 1.05e-17 |
| corridor     | pedestrian | dispersion $k$   |  0.000493 | 0.120639 |    0.997 |
| intersection | motorized  | constant         | -2.708459 | 0.140917 | 2.51e-82 |
| intersection | motorized  | 4+ branches      |  1.496557 | 0.125972 |  1.5e-32 |
| intersection | motorized  | principal        |  1.410325 | 0.143068 | 6.35e-23 |
| intersection | motorized  | connector        |  1.055803 | 0.145383 | 3.81e-13 |
| intersection | motorized  | calmed           | -0.901716 | 0.229147 | 8.32e-05 |
| intersection | motorized  | traffic signal   |  0.449735 | 0.123418 | 0.000268 |
| intersection | motorized  | dispersion $k$   |  2.109284 | 0.185542 | 6.02e-30 |
| intersection | cycling    | constant         | -4.429262 | 0.276802 | 1.25e-57 |
| intersection | cycling    | 4+ branches      |  1.488369 | 0.222210 | 2.11e-11 |
| intersection | cycling    | principal        |  0.681059 | 0.251343 |  0.00673 |
| intersection | cycling    | connector        |  0.788590 | 0.256199 |  0.00208 |
| intersection | cycling    | calmed           | -0.683587 | 0.361407 |   0.0586 |
| intersection | cycling    | traffic signal   |  1.064747 | 0.188577 | 1.64e-08 |
| intersection | cycling    | dispersion $k$   |  1.678692 | 0.328606 | 3.25e-07 |
| intersection | pedestrian | constant         | -4.031087 | 0.224438 | 3.95e-72 |
| intersection | pedestrian | 4+ branches      |  1.398201 | 0.196782 |  1.2e-12 |
| intersection | pedestrian | principal        |  0.611527 | 0.213033 |   0.0041 |
| intersection | pedestrian | connector        |  0.599240 | 0.237260 |   0.0115 |
| intersection | pedestrian | calmed           | -0.366461 | 0.297294 |    0.218 |
| intersection | pedestrian | traffic signal   |  0.477301 | 0.174795 |  0.00632 |
| intersection | pedestrian | dispersion $k$   |  1.104147 | 0.305857 | 0.000306 |

Table S4. Estimated coefficients and HC0 standard errors of the six SPFs. Local streets and three-branch intersections are the reference categories.

## Temporal validation

Models were fitted to 2024 and evaluated against 2025 in the same statistical units. The six cases cross two unit types with three participant groups. Likelihood uses fitted NB2 dispersion, with the Poisson expression at the boundary. Raw-history zero means are floored at 0.01 for likelihood and 0.5 in the sensitivity check; its MAE always uses unmodified counts. EB has higher mean log-likelihood under both floors but higher MAE than raw history in all six cases. EB improves on SPF under likelihood in five cases and ties for pedestrian corridors. Thus smoothing is favored under one score, not uniformly superior prediction. Spatial validation uses five folds of 500 m blocks; its paired score intervals ignore spatial dependence. Calibration concerns SPF, not independently calibrated EB posterior rates. One pair of years does not validate route-level crash probabilities.

| Unit         | Group      | Raw MAE | SPF MAE | EB MAE | Raw LL  | EB LL   |
|:-------------|:-----------|:--------|:--------|:-------|:--------|:--------|
| Corridor     | cycling    | 0.0653  | 0.0787  | 0.0785 | -0.2097 | -0.1659 |
| Corridor     | motorized  | 0.2710  | 0.3202  | 0.2918 | -0.6882 | -0.4940 |
| Corridor     | pedestrian | 0.0844  | 0.0889  | 0.0889 | -0.2474 | -0.1778 |
| Intersection | cycling    | 0.1151  | 0.1443  | 0.1342 | -0.2891 | -0.2275 |
| Intersection | motorized  | 0.4339  | 0.6371  | 0.4717 | -0.8547 | -0.6818 |
| Intersection | pedestrian | 0.1096  | 0.1338  | 0.1323 | -0.3435 | -0.2518 |

Table S5. 2024-to-2025 validation. MAE measures annual assigned event mass per unit; higher mean log-likelihood (LL) is better. Raw LL uses floor 0.01; complete scores accompany the electronic tables.
