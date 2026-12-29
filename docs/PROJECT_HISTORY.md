# Experiment history

The numbered notebooks document the development of the project. They are not 13 mandatory sequential commands.

| Notebook(s) | Experiment | What changed |
|---|---|---|
| 01 | Dataset EDA | Graph size, degree, class balance, Laplacian timing, 10-fold split preparation |
| 02–03 | Adaptive M, hybrid IDs, graph pairs | Fixed vs adaptive samples; random vs degree-based identifiers; robustness and equivariance |
| 04 | From-scratch longer encoder training | Investigated trained random-probe sensitivity, calibration, and structural separation |
| 05 | Encoder diagnostics and recovery | Initializations, residual paths, diffusion auxiliary loss |
| 06 | Unified smoke workflow | Combined diagnostics and controls in a small pilot |
| 07–09 | Parity study | Even/odd decomposition, antithetic sampling, adapted budgets; three-seed paper-mode evaluation |
| 10 | CV-1 | Structural control-variate prototype |
| 11 | CV-2 | Selective computation, caching, cold/cached timing and matched-variance comparisons |
| 12–13 | CV-3 integrated | Calibration-safe precision selection, held-out evaluation, and final status records |

**Important:** The integrated notebook has source code for optional external benchmarks but those modules were disabled or unfinished in the archived run. Source code presence is not evidence that an experiment completed.

See [REPRODUCE.md](REPRODUCE.md) for current file locations and archive conventions.
