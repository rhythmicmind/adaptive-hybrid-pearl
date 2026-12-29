# SCV-PE — Submission Folder and File Guide

This guide corresponds exactly to the appendix of `SCVPE_Final_Course_Report.pdf`.
All filenames below are copied unchanged from the latest renamed research archive.

**Read first:** final report → notebook 13 → integrated output archive. The optional official PEARL, CSL, REDDIT-MULTI-5K, and Elliptic stages in notebook 13 were not executed in the archived run.

```text
PEARL_SCVPE_Submission/
├── 00_Reports_and_Submission/
│   ├── SCVPE_Final_Course_Report.pdf
│   ├── SCVPE_Final_Report_Overleaf_Source.zip
│   ├── Week01_Research_Progress_and_Actionables.docx
│   ├── Week02_Adaptive_Hybrid_PE_Experimental_Findings.pdf
│   └── Week03_Encoder_Diagnostics_Progress_Slides.pdf
├── 01_Early_PE_Experiments/
│   ├── 01_Data_Collection_EDA_Benchmarks_Executed.ipynb
│   ├── 02_Adaptive_Hybrid_PE_Training_Pilot_Revised_Source.ipynb
│   ├── 03_Uncertainty_Expressiveness_Robustness_Extended_Executed.ipynb
│   ├── 04_RandomProbe_Encoder_FromScratch_LongRun_Executed.ipynb
│   ├── 05_Encoder_Collapse_Diagnostics_Recovery_Executed.ipynb
│   └── 06_Unified_PE_Research_Smoke_Executed.ipynb
├── 02_PARPE_Parity_Study/
│   ├── 07_PARPE_Parity_Quick_Executed.ipynb
│   ├── 08_PARPE_Parity_Full_Seed42_Executed.ipynb
│   └── 09_PARPE_Parity_Paper_ThreeSeeds_Executed.ipynb
├── 03_SCVPE_Control_Variates/
│   ├── 10_SCVPE_CV1_Control_Variates_Pilot_Executed.ipynb
│   ├── 11_SCVPE_CV2_Optimized_Control_Variates_Full_Executed.ipynb
│   ├── 12_SCVPE_CV3_Integrated_ThreeSeed_Core_Executed.ipynb
│   └── 13_SCVPE_Final_AllInOne_Core_Executed_OptionalStagesOff.ipynb
├── 04_Experimental_Output_Archives/
│   ├── PARPE_Parity_ThreeSeed_Results.zip
│   ├── SCVPE_Integrated_Core_ThreeSeed_Results.zip
│   ├── Week03_Encoder_Recovery_Results.zip
│   └── Week03_RandomProbe_LongRun_Results.zip
├── 90_Archived_Versions/
│   ├── 02_Adaptive_Hybrid_PE_Training_Pilot_Original_Source.ipynb
│   ├── 03_Uncertainty_Expressiveness_Robustness_Earlier_Executed.ipynb
│   ├── 04_RandomProbe_Encoder_FromScratch_QuickRun_Executed.ipynb
│   ├── PEARL_Week03_Original_Collected_Archive.zip
│   └── Week03_RandomProbe_QuickRun_Results.zip
├── README_FIRST.md
└── FILE_RENAME_MANIFEST.csv
```

## Recommended reading order

1. `00_Reports_and_Submission/SCVPE_Final_Course_Report.pdf` — report and results.
2. `03_SCVPE_Control_Variates/13_SCVPE_Final_AllInOne_Core_Executed_OptionalStagesOff.ipynb` — full core research notebook.
3. `04_Experimental_Output_Archives/SCVPE_Integrated_Core_ThreeSeed_Results.zip` — results, checkpoints, splits, and CSV tables.
4. Earlier `01`–`12` notebooks — development history, pilots, and replication checks.

**Evidence boundary:** The official R-PEARL, CSL, REDDIT-MULTI-5K and Elliptic modules are present only as protocols in the saved all-in-one notebook and must not be reported as completed experiments.

**Archive note:** `90_Archived_Versions` documents superseded code and runs. It need not be submitted if the professor wants a minimal bundle, provided final experiments and their evidence remain.
