# %% Taxonomic quality review
import pandas as pd
from config.settings import GBIF_QC_AUDIT
qc = pd.read_csv(GBIF_QC_AUDIT)
print("Shape:", qc.shape)
print(qc["Primary_QC_Category"].value_counts(dropna=False))
print(pd.crosstab(qc["Match_Type"], qc["Taxonomic_Status"]))
# TODO: merge completed synonym API checkpoints; manually review fuzzy/doubtful matches.
