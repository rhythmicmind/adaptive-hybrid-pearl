# Files and purpose

## Notebooks

`notebooks/01_early_pe`: the exploration, adaptive/hybrid work and encoder diagnosis. Notebook 02 is source-only; its pilot numerical findings were documented in the Week 2 progress report.

`notebooks/02_parity_study`: initial parity quick/full studies, followed by the three-seed completed evaluation.

`notebooks/03_control_variates`: the CV-1 pilot, independently executed CV-2 full run, integrated CV-3, and final all-in-one executed core. Notebook 13 contains optional experiment code that has not been fully exercised.

## Results

`results/` contains readable CSV/JSON/PNG outputs. `artifacts/` contains the original result ZIPs, including models and other non-CSV assets necessary for resuming in Kaggle.

## Reports

`reports/SCVPE_Final_Course_Report.pdf` is the final submitted project write-up. `reports/latex_project/` contains its editable LaTeX source and compilation assets. `reports/progress/` contains earlier progress documentation. The report's appendix uses a separate course-submission tree; this repository uses a flatter, GitHub-friendly structure.

## Exclusions

No raw REDDIT or ZINC datasets are included; download through the notebook's dataset loaders. We have not duplicated the external PEARL paper PDF (see its original publication). Obsolete scratch notebooks, nested overlapping ZIP copies, and old generated report variants were intentionally omitted.
