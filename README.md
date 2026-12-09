# TrialReplay

TrialReplay reviews before-and-after benchmark timings collected in matched blocks. It shows each paired result, its exact two-sided randomization p-value, and a reproducible percentile bootstrap interval for the mean difference.

~~~sh
python -m unittest discover -v
python cli.py example.csv
python app.py
~~~

Open http://127.0.0.1:8096. Compare the consistent and mixed fixtures, then rerun after excluding the largest absolute change. The default fixture returns 2/1024 as its exact p-value. The exclusion is an exploratory sensitivity check and its result should not be reported as a new primary test.

Select **Omit each block in turn** to check whether one result dominates the reported mean. The workbench sorts each refit by absolute change in the mean and reports its signed shift and exact p-value. The p-values are exploratory comparisons on overlapping samples.

## Assumptions and validation

The sign-flip null assumes condition labels are exchangeable independently within blocks, as with independently randomized order in a crossover benchmark under a sharp null. Thermal drift, shared-cache carryover, run-order bias, or autocorrelation can break that design. Collect paired blocks under controlled conditions and predeclare the endpoint. The sample data are synthetic.

The statistic is the absolute sum of integer pair differences. Gray-code enumeration changes one sign at a time and counts ties in the tail. Tests check it against exhaustive sign-vector multiplication. The bootstrap resamples blocks with replacement 4,000 times with an explicit seed. Its percentile bounds capture variation across the observed pairs and can be fragile at small sample sizes. Exact enumeration costs O(2^n), so the engine caps n at 16.
