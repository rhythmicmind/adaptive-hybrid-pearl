# Reproducing the experiments

## Scope

The main completed study is **REDDIT-BINARY, one fold, seeds 42/43/44**, with three trained checkpoints and frozen-encoder sampling comparisons. `notebooks/03_control_variates/13_SCVPE_Final_AllInOne_Core_Executed_OptionalStagesOff.ipynb` is the last executed integrated notebook. The official R-PEARL/CSL/REDDIT-MULTI-5K/Elliptic stages are in its source code but were not executed in the saved results.

## Software and hardware

The archived integrated run recorded:

- Python 3.13.16
- PyTorch 2.11.0+cu130
- CUDA-enabled Kaggle GPU
- PyTorch Geometric and scientific Python packages

These are recorded environment details, not a guarantee that the identical CUDA/PyTorch builds remain available. Kaggle images change; the notebooks should be treated as historical execution records. Install appropriate PyTorch and PyTorch Geometric versions for the selected GPU runtime; `requirements.txt` lists the general scientific dependencies.

## Quick verification of the archive

```bash
python scripts/verify_research_files.py
```

This checks notebook JSON and the principal CSV/JSON records, without downloading datasets or running GPUs.

## Running the experiments in Kaggle

1. Upload any notebook of interest to Kaggle. Enable a GPU, and Internet access for the first dataset download.
2. To train the integrated core from scratch, use notebook 13 with `RUN_CORE_FROM_SCRATCH=True`. This is computationally expensive.
3. To reuse existing models, attach `artifacts/SCVPE_Integrated_Core_ThreeSeed_Results.zip` as a Kaggle input, then set `RUN_CORE_FROM_SCRATCH=False`, `RUN_CV2=True` and `RUN_CV3=True`. Check the notebook's own configuration for the artifact discovery variables.
4. Run all cells relevant to the selected stage. Preserve the ZIP produced by Kaggle, plus the notebook with its execution outputs.
5. Do not label optional modules as completed unless their status file and experiment tables show a successful run.

The archive has the directory layout:

```text
PARPE_study_paper/                # three-seed training, splits, model checkpoints
PARPE_CV2_full/                   # fixed-encoder control-variate comparison
SCVPE_CV3_calibration_safe/       # calibrated budgets, held-out tests, timing
SCVPE_FINAL_REPORTABLE/          # run manifest, stage status, figures
```

For the executed final run, `SCVPE_FINAL_REPORTABLE/final_stage_status.json` records CV-3 as completed and external stages as not run/not completed.

## Where to find the key results

- Model classification: `results/integrated/PARPE_study_paper/model_results.csv`
- CV-2 variance: `results/integrated/PARPE_CV2_full/variance_summary.csv`
- CV-3 chosen budgets: `results/integrated/SCVPE_CV3_calibration_safe/frozen_policy_choices.csv`
- Held-out variance and p90 audit: `results/integrated/SCVPE_CV3_calibration_safe/HELDOUT_mean_p90_precision_audit.csv`
- Paired timing intervals: `results/integrated/SCVPE_CV3_calibration_safe/HELDOUT_latency_graph_bootstrap.csv`
- Reuse break-even calculation: `results/integrated/SCVPE_CV3_calibration_safe/HELDOUT_reuse_breakeven.csv`
- Run status: `results/integrated/SCVPE_FINAL_REPORTABLE/final_stage_status.json`

## Evaluation rules

- Keep calibration separate from test evaluation.
- Compare estimators at equal **total encoder evaluations** or independently selected matched precision.
- Distinguish cached from cold inference; cold includes the graph-statistics setup.
- Do not interpret repeated samples or random seeds as independent dataset folds.
- The reference encoding is an independent finite-sample approximation, not an exact expectation.
- Do not claim a numerical difference is statistically reliable solely because its point estimate meets a threshold.

## Checkpoint safety

Only load `.pt` files you trust. PyTorch checkpoints can contain serialized objects, so treat archives and externally downloaded checkpoints as potentially unsafe. Use restrictive `torch.load` options where supported by the existing checkpoint format.
