# Results and limitations

## Confirmed observations in the final integrated run

| Finding | Evidence | Interpretation |
|---|---|---|
| Structural CV vs antithetic at M = 16 | Variance reduction approximately 64.7%, 74.9%, 60.3% for seeds 42, 43, and 44 | A large residual variance reduction on the evaluated encoder/fold |
| CV-3 cached latency | About 27–30% lower than fixed antithetic M = 64 for calibration-selected budgets 16 or 32 | Cached high-precision advantage in this measured setup |
| CV-3 cold latency | Small improvements; graph-level bootstrap intervals include zero | No robust cold-inference speed claim |
| Seed 43 precision | Mean ratio roughly 1.018, p90 ratio roughly 0.900; upper CI can exceed 1.05 | Point estimate within target; not a high-confidence guarantee |
| Classification | No-PE GNN and joint-loss encoder both approximately 91.0% across three seeds | Estimator accuracy is not equivalent to better predictions |

The three seeds share one test fold. The CV-3 final test uses 64 sampled graphs per seed for variance, and timing uses 16 timed graphs per seed. See the exact CSVs for their confidence intervals and values; rounding differs between exported tables and report figures.

## What was investigated but not established

- Early adaptive M and parity-aware controllers did not reliably outperform carefully selected fixed-budget methods after controller overhead.
- Higher probe sensitivity did not establish better downstream classification.
- The trained PEARL-inspired encoder did not consistently separate certain hard 1-WL-indistinguishable graph pairs.
- Orthogonal probes were explored, but no general improvement over fixed antithetic sampling was established.
- This work does not establish an expressiveness theorem for original PEARL or a new universal variance-reduction theorem.

## Generalization gaps

1. Original R-PEARL architecture remains an uncompleted comparison.
2. REDDIT-MULTI-5K and CSL are coded as optional studies but not completed in the archive.
3. Elliptic Bitcoin financial evaluation is future work.
4. More independent folds and repeated latency runs would be required for a strong generalization claim.
5. Structural control variates have preprocessing overhead. Their value depends on precision requirements and graph reuse.
