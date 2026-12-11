# Wildlife Species Risk Assessment

Starter workspace for the AN1 Project Review 3 project using:
- Generalized Additive Models (GAM)
- Bayesian Model Averaging (BMA)
- Ensemble Learning

## Setup
Open this folder in VS Code. In its terminal, activate your existing environment:
```bat
C:\Users\mitra\wildlife_env\Scripts\activate
```
Then run:
```bat
python -m pip install -r requirements.txt
python -m ipykernel install --user --name wildlife_env --display-name "Python (Wildlife Risk Assessment)"
```
Select the `Python (Wildlife Risk Assessment)` kernel in notebooks.

## Add your existing Google Drive files manually
Copy:
- `wildlife_species_master.csv` -> `data/raw/iucn/`
- `gbif_species_matches_complete.csv` -> `data/raw/gbif/`
- `gbif_taxonomic_quality_audit.csv` -> `data/raw/gbif/`
- synonym API checkpoint CSVs -> `data/raw/gbif/synonym_checkpoints/`

Keep raw source files unchanged.

## Workflow
Run notebooks in order:
1. `00_project_setup.py`
2. `01_taxonomic_qc.py`
3. `02_occurrence_acquisition.py`
4. `03_environmental_data.py`
5. `04_eda_feature_engineering.py`
6. `05_gam.py`
7. `06_bma.py`
8. `07_ensemble.py`
9. `08_evaluation.py`
10. `09_reporting.py`

These are starter notebooks/scripts, not completed analyses. They deliberately contain TODOs and do not invent results.

## Scientific safeguards
- Do not use IUCN `threatStatus` as a predictor if it defines the target.
- GBIF occurrence counts are not population size or abundance.
- Do not label a species threatened because it has zero GBIF records.
- Exclude or separately handle Data Deficient, Extinct, Extinct in the Wild and legacy categories; document the target definition.
- Reject `HIGHERRANK` GBIF matches for species-level occurrence retrieval.
- Review fuzzy, doubtful and synonym matches before use.
- Preserve original taxon names/keys alongside resolved values.
- Account for spatial sampling bias and prefer spatially aware validation.
- Observational associations are not proof of causation.

## Hardware note
Your 16 GB RAM and 4 GB RTX 2050 are suitable for moderate modelling. Process large files in chunks. XGBoost GPU training was tested successfully in your environment; GAM/BMA can run on CPU.
