# Adaptive & Hybrid PEARL

**Random-probe graph positional encodings: sampling, encoder diagnostics, and structural control variates**

Graph Theory research project at **IIT Madras Zanzibar**. We started with the ICLR 2025 PEARL framework, tested adaptive sampling and hybrid node identifiers, and then studied how to estimate learned positional encodings with less Monte Carlo noise.

**Researchers:** Sri Advaita Varakavi and Saleh Abdillahi Saleh  
**Faculty guide:** Prof. Manoj Kumar  
**Project period:** November–December 2026  
**Status:** Course project completed; external validation remains future work.

## Summary

PEARL constructs graph positional encodings by processing random node inputs (probes) with a GNN and averaging the outputs. More probes improve precision but require more computation. Our study examines how sampling can be made more efficient without retraining an already trained encoder.

We investigated adaptive probe budgets, hybrid random/structural inputs, encoder probe sensitivity, antithetic sampling, and graph-derived control variates. The most useful estimator combines opposite-sign probe pairs with centered structural moments of graph-propagated Gaussian inputs.

### Main findings

| Evaluation | Result | Scope |
|---|---|---|
| Structural control variates vs. fixed antithetic | **60–75% lower estimator variance** at M = 16 | Three seeds, one REDDIT-BINARY fold, 64 sampled test graphs per seed |
| Independently selected high-precision operating point | **Approximately 29% less cached estimation latency** | Calibration-selected budgets, compared against antithetic M = 64 |
| Cold inference | Small observed improvement; uncertainty intervals include no improvement | Graph preprocessing included |
| Graph classification | **No reliable accuracy improvement** over the GNN without positional encodings | No-PE GNN and joint-loss model both ~91% mean test accuracy |

The precision results do **not** establish a faster graph classifier, a universally better positional encoding, or an improvement to the official R-PEARL model. See [Results and limitations](docs/RESULTS_AND_LIMITATIONS.md).

![Variance by sampling method](results/integrated/PARPE_CV2_full/A_variance_vs_M.png)

## From the original paper to our experiments

1. **Dataset analysis.** REDDIT-BINARY contains 2,000 discussion graphs of widely varying size. Class-average sizes differ (approximately 641 vs. 218 nodes), so a graph-size/degree baseline is essential.
2. **Adaptive & hybrid PEARL pilots.** Compared fixed and adaptive probe budgets, random versus hybrid node identifiers, and structural controls.
3. **Probe sensitivity.** Strong classification accuracy could coexist with almost no response to random probes; sample convergence alone was not evidence of useful positional information.
4. **Parity and antithetic sampling.** Paired probes `z` and `-z` cancelled odd variation and reduced estimation error, but a pilot-based adaptive policy added cost without improving on fixed antithetic sampling.
5. **Structural control variates (CV-1/CV-2).** Used centered zero-/one-/two-hop squared graph-propagation signals to reduce the residual variance left after antithetic pairing. CV-2 optimized preprocessing and caching.
6. **Calibration-safe evaluation (CV-3).** Selected coefficients and budgets on calibration graphs and evaluated the frozen choices on held-out graphs. Measured variance and cold/cached GPU inference separately.

### Mathematical idea

For graph `G`, probe `z`, and a trained encoder `f`, PEARL-style averaging estimates `E[f(G,z)]`. Antithetic sampling uses `[f(G,z)+f(G,-z)]/2`. For graph propagation operator `P` and standard Gaussian `z`,

`E[(P^k z)_i^2] = [P^k (P^k)^T]_(i,i)`.

Subtracting the known expected second moment produces a centered structural control. Fixed coefficients fitted on separate calibration graphs preserve the expected encoding; whether they reduce variance must be verified empirically. These are applications of established variance-reduction principles, not claims of inventing antithetic sampling or control variates.

## Repository guide

| Path | Contents |
|---|---|
| [`notebooks/01_early_pe/`](notebooks/01_early_pe/) | Notebooks 01–06: EDA, early sampling, encoder diagnosis/recovery |
| [`notebooks/02_parity_study/`](notebooks/02_parity_study/) | Notebooks 07–09: quick, full and three-seed parity studies |
| [`notebooks/03_control_variates/`](notebooks/03_control_variates/) | Notebooks 10–13: CV-1, CV-2, CV-3 and integrated pipeline |
| [`results/`](results/) | Browsable experiment tables, configurations, per-graph results and figures |
| [`artifacts/`](artifacts/) | Complete output archives containing checkpoints and Kaggle resume inputs |
| [`reports/`](reports/) | Final report (PDF), editable LaTeX project and progress reports |
| [`presentation/`](presentation/) | Concise research presentation |
| [`docs/`](docs/) | Reproduction steps, file map, experimental history and limitations |

**Start here:** [Final report](reports/SCVPE_Final_Course_Report.pdf) · [Executed integrated notebook](notebooks/03_control_variates/13_SCVPE_Final_AllInOne_Core_Executed_OptionalStagesOff.ipynb) · [Reproduction guide](docs/REPRODUCE.md)

## Reproducing the study

The notebooks were developed for **Kaggle with GPU acceleration**. Datasets are downloaded when network access is enabled. Notebook 13 can train the core model from scratch, or resume CV-2/CV-3 using `artifacts/SCVPE_Integrated_Core_ThreeSeed_Results.zip` attached as a Kaggle input.

See [docs/REPRODUCE.md](docs/REPRODUCE.md) for the run modes, archive structure, software environment, and expected output files. Do not run all 13 notebooks in order as though they were required stages: several are standalone alternatives or exploratory runs.

## Limits and future work

- Experiments used a custom **PEARL-inspired** encoder, not the official author's R-PEARL implementation.
- All three seeds share a single REDDIT-BINARY test fold; there is no completed multi-fold generalization study.
- The optional official PEARL, CSL, REDDIT-MULTI-5K, and Elliptic modules in notebook 13 **were not completed** in the archived execution.
- For seed 43, the confidence interval does not establish the predefined 5% variance allowance with high confidence.
- Follow-up: reproduce official R-PEARL, test structural benchmarks and additional folds, then evaluate efficiency in repeated financial or security graph queries.

## References

- C. I. Kanatsoulis *et al.*, [Learning Efficient Positional Encodings with Graph Neural Networks](https://github.com/ehejin/Pearl-PE), ICLR 2025.
- M. Eliasof *et al.*, *Graph Positional Encoding via Random Feature Propagation*, ICML 2023.
- K. Xu *et al.*, *How Powerful are Graph Neural Networks?*, ICLR 2019.

For technical definitions, detailed methods, tables, limitations and acknowledgments, see the [final report](reports/SCVPE_Final_Course_Report.pdf). This repository is an archive of an academic project; no peer-reviewed publication is claimed.
