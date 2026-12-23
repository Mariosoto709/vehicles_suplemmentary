# S2. Experimental domains and operational inputs

N8, N20 and N50 indicate the number of delivery customers. The three neighborhoods are B10 (Sant Antoni), B04 (Ribera) and B08 (Antiga Esquerra); the travel modes are driving, cycling and walking. Customers are official street addresses; each receives between 1 and 15 parcels (7.5 on average), and the demand profile of a given size is the same in the three neighborhoods. Deliveries start and end at Vanapedal-Estació de França for B04 and at Ecopol-Mercat del Ninot for B08 and B10. The five seeds vary the search, not the instance. In N50, one customer address in B08 (slot 30) and one in B10 (slot 44) whose delivery point could not be associated with a supported unit were replaced, before any reference or search was run, by the first eligible address in a fixed pseudo-random order that does not depend on coefficients, costs or results. Addresses were sampled uniformly without replacement from numbered official postal records with an identifiable street, unambiguous neighborhood membership, and unique postal identifiers and coordinates. Eligibility replacements followed the deterministic address order, without reference to favorable cost or H outcomes.

| Domain          | Parcels | Reference   | Capacity | Cost/km | Labor/hour |
|:----------------|:--------|:------------|:---------|:--------|:-----------|
| N8-B04-cycling  | 60      | Exact       | 60       | 0.42    | 12.00      |
| N8-B04-driving  | 60      | Exact       | 300      | 0.25    | 12.00      |
| N8-B04-walking  | 60      | Exact       | 20       | 0.00    | 12.00      |
| N8-B08-cycling  | 60      | Exact       | 60       | 0.42    | 12.00      |
| N8-B08-driving  | 60      | Exact       | 300      | 0.25    | 12.00      |
| N8-B08-walking  | 60      | Exact       | 20       | 0.00    | 12.00      |
| N8-B10-cycling  | 60      | Exact       | 60       | 0.42    | 12.00      |
| N8-B10-driving  | 60      | Exact       | 300      | 0.25    | 12.00      |
| N8-B10-walking  | 60      | Exact       | 20       | 0.00    | 12.00      |
| N20-B04-cycling | 150     | Preliminary | 60       | 0.42    | 12.00      |
| N20-B04-driving | 150     | Preliminary | 300      | 0.25    | 12.00      |
| N20-B04-walking | 150     | Preliminary | 20       | 0.00    | 12.00      |
| N20-B08-cycling | 150     | Preliminary | 60       | 0.42    | 12.00      |
| N20-B08-driving | 150     | Preliminary | 300      | 0.25    | 12.00      |
| N20-B08-walking | 150     | Preliminary | 20       | 0.00    | 12.00      |
| N20-B10-cycling | 150     | Preliminary | 60       | 0.42    | 12.00      |
| N20-B10-driving | 150     | Preliminary | 300      | 0.25    | 12.00      |
| N20-B10-walking | 150     | Preliminary | 20       | 0.00    | 12.00      |
| N50-B04-cycling | 375     | Preliminary | 60       | 0.42    | 12.00      |
| N50-B04-driving | 375     | Preliminary | 300      | 0.25    | 12.00      |
| N50-B04-walking | 375     | Preliminary | 20       | 0.00    | 12.00      |
| N50-B08-cycling | 375     | Preliminary | 60       | 0.42    | 12.00      |
| N50-B08-driving | 375     | Preliminary | 300      | 0.25    | 12.00      |
| N50-B08-walking | 375     | Preliminary | 20       | 0.00    | 12.00      |
| N50-B10-cycling | 375     | Preliminary | 60       | 0.42    | 12.00      |
| N50-B10-driving | 375     | Preliminary | 300      | 0.25    | 12.00      |
| N50-B10-walking | 375     | Preliminary | 20       | 0.00    | 12.00      |

Table S2. Benchmark domains and operating inputs.

All operational inputs, including preparation, service and maximum duration, appear in [OPERATIONAL_PARAMETERS.csv](../data/OPERATIONAL_PARAMETERS.csv). [FINAL_INVENTORY.csv](../data/FINAL_INVENTORY.csv) identifies the domains and reference classes; [SEEDS_AND_COSTS_27.csv](../data/SEEDS_AND_COSTS_27.csv) records instance SHA-256 values and generation and optimization seeds. A reference front applies to the path catalog and operating model of its domain, not to an unconstrained citywide optimum.

Operating inputs were adopted from the versioned internal GLIMS configuration and frozen as scenario assumptions. Capacities come from the vehicle-model records; monetary rates come from the separate cost catalog. These inputs are not estimates calibrated to observed delivery operations.
