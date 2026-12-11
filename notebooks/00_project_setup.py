# %% Verify project paths and Python interpreter
import sys
from config.settings import IUCN_MASTER, GBIF_MATCHES, GBIF_QC_AUDIT
print("Python:", sys.executable)
for name, path in [("IUCN master", IUCN_MASTER), ("GBIF matches", GBIF_MATCHES), ("GBIF QC audit", GBIF_QC_AUDIT)]:
    print(name, "FOUND" if path.exists() else "MISSING", path)
