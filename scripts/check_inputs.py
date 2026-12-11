from config.settings import IUCN_MASTER, GBIF_MATCHES, GBIF_QC_AUDIT

for label, path in [
    ("IUCN master", IUCN_MASTER),
    ("GBIF matches", GBIF_MATCHES),
    ("GBIF taxonomic QC audit", GBIF_QC_AUDIT),
]:
    print(f"{label}: {'FOUND' if path.exists() else 'MISSING'}")
    print(path)
