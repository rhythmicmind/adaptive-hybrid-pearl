#!/usr/bin/env python3
"""Basic offline integrity checks for the archived research repository."""
from pathlib import Path
import json,csv,zipfile

ROOT=Path(__file__).resolve().parents[1]
notebooks=sorted((ROOT/'notebooks').rglob('*.ipynb'))
assert len(notebooks)==13, f'Expected 13 notebooks, found {len(notebooks)}'
for path in notebooks:
    obj=json.loads(path.read_text(encoding='utf8'))
    assert obj.get('cells') and obj.get('nbformat')==4, f'Invalid notebook: {path}'
print(f'PASS: {len(notebooks)} notebook JSON files')

main=ROOT/'artifacts/SCVPE_Integrated_Core_ThreeSeed_Results.zip'
with zipfile.ZipFile(main) as z:
    assert z.testzip() is None, 'CRC failure in integrated results ZIP'
    cfg=json.loads(z.read('SCVPE_FINAL_REPORTABLE/final_stage_status.json'))
    assert cfg.get('cv3')=='COMPLETED'
    assert cfg.get('official')=='NOT_RUN'
    assert cfg.get('finance_classification')=='NOT_COMPLETED'
print('PASS: integrated archive + stage status')

for part in ['SCVPE_CV3_calibration_safe/HELDOUT_mean_p90_precision_audit.csv',
             'SCVPE_CV3_calibration_safe/HELDOUT_latency_graph_bootstrap.csv',
             'SCVPE_CV3_calibration_safe/frozen_policy_choices.csv']:
    file=ROOT/'results/integrated'/part
    with file.open(newline='',encoding='utf8') as fp:
        assert list(csv.DictReader(fp)), f'Empty: {file}'
print('PASS: CV-3 audit and timing records')
print('PASS: key research files are present (does not rerun GPU experiments)')
