# Small API connectivity test only; this does not download occurrence records.
import pandas as pd
from config.settings import GBIF_QC_AUDIT, INTERIM
from src.gbif import coordinate_occurrence_count

df = pd.read_csv(GBIF_QC_AUDIT, nrows=20)
usable = df[
    df["Match_Type"].astype(str).str.upper().eq("EXACT")
    & df["Taxonomic_Status"].astype(str).str.upper().eq("ACCEPTED")
]
rows = []
for key in usable["GBIF_Key"].dropna().astype(int):
    try:
        rows.append({"GBIF_Key": key, "Coordinate_Occurrence_Count": coordinate_occurrence_count(key), "Error": ""})
        print(rows[-1])
    except Exception as exc:
        rows.append({"GBIF_Key": key, "Coordinate_Occurrence_Count": None, "Error": str(exc)})
INTERIM.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(INTERIM / "occurrence_count_smoke_test.csv", index=False)
